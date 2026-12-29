#!/usr/bin/env node
'use strict';
/**
 * Setare NG — a Mahsa-NG-style V2Ray/Xray client.
 * Zero dependencies: node:http + the Xray core binary (optional, for tunneling).
 */

const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

const store = require('./lib/store');
const core = require('./lib/core');
const { parseText } = require('./lib/parser');
const { pingMany, tcpPing } = require('./lib/ping');
const { fetchSubscription } = require('./lib/subscription');
const { testThroughProxy } = require('./lib/proxyTest');

const PORT = Number(process.env.PORT) || 3000;
const HOST = process.env.HOST || '0.0.0.0';
const PUBLIC_DIR = path.join(__dirname, 'public');

store.load();

/* ------------------------------------------------------------- helpers --- */
const MIME = {
  '.html': 'text/html; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.png': 'image/png',
  '.woff2': 'font/woff2',
  '.txt': 'text/plain; charset=utf-8',
  '.ico': 'image/x-icon',
};

function json(res, code, data) {
  const body = JSON.stringify(data);
  res.writeHead(code, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    'Content-Length': Buffer.byteLength(body),
  });
  res.end(body);
}

function readBody(req, limit = 8 * 1024 * 1024) {
  return new Promise((resolve, reject) => {
    let size = 0;
    const chunks = [];
    req.on('data', (c) => {
      size += c.length;
      if (size > limit) {
        reject(new Error('body too large'));
        req.destroy();
        return;
      }
      chunks.push(c);
    });
    req.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
    req.on('error', reject);
  });
}

async function jsonBody(req) {
  const raw = await readBody(req);
  if (!raw) return {};
  try {
    return JSON.parse(raw);
  } catch {
    throw new Error('بدنهٔ درخواست JSON معتبر نیست');
  }
}

function publicProfile(p) {
  return {
    id: p.id,
    protocol: p.protocol,
    name: p.name,
    address: p.address,
    port: p.port,
    network: p.network,
    security: p.security,
    sni: p.sni,
    host: p.host,
    path: p.path,
    ping: p.ping ?? null,
    favorite: Boolean(p.favorite),
    source: p.source || '',
    subscriptionId: p.subscriptionId || '',
    addedAt: p.addedAt,
  };
}

function statePayload() {
  const db = store.get();
  const detected = core.detectCore(db.settings);
  return {
    settings: db.settings,
    selectedId: db.selectedId,
    profiles: db.profiles.map(publicProfile),
    subscriptions: db.subscriptions,
    connection: core.status(),
    core: { ...detected, configured: db.settings.corePath || '' },
    platform: { platform: process.platform, arch: process.arch, node: process.version },
  };
}

/* --------------------------------------------------------------- routes -- */
const routes = [];
function route(method, pattern, handler) {
  const keys = [];
  const regex = new RegExp(`^${pattern.replace(/:([a-zA-Z]+)/g, (_, k) => { keys.push(k); return '([^/]+)'; })}$`);
  routes.push({ method, regex, keys, handler });
}

route('GET', '/api/state', async (req, res) => json(res, 200, statePayload()));

route('GET', '/api/status', async (req, res) => json(res, 200, {
  connection: core.status(),
  core: core.detectCore(store.get().settings),
}));

route('GET', '/api/core', async (req, res) => json(res, 200, core.detectCore(store.get().settings)));

route('POST', '/api/core/download', async (req, res) => {
  try {
    const info = await core.downloadCore();
    json(res, 200, { ok: true, ...info, state: statePayload() });
  } catch (err) {
    json(res, 502, { ok: false, error: err.message });
  }
});

route('POST', '/api/import', async (req, res) => {
  const body = await jsonBody(req);
  const text = body.text || '';
  const { profiles, errors, skipped } = parseText(text);
  if (!profiles.length) {
    return json(res, 400, {
      ok: false,
      error: 'هیچ کانفیگ معتبری پیدا نشد. لینک‌های vless/vmess/trojan/ss را بچسبانید.',
      errors,
      skipped,
    });
  }
  const stat = store.upsertProfiles(profiles, {
    source: body.source || 'manual',
    subscriptionId: body.subscriptionId || '',
    favorite: Boolean(body.favorite),
  });
  return json(res, 200, { ok: true, ...stat, errors, skipped, state: statePayload() });
});

route('POST', '/api/profiles/:id/select', async (req, res, params) => {
  const db = store.get();
  if (!store.findProfile(params.id)) return json(res, 404, { ok: false, error: 'کانفیگ پیدا نشد' });
  db.selectedId = params.id;
  store.save();
  return json(res, 200, { ok: true, selectedId: db.selectedId });
});

route('POST', '/api/profiles/:id/favorite', async (req, res, params) => {
  const p = store.findProfile(params.id);
  if (!p) return json(res, 404, { ok: false, error: 'کانفیگ پیدا نشد' });
  const body = await jsonBody(req);
  p.favorite = body.favorite === undefined ? !p.favorite : Boolean(body.favorite);
  store.save();
  return json(res, 200, { ok: true, favorite: p.favorite });
});

route('DELETE', '/api/profiles/:id', async (req, res, params) => {
  const ok = store.removeProfile(params.id);
  return json(res, ok ? 200 : 404, { ok, state: statePayload() });
});

route('POST', '/api/ping', async (req, res) => {
  const body = await jsonBody(req);
  const db = store.get();
  const targets = body.ids && body.ids.length
    ? db.profiles.filter((p) => body.ids.includes(p.id))
    : db.profiles;
  if (!targets.length) return json(res, 200, { ok: true, results: [] });

  const started = Date.now();
  const results = await pingMany(targets, {
    timeout: Number(db.settings.pingTimeout) || 3000,
    concurrency: 10,
  });
  for (const r of results) store.setPing(r.id, r.ping);
  store.saveNow();
  return json(res, 200, {
    ok: true,
    took: Date.now() - started,
    results,
    profiles: db.profiles.map(publicProfile),
  });
});

route('POST', '/api/connect', async (req, res) => {
  const body = await jsonBody(req);
  const db = store.get();
  const id = body.id || db.selectedId;
  const profile = store.findProfile(id);
  if (!profile) return json(res, 400, { ok: false, error: 'اول یک کانفیگ انتخاب کنید' });
  db.selectedId = profile.id;
  try {
    const status = await core.start(profile, db.settings);
    return json(res, 200, { ok: true, connection: status, state: statePayload() });
  } catch (err) {
    return json(res, 500, { ok: false, error: err.message, connection: core.status(), state: statePayload() });
  }
});

route('POST', '/api/disconnect', async (req, res) => {
  const status = await core.stop();
  return json(res, 200, { ok: true, connection: status, state: statePayload() });
});

route('POST', '/api/test', async (req, res) => {
  const body = await jsonBody(req);
  const db = store.get();
  const st = core.status();
  if (st.status !== 'connected') {
    return json(res, 400, { ok: false, error: 'اول وصل شوید تا تست از طریق پروکسی انجام شود' });
  }
  try {
    const result = await testThroughProxy({
      proxyPort: st.httpPort,
      url: body.url || db.settings.testUrl,
    });
    return json(res, 200, { ok: true, ...result });
  } catch (err) {
    return json(res, 502, { ok: false, error: err.message });
  }
});

route('GET', '/api/logs', async (req, res, params, url) => {
  const since = Number(url.searchParams.get('since') || 0);
  return json(res, 200, { logs: core.logSince(since), seq: core.status().logSeq });
});

route('POST', '/api/settings', async (req, res) => {
  const body = await jsonBody(req);
  const allowed = ['corePath', 'socksPort', 'httpPort', 'routing', 'testUrl', 'pingTimeout', 'theme', 'autoPing', 'logLevel'];
  const patch = {};
  for (const key of allowed) {
    if (body[key] !== undefined) patch[key] = body[key];
  }
  if (patch.socksPort) patch.socksPort = Number(patch.socksPort);
  if (patch.httpPort) patch.httpPort = Number(patch.httpPort);
  if (patch.pingTimeout) patch.pingTimeout = Number(patch.pingTimeout);
  store.updateSettings(patch);
  return json(res, 200, { ok: true, state: statePayload() });
});

route('POST', '/api/subscriptions', async (req, res) => {
  const body = await jsonBody(req);
  const url = String(body.url || '').trim();
  if (!/^https?:\/\//i.test(url)) return json(res, 400, { ok: false, error: 'آدرس نامعتبر است' });
  const db = store.get();
  if (db.subscriptions.some((s) => s.url === url)) {
    return json(res, 400, { ok: false, error: 'این اشتراک قبلاً اضافه شده است' });
  }
  const sub = {
    id: crypto.randomBytes(5).toString('hex'),
    name: String(body.name || '').trim() || new URL(url).hostname,
    url,
    count: 0,
    updatedAt: null,
    error: null,
  };
  try {
    const text = await fetchSubscription(url);
    const { profiles, errors } = parseText(text);
    if (!profiles.length) throw new Error('در پاسخ اشتراک کانفیگی نبود');
    const stat = store.upsertProfiles(profiles, { source: 'subscription', subscriptionId: sub.id });
    sub.count = stat.total ? profiles.length : 0;
    sub.updatedAt = Date.now();
    if (errors.length) sub.warning = errors[0];
  } catch (err) {
    sub.error = err.message;
  }
  db.subscriptions.push(sub);
  store.save();
  return json(res, 200, { ok: !sub.error, error: sub.error || undefined, subscription: sub, state: statePayload() });
});

route('POST', '/api/subscriptions/:id/refresh', async (req, res, params) => {
  const db = store.get();
  const sub = db.subscriptions.find((s) => s.id === params.id);
  if (!sub) return json(res, 404, { ok: false, error: 'اشتراک پیدا نشد' });
  try {
    const text = await fetchSubscription(sub.url);
    const { profiles } = parseText(text);
    if (!profiles.length) throw new Error('در پاسخ اشتراک کانفیگی نبود');
    store.removeProfilesBySubscription(sub.id);
    store.upsertProfiles(profiles, { source: 'subscription', subscriptionId: sub.id });
    sub.count = profiles.length;
    sub.updatedAt = Date.now();
    sub.error = null;
    store.save();
    return json(res, 200, { ok: true, subscription: sub, state: statePayload() });
  } catch (err) {
    sub.error = err.message;
    store.save();
    return json(res, 502, { ok: false, error: err.message, subscription: sub });
  }
});

route('DELETE', '/api/subscriptions/:id', async (req, res, params) => {
  const db = store.get();
  const before = db.subscriptions.length;
  db.subscriptions = db.subscriptions.filter((s) => s.id !== params.id);
  if (db.subscriptions.length === before) return json(res, 404, { ok: false, error: 'اشتراک پیدا نشد' });
  const removedProfiles = Number(req.query?.keepProfiles) ? 0 : store.removeProfilesBySubscription(params.id);
  store.save();
  return json(res, 200, { ok: true, removedProfiles, state: statePayload() });
});

route('GET', '/api/export', async (req, res) => {
  const db = store.get();
  const links = db.profiles.map((p) => p.raw).filter(Boolean).join('\n');
  res.writeHead(200, {
    'Content-Type': 'text/plain; charset=utf-8',
    'Content-Disposition': 'attachment; filename="setare-subscription.txt"',
    'Cache-Control': 'no-store',
  });
  res.end(links);
});

route('GET', '/api/export/base64', async (req, res) => {
  const db = store.get();
  const links = db.profiles.map((p) => p.raw).filter(Boolean).join('\n');
  const body = Buffer.from(links, 'utf8').toString('base64');
  res.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8', 'Cache-Control': 'no-store' });
  res.end(body);
});

route('POST', '/api/reset', async (req, res) => {
  const body = await jsonBody(req);
  if (body.confirm !== 'delete-all') return json(res, 400, { ok: false, error: 'تأیید لازم است' });
  await core.stop();
  store.get().profiles = [];
  store.get().subscriptions = [];
  store.get().selectedId = null;
  store.saveNow();
  return json(res, 200, { ok: true, state: statePayload() });
});

/* --------------------------------------------------------------- static -- */
function serveStatic(req, res, pathname) {
  let rel = decodeURIComponent(pathname);
  if (rel === '/' || rel === '') rel = '/index.html';
  const filePath = path.join(PUBLIC_DIR, path.normalize(rel).replace(/^(\.\.[/\\])+/, ''));
  if (!filePath.startsWith(PUBLIC_DIR)) {
    res.writeHead(403).end('forbidden');
    return;
  }
  fs.stat(filePath, (err, st) => {
    if (err || !st.isFile()) {
      // SPA fallback
      const index = path.join(PUBLIC_DIR, 'index.html');
      fs.readFile(index, (e2, buf) => {
        if (e2) {
          res.writeHead(404, { 'Content-Type': 'text/plain; charset=utf-8' }).end('not found');
          return;
        }
        res.writeHead(200, { 'Content-Type': MIME['.html'], 'Cache-Control': 'no-cache' });
        res.end(buf);
      });
      return;
    }
    const ext = path.extname(filePath).toLowerCase();
    const headers = {
      'Content-Type': MIME[ext] || 'application/octet-stream',
      'Content-Length': st.size,
      'Cache-Control': ext === '.woff2' || ext === '.svg' || ext === '.png'
        ? 'public, max-age=604800'
        : 'no-cache',
    };
    res.writeHead(200, headers);
    fs.createReadStream(filePath).pipe(res);
  });
}

/* --------------------------------------------------------------- server -- */
const server = http.createServer(async (req, res) => {
  const url = new URL(req.url, `http://${req.headers.host || 'localhost'}`);
  const pathname = url.pathname;

  res.setHeader('X-Content-Type-Options', 'nosniff');

  if (req.method === 'OPTIONS') {
    res.writeHead(204, {
      'Access-Control-Allow-Origin': '*',
      'Access-Control-Allow-Methods': 'GET,POST,DELETE,PATCH,OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
    });
    res.end();
    return;
  }

  if (!pathname.startsWith('/api/')) {
    if (req.method !== 'GET' && req.method !== 'HEAD') {
      res.writeHead(405).end('method not allowed');
      return;
    }
    serveStatic(req, res, pathname);
    return;
  }

  for (const r of routes) {
    if (r.method !== req.method) continue;
    const m = r.regex.exec(pathname);
    if (!m) continue;
    const params = {};
    r.keys.forEach((k, i) => { params[k] = decodeURIComponent(m[i + 1]); });
    try {
      await r.handler(req, res, params, url);
    } catch (err) {
      if (!res.headersSent) json(res, 500, { ok: false, error: err.message });
      else res.end();
    }
    return;
  }

  json(res, 404, { ok: false, error: `مسیر پیدا نشد: ${req.method} ${pathname}` });
});

/* ------------------------------------------------------------- bootstrap -- */
function seedFromProject() {
  const db = store.get();
  const seedFile = process.env.SETARE_SEED_FILE || path.join(__dirname, '..', 'v2ray_agent', 'sub.txt');
  if (!fs.existsSync(seedFile)) return;
  try {
    const text = fs.readFileSync(seedFile, 'utf8');
    const { profiles } = parseText(text);
    if (!profiles.length) return;
    store.upsertProfiles(profiles, { source: 'project-sub' });
    core.pushLog(`seed: ${profiles.length} configs imported from ${path.basename(seedFile)}`, 'app');
  } catch (err) {
    core.pushLog(`seed failed: ${err.message}`, 'app');
  }
}

server.listen(PORT, HOST, () => {
  const db = store.get();
  if (!db.profiles.length) seedFromProject();
  const detected = core.detectCore(db.settings);
  console.log(`\n  ✦ Setare NG running at http://${HOST === '0.0.0.0' ? 'localhost' : HOST}:${PORT}`);
  console.log(`    configs: ${store.get().profiles.length} · xray: ${detected.version || 'not found'}`);
  console.log(`    data: ${store.DATA_DIR}\n`);
  core.pushLog(`app: listening on ${HOST}:${PORT}`, 'app');
  core.pushLog(`app: xray ${detected.version || 'not installed'}`, 'app');
});

process.on('SIGINT', async () => {
  await core.stop();
  store.saveNow();
  process.exit(0);
});
process.on('SIGTERM', async () => {
  await core.stop();
  store.saveNow();
  process.exit(0);
});
