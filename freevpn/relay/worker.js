// worker.js — a private, free VLESS-over-WebSocket relay on Cloudflare Workers.
//
// Why this exists: the public configs FreeVPN collects can die at any moment.
// With a Cloudflare account (free plan, no card, no server) you can run *your
// own* relay for yourself and a few friends, so there is always a fallback
// that nobody else can burn.
//
// Deploy (2 minutes):
//   1. https://dash.cloudflare.com → Workers & Pages → Create → Worker
//   2. paste this file (and vless.js next to it, or inline it) → Deploy
//   3. Settings → Variables → add  UUID = <your uuid>   (generate one below)
//   4. open https://<worker>.workers.dev/  → it prints your subscription URL
//
// Generate a UUID:  node -e "console.log(crypto.randomUUID())"
//
// Optional variables:
//   UUID        required, one or more comma separated UUIDs
//   PROXYIP     optional, host:port of a VLESS proxy to chain to (ProxyIP)
//   SUBPATH     optional, path that serves the subscription (default /sub)
//   WORKER_NAME optional, label used in the subscription names

import { connect } from "cloudflare:sockets";

import {
  base64Utf8,
  CMD,
  buildVlessLink,
  isValidUuid,
  listFrom,
  parseVlessRequest,
  uuidEquals,
  vlessResponseHeader,
} from "./vless.js";

const WS_PATH = "/ws";
const MAX_HEADER = 4096;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const upgrade = (request.headers.get("Upgrade") || "").toLowerCase();

    if (upgrade === "websocket") {
      return handleWebSocket(request, env, url);
    }
    if (url.pathname === (env.SUBPATH || "/sub")) {
      return handleSubscription(request, env, url);
    }
    return handleIndex(request, env, url);
  },
};

// ---------------------------------------------------------------------- //
// WebSocket → VLESS relay
// ---------------------------------------------------------------------- //
async function handleWebSocket(request, env, url) {
  const uuids = listFrom(env.UUID);
  if (!uuids.length || !uuids.every(isValidUuid)) {
    return new Response("UUID variable is missing or invalid", { status: 500 });
  }

  const pair = new WebSocketPair();
  const [client, server] = Object.values(pair);
  server.accept();

  let remote = null;
  let remoteWriter = null;
  let headerDone = false;
  let pending = new Uint8Array(0);

  const closeAll = () => {
    try {
      remote?.close();
    } catch (_) {}
    try {
      server.close();
    } catch (_) {}
  };

  const flush = async (chunk) => {
    if (!remoteWriter) return;
    try {
      await remoteWriter.write(chunk);
    } catch (_) {
      closeAll();
    }
  };

  server.addEventListener("message", async (event) => {
    const data = event.data;
    const bytes =
      data instanceof ArrayBuffer
        ? new Uint8Array(data)
        : new Uint8Array(await new Response(data).arrayBuffer());

    if (headerDone) {
      await flush(bytes);
      return;
    }

    pending = concat(pending, bytes);
    if (pending.length > MAX_HEADER) {
      closeAll();
      return;
    }

    const parsed = parseVlessRequest(pending);
    if (!parsed.ok) {
      if (pending.length < 64) return; // wait for more bytes
      closeAll();
      return;
    }
    if (parsed.command !== CMD.TCP) {
      closeAll();
      return;
    }
    if (!uuids.some((id) => uuidEquals(id, parsed.uuid))) {
      closeAll();
      return;
    }

    headerDone = true;
    try {
      remote = connect({ hostname: parsed.address, port: parsed.port });
      remoteWriter = remote.writable.getWriter();
      await remoteWriter.write(vlessResponseHeader());
      if (parsed.payload.length) await flush(parsed.payload);
    } catch (_) {
      closeAll();
      return;
    }

    remote.closed.catch(() => {}).finally(() => closeAll());
    pump(remote, server, closeAll);
  });

  server.addEventListener("close", closeAll);
  server.addEventListener("error", closeAll);

  return new Response(null, { status: 101, webSocket: client });
}

async function pump(remote, server, onDone) {
  const reader = remote.readable.getReader();
  try {
    while (true) {
      const { value, done } = await reader.read();
      if (done) break;
      if (value?.byteLength) server.send(value);
    }
  } catch (_) {
    // fall through to close
  } finally {
    try {
      reader.releaseLock();
    } catch (_) {}
    onDone();
  }
}

function concat(a, b) {
  if (!a.length) return b;
  if (!b.length) return a;
  const out = new Uint8Array(a.length + b.length);
  out.set(a, 0);
  out.set(b, a.length);
  return out;
}

// ---------------------------------------------------------------------- //
// subscription + landing page
// ---------------------------------------------------------------------- //
const CLEAN_IPS = [
  "104.16.0.0",
  "104.17.0.0",
  "104.18.0.0",
  "104.19.0.0",
  "104.20.0.0",
  "172.64.0.0",
  "172.67.0.0",
  "162.159.0.0",
];

function buildLinks(request, env) {
  const url = new URL(request.url);
  const host = url.hostname;
  const hostHeader = request.headers.get("Host") || host;
  const uuids = listFrom(env.UUID).filter(isValidUuid);
  const name = env.WORKER_NAME || "FreeVPN edge";
  const links = [];
  for (const [index, uuid] of uuids.entries()) {
    // direct hostname
    links.push(
      buildVlessLink({
        host: hostHeader,
        uuid,
        path: WS_PATH,
        name: `${name} ${index + 1}`,
      }),
    );
    // clean-IP variants: SNI/Host stay the worker hostname, the TCP target
    // is a Cloudflare anycast address (survives DNS based blocking)
    for (const ip of CLEAN_IPS.slice(0, 4)) {
      links.push(
        buildVlessLink({
          host: hostHeader,
          uuid,
          path: WS_PATH,
          address: ip,
          name: `${name} ${index + 1} · ${ip}`,
        }),
      );
    }
  }
  return links;
}

function handleSubscription(request, env, url) {
  const links = buildLinks(request, env);
  if (!links.length) {
    return new Response("UUID variable is missing or invalid\n", {
      status: 500,
      headers: { "content-type": "text/plain; charset=utf-8" },
    });
  }
  const body = base64Utf8(links.join("\n"));
  return new Response(body, {
    headers: {
      "content-type": "text/plain; charset=utf-8",
      "profile-title": "FreeVPN edge",
      "profile-update-interval": "12",
      "cache-control": "no-store",
    },
  });
}

function handleIndex(request, env, url) {
  const links = buildLinks(request, env);
  const ready = links.length > 0;
  const subUrl = `${url.origin}${env.SUBPATH || "/sub"}`;
  const html = `<!doctype html><html lang="fa" dir="rtl"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FreeVPN edge</title>
<style>
body{font-family:system-ui,Tahoma,sans-serif;background:#0f1115;color:#e8eaed;padding:22px;line-height:1.8}
code{background:#1b1f27;padding:2px 6px;border-radius:6px;direction:ltr;display:inline-block}
a{color:#7aa2ff}
.card{background:#171a21;border:1px solid #232733;border-radius:14px;padding:16px;margin-bottom:14px}
.ok{color:#45d17a}.bad{color:#ff6b6b}
</style>
<h2>FreeVPN edge relay</h2>
<div class="card">
<p>وضعیت: ${
    ready
      ? '<span class="ok">آماده — UUID تنظیم شده است</span>'
      : '<span class="bad">UUID تنظیم نشده — در Settings → Variables یک UUID بسازید</span>'
  }</p>
<p>لینک اشتراک: <code>${subUrl}</code></p>
<p>این لینک را در v2rayNG / Hiddify / NekoBox به‌صورت «Import from URL» اضافه کنید.</p>
</div>
<div class="card">
<p>اگر دامنهٔ workers.dev در شبکه‌تان مسدود است، نسخه‌های «clean IP» را
امتحان کنید: همان UUID و همان مسیر، ولی آدرس سرور یکی از IPهای کلادفلر است
(در ساب اشتراک از قبل ساخته شده‌اند).</p>
</div>
</html>`;
  return new Response(html, {
    headers: { "content-type": "text/html; charset=utf-8" },
  });
}
