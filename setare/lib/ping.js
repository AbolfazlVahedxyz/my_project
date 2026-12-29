'use strict';
/** Real TCP latency measurement (3 tries, median) — no external tools needed. */

const net = require('node:net');

function tcpPing(host, port, timeout = 3000) {
  return new Promise((resolve) => {
    const started = process.hrtime.bigint();
    const socket = new net.Socket();
    let settled = false;
    const done = (value) => {
      if (settled) return;
      settled = true;
      socket.destroy();
      resolve(value);
    };
    socket.setTimeout(timeout);
    socket.once('connect', () => {
      const ms = Number(process.hrtime.bigint() - started) / 1e6;
      done(Math.max(1, Math.round(ms)));
    });
    socket.once('timeout', () => done(null));
    socket.once('error', () => done(null));
    try {
      socket.connect(port, host);
    } catch {
      done(null);
    }
  });
}

async function medianPing(host, port, { attempts = 3, timeout = 3000 } = {}) {
  const results = [];
  for (let i = 0; i < attempts; i++) {
    // eslint-disable-next-line no-await-in-loop
    const ms = await tcpPing(host, port, timeout);
    if (ms != null) results.push(ms);
    else if (i === 0 && attempts > 1) {
      // first attempt failed: give it one more chance only
      continue;
    }
  }
  if (!results.length) return { ping: null, jitter: null, samples: [] };
  results.sort((a, b) => a - b);
  const ping = results[Math.floor(results.length / 2)];
  const jitter = results.length > 1 ? results[results.length - 1] - results[0] : 0;
  return { ping, jitter, samples: results };
}

async function pingMany(profiles, { concurrency = 8, timeout = 3000 } = {}) {
  const queue = [...profiles];
  const out = [];
  const workers = Array.from({ length: Math.min(concurrency, queue.length) }, async () => {
    while (queue.length) {
      const p = queue.shift();
      // eslint-disable-next-line no-await-in-loop
      const res = await medianPing(p.address, p.port, { timeout });
      out.push({ id: p.id, ...res });
    }
  });
  await Promise.all(workers);
  return out;
}

module.exports = { tcpPing, medianPing, pingMany };
