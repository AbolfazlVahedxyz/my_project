'use strict';
/** Tiny JSON store — no dependencies, atomic writes, debounced saves. */

const fs = require('node:fs');
const path = require('node:path');

const DATA_DIR = process.env.SETARE_DATA_DIR || path.join(__dirname, '..', 'data');
const DB_FILE = path.join(DATA_DIR, 'db.json');

const DEFAULT_SETTINGS = {
  corePath: '',
  socksPort: 10808,
  httpPort: 10809,
  routing: 'global',        // global | bypass-ir
  testUrl: 'https://www.gstatic.com/generate_204',
  pingTimeout: 3000,
  theme: 'dark',
  autoPing: true,
  logLevel: 'warning',
};

function emptyDb() {
  return {
    version: 1,
    settings: { ...DEFAULT_SETTINGS },
    profiles: [],
    subscriptions: [],
    selectedId: null,
    seeded: false,
  };
}

let db = emptyDb();
let saveTimer = null;

function load() {
  try {
    fs.mkdirSync(DATA_DIR, { recursive: true });
    const raw = fs.readFileSync(DB_FILE, 'utf8');
    const parsed = JSON.parse(raw);
    db = { ...emptyDb(), ...parsed };
    db.settings = { ...DEFAULT_SETTINGS, ...(parsed.settings || {}) };
    db.profiles = Array.isArray(parsed.profiles) ? parsed.profiles : [];
    db.subscriptions = Array.isArray(parsed.subscriptions) ? parsed.subscriptions : [];
  } catch {
    db = emptyDb();
  }
  return db;
}

function saveNow() {
  try {
    fs.mkdirSync(DATA_DIR, { recursive: true });
    const tmp = `${DB_FILE}.tmp`;
    fs.writeFileSync(tmp, JSON.stringify(db, null, 2));
    fs.renameSync(tmp, DB_FILE);
  } catch (err) {
    console.error('[store] save failed:', err.message);
  }
}

function save() {
  clearTimeout(saveTimer);
  saveTimer = setTimeout(saveNow, 150);
}

function get() {
  return db;
}

function findProfile(id) {
  return db.profiles.find((p) => p.id === id) || null;
}

function upsertProfiles(profiles, meta = {}) {
  const byId = new Map(db.profiles.map((p) => [p.id, p]));
  let added = 0;
  let updated = 0;
  for (const p of profiles) {
    const existing = byId.get(p.id);
    if (existing) {
      // keep user state (favorite, ping) but refresh the link details
      Object.assign(existing, p, {
        favorite: existing.favorite || p.favorite,
        ping: existing.ping ?? p.ping ?? null,
        addedAt: existing.addedAt,
      });
      updated++;
    } else {
      const fresh = {
        ...p,
        favorite: Boolean(meta.favorite),
        subscriptionId: meta.subscriptionId || '',
        source: meta.source || p.source || '',
      };
      db.profiles.push(fresh);
      byId.set(fresh.id, fresh);
      added++;
    }
  }
  if (!db.selectedId && db.profiles.length) db.selectedId = db.profiles[0].id;
  save();
  return { added, updated, total: db.profiles.length };
}

function removeProfile(id) {
  const before = db.profiles.length;
  db.profiles = db.profiles.filter((p) => p.id !== id);
  if (db.selectedId === id) db.selectedId = db.profiles[0]?.id || null;
  save();
  return before !== db.profiles.length;
}

function removeProfilesBySubscription(subscriptionId) {
  const before = db.profiles.length;
  db.profiles = db.profiles.filter((p) => p.subscriptionId !== subscriptionId);
  if (!db.profiles.find((p) => p.id === db.selectedId)) db.selectedId = db.profiles[0]?.id || null;
  save();
  return before - db.profiles.length;
}

function updateSettings(patch) {
  db.settings = { ...db.settings, ...patch };
  save();
  return db.settings;
}

function setPing(id, ping) {
  const p = findProfile(id);
  if (!p) return;
  p.ping = ping;
  p.lastPingAt = Date.now();
  save();
}

function publicState() {
  return {
    settings: db.settings,
    profiles: db.profiles,
    subscriptions: db.subscriptions,
    selectedId: db.selectedId,
  };
}

module.exports = {
  DATA_DIR,
  DB_FILE,
  DEFAULT_SETTINGS,
  load,
  get,
  save,
  saveNow,
  findProfile,
  upsertProfiles,
  removeProfile,
  removeProfilesBySubscription,
  updateSettings,
  setPing,
  publicState,
};
