'use strict';
/**
 * Xray-core integration: turn a parsed profile into a real Xray config,
 * run the core, and expose its logs to the UI.
 */

const fs = require('node:fs');
const path = require('node:path');
const net = require('node:net');
const { spawn, execFileSync } = require('node:child_process');

const DATA_DIR = process.env.SETARE_DATA_DIR || path.join(__dirname, '..', 'data');
const CONFIG_PATH = path.join(DATA_DIR, 'xray-config.json');

const SUPPORTED_BY_XRAY = new Set(['vmess', 'vless', 'trojan', 'ss', 'socks', 'http']);

/* ------------------------------------------------------------- config ---- */
function streamSettings(p) {
  const out = { network: p.network === 'h2' ? 'h2' : p.network, security: p.security };

  if (p.security === 'tls') {
    out.tlsSettings = {
      serverName: p.sni || p.host || p.address,
      allowInsecure: Boolean(p.allowInsecure),
      fingerprint: p.fp || undefined,
      alpn: p.alpn ? p.alpn.split(',').map((s) => s.trim()).filter(Boolean) : undefined,
    };
  } else if (p.security === 'reality') {
    out.realitySettings = {
      serverName: p.sni || p.host || p.address,
      fingerprint: p.fp || 'chrome',
      publicKey: p.pbk,
      shortId: p.sid || '',
      spiderX: p.spx || '/',
      show: false,
    };
  }

  if (p.network === 'ws') {
    out.wsSettings = {
      path: p.path || '/',
      headers: p.host ? { Host: p.host } : {},
    };
  } else if (p.network === 'grpc') {
    out.grpcSettings = {
      serviceName: p.serviceName || '',
      multiMode: p.mode === 'multi',
    };
  } else if (p.network === 'xhttp' || p.network === 'splithttp') {
    out.xhttpSettings = { path: p.path || '/', host: p.host || p.sni || undefined, mode: p.mode || 'auto' };
  } else if (p.network === 'h2' || p.network === 'http') {
    out.httpSettings = { path: p.path || '/', host: [p.host || p.sni || p.address] };
  } else if (p.network === 'tcp' && p.headerType === 'http') {
    out.tcpSettings = {
      header: {
        type: 'http',
        request: {
          version: '1.1',
          method: 'GET',
          path: [p.path || '/'],
          headers: { Host: [p.host || p.sni || p.address] },
        },
      },
    };
  }
  return out;
}

function outboundFor(p) {
  if (!SUPPORTED_BY_XRAY.has(p.protocol)) {
    throw new Error(`Xray از پروتکل ${p.protocol.toUpperCase()} پشتیبانی نمی‌کند. از sing-box یا هسته دیگر استفاده کنید.`);
  }
  if (p.protocol === 'vmess') {
    return {
      protocol: 'vmess',
      settings: {
        vnext: [{
          address: p.address,
          port: Number(p.port),
          users: [{ id: p.uuid, alterId: Number(p.aid) || 0, security: p.scy || 'auto' }],
        }],
      },
      streamSettings: streamSettings(p),
    };
  }
  if (p.protocol === 'vless') {
    return {
      protocol: 'vless',
      settings: {
        vnext: [{
          address: p.address,
          port: Number(p.port),
          users: [{ id: p.uuid, encryption: 'none', flow: p.flow || '' }],
        }],
      },
      streamSettings: streamSettings(p),
    };
  }
  if (p.protocol === 'trojan') {
    return {
      protocol: 'trojan',
      settings: {
        servers: [{ address: p.address, port: Number(p.port), password: p.password }],
      },
      streamSettings: streamSettings(p),
    };
  }
  if (p.protocol === 'ss') {
    return {
      protocol: 'shadowsocks',
      settings: {
        servers: [{
          address: p.address,
          port: Number(p.port),
          method: p.method,
          password: p.password,
        }],
      },
      streamSettings: { network: 'tcp', security: 'none' },
    };
  }
  throw new Error(`پروتکل ناشناخته: ${p.protocol}`);
}

function buildConfig(profile, settings) {
  const routingRules = [
    { type: 'field', ip: ['geoip:private'], outboundTag: 'direct' },
  ];
  if (settings.routing === 'bypass-ir') {
    routingRules.push(
      { type: 'field', domain: ['domain:ir', 'geosite:category-ir'], outboundTag: 'direct' },
      { type: 'field', ip: ['geoip:ir'], outboundTag: 'direct' },
    );
  }

  return {
    log: { loglevel: settings.logLevel || 'warning' },
    dns: {
      servers: ['1.1.1.1', '8.8.8.8', 'localhost'],
    },
    inbounds: [
      {
        tag: 'socks-in',
        listen: '127.0.0.1',
        port: Number(settings.socksPort),
        protocol: 'socks',
        settings: { auth: 'noauth', udp: true, userLevel: 0 },
        sniffing: { enabled: true, destOverride: ['http', 'tls', 'quic'], routeOnly: false },
      },
      {
        tag: 'http-in',
        listen: '127.0.0.1',
        port: Number(settings.httpPort),
        protocol: 'http',
        settings: { allowTransparent: false },
        sniffing: { enabled: true, destOverride: ['http', 'tls', 'quic'], routeOnly: false },
      },
    ],
    outbounds: [
      { ...outboundFor(profile), tag: 'proxy' },
      { protocol: 'freedom', tag: 'direct', settings: { domainStrategy: 'UseIP' } },
      { protocol: 'blackhole', tag: 'block', settings: {} },
    ],
    routing: { domainStrategy: 'AsIs', domainMatcher: 'hybrid', rules: routingRules },
  };
}

module.exports = { buildConfig, CONFIG_PATH, SUPPORTED_BY_XRAY };
