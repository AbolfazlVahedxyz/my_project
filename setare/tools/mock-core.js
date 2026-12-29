#!/usr/bin/env node
'use strict';
/**
 * DEV ONLY — a tiny stand-in for the Xray binary.
 *
 * It reads the generated Xray config, checks it looks sane, then listens on
 * the SOCKS/HTTP inbound ports and tunnels HTTP CONNECT requests straight to
 * the destination. This lets you exercise the whole app (connect, logs, the
 * "real test" button) on a machine where downloading xray-core is not
 * possible. It is NOT a proxy client and gives no privacy.
 *
 * usage: node tools/mock-core.js run -c data/xray-config.json
 */
const fs = require('node:fs');
const net = require('node:net');

const args = process.argv.slice(2);
const cfgIdx = args.indexOf('-c');
if (cfgIdx === -1) {
  console.error('mock-core: missing -c <config>');
  process.exit(2);
}
const cfg = JSON.parse(fs.readFileSync(args[cfgIdx + 1], 'utf8'));
const out = cfg.outbounds?.[0];
if (!out || !out.protocol) {
  console.error('mock-core: config has no proxy outbound');
  process.exit(1);
}
console.log(`mock-core: outbound=${out.protocol} nitems=${JSON.stringify(out.settings).length} bytes`);
if (!cfg.inbounds?.length) {
  console.error('mock-core: no inbounds');
  process.exit(1);
}

function tunnel(socket) {
  let buf = '';
  let connected = false;

  socket.once('data', (chunk) => {
    buf += chunk.toString('latin1');
    const end = buf.indexOf('\r\n\r\n');
    if (end === -1) return socket.destroy();
    const first = buf.split('\r\n')[0];
    const [method, target] = first.split(' ');
    if (method !== 'CONNECT') {
      socket.end('HTTP/1.1 405 Method Not Allowed\r\n\r\n');
      return;
    }
    const [host, port] = target.split(':');
    const upstream = net.connect({ host, port: Number(port) || 443 }, () => {
      connected = true;
      socket.write('HTTP/1.1 200 Connection Established\r\n\r\n');
      const rest = buf.slice(end + 4);
      if (rest) upstream.write(Buffer.from(rest, 'latin1'));
      socket.pipe(upstream);
      upstream.pipe(socket);
      console.log(`mock-core: tunnel ${host}:${port || 443}`);
    });
    upstream.on('error', (err) => {
      console.log(`mock-core: tunnel failed ${host} ${err.message}`);
      if (!connected) socket.end('HTTP/1.1 502 Bad Gateway\r\n\r\n');
      else socket.destroy();
    });
    socket.on('error', () => upstream.destroy());
  });
  socket.on('error', () => {});
}

for (const inbound of cfg.inbounds) {
  const srv = net.createServer(tunnel);
  srv.listen(inbound.port, inbound.listen || '127.0.0.1', () => {
    console.log(`mock-core: ${inbound.protocol} listening on ${inbound.listen}:${inbound.port}`);
  });
}

process.on('SIGTERM', () => process.exit(0));
