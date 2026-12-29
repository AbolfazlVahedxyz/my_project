'use strict';
/** Runs and controls the Xray-core process. */

const fs = require('node:fs');
const path = require('node:path');
const net = require('node:net');
const https = require('node:https');
const { spawn, execFileSync } = require('node:child_process');
const { buildConfig, CONFIG_PATH } = require('./xray');
const store = require('./store');
const { extractZip } = require('./zip');

const DATA_DIR = store.DATA_DIR;
const CORE_DIR = path.join(DATA_DIR, 'core');
const MAX_LOG_LINES = 500;

const state = {
  status: 'disconnected', // disconnected | connecting | connected | error
  profileId: null,
  profileName: '',
  startedAt: null,
  socksPort: null,
  httpPort: null,
  error: null,
  corePath: '',
  coreVersion: '',
  lastExit: null,
};

let child = null;
const logs = [];
let logSeq = 0;

/* ---------------------------------------------------------------- utils -- */
function pushLog(line, stream = 'core') {
  const clean = String(line).replace(/\u001b\[[0-9;]*m/g, '').trimEnd();
  if (!clean) return;
  logs.push({ seq: ++logSeq, at: Date.now(), stream, line: clean });
  if (logs.length > MAX_LOG_LINES) logs.splice(0, logs.length - MAX_LOG_LINES);
}

function logSince(since = 0) {
  return logs.filter((l) => l.seq > since);
}

function portFree(port, host = '127.0.0.1') {
  return new Promise((resolve) => {
    const srv = net.createServer();
    srv.once('error', () => resolve(false));
    srv.once('listening', () => srv.close(() => resolve(true)));
    srv.listen(port, host);
  });
}

async function pickPort(preferred) {
  for (let p = Number(preferred); p < Number(preferred) + 60; p++) {
    // eslint-disable-next-line no-await-in-loop
    if (await portFree(p)) return p;
  }
  throw new Error('هیچ پورت آزادی پیدا نشد');
}

function tcpReachable(port, host = '127.0.0.1') {
  return new Promise((resolve) => {
    const s = net.connect({ port, host });
    const done = (v) => { s.destroy(); resolve(v); };
    s.once('connect', () => done(true));
    s.once('error', () => done(false));
    s.setTimeout(400, () => done(false));
  });
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

/* --------------------------------------------------------------- binary -- */
function candidatePaths(settings = {}) {
  const list = [];
  if (settings.corePath) list.push(settings.corePath);
  if (process.env.SETARE_CORE) list.push(process.env.SETARE_CORE);
  list.push(
    path.join(CORE_DIR, process.platform === 'win32' ? 'xray.exe' : 'xray'),
    path.join(__dirname, '..', 'bin', process.platform === 'win32' ? 'xray.exe' : 'xray'),
    '/usr/local/bin/xray',
    '/usr/bin/xray',
    '/opt/homebrew/bin/xray',
    '/usr/local/xray/xray',
  );
  return list.filter(Boolean);
}

function findBinary(settings = {}) {
  for (const candidate of candidatePaths(settings)) {
    try {
      const st = fs.statSync(candidate);
      if (st.isFile()) return candidate;
    } catch { /* keep looking */ }
  }
  try {
    const which = execFileSync(process.platform === 'win32' ? 'where' : 'which', ['xray'], {
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'ignore'],
    }).trim().split('\n')[0];
    if (which) return which;
  } catch { /* not in PATH */ }
  return '';
}

function readVersion(bin) {
  if (!bin) return '';
  try {
    const out = execFileSync(bin, ['version'], { encoding: 'utf8', timeout: 4000, stdio: ['ignore', 'pipe', 'ignore'] });
    const m = out.match(/Xray\s+([0-9][^\s]*)/i);
    return m ? `Xray ${m[1]}` : out.split('\n')[0].trim().slice(0, 60);
  } catch {
    return '';
  }
}

function detectCore(settings = {}) {
  const bin = findBinary(settings);
  const version = bin ? readVersion(bin) : '';
  return { path: bin, version, available: Boolean(bin) };
}

/* ------------------------------------------------------------- download -- */
function assetName() {
  const arch = process.arch; // x64 | arm64
  if (process.platform === 'linux') return arch === 'arm64' ? 'Xray-linux-arm64-v8a.zip' : 'Xray-linux-64.zip';
  if (process.platform === 'darwin') return arch === 'arm64' ? 'Xray-macos-arm64-v8a.zip' : 'Xray-macos-64.zip';
  if (process.platform === 'win32') return arch === 'arm64' ? 'Xray-windows-arm64-v8a.zip' : 'Xray-windows-64.zip';
  return 'Xray-linux-64.zip';
}

function caBundle() {
  const file = process.env.SETARE_CA_BUNDLE;
  if (!file) return undefined;
  try {
    return fs.readFileSync(file);
  } catch {
    return undefined;
  }
}

function httpsGet(url, redirects = 0) {
  return new Promise((resolve, reject) => {
    if (redirects > 6) return reject(new Error('redirect loop'));
    const req = https.get(url, {
      headers: { 'User-Agent': 'SetareNG/1.0', Accept: 'application/vnd.github+json' },
      timeout: 120000,
      ca: caBundle(),
    }, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        res.resume();
        resolve(httpsGet(res.headers.location, redirects + 1));
        return;
      }
      if (res.statusCode !== 200) {
        res.resume();
        reject(new Error(`HTTP ${res.statusCode} برای ${url}`));
        return;
      }
      const chunks = [];
      res.on('data', (c) => chunks.push(c));
      res.on('end', () => resolve(Buffer.concat(chunks)));
      res.on('error', reject);
    });
    req.on('error', reject);
    req.on('timeout', () => req.destroy(new Error('timeout')));
  });
}

async function downloadCore() {
  try {
    return await downloadCoreInner();
  } catch (err) {
    const msg = String(err.message || err);
    if (/certificate|TLS|socket|ECONN|ENOTFOUND|EAI_AGAIN|timeout/i.test(msg)) {
      throw new Error(
        `اتصال به GitHub برقرار نشد (${msg}). ` +
        'اگر شبکه‌ات گواهی سفارشی دارد SETARE_CA_BUNDLE را تنظیم کن، ' +
        'وگرنه xray را دستی نصب کن و مسیرش را در تنظیمات وارد کن.',
      );
    }
    throw err;
  }
}

async function downloadCoreInner() {
  const wanted = assetName();
  pushLog(`download: looking for ${wanted} …`, 'app');
  const release = JSON.parse((await httpsGet('https://api.github.com/repos/XTLS/Xray-core/releases/latest')).toString('utf8'));
  const asset = (release.assets || []).find((a) => a.name === wanted)
    || (release.assets || []).find((a) => a.name.startsWith(wanted.replace('.zip', '')));
  if (!asset) throw new Error(`فایل ${wanted} در آخرین نسخهٔ Xray پیدا نشد`);

  pushLog(`download: ${asset.name} (${(asset.size / 1048576).toFixed(1)} MB)`, 'app');
  const zip = await httpsGet(asset.browser_download_url);

  fs.mkdirSync(CORE_DIR, { recursive: true });
  for (const file of extractZip(zip)) {
    const target = path.join(CORE_DIR, path.basename(file.name));
    fs.writeFileSync(target, file.data);
    if (path.basename(file.name) === 'xray' || path.basename(file.name) === 'xray.exe') {
      fs.chmodSync(target, 0o755);
    }
  }
  const bin = path.join(CORE_DIR, process.platform === 'win32' ? 'xray.exe' : 'xray');
  if (!fs.existsSync(bin)) throw new Error('فایل اجرایی xray در آرشیو نبود');

  const version = readVersion(bin);
  store.updateSettings({ corePath: bin });
  pushLog(`download: installed ${version || 'xray'} at ${bin}`, 'app');
  return { path: bin, version };
}

/* ------------------------------------------------------------ lifecycle -- */
function isRunning() {
  return Boolean(child && child.exitCode === null);
}

async function start(profile, settings) {
  if (isRunning()) await stop();
  const core = detectCore(settings);
  if (!core.available) {
    throw new Error('هستهٔ Xray پیدا نشد. از تنظیمات، دانلود خودکار را بزنید یا مسیر xray را وارد کنید.');
  }

  const socksPort = await pickPort(settings.socksPort || 10808);
  const httpPort = await pickPort(socksPort + 1);
  if (socksPort !== Number(settings.socksPort) || httpPort !== Number(settings.httpPort)) {
    store.updateSettings({ socksPort, httpPort });
  }

  const config = buildConfig(profile, { ...settings, socksPort, httpPort });
  fs.mkdirSync(DATA_DIR, { recursive: true });
  fs.writeFileSync(CONFIG_PATH, JSON.stringify(config, null, 2));

  Object.assign(state, {
    status: 'connecting',
    profileId: profile.id,
    profileName: profile.name,
    startedAt: Date.now(),
    socksPort,
    httpPort,
    error: null,
    corePath: core.path,
    coreVersion: core.version,
    lastExit: null,
  });

  pushLog(`start: ${profile.protocol.toUpperCase()} ${profile.address}:${profile.port} (${profile.name})`, 'app');
  child = spawn(core.path, ['run', '-c', CONFIG_PATH], {
    stdio: ['ignore', 'pipe', 'pipe'],
    env: { ...process.env, XRAY_LOCATION_ASSET: CORE_DIR },
  });

  child.stdout.on('data', (d) => d.toString().split('\n').forEach((l) => pushLog(l, 'core')));
  child.stderr.on('data', (d) => d.toString().split('\n').forEach((l) => pushLog(l, 'core')));

  const exited = new Promise((resolve) => {
    child.once('exit', (code, signal) => {
      state.lastExit = { code, signal, at: Date.now() };
      resolve({ code, signal });
    });
    child.once('error', (err) => {
      state.lastExit = { code: -1, signal: null, at: Date.now(), error: err.message };
      resolve({ code: -1, error: err.message });
    });
  });

  // wait for the local inbound to answer
  for (let i = 0; i < 60; i++) {
    // eslint-disable-next-line no-await-in-loop
    if (await tcpReachable(socksPort)) {
      state.status = 'connected';
      state.startedAt = Date.now();
      pushLog(`start: ready — SOCKS 127.0.0.1:${socksPort} · HTTP 127.0.0.1:${httpPort}`, 'app');
      return { ...state };
    }
    const early = await Promise.race([exited, sleep(100).then(() => null)]);
    if (early) {
      state.status = 'error';
      const tail = logs.slice(-6).map((l) => l.line).join(' | ');
      state.error = `هسته اجرا نشد (${early.error || `کد ${early.code}`}). ${tail}`;
      pushLog(`error: ${state.error}`, 'app');
      child = null;
      throw new Error(state.error);
    }
  }

  state.status = 'error';
  state.error = 'هسته بالا آمد ولی پورت محلی پاسخ نداد';
  await stop();
  throw new Error(state.error);
}

async function stop() {
  if (child && child.exitCode === null) {
    const proc = child;
    child = null;
    pushLog('stop: terminating core …', 'app');
    proc.kill('SIGTERM');
    const dead = await Promise.race([
      new Promise((r) => proc.once('exit', () => r(true))),
      sleep(2500).then(() => false),
    ]);
    if (!dead) proc.kill('SIGKILL');
  }
  child = null;
  Object.assign(state, {
    status: 'disconnected',
    profileId: null,
    profileName: '',
    startedAt: null,
    error: null,
    socksPort: null,
    httpPort: null,
  });
  pushLog('stop: disconnected', 'app');
  return { ...state };
}

function status() {
  return {
    ...state,
    running: isRunning(),
    uptime: state.startedAt && state.status === 'connected' ? Date.now() - state.startedAt : 0,
    logSeq,
  };
}

process.on('exit', () => { if (child && child.exitCode === null) child.kill('SIGKILL'); });

module.exports = {
  start, stop, status, detectCore, downloadCore, logSince, pushLog, isRunning, CORE_DIR, state,
};
