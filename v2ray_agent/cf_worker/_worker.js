/**
 * VLESS over WebSocket — a proxy that runs on Cloudflare's free plan.
 *
 * Why this exists: a *public* config is shared by thousands of people and dies
 * in days. A Worker is yours alone, costs nothing, needs no card and no VPS,
 * and if the hostname gets blocked you can move it to another IP or domain in
 * two minutes instead of hunting for a new subscription.
 *
 *   inbound : VLESS over WebSocket+TLS (TLS terminated by Cloudflare's edge)
 *   outbound: cloudflare:sockets TCP connect, optional PROXYIP fallback
 *   UDP     : DNS (port 53) is answered over DNS-over-HTTPS, everything else
 *             is refused — Workers have no UDP API
 *   no REALITY / XTLS flow: both need raw TCP on the server side, which the
 *             edge does not give us
 *
 * Deploy: Workers & Pages → Create → Worker → paste this file → set the
 * variables UUID (mandatory) and optionally PATH / PROXYIP → Deploy.
 * Then open https://<worker>.<sub>.workers.dev/ for the client link.
 */

import { connect } from 'cloudflare:sockets';

const enc = new TextEncoder();
const dec = new TextDecoder();

const CMD_TCP = 1;
const CMD_UDP = 2;

const ATYP_IPV4 = 1;
const ATYP_DOMAIN = 2;
const ATYP_IPV6 = 3;

const DOH = 'https://1.1.1.1/dns-query';

/* ------------------------------------------------------------------ utils */

function uuidToBytes(uuid) {
  const hex = uuid.replace(/-/g, '').toLowerCase();
  if (hex.length !== 32) return null;
  const out = new Uint8Array(16);
  for (let i = 0; i < 16; i++) {
    const b = parseInt(hex.slice(i * 2, i * 2 + 2), 16);
    if (Number.isNaN(b)) return null;
    out[i] = b;
  }
  return out;
}

function sameBytes(a, b) {
  if (a.length !== b.length) return false;
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) return false;
  return true;
}

function toU8(data) {
  if (data instanceof Uint8Array) return data;
  if (data instanceof ArrayBuffer) return new Uint8Array(data);
  if (ArrayBuffer.isView(data)) {
    return new Uint8Array(data.buffer, data.byteOffset, data.byteLength);
  }
  return new Uint8Array(0);
}

function concat(a, b) {
  const out = new Uint8Array(a.length + b.length);
  out.set(a, 0);
  out.set(b, a.length);
  return out;
}

/**
 * A fresh deploy with no variables still has to work: derive a stable UUID from
 * the worker's own hostname instead of refusing to start. Set UUID in the
 * dashboard to replace it with a secret of your own.
 */
async function effectiveUuid(env, request) {
  const explicit = (env.UUID || '').trim().toLowerCase();
  if (/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/.test(explicit)) {
    return explicit;
  }
  const host = new URL(request.url).host;
  const data = enc.encode(`${host}|${env.PATH || '/'}|vless-on-workers`);
  const digest = new Uint8Array(await crypto.subtle.digest('SHA-256', data));
  const hex = Array.from(digest.slice(0, 16))
    .map((b) => b.toString(16).padStart(2, '0'))
    .join('');
  return `${hex.slice(0, 8)}-${hex.slice(8, 12)}-4${hex.slice(13, 16)}-a${hex.slice(17, 20)}-${hex.slice(20, 32)}`;
}

/* ------------------------------------------------------- VLESS header */

/**
 * Returns {uuid, cmd, host, port, rest} or {need: n} when more bytes are
 * required, or null when the buffer cannot be a VLESS header at all.
 */
function parseHeader(buf) {
  if (buf.length < 18) return { need: 18 };

  const uuid = buf.slice(1, 17);
  let i = 17;
  const addonLen = buf[i];
  i += 1;
  if (buf.length < i + addonLen + 4) return { need: i + addonLen + 4 };
  i += addonLen;

  const cmd = buf[i];
  i += 1;
  const port = (buf[i] << 8) | buf[i + 1];
  i += 2;
  const atyp = buf[i];
  i += 1;

  let host;
  if (atyp === ATYP_IPV4) {
    if (buf.length < i + 4) return { need: i + 4 };
    host = Array.from(buf.slice(i, i + 4)).join('.');
    i += 4;
  } else if (atyp === ATYP_DOMAIN) {
    if (buf.length < i + 1) return { need: i + 1 };
    const len = buf[i];
    i += 1;
    if (buf.length < i + len) return { need: i + len };
    host = dec.decode(buf.slice(i, i + len));
    i += len;
  } else if (atyp === ATYP_IPV6) {
    if (buf.length < i + 16) return { need: i + 16 };
    const parts = [];
    for (let k = 0; k < 8; k++) {
      parts.push(((buf[i + k * 2] << 8) | buf[i + k * 2 + 1]).toString(16));
    }
    host = parts.join(':');
    i += 16;
  } else {
    return null;
  }

  if (!host || !port) return null;
  return { uuid, cmd, host, port, rest: buf.slice(i) };
}

/* --------------------------------------------------------------- DNS hop */

async function dnsOverHttps(query) {
  const res = await fetch(DOH, {
    method: 'POST',
    headers: { 'content-type': 'application/dns-message', accept: 'application/dns-message' },
    body: query,
  });
  if (!res.ok) throw new Error(`doh ${res.status}`);
  return new Uint8Array(await res.arrayBuffer());
}

/* -------------------------------------------------------------- session */

function replyHeader() {
  // version 0, no addons, no command
  return new Uint8Array([0, 0]);
}

async function runTcp(ws, host, port, env, firstPayload) {
  const target = { hostname: host.includes(':') ? `[${host}]` : host, port };
  let socket;
  try {
    socket = connect(target);
  } catch (err) {
    // optional relay fallback (a proxyIP that still speaks plain TCP)
    const relay = (env.PROXYIP || '').trim();
    if (!relay) throw err;
    const [rHost, rPort] = relay.split(':');
    socket = connect({ hostname: rHost, port: Number(rPort) || 443 });
  }

  const writer = socket.writable.getWriter();
  let chain = Promise.resolve();
  const send = (chunk) => {
    chain = chain.then(() => writer.write(chunk)).catch(() => {});
    return chain;
  };

  if (firstPayload && firstPayload.length) await send(firstPayload);

  socket.readable
    .pipeTo(
      new WritableStream({
        write(chunk) {
          ws.send(chunk);
        },
      }),
    )
    .catch(() => {});

  return {
    write: (chunk) => send(chunk),
    close: () => {
      try { writer.close(); } catch { /* already gone */ }
      try { socket.close(); } catch { /* already gone */ }
    },
  };
}

function runUdp(ws, firstPayload) {
  const queue = [];
  let pending = firstPayload ? toU8(firstPayload) : new Uint8Array(0);

  const answer = async (packet) => {
    try {
      const res = await dnsOverHttps(packet);
      ws.send(concat(replyHeader(), res));
    } catch {
      ws.close(1011, 'doh failed');
    }
  };

  const drain = () => {
    while (pending.length >= 2) {
      const len = (pending[0] << 8) | pending[1];
      if (pending.length < 2 + len) return;
      const packet = pending.slice(2, 2 + len);
      pending = pending.slice(2 + len);
      queue.push(packet);
      void answer(packet);
    }
  };
  drain();

  return {
    write(chunk) {
      pending = concat(pending, toU8(chunk));
      drain();
    },
    close() {
      try { ws.close(1000); } catch { /* already gone */ }
    },
  };
}

async function handleVless(request, env, expected) {
  if (!expected) {
    return new Response('worker has no usable UUID', { status: 500 });
  }

  const pair = new WebSocketPair();
  const [client, server] = Object.values(pair);
  server.accept();

  let buffer = new Uint8Array(0);
  let session = null;
  let state = 'header'; // header → connecting → open
  let queued = [];
  let closed = false;

  const fail = (why) => {
    if (closed) return;
    closed = true;
    try { server.close(1008, why); } catch { /* already gone */ }
  };

  const open = (s) => {
    if (closed) return s.close();
    session = s;
    state = 'open';
    const pending = queued;
    queued = [];
    for (const chunk of pending) session.write(chunk);
  };

  server.addEventListener('message', (event) => {
    if (closed) return;
    const chunk = toU8(event.data);

    if (state === 'open') return session.write(chunk);
    if (state === 'connecting') return queued.push(chunk);

    buffer = concat(buffer, chunk);
  const head = parseHeader(buffer);
    if (!head) return fail('bad header');
    if (head.need) return; // wait for the rest
    if (!sameBytes(head.uuid, expected)) return fail('wrong uuid');

    const rest = head.rest;
    buffer = new Uint8Array(0);
    if (head.cmd === CMD_TCP) {
      state = 'connecting';
      server.send(replyHeader());
      runTcp(server, head.host, head.port, env, rest)
        .then(open)
        .catch((err) => fail(`connect failed: ${err.message}`));
    } else if (head.cmd === CMD_UDP) {
      state = 'connecting';
      server.send(replyHeader());
      open(runUdp(server, rest));
    } else {
      fail('unsupported command');
    }
  });

  server.addEventListener('close', () => {
    closed = true;
    if (session) session.close();
  });
  server.addEventListener('error', () => {
    closed = true;
    if (session) session.close();
  });

  return new Response(null, { status: 101, webSocket: client });
}

/* ------------------------------------------------------------- pages */

function clientLink(request, env, uuid) {
  const wsPath = (env.PATH && env.PATH !== '' ? env.PATH : '/');
  const host = new URL(request.url).host;
  const q = new URLSearchParams({ encryption: 'none', security: 'tls', sni: host, type: 'ws', host, path: `${wsPath}?ed=2048`, fp: 'chrome' });
  return `vless://${uuid}@${host}:443?${q.toString()}#cf-worker`;
}

function infoPage(request, env, uuid) {
  const link = clientLink(request, env, uuid);
  const derived = !(env.UUID || '').trim();
  return `<!doctype html><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>ok</title>
<body style="font-family:system-ui;max-width:42rem;margin:2rem auto;padding:0 1rem;line-height:1.9">
<h1 style="margin-bottom:.2rem">سرورت آماده است</h1>
<p style="color:#666;margin-top:0">این آدرس مخصوص خودت است. لینک زیر را در Hiddify یا v2rayNG ایمپورت کن.</p>
<pre id="link" style="white-space:pre-wrap;word-break:break-all;background:#f4f4f4;padding:1rem;border-radius:8px;font-size:12px;direction:ltr;text-align:left">${link}</pre>
<button onclick="navigator.clipboard.writeText(document.getElementById('link').textContent.trim());this.textContent='کپی شد ✓'"
 style="padding:.7rem 1.2rem;font-size:1rem;border:0;border-radius:8px;background:#111;color:#fff">کپی لینک</button>
<p style="color:#666;font-size:13px">UUID: <code dir="ltr">${uuid}</code></p>
${derived ? '<p style="color:#a35;font-size:13px">این UUID از روی آدرس worker ساخته شده. برای امنیت بیشتر، در Settings → Variables یک <code>UUID</code> از <span dir="ltr">uuidgenerator.net/version4</span> بگذار و دوباره Deploy کن.</p>' : ''}
</body>`;
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const wsPath = env.PATH && env.PATH !== '' ? env.PATH : '/';
    const upgrade = (request.headers.get('Upgrade') || '').toLowerCase();

    const uuid = await effectiveUuid(env, request);

    if (upgrade === 'websocket') {
      if (url.pathname !== wsPath) return new Response('not found', { status: 404 });
      return handleVless(request, env, uuidToBytes(uuid));
    }
    if (url.pathname === '/' || url.pathname === '/link') {
      return new Response(infoPage(request, env, uuid), {
        headers: { 'content-type': 'text/html; charset=utf-8' },
      });
    }
    return new Response('not found', { status: 404 });
  },
};
