'use strict';
/**
 * Real end-to-end check: open a CONNECT tunnel through the local Xray HTTP
 * inbound and fetch a URL through it. Tells the user "this config actually
 * works from here", not just "the server answers TCP".
 */

const net = require('node:net');
const tls = require('node:tls');

function readHeaders(socket, timeout) {
  return new Promise((resolve, reject) => {
    let buf = '';
    const timer = setTimeout(() => cleanup(new Error('timeout')), timeout);
    const onData = (chunk) => {
      buf += chunk.toString('latin1');
      const idx = buf.indexOf('\r\n\r\n');
      if (idx !== -1) {
        socket.removeListener('data', onData);
        cleanup(null, buf.slice(0, idx));
      }
    };
    const onErr = (err) => cleanup(err);
    function cleanup(err, value) {
      clearTimeout(timer);
      socket.removeListener('data', onData);
      socket.removeListener('error', onErr);
      if (err) reject(err);
      else resolve(value);
    }
    socket.on('data', onData);
    socket.once('error', onErr);
  });
}

async function testThroughProxy({ proxyPort, proxyHost = '127.0.0.1', url, timeout = 9000 }) {
  const started = Date.now();
  const target = new URL(url);
  const secure = target.protocol === 'https:';
  const host = target.hostname;
  const port = Number(target.port) || (secure ? 443 : 80);
  const hostport = `${host}:${port}`;

  const socket = net.connect({ host: proxyHost, port: proxyPort });
  socket.setTimeout(timeout);
  socket.on('error', () => {});
  await new Promise((resolve, reject) => {
    socket.once('connect', resolve);
    socket.once('error', reject);
    socket.once('timeout', () => reject(new Error('proxy timeout')));
  });

  socket.write(`CONNECT ${hostport} HTTP/1.1\r\nHost: ${hostport}\r\n\r\n`);
  const headers = await readHeaders(socket, timeout);
  const status = Number((headers.match(/^HTTP\/1\.[01] (\d{3})/) || [])[1] || 0);
  if (status !== 200) throw new Error(`CONNECT ${status || 'failed'}`);

  const stream = secure
    ? tls.connect({ socket, servername: host, rejectUnauthorized: false, ALPNProtocols: ['http/1.1'] })
    : socket;

  if (secure) {
    await new Promise((resolve, reject) => {
      stream.once('secureConnect', resolve);
      stream.once('error', reject);
      stream.once('timeout', () => reject(new Error('tls timeout')));
    });
  }

  stream.write(
    `GET ${target.pathname}${target.search} HTTP/1.1\r\n` +
    `Host: ${host}\r\nUser-Agent: SetareNG/1.0\r\nAccept: */*\r\nConnection: close\r\n\r\n`,
  );

  const head = await readHeaders(stream, timeout);
  const code = Number((head.match(/^HTTP\/1\.[01] (\d{3})/) || [])[1] || 0);
  const ms = Date.now() - started;
  stream.destroy();
  socket.destroy();
  return { ok: code >= 200 && code < 400, status: code, ms, url };
}

module.exports = { testThroughProxy };
