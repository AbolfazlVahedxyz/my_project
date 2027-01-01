// ویجتول — سرور کامل
// وب‌اپ + API همگام‌سازی آنلاین با دوست (اتاق با کد ۶ رقمی)
// بدون هیچ وابستگی خارجی: فقط Node.js
const http = require("http");
const fs = require("fs");
const path = require("path");
const crypto = require("crypto");
const QuestEngine = require("./public/quests.js");

const PORT = process.env.PORT || 3000;
const HOST = "0.0.0.0";
const PUBLIC_DIR = path.join(__dirname, "public");
const DATA_FILE = process.env.DATA_FILE || path.join(__dirname, "server-data.json");

let db = { rooms: {} };
try {
  if (fs.existsSync(DATA_FILE)) db = JSON.parse(fs.readFileSync(DATA_FILE, "utf8"));
  if (!db.rooms) db = { rooms: {} };
} catch (e) { console.error("load data failed", e); }

function save() {
  try {
    const temporary = DATA_FILE + ".tmp";
    fs.writeFileSync(temporary, JSON.stringify(db, null, 2));
    fs.renameSync(temporary, DATA_FILE);
  } catch (e) { console.error("save data failed", e); }
}

function tehranDay(d = new Date()) {
  try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Tehran", year: "numeric", month: "2-digit", day: "2-digit" }).format(d); }
  catch { return d.toISOString().slice(0, 10); }
}

const CODE_ALPHABET = "ABCDEFGHJKMNPQRSTUVWXYZ23456789";
function genCode() {
  let attempts = 0;
  while (attempts++ < 50) {
    let c = "";
    for (let i = 0; i < 6; i++) c += CODE_ALPHABET[Math.floor(Math.random() * CODE_ALPHABET.length)];
    if (!db.rooms[c]) return c;
  }
  return String(Date.now()).slice(-6);
}

const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
function ensureRoom(room) {
  room.pets = (Array.isArray(room.pets) ? room.pets : []).filter(Boolean);
  room.pins = (Array.isArray(room.pins) ? room.pins : []).filter(Boolean);
  room.posts = (Array.isArray(room.posts) ? room.posts : []).filter(Boolean);
  room.moodLog = (Array.isArray(room.moodLog) ? room.moodLog : []).filter(Boolean);
  room.questClaims = (Array.isArray(room.questClaims) ? room.questClaims : []).filter(Boolean);
  room.members = (Array.isArray(room.members) ? room.members : []).filter(Boolean);
  room.logs = (Array.isArray(room.logs) ? room.logs : []).filter(Boolean);
  room.members.forEach(member => {
    member.xp = Math.max(0, Number(member.xp) || 0);
    member.coins = Math.max(0, Number(member.coins) || 0);
  });
  if (!("plant" in room)) room.plant = null;
  if (!("themeId" in room)) room.themeId = null;
  if (room.plant) {
    room.plant.xp = Number(room.plant.xp) || 0;
    room.plant.water = Number(room.plant.water) || 0;
    room.plant.sun = Number(room.plant.sun) || 0;
  }
  room.pets.forEach(p => {
    p.hunger = Number.isFinite(Number(p.hunger)) ? Number(p.hunger) : 70;
    p.happiness = Number.isFinite(Number(p.happiness)) ? Number(p.happiness) : 70;
    p.energy = Number.isFinite(Number(p.energy)) ? Number(p.energy) : 80;
    p.xp = Number(p.xp) || 0;
  });
  room.posts.forEach(p => {
    p.likes = Array.isArray(p.likes) ? p.likes : [];
    p.comments = Array.isArray(p.comments) ? p.comments : [];
  });
  room.pins.forEach(p => { p.reactions = Array.isArray(p.reactions) ? p.reactions : []; p.strokes = Array.isArray(p.strokes) ? p.strokes : []; });
  return room;
}
// آمار حیون با گذر زمان کم و زیاد می‌شه (گرسنگی زیاد، انرژی با استراحت برمی‌گرده)
function petEff(pet, now = Date.now()) {
  const h = Math.max(0, (now - (pet.updatedAt || now)) / 36e5);
  return {
    ...pet,
    hunger: Math.round(clamp((pet.hunger ?? 70) - h * 3, 0, 100)),
    happiness: Math.round(clamp((pet.happiness ?? 70) - h * 1.2, 0, 100)),
    energy: Math.round(clamp((pet.energy ?? 80) + h * 4, 0, 100)),
  };
}

function publicState(room) {
  ensureRoom(room);
  const now = Date.now();
  return {
    code: room.code,
    createdAt: room.createdAt,
    themeId: room.themeId || null,
    members: room.members.map(m => ({
      id: m.id, name: m.name, avatar: m.avatar, joinedAt: m.joinedAt, lastSeen: m.lastSeen,
      mood: m.mood || null, status: m.status || null, sleep: m.sleep || null,
      location: m.location || null, xp: Number(m.xp) || 0, coins: Number(m.coins) || 0,
    })),
    logs: room.logs.slice(-1000),
    pets: room.pets.map(p => petEff(p, now)),
    plant: room.plant,
    pins: room.pins.slice(-50),
    posts: room.posts.slice(-100),
    moodLog: room.moodLog.slice(-500),
    questClaims: room.questClaims.slice(-500),
    serverTime: now,
  };
}

function sendJson(res, status, obj) {
  const body = JSON.stringify(obj);
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Allow-Methods": "GET,POST,OPTIONS", "X-Content-Type-Options": "nosniff", "Referrer-Policy": "no-referrer" });
  res.end(body);
}
function readBody(req) {
  return new Promise((resolve, reject) => {
    let data = "", size = 0, settled = false;
    const fail = (status, message) => {
      if (settled) return;
      settled = true;
      const error = new Error(message); error.status = status; reject(error);
    };
    req.on("data", chunk => {
      if (settled) return;
      size += chunk.length;
      if (size > 262144) { fail(413, "بدنه‌ی درخواست خیلی بزرگه"); req.resume(); return; }
      data += chunk;
    });
    req.on("end", () => {
      if (settled) return;
      settled = true;
      if (!data) return resolve({});
      try {
        const parsed = JSON.parse(data);
        if (!parsed || typeof parsed !== "object" || Array.isArray(parsed)) throw new Error("invalid");
        resolve(parsed);
      } catch { const error = new Error("JSON نامعتبره"); error.status = 400; reject(error); }
    });
    req.on("error", () => fail(400, "خواندن درخواست ناموفق بود"));
  });
}
const graphemeSegmenter = typeof Intl.Segmenter === "function" ? new Intl.Segmenter("fa", { granularity: "grapheme" }) : null;
const cleanStr = (v, max = 40) => {
  const text = String(v ?? "").trim();
  if (!graphemeSegmenter) return Array.from(text).slice(0, max).join("");
  return Array.from(graphemeSegmenter.segment(text), part => part.segment).slice(0, max).join("");
};
const TYPES = new Set(["poop", "fart", "water", "missyou"]);

function roomLogDay(log) {
  if (log.day) return log.day;
  try { return tehranDay(new Date(log.ts)); } catch { return ""; }
}

// Remove units from the newest matching logs first. Never create a negative amount.
function decrementRoomLogs(room, memberId, type, amount, day, logId = "") {
  let remaining = Math.max(1, Math.min(24, Math.floor(Number(amount) || 1)));
  let decremented = 0;
  for (let i = room.logs.length - 1; i >= 0 && remaining > 0; i--) {
    const log = room.logs[i];
    if (!log || log.memberId !== memberId || log.type !== type) continue;
    if (logId ? log.id !== logId : roomLogDay(log) !== day) continue;
    const rawAmount = Number(log.amount);
    const current = Math.max(0, Math.floor(Number.isFinite(rawAmount) ? rawAmount : 1));
    if (current <= 0) { room.logs.splice(i, 1); continue; }
    const take = Math.min(current, remaining);
    const next = current - take;
    if (next <= 0) room.logs.splice(i, 1);
    else room.logs[i].amount = next;
    remaining -= take;
    decremented += take;
  }
  return decremented;
}

function ctx(b) {
  const room = db.rooms[cleanStr(b.room, 12).toUpperCase()];
  if (!room) return { error: [404, "اتاق پیدا نشد"] };
  ensureRoom(room);
  const member = room.members.find(m => m.id === cleanStr(b.memberId, 64));
  if (!member) return { error: [404, "عضو پیدا نشد"] };
  return { room, member };
}
function questContext(room, member, day) {
  return {
    day, memberId: member.id, member,
    logs: room.logs, moodLog: room.moodLog, posts: room.posts, pins: room.pins,
    pets: room.pets, plant: room.plant,
    dayOf: ts => tehranDay(new Date(ts)),
  };
}
function ok(res, room) { save(); return sendJson(res, 200, { state: publicState(room) }); }

const server = http.createServer((req, res) => {
  handleRequest(req, res).catch(error => {
    if (!error.status || error.status >= 500) console.error("request failed", error.message);
    if (!res.headersSent) sendJson(res, error.status || 500, { error: error.status ? error.message : "خطای داخلی سرور" });
    else res.destroy();
  });
});

async function handleRequest(req, res) {
  const u = new URL(req.url, "http://localhost");
  if (req.method === "OPTIONS") { sendJson(res, 204, {}); return; }

  if (u.pathname === "/api/health") return sendJson(res, 200, { ok: true, app: "widgetool", version: 2, time: Date.now() });

  // عضویت / ساخت اتاق / ورود
  if (req.method === "POST" && u.pathname === "/api/join") {
    const b = await readBody(req);
    const name = cleanStr(b.name, 30) || "رفیق";
    const avatar = cleanStr(b.avatar, 4) || "🐼";
    let code = cleanStr(b.code, 12).toUpperCase().replace(/\s/g, "");
    let room;
    if (code) {
      room = db.rooms[code];
      if (!room) return sendJson(res, 404, { error: "اتاقی با این کد پیدا نشد" });
      ensureRoom(room);
    } else {
      code = genCode();
      room = ensureRoom({ code, createdAt: Date.now(), members: [], logs: [], pets: [], pins: [], posts: [], moodLog: [], questClaims: [], plant: null, themeId: null });
      db.rooms[code] = room;
    }
    let memberId = cleanStr(b.memberId, 64);
    let member = memberId ? room.members.find(m => m.id === memberId) : null;
    if (!member) {
      memberId = memberId || crypto.randomUUID();
      member = { id: memberId, name, avatar, joinedAt: Date.now(), lastSeen: Date.now(), mood: null, status: null, sleep: null, location: null, xp: 0, coins: 0 };
      room.members.push(member);
    } else { member.name = name; member.avatar = avatar; member.lastSeen = Date.now(); }
    save();
    return sendJson(res, 200, { roomCode: code, memberId, state: publicState(room) });
  }

  // ثبت فعالیت (ریدن/گوز/آب/دلتنگی)
  if (req.method === "POST" && u.pathname === "/api/log") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    if (!TYPES.has(b.type)) return sendJson(res, 400, { error: "نوع نامعتبر" });
    const amount = clamp(parseInt(b.amount, 10) || 1, 1, 24);
    const day = /^\d{4}-\d{2}-\d{2}$/.test(b.day || "") ? b.day : tehranDay();
    c.room.logs.push({ id: crypto.randomUUID(), memberId: c.member.id, type: b.type, amount, ts: Date.now(), day });
    c.member.lastSeen = Date.now();
    if (b.type === "poop") c.member.status = { key: "poop", emoji: "💩", label: "دستشوییم", note: "", ts: Date.now() };
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/log/decrement") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    if (!TYPES.has(b.type)) return sendJson(res, 400, { error: "نوع نامعتبر" });
    const amount = clamp(parseInt(b.amount, 10) || 1, 1, 24);
    const day = /^\d{4}-\d{2}-\d{2}$/.test(b.day || "") ? b.day : tehranDay();
    const decremented = decrementRoomLogs(c.room, c.member.id, b.type, amount, day, cleanStr(b.logId, 64));
    c.member.lastSeen = Date.now();
    save();
    return sendJson(res, 200, { state: publicState(c.room), decremented });
  }
  if (req.method === "POST" && u.pathname === "/api/delete-log") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const before = c.room.logs.length;
    c.room.logs = c.room.logs.filter(l => !(l.id === cleanStr(b.logId, 64) && l.memberId === c.member.id));
    return sendJson(res, 200, { state: (save(), publicState(c.room)), deleted: c.room.logs.length < before });
  }
  if (req.method === "POST" && u.pathname === "/api/clear-mine") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.room.logs = c.room.logs.filter(l => l.memberId !== c.member.id);
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/update-profile") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.member.name = cleanStr(b.name, 30) || c.member.name;
    c.member.avatar = cleanStr(b.avatar, 4) || c.member.avatar;
    c.member.lastSeen = Date.now();
    return ok(res, c.room);
  }

  // وضعیت (نقش/استاتوس) + مود + خواب + موقعیت
  if (req.method === "POST" && u.pathname === "/api/status") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.member.status = { key: cleanStr(b.key, 20), emoji: cleanStr(b.emoji, 4) || "😎", label: cleanStr(b.label, 30) || "بیدارم", note: cleanStr(b.note, 80), ts: Date.now() };
    c.member.lastSeen = Date.now(); return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/mood") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const emoji = cleanStr(b.emoji, 4) || "🙂"; const label = cleanStr(b.label, 30) || "خوبم";
    c.member.mood = { emoji, label, ts: Date.now() };
    c.room.moodLog.push({ id: crypto.randomUUID(), memberId: c.member.id, emoji, label, ts: Date.now(), day: tehranDay() });
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/sleep") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const minutes = clamp(parseInt(b.minutes, 10) || 420, 30, 1440);
    c.member.sleep = { minutes, quality: cleanStr(b.quality, 4) || "🙂", ts: Date.now(), day: tehranDay() };
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/location") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const lat = parseFloat(b.lat), lng = parseFloat(b.lng);
    if (!isFinite(lat) || !isFinite(lng)) return sendJson(res, 400, { error: "موقعیت نامعتبر" });
    c.member.location = b.clear ? null : { lat, lng, ts: Date.now() };
    return ok(res, c.room);
  }

  // حیون مشترک
  if (req.method === "POST" && u.pathname === "/api/pet/create") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    if (c.room.pets.length >= 4) return sendJson(res, 400, { error: "حداکثر ۴ حیون توی یه اتاق!" });
    c.room.pets.push({
      id: crypto.randomUUID(), name: cleanStr(b.name, 24) || "حیون ویجتول",
      species: cleanStr(b.species, 4) || "🦦", hunger: 70, happiness: 70, energy: 80,
      xp: 0, createdBy: c.member.id, createdAt: Date.now(), updatedAt: Date.now(),
    });
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/pet/action") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const pet = c.room.pets.find(p => p.id === cleanStr(b.petId, 64));
    if (!pet) return sendJson(res, 404, { error: "حیون پیدا نشد" });
    const eff = petEff(pet); Object.assign(pet, { hunger: eff.hunger, happiness: eff.happiness, energy: eff.energy });
    const act = cleanStr(b.action, 12);
    if (act === "feed") { pet.hunger = clamp(pet.hunger + 35, 0, 100); pet.happiness = clamp(pet.happiness + 5, 0, 100); pet.xp += 15; }
    else if (act === "play") { pet.happiness = clamp(pet.happiness + 25, 0, 100); pet.energy = clamp(pet.energy - 20, 0, 100); pet.hunger = clamp(pet.hunger - 8, 0, 100); pet.xp += 20; }
    else if (act === "clean") { pet.happiness = clamp(pet.happiness + 15, 0, 100); pet.xp += 10; }
    else if (act === "nap") { pet.energy = clamp(pet.energy + 50, 0, 100); pet.xp += 8; }
    else return sendJson(res, 400, { error: "کار نامعتبر" });
    pet.updatedAt = Date.now(); pet.lastBy = c.member.id;
    return ok(res, c.room);
  }

  // باغ / گیاه مشترک
  if (req.method === "POST" && u.pathname === "/api/plant/create") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.room.plant = { id: crypto.randomUUID(), seed: cleanStr(b.seed, 4) || "🌱", name: cleanStr(b.name, 24) || "گیاه ما", xp: 0, water: 0, sun: 0, createdBy: c.member.id, createdAt: Date.now() };
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/plant/action") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    if (!c.room.plant) return sendJson(res, 404, { error: "گیاهی نیست" });
    const act = cleanStr(b.action, 12);
    if (act === "water") { c.room.plant.water++; c.room.plant.xp += 10; }
    else if (act === "sun") { c.room.plant.sun++; c.room.plant.xp += 8; }
    else if (act === "sing") { c.room.plant.xp += 6; }
    else return sendJson(res, 400, { error: "کار نامعتبر" });
    return ok(res, c.room);
  }

  // پین (Pin It!) — پیام/نقاشی روی صفحه‌ی رفیق
  if (req.method === "POST" && u.pathname === "/api/pin") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const strokes = Array.isArray(b.strokes) ? b.strokes.slice(0, 40).map(s => (Array.isArray(s) ? s.slice(0, 300).map(n => Math.round(clamp(parseFloat(n) || 0, 0, 1) * 1000) / 1000) : [])) : [];
    c.room.pins.push({
      id: crypto.randomUUID(), fromId: c.member.id, emoji: cleanStr(b.emoji, 4) || "💌",
      text: cleanStr(b.text, 160), color: /^#[0-9a-f]{6}$/i.test(String(b.color || "")) ? b.color : "#ffd9ec",
      strokes, reactions: [], ts: Date.now(),
    });
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/pin/react") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const pin = c.room.pins.find(p => p.id === cleanStr(b.pinId, 64));
    if (pin) {
      pin.reactions = pin.reactions || [];
      const i = pin.reactions.indexOf(c.member.id);
      if (i >= 0) pin.reactions.splice(i, 1); else pin.reactions.push(c.member.id);
    }
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/pin/delete") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.room.pins = c.room.pins.filter(p => !(p.id === cleanStr(b.pinId, 64) && p.fromId === c.member.id));
    return ok(res, c.room);
  }

  // فید لحظه‌ها (پست + لایک + کامنت)
  if (req.method === "POST" && u.pathname === "/api/post") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.room.posts.push({ id: crypto.randomUUID(), memberId: c.member.id, emoji: cleanStr(b.emoji, 4) || "📸", text: cleanStr(b.text, 280), likes: [], comments: [], ts: Date.now() });
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/post/like") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const post = c.room.posts.find(p => p.id === cleanStr(b.postId, 64));
    if (post) { const i = post.likes.indexOf(c.member.id); if (i >= 0) post.likes.splice(i, 1); else post.likes.push(c.member.id); }
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/post/comment") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const post = c.room.posts.find(p => p.id === cleanStr(b.postId, 64));
    const text = cleanStr(b.text, 200);
    if (post && text) post.comments.push({ id: crypto.randomUUID(), memberId: c.member.id, text, ts: Date.now() });
    return ok(res, c.room);
  }
  if (req.method === "POST" && u.pathname === "/api/post/delete") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    c.room.posts = c.room.posts.filter(p => !(p.id === cleanStr(b.postId, 64) && p.memberId === c.member.id));
    return ok(res, c.room);
  }

  // تم مشترک اتاق
  if (req.method === "POST" && u.pathname === "/api/room-theme") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const allowedThemes = new Set(["primary", "sunset", "ocean", "grape", "mint", "night"]);
    c.room.themeId = allowedThemes.has(b.themeId) ? b.themeId : null;
    return ok(res, c.room);
  }

  // چالش‌های روزانه + جایزه؛ همان منطق shared quest engine در کلاینت هم استفاده می‌شود.
  if (req.method === "POST" && u.pathname === "/api/quest/claim") {
    const b = await readBody(req); const c = ctx(b); if (c.error) return sendJson(res, c.error[0], { error: c.error[1] });
    const day = cleanStr(b.day, 10) || tehranDay();
    if (!/^\d{4}-\d{2}-\d{2}$/.test(day) || day !== tehranDay()) return sendJson(res, 400, { error: "فقط می‌توانی چالش امروز رو جایزه بگیری." });
    const quest = QuestEngine.questsForDay(day).find(item => item.id === cleanStr(b.questId, 40));
    if (!quest) return sendJson(res, 400, { error: "این چالش برای امروز فعال نیست." });
    const already = c.room.questClaims.some(claim => claim.memberId === c.member.id && claim.questId === quest.id && claim.day === day);
    if (already) return sendJson(res, 409, { error: "این چالش امروز قبلاً جایزه گرفته شده." });
    const progress = QuestEngine.questProgress(quest, questContext(c.room, c.member, day));
    if (progress < quest.target) return sendJson(res, 400, { error: "هنوز هدف این چالش کامل نشده." });
    c.member.xp = (Number(c.member.xp) || 0) + quest.rewardXp;
    c.member.coins = (Number(c.member.coins) || 0) + quest.rewardCoins;
    c.room.questClaims.push({ id: crypto.randomUUID(), memberId: c.member.id, questId: quest.id, day, rewardXp: quest.rewardXp, rewardCoins: quest.rewardCoins, ts: Date.now() });
    return ok(res, c.room);
  }

  if (req.method === "GET" && u.pathname === "/api/state") {
    const room = db.rooms[(u.searchParams.get("room") || "").toUpperCase()];
    if (!room) return sendJson(res, 404, { error: "اتاق پیدا نشد" });
    ensureRoom(room);
    const member = room.members.find(m => m.id === (u.searchParams.get("member") || ""));
    if (!member) return sendJson(res, 401, { error: "عضویت معتبر نیست؛ دوباره وارد اتاق شو" });
    member.lastSeen = Date.now();
    save();
    return sendJson(res, 200, { state: publicState(room) });
  }
  if (u.pathname.startsWith("/api/")) return sendJson(res, 404, { error: "پیدا نشد" });

  // استاتیک: فقط فایل‌های داخل public و fallback برای navigation، نه برای assetهای گم‌شده
  let pathname;
  try { pathname = decodeURIComponent(u.pathname); } catch { return sendJson(res, 400, { error: "آدرس نامعتبر" }); }
  const relative = pathname === "/" ? "index.html" : pathname.replace(/^\/+/, "");
  let filePath = path.resolve(PUBLIC_DIR, relative);
  if (filePath !== PUBLIC_DIR && !filePath.startsWith(PUBLIC_DIR + path.sep)) return sendJson(res, 403, { error: "دسترسی مجاز نیست" });
  if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    if (path.extname(relative)) return sendJson(res, 404, { error: "فایل پیدا نشد" });
    filePath = path.join(PUBLIC_DIR, "index.html");
  }
  const ext = path.extname(filePath).toLowerCase();
  const mime = { ".html": "text/html; charset=utf-8", ".css": "text/css; charset=utf-8", ".js": "text/javascript; charset=utf-8", ".json": "application/json; charset=utf-8", ".webmanifest": "application/manifest+json; charset=utf-8", ".svg": "image/svg+xml", ".png": "image/png", ".ico": "image/x-icon" }[ext] || "application/octet-stream";
  res.writeHead(200, { "Content-Type": mime, "Cache-Control": [".html", ".js", ".css"].includes(ext) ? "no-cache" : "public, max-age=3600", "X-Content-Type-Options": "nosniff", "Referrer-Policy": "no-referrer" });
  const stream = fs.createReadStream(filePath);
  stream.on("error", () => { if (!res.headersSent) sendJson(res, 404, { error: "فایل پیدا نشد" }); else res.destroy(); });
  stream.pipe(res);
}

if (require.main === module) server.listen(PORT, HOST, () => console.log(`Widgetool (ویجتول) v2 on http://${HOST}:${PORT}`));

module.exports = { server };
