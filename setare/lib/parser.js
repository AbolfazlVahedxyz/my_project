'use strict';
/**
 * Parser for V2Ray / Xray / sing-box share links.
 *
 * Supported: vmess://, vless://, trojan://, ss://, hysteria2:// (hy2://),
 *            tuic://, plus base64 subscription blobs (single blob or a list).
 * Anything else in the text is ignored, so pasting a whole web page works.
 */

const crypto = require('node:crypto');

const LINK_RE = /(?:vmess|vless|trojan|ss|hysteria2|hy2|tuic):\/\/[^\s<>"'`]+/gi;

const PROTOCOLS = ['vmess', 'vless', 'trojan', 'ss', 'hysteria2', 'tuic'];

function b64decode(text) {
  let s = String(text).trim().replace(/-/g, '+').replace(/_/g, '/');
  s = s.replace(/\s+/g, '');
  s += '='.repeat((4 - (s.length % 4)) % 4);
  return Buffer.from(s, 'base64').toString('utf8');
}

function looksBase64(text) {
  const s = String(text).trim().replace(/\s+/g, '');
  if (s.length < 16) return false;
  return /^[A-Za-z0-9+/=_-]+$/.test(s);
}

function splitHostPort(hostport) {
  const hp = String(hostport || '').trim();
  if (hp.startsWith('[')) {
    const end = hp.indexOf(']');
    if (end === -1) return [hp, 0];
    const host = hp.slice(1, end);
    const rest = hp.slice(end + 1);
    return [host, rest.startsWith(':') ? parseInt(rest.slice(1), 10) || 0 : 0];
  }
  const idx = hp.lastIndexOf(':');
  if (idx > 0) {
    const port = parseInt(hp.slice(idx + 1), 10);
    if (Number.isFinite(port)) return [hp.slice(0, idx), port];
  }
  return [hp, 0];
}

function normSecurity(v) {
  const s = String(v || '').trim().toLowerCase();
  if (s === 'reality') return 'reality';
  if (s === 'tls' || s === 'xtls' || s === 'ssl') return 'tls';
  return 'none';
}

function safeName(name, fallback) {
  const n = String(name || '').trim();
  return n || fallback;
}

function idFor(obj) {
  const key = [
    obj.protocol, (obj.address || '').toLowerCase(), obj.port,
    (obj.uuid || '').toLowerCase(), (obj.method || '').toLowerCase(),
    (obj.password || ''), (obj.network || '').toLowerCase(),
    (obj.security || '').toLowerCase(), (obj.sni || '').toLowerCase(),
    (obj.path || ''), (obj.serviceName || ''), (obj.pbk || '').toLowerCase(),
  ].join('|');
  return crypto.createHash('sha1').update(key).digest('hex').slice(0, 16);
}

function baseProfile(protocol, name, address, port) {
  return {
    id: '',
    protocol,
    name: '',
    address,
    port: Number(port) || 0,
    uuid: '',
    password: '',
    method: '',
    network: 'tcp',
    security: 'none',
    flow: '',
    sni: '',
    host: '',
    path: '',
    fp: '',
    alpn: '',
    pbk: '',
    sid: '',
    spx: '',
    headerType: '',
    serviceName: '',
    mode: '',
    authority: '',
    aid: '0',
    scy: 'auto',
    allowInsecure: false,
    raw: '',
    source: '',
    subscriptionId: '',
    favorite: false,
    addedAt: Date.now(),
    ping: null,
    _name: name,
  };
}

function finish(p) {
  p.name = safeName(p._name, `${p.protocol.toUpperCase()} ${p.address}:${p.port}`);
  delete p._name;
  p.id = idFor(p);
  return p;
}

/* ------------------------------------------------------------------ vmess */
function parseVmess(link) {
  let data;
  try {
    data = JSON.parse(b64decode(link.slice('vmess://'.length)));
  } catch {
    return null;
  }
  if (!data || !data.add) return null;
  const p = baseProfile('vmess', data.ps, String(data.add), parseInt(data.port, 10));
  p.uuid = String(data.id || '');
  p.aid = String(data.aid ?? '0');
  p.scy = String(data.scy || 'auto');
  p.network = String(data.net || 'tcp').toLowerCase();
  p.security = normSecurity(data.tls);
  p.host = String(data.host || '');
  p.path = String(data.path || '');
  p.sni = String(data.sni || data.host || '');
  p.alpn = String(data.alpn || '');
  p.fp = String(data.fp || '');
  p.headerType = String(data.type || '');
  return finish(p);
}

/* --------------------------------------------------------- vless / trojan */
function parseUrlLike(protocol, link) {
  let url;
  try {
    url = new URL(link);
  } catch {
    return null;
  }
  if (!url.hostname) return null;
  const q = url.searchParams;
  const cred = decodeURIComponent(url.username || '');
  const pass = decodeURIComponent(url.password || '');
  const name = decodeURIComponent((url.hash || '').slice(1));
  const p = baseProfile(protocol, name, url.hostname, parseInt(url.port, 10));

  p.network = (q.get('type') || q.get('net') || 'tcp').toLowerCase();
  p.security = normSecurity(q.get('security'));
  p.flow = q.get('flow') || '';
  p.sni = q.get('sni') || q.get('peer') || '';
  p.host = q.get('host') || '';
  p.path = q.get('path') || '';
  p.fp = q.get('fp') || '';
  p.alpn = q.get('alpn') || '';
  p.pbk = q.get('pbk') || '';
  p.sid = q.get('sid') || '';
  p.spx = q.get('spx') || '';
  p.headerType = q.get('headerType') || '';
  p.serviceName = q.get('serviceName') || q.get('servicename') || '';
  p.mode = q.get('mode') || '';
  p.authority = q.get('authority') || '';
  p.allowInsecure = ['1', 'true'].includes((q.get('allowInsecure') || '').toLowerCase());

  if (protocol === 'vless') {
    p.uuid = cred;
    if (q.get('encryption') === 'none' || !q.get('encryption')) p.security = p.security;
  } else if (protocol === 'trojan') {
    p.password = cred || pass;
  } else if (protocol === 'tuic') {
    p.uuid = cred;
    p.password = pass;
    p.network = 'tuic';
  }
  if (!p.path && p.network === 'ws') p.path = '/';
  return finish(p);
}

/* ------------------------------------------------------------ shadowsocks */
function parseSS(link) {
  let rest = link.slice('ss://'.length);
  let name = '';
  const hash = rest.indexOf('#');
  if (hash !== -1) {
    name = decodeURIComponent(rest.slice(hash + 1));
    rest = rest.slice(0, hash);
  }
  rest = rest.split('?')[0];

  let method = '';
  let password = '';
  let hostport = '';

  if (rest.includes('@')) {
    const at = rest.lastIndexOf('@');
    let userinfo = rest.slice(0, at);
    hostport = rest.slice(at + 1);
    if (!userinfo.includes(':')) {
      const dec = b64decode(userinfo);
      if (!dec.includes(':')) return null;
      userinfo = dec;
    } else {
      userinfo = decodeURIComponent(userinfo);
    }
    const i = userinfo.indexOf(':');
    method = userinfo.slice(0, i);
    password = userinfo.slice(i + 1);
  } else {
    const dec = b64decode(rest);
    const at = dec.lastIndexOf('@');
    if (at === -1) return null;
    const [m, ...pw] = dec.slice(0, at).split(':');
    method = m;
    password = pw.join(':');
    hostport = dec.slice(at + 1);
  }

  const [address, port] = splitHostPort(hostport);
  if (!address || !port) return null;
  const p = baseProfile('ss', name, address, port);
  p.method = method;
  p.password = password;
  return finish(p);
}

/* ------------------------------------------------------------- hysteria2 */
function parseHysteria2(link) {
  const url = new URL(link.replace(/^hy2:\/\//i, 'hysteria2://'));
  if (!url.hostname) return null;
  const q = url.searchParams;
  const p = baseProfile('hysteria2', decodeURIComponent((url.hash || '').slice(1)), url.hostname, parseInt(url.port, 10) || 443);
  p.password = decodeURIComponent(url.username || '') || url.password || '';
  p.network = 'hysteria2';
  p.security = 'tls';
  p.sni = q.get('sni') || '';
  p.alpn = q.get('alpn') || '';
  p.allowInsecure = ['1', 'true'].includes((q.get('insecure') || '').toLowerCase());
  p.mode = q.get('obfs') || '';
  return finish(p);
}

function parseOne(link) {
  try {
    const lower = link.toLowerCase();
    if (lower.startsWith('vmess://')) return parseVmess(link);
    if (lower.startsWith('vless://')) return parseUrlLike('vless', link);
    if (lower.startsWith('trojan://')) return parseUrlLike('trojan', link);
    if (lower.startsWith('ss://')) return parseSS(link);
    if (lower.startsWith('hysteria2://') || lower.startsWith('hy2://')) return parseHysteria2(link);
    if (lower.startsWith('tuic://')) return parseUrlLike('tuic', link);
  } catch {
    return null;
  }
  return null;
}

/**
 * Parse whatever the user pasted: one link, many links, a base64 blob, a
 * whole HTML/markdown page or a plain-text subscription.
 * @returns {{profiles: object[], errors: string[], skipped: number}}
 */
function parseText(input) {
  const text = String(input || '');
  const links = [];

  const direct = text.match(LINK_RE) || [];
  links.push(...direct);

  if (!links.length && looksBase64(text)) {
    const decoded = b64decode(text);
    const inner = decoded.match(LINK_RE) || [];
    links.push(...inner);
  }

  const seen = new Set();
  const profiles = [];
  const errors = [];
  let skipped = 0;

  for (let link of links) {
    link = link.replace(/[),.;]+$/, '');
    const p = parseOne(link);
    if (!p) {
      skipped++;
      if (errors.length < 5) errors.push(`لینک نامعتبر: ${link.slice(0, 48)}…`);
      continue;
    }
    if (!p.address || !p.port) {
      skipped++;
      continue;
    }
    p.raw = link;
    if (seen.has(p.id)) continue;
    seen.add(p.id);
    profiles.push(p);
  }

  return { profiles, errors, skipped };
}

module.exports = { parseText, parseOne, b64decode, PROTOCOLS };
