'use strict';
/** Fetch a subscription URL (http/https, redirects) and return its text. */

const fs = require('node:fs');
const http = require('node:http');
const https = require('node:https');

function caBundle() {
  const file = process.env.SETARE_CA_BUNDLE;
  if (!file) return undefined;
  try {
    return fs.readFileSync(file);
  } catch {
    return undefined;
  }
}

const UA = 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36';

function request(url, redirects = 0) {
  return new Promise((resolve, reject) => {
    if (redirects > 6) return reject(new Error('too many redirects'));
    const lib = url.startsWith('https:') ? https : http;
    const req = lib.get(url, {
      headers: { 'User-Agent': UA, Accept: '*/*' },
      timeout: 20000,
      ca: caBundle(),
    }, (res) => {
      if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
        res.resume();
        const next = new URL(res.headers.location, url).toString();
        resolve(request(next, redirects + 1));
        return;
      }
      if (res.statusCode !== 200) {
        res.resume();
        reject(new Error(`HTTP ${res.statusCode}`));
        return;
      }
      const chunks = [];
      res.on('data', (c) => chunks.push(c));
      res.on('end', () => resolve(Buffer.concat(chunks).toString('utf8')));
      res.on('error', reject);
    });
    req.on('error', reject);
    req.on('timeout', () => req.destroy(new Error('timeout')));
  });
}

async function fetchSubscription(url) {
  if (!/^https?:\/\//i.test(url)) throw new Error('آدرس اشتراک باید با http یا https شروع شود');
  const text = await request(url);
  if (!text || !text.trim()) throw new Error('پاسخ اشتراک خالی بود');
  return text;
}

module.exports = { fetchSubscription };
