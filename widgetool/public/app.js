// ویجتول — نسخه‌ی کامل: ریدن 💩 • گوز 💨 • آب 💧 • دلتنگی 💌 • حیون 🦦 • باغ 🌿 • خواب 😴 • مود 🫧 • فاصله 📍 • پین 📌 • لحظه‌ها 📸
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const QuestEngine = window.WidgetoolQuests;
const LS = "widgetool-v1", LS_LOCAL = "widgetool-local-logs-v1", LS_THEME = "widgetool-theme-v1", LS_WALL = "widgetool-wall-v1", LS_SERVER = "widgetool-server-v1", LS_CACHE = "widgetool-cached-state-v2";
const AVATARS = ["🐼","🦊","🐯","🐸","🦦","🐰","🦄","🐨","🦁","🐙"];
const SPECIES = ["🦦","🐼","🦊","🐯","🐸","🐰","🦄","🐨","🦁","🐙","🐶","🐱"];
const SEEDS = ["🌱","🌻","🌹","🌷","🌵","🫘","🪴","🌳"];
const MOODS = [
  { emoji: "😄", label: "عالی" }, { emoji: "🙂", label: "خوبم" }, { emoji: "😐", label: "معمولی" },
  { emoji: "😌", label: "آروم" }, { emoji: "😴", label: "خسته" }, { emoji: "😤", label: "کلافه" },
  { emoji: "😢", label: "ناراحت" }, { emoji: "😍", label: "عاشق" }, { emoji: "🤒", label: "مریض" }, { emoji: "😡", label: "عصبی" },
];
const STATUSES = [
  { key: "awake", emoji: "😎", label: "بیدارم" }, { key: "sleep", emoji: "😴", label: "خوابم" },
  { key: "gaming", emoji: "🎮", label: "گیم می‌زنم" }, { key: "study", emoji: "📚", label: "درس می‌خونم" },
  { key: "gym", emoji: "💪", label: "باشگاهم" }, { key: "eat", emoji: "🍔", label: "غذا می‌خورم" },
  { key: "poop", emoji: "💩", label: "دستشوییم" }, { key: "out", emoji: "🚶", label: "بیرونم" },
  { key: "work", emoji: "💼", label: "سر کارم" }, { key: "home", emoji: "🏠", label: "خونه‌ام" },
];
const SLEEP_QUALITIES = ["😴", "🙂", "😪", "🤩", "😵‍💫"];
const PIN_EMOJIS = ["💌","💩","💨","💧","❤️","🌸","⭐","🎁","🍕","☕","🌈","💪"];
const PIN_COLORS = ["#ffd9ec","#ffe9b8","#d9f5ff","#dcffdd","#e9e4ff","#ffd2c2"];
const POST_EMOJIS = ["📸","☕","🍔","🌅","🎮","💩","💧","❤️","🌸","🚶","🎵","😄"];
const THEMES = [
  { id: "primary", label: "بنفش 💜" }, { id: "sunset", label: "غروب 🌅" }, { id: "ocean", label: "اقیانوس 🌊" },
  { id: "grape", label: "انگوری 🍇" }, { id: "mint", label: "نعنایی 🌿" }, { id: "night", label: "شب 🌙" },
];
const WALLS = ["💩","💨","💧","🌸","⭐","🦦","🌿","❤️","🫧"];
const TYPES = {
  poop:    { emoji: "💩", label: "ریدن", verb: "ریدم" },
  fart:    { emoji: "💨", label: "گوزیدن", verb: "گوزیدم" },
  water:   { emoji: "💧", label: "آب خوردن", verb: "آب خوردم" },
  missyou: { emoji: "💌", label: "دلتنگی", verb: "دلم برات تنگ شد" },
};
const WATER_GOAL_GLASSES = 8;

let identity = null;
let state = null;
let online = true;
let pollTimer = null;
let deferredInstall = null;
let selectedAvatar = "🐼";
let selectedSpecies = "🦦";
let selectedSeed = "🌱";
let selectedSleepQuality = "🙂";
let selectedStatus = STATUSES[0];
let selectedPinEmoji = "💌";
let selectedPinColor = "#ffd9ec";
let selectedPostEmoji = "📸";
let selectedTheme = "primary";
let doodleStrokes = [], doodleCurrent = null;

try { identity = JSON.parse(localStorage.getItem(LS) || "null"); } catch { identity = null; }
try { selectedTheme = localStorage.getItem(LS_THEME) || "primary"; } catch {}
function saveIdentity() { try { localStorage.setItem(LS, JSON.stringify(identity)); } catch {} }
function localLogs() { try { const value = JSON.parse(localStorage.getItem(LS_LOCAL) || "[]"); return Array.isArray(value) ? value : []; } catch { return []; } }
function saveLocalLogs(l) { try { localStorage.setItem(LS_LOCAL, JSON.stringify(Array.isArray(l) ? l : [])); } catch {} }
function cacheState() {
  if (!state) return;
  try { localStorage.setItem(LS_CACHE, JSON.stringify(state)); } catch {}
}
function readCachedState() {
  try { const value = JSON.parse(localStorage.getItem(LS_CACHE) || "null"); return value && typeof value === "object" ? value : null; } catch { return null; }
}
function emptyState(code = "-") {
  return { code, members: [], logs: [], pets: [], plant: null, pins: [], posts: [], moodLog: [], questClaims: [], themeId: null };
}
function localId(prefix = "local") {
  return `${prefix}-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 8)}`;
}

const faNum = (n) => Number(n).toLocaleString("fa-IR");
function tehranDayKey(date = new Date()) {
  try { return new Intl.DateTimeFormat("en-CA", { timeZone: "Asia/Tehran", year: "numeric", month: "2-digit", day: "2-digit" }).format(date); }
  catch { return date.toISOString().slice(0, 10); }
}
function faTime(ts) { try { return new Intl.DateTimeFormat("fa-IR", { hour: "2-digit", minute: "2-digit", timeZone: "Asia/Tehran" }).format(new Date(ts)); } catch { return ""; } }
function faDayLabel(dayKey) {
  if (dayKey === tehranDayKey()) return "امروز";
  if (dayKey === tehranDayKey(new Date(Date.now() - 864e5))) return "دیروز";
  try { return new Intl.DateTimeFormat("fa-IR", { weekday: "short", day: "numeric", month: "short", timeZone: "Asia/Tehran" }).format(new Date(dayKey + "T12:00:00")); } catch { return dayKey; }
}
function faHours(minutes) {
  if (minutes == null) return "—";
  const h = Math.round(minutes / 60 * 10) / 10;
  return `${faNum(h)} ساعت`;
}

let toastTimer;
function toast(msg) { const t = $("#toast"); t.textContent = msg; t.classList.remove("hidden"); clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.add("hidden"), 2800); }
function burst(x, y, emoji) {
  // انفجار گوگولی: ایموجی اصلی + قلب و ستاره و برق ✨
  const parts = [emoji, "✨", "💖", "⭐", emoji, "💫", "🎀", "✨"];
  parts.forEach((p, i) => {
    const s = document.createElement("span");
    s.className = "float-emoji"; s.textContent = p;
    s.style.left = (x + (Math.random() * 70 - 35)) + "px";
    s.style.top = (y + (Math.random() * 24 - 12)) + "px";
    s.style.fontSize = (i === 0 ? 34 : 18 + Math.random() * 14) + "px";
    s.style.setProperty("--dx", (Math.random() * 90 - 45) + "px");
    s.style.animationDelay = (i * 0.05) + "s";
    document.body.appendChild(s); setTimeout(() => s.remove(), 1400);
  });
}
/* آدرس سرور آنلاین: در وب خالی (نسبی)، در اندروید از تنظیمات یا api-config.js */
function getApiBase() {
  let base = "";
  try { base = localStorage.getItem(LS_SERVER) || ""; } catch {}
  if (!base) base = (window.WIDGETOOL_API_BASE || "");
  return String(base || "").trim().replace(/\/+$/, "");
}
function refreshServerSettingsUI() {
  const inp = $("#serverUrlInput"); const st = $("#serverStatus");
  const base = getApiBase();
  if (inp) inp.value = base;
  if (st) st.textContent = base ? `سرور فعلی: ${base}` : "سرور فعلی: همین اپ (وب)";
}
async function api(path, opts = {}) {
  let r;
  try {
    r = await fetch(getApiBase() + path, { headers: { "Content-Type": "application/json" }, ...opts });
  } catch {
    const error = new Error("سرور در دسترس نیست؛ ارتباطت رو چک کن");
    error.network = true;
    throw error;
  }
  let j;
  try { j = await r.json(); }
  catch {
    const error = new Error(r.ok ? "پاسخ سرور معتبر نیست؛ دوباره تلاش کن" : "خطای سرور");
    error.status = r.status;
    // Capacitor can return its HTML shell for an unknown relative API URL.
    // Never treat that response as an empty successful API response.
    if (r.ok) error.network = true;
    throw error;
  }
  if (!r.ok) {
    const error = new Error(j.error || "خطای سرور");
    error.status = r.status;
    throw error;
  }
  if (!j || typeof j !== "object" || Array.isArray(j)) {
    const error = new Error("پاسخ سرور معتبر نیست؛ دوباره تلاش کن");
    error.network = true;
    throw error;
  }
  return j;
}
function invalidServerResponse() {
  const error = new Error("پاسخ سرور معتبر نیست؛ دوباره تلاش کن");
  error.network = true;
  return error;
}
function stateFromResponse(j) {
  if (!j?.state || typeof j.state !== "object" || Array.isArray(j.state) || !Array.isArray(j.state.members)) {
    throw invalidServerResponse();
  }
  return j.state;
}
async function postAction(path, body, msg) {
  if (!online || identity?.room === "OFFLINE") return localAction(path, body, msg);
  try {
    const j = await api(path, { method: "POST", body: JSON.stringify({ room: identity.room, memberId: identity.memberId, ...body }) });
    state = stateFromResponse(j); renderAll();
    if (msg) toast(msg);
    return j;
  } catch (e) {
    if (e.network || (e.status && e.status >= 500)) {
      online = false;
      cacheState();
      renderAll();
      toast("اتصال قطع شد؛ حالا می‌تونی آفلاین ادامه بدی 📱");
    } else toast("خطا: " + e.message);
    return null;
  }
}

/* حالت آفلاین، همین state را روی گوشی تغییر می‌دهد تا هیچ دکمه‌ای بی‌اثر نماند. */
function localAction(path, body = {}, msg = "") {
  if (!state || !identity) return null;
  for (const key of ["members", "logs", "pets", "pins", "posts", "moodLog", "questClaims"]) {
    if (!Array.isArray(state[key])) state[key] = [];
  }
  state.code = "OFFLINE";
  let me = state.members.find(m => m.id === identity.memberId);
  if (!me) {
    me = { id: identity.memberId, name: identity.name, avatar: identity.avatar, joinedAt: Date.now(), lastSeen: Date.now(), mood: null, status: null, sleep: null, location: null, xp: 0, coins: 0 };
    state.members.push(me);
  }
  me.lastSeen = Date.now();
  const clampValue = (value, min, max) => Math.max(min, Math.min(max, value));
  const amount = clampValue(parseInt(body.amount, 10) || 1, 1, 24);
  let supported = true;
  let removedAmount = 0;

  if (path === "/api/log") {
    if (!TYPES[body.type]) supported = false;
    else state.logs.push({ id: localId("log"), memberId: me.id, type: body.type, amount, ts: Date.now(), day: body.day || todayKey() });
  } else if (path === "/api/log/decrement") {
    if (!TYPES[body.type]) supported = false;
    else removedAmount = decrementLogEntries(state.logs, me.id, body.type, amount, String(body.day || todayKey()), String(body.logId || ""));
  } else if (path === "/api/delete-log") {
    state.logs = state.logs.filter(l => !(l.id === body.logId && l.memberId === me.id));
  } else if (path === "/api/clear-mine") {
    state.logs = state.logs.filter(l => l.memberId !== me.id);
  } else if (path === "/api/update-profile") {
    me.name = String(body.name || me.name || identity.name).trim().slice(0, 30);
    me.avatar = body.avatar || me.avatar || identity.avatar;
    identity.name = me.name; identity.avatar = me.avatar; saveIdentity();
  } else if (path === "/api/status") {
    me.status = { key: body.key || "awake", emoji: body.emoji || "😎", label: body.label || "بیدارم", note: String(body.note || "").slice(0, 80), ts: Date.now() };
  } else if (path === "/api/mood") {
    me.mood = { emoji: body.emoji || "🙂", label: body.label || "خوبم", ts: Date.now() };
    state.moodLog.push({ id: localId("mood"), memberId: me.id, ...me.mood, day: todayKey() });
  } else if (path === "/api/sleep") {
    me.sleep = { minutes: clampValue(parseInt(body.minutes, 10) || 420, 30, 1440), quality: body.quality || "🙂", ts: Date.now(), day: todayKey() };
  } else if (path === "/api/location") {
    if (body.clear) me.location = null;
    else {
      const lat = Number(body.lat), lng = Number(body.lng);
      if (!Number.isFinite(lat) || !Number.isFinite(lng)) { toast("موقعیت نامعتبر است"); return null; }
      me.location = { lat, lng, ts: Date.now() };
    }
  } else if (path === "/api/pet/create") {
    if (state.pets.length >= 4) { toast("حداکثر ۴ حیون در یک اتاق!"); return null; }
    state.pets.push({ id: localId("pet"), name: String(body.name || "حیون ویجتول").slice(0, 24), species: body.species || "🦦", hunger: 70, happiness: 70, energy: 80, xp: 0, createdBy: me.id, createdAt: Date.now(), updatedAt: Date.now() });
  } else if (path === "/api/pet/action") {
    const pet = state.pets.find(p => p.id === body.petId);
    if (!pet) { toast("حیون پیدا نشد"); return null; }
    pet.hunger = Number.isFinite(pet.hunger) ? pet.hunger : 70;
    pet.happiness = Number.isFinite(pet.happiness) ? pet.happiness : 70;
    pet.energy = Number.isFinite(pet.energy) ? pet.energy : 80;
    pet.xp = Number(pet.xp) || 0;
    if (body.action === "feed") { pet.hunger = clampValue(pet.hunger + 35, 0, 100); pet.happiness = clampValue(pet.happiness + 5, 0, 100); pet.xp += 15; }
    else if (body.action === "play") { pet.happiness = clampValue(pet.happiness + 25, 0, 100); pet.energy = clampValue(pet.energy - 20, 0, 100); pet.hunger = clampValue(pet.hunger - 8, 0, 100); pet.xp += 20; }
    else if (body.action === "clean") { pet.happiness = clampValue(pet.happiness + 15, 0, 100); pet.xp += 10; }
    else if (body.action === "nap") { pet.energy = clampValue(pet.energy + 50, 0, 100); pet.xp += 8; }
    else supported = false;
    pet.updatedAt = Date.now(); pet.lastBy = me.id;
  } else if (path === "/api/plant/create") {
    state.plant = { id: localId("plant"), seed: body.seed || "🌱", name: String(body.name || "گیاه ما").slice(0, 24), xp: 0, water: 0, sun: 0, createdBy: me.id, createdAt: Date.now() };
  } else if (path === "/api/plant/action") {
    if (!state.plant) { toast("گیاهی نیست"); return null; }
    state.plant.xp = Number(state.plant.xp) || 0; state.plant.water = Number(state.plant.water) || 0; state.plant.sun = Number(state.plant.sun) || 0;
    if (body.action === "water") { state.plant.water++; state.plant.xp += 10; }
    else if (body.action === "sun") { state.plant.sun++; state.plant.xp += 8; }
    else if (body.action === "sing") state.plant.xp += 6;
    else supported = false;
  } else if (path === "/api/pin") {
    state.pins.push({ id: localId("pin"), fromId: me.id, emoji: body.emoji || "💌", text: String(body.text || "").slice(0, 160), color: body.color || "#ffd9ec", strokes: Array.isArray(body.strokes) ? body.strokes : [], reactions: [], ts: Date.now() });
  } else if (path === "/api/pin/react") {
    const pin = state.pins.find(p => p.id === body.pinId);
    if (pin) { pin.reactions = Array.isArray(pin.reactions) ? pin.reactions : []; const i = pin.reactions.indexOf(me.id); if (i >= 0) pin.reactions.splice(i, 1); else pin.reactions.push(me.id); }
  } else if (path === "/api/pin/delete") {
    state.pins = state.pins.filter(p => !(p.id === body.pinId && p.fromId === me.id));
  } else if (path === "/api/post") {
    state.posts.push({ id: localId("post"), memberId: me.id, emoji: body.emoji || "📸", text: String(body.text || "").slice(0, 280), likes: [], comments: [], ts: Date.now() });
  } else if (path === "/api/post/like") {
    const post = state.posts.find(p => p.id === body.postId);
    if (post) { post.likes = Array.isArray(post.likes) ? post.likes : []; const i = post.likes.indexOf(me.id); if (i >= 0) post.likes.splice(i, 1); else post.likes.push(me.id); }
  } else if (path === "/api/post/comment") {
    const post = state.posts.find(p => p.id === body.postId); const text = String(body.text || "").trim().slice(0, 200);
    if (post && text) { post.comments = Array.isArray(post.comments) ? post.comments : []; post.comments.push({ id: localId("comment"), memberId: me.id, text, ts: Date.now() }); }
  } else if (path === "/api/post/delete") {
    state.posts = state.posts.filter(p => !(p.id === body.postId && p.memberId === me.id));
  } else if (path === "/api/quest/claim") {
    const day = String(body.day || todayKey());
    if (day !== todayKey()) { toast("فقط می‌توانی چالش امروز را جایزه بگیری."); return null; }
    const quest = QuestEngine.questsForDay(day).find(item => item.id === body.questId);
    const already = state.questClaims.some(claim => claim.memberId === me.id && claim.questId === body.questId && claim.day === day);
    const progress = quest ? QuestEngine.questProgress(quest, questContext(me.id, day)) : 0;
    if (!quest) supported = false;
    else if (already) { toast("این چالش امروز قبلاً جایزه گرفته شده."); return null; }
    else if (progress < quest.target) { toast("هنوز هدف این چالش کامل نشده."); return null; }
    else {
      me.xp = (Number(me.xp) || 0) + quest.rewardXp;
      me.coins = (Number(me.coins) || 0) + quest.rewardCoins;
      state.questClaims.push({ id: localId("quest"), memberId: me.id, questId: quest.id, day, rewardXp: quest.rewardXp, rewardCoins: quest.rewardCoins, ts: Date.now() });
    }
  } else if (path === "/api/room-theme") {
    state.themeId = body.themeId || null;
  } else supported = false;

  if (!supported) { toast("این اکشن در حالت آفلاین پشتیبانی نمی‌شود"); return null; }
  saveLocalLogs(state.logs);
  cacheState();
  renderAll();
  if (msg) toast(msg);
  return { state, decremented: removedAmount };
}

/* ---------- تم و والپیپر ---------- */
function applyTheme(id) {
  selectedTheme = id || "primary";
  document.body.dataset.theme = selectedTheme;
  try { localStorage.setItem(LS_THEME, selectedTheme); } catch {}
  $$("#themePicker .theme-opt").forEach(b => b.classList.toggle("sel", b.dataset.themeId === selectedTheme));
}
function applyWallpaper(emoji) {
  const holder = $("#phoneBg");
  if (!holder) return;
  if (!emoji) { holder.replaceChildren(); try { localStorage.setItem(LS_WALL, ""); } catch {} return; }
  holder.replaceChildren(...Array.from({ length: 5 }, () => { const span = document.createElement("span"); span.textContent = emoji; return span; }));
  try { localStorage.setItem(LS_WALL, emoji); } catch {}
  $$("#wallpaperPicker .avatar-opt").forEach(b => b.classList.toggle("selected", b.dataset.value === emoji));
}

/* ---------- انتخابگرها ---------- */
function pickerHTML(container, items, selected, attr, emojiOf = x => x) {
  const box = typeof container === "string" ? $(container) : container;
  if (!box) return;
  box.innerHTML = items.map(it => {
    const val = typeof it === "object" ? it[attr] : it;
    const em = emojiOf(it);
    return `<button type="button" class="avatar-opt ${String(val) === String(selected) ? "selected" : ""}" data-pick="${escapeHtml(attr)}" data-value="${escapeHtml(val)}" aria-label="${escapeHtml(val)}">${escapeHtml(em)}</button>`;
  }).join("");
}
function renderPickers() {
  pickerHTML("#avatarPicker", AVATARS, selectedAvatar, "avatar");
  pickerHTML("#avatarPicker2", AVATARS, selectedAvatar, "avatar");
  pickerHTML("#speciesPicker", SPECIES, selectedSpecies, "species");
  pickerHTML("#sleepQuality", SLEEP_QUALITIES, selectedSleepQuality, "sleepq");
  pickerHTML("#pinEmojiPicker", PIN_EMOJIS, selectedPinEmoji, "pinemoji");
  pickerHTML("#postEmojiPicker", POST_EMOJIS, selectedPostEmoji, "postemoji");
  const wallBox = $("#wallpaperPicker");
  if (wallBox) {
    let curWall = ""; try { curWall = localStorage.getItem(LS_WALL) || ""; } catch {}
    wallBox.innerHTML = [`<button type="button" class="avatar-opt ${!curWall ? "selected" : ""}" data-pick="wall" data-value="" aria-label="بدون والپیپر">🚫</button>`,
      ...WALLS.map(w => `<button type="button" class="avatar-opt ${w === curWall ? "selected" : ""}" data-pick="wall" data-value="${w}" aria-label="${w}">${w}</button>`)].join("");
  }
  const cc = $("#pinColorPicker");
  if (cc) cc.innerHTML = PIN_COLORS.map(c => `<button type="button" class="swatch ${c === selectedPinColor ? "sel" : ""}" data-pick="pincolor" data-value="${c}" style="background:${c}" aria-label="${c}"></button>`).join("");
  const tp = $("#themePicker");
  if (tp) tp.innerHTML = THEMES.map(t => `<button type="button" class="theme-opt th-${t.id} ${t.id === selectedTheme ? "sel" : ""}" data-theme-id="${t.id}">${t.label}</button>`).join("");
  const sp = $("#statusPicker");
  if (sp) sp.innerHTML = STATUSES.map(s => `<button type="button" class="status-chip ${s.key === selectedStatus.key ? "sel" : ""}" data-status-key="${s.key}">${s.emoji} ${s.label}</button>`).join("");
  const sq = $("#sleepQuick");
  if (sq) sq.innerHTML = [5, 6, 7, 8, 9, 10].map(h => `<button type="button" data-sleep-min="${h * 60}">${faNum(h)} ساعت</button>`).join("");
}

/* ---------- ورود ---------- */
async function joinServer(code, name, avatar, memberId) {
  const j = await api("/api/join", { method: "POST", body: JSON.stringify({ code: code || "", name, avatar, memberId: memberId || "" }) });
  const nextState = stateFromResponse(j);
  if (typeof j.roomCode !== "string" || !j.roomCode || typeof j.memberId !== "string" || !j.memberId ||
      !nextState.members.some(member => member?.id === j.memberId)) {
    throw invalidServerResponse();
  }
  identity = { room: j.roomCode, memberId: j.memberId, name, avatar };
  saveIdentity();
  state = { ...emptyState(j.roomCode), ...nextState }; online = true;
  enterApp();
}
function enterApp() {
  $("#onboarding").classList.add("hidden");
  $("#mainApp").classList.remove("hidden");
  $("#bottomNav").classList.remove("hidden");
  switchTab("home");
  const p = $("#profileName"); if (p) p.value = identity?.name || "";
  selectedAvatar = identity?.avatar || "🐼";
  renderPickers();
  refreshServerSettingsUI();
  if (state?.themeId) applyTheme(state.themeId);
  renderAll(); startPolling();
}
function enterOffline(name, avatar, cached = null) {
  const previous = identity;
  const memberId = previous?.memberId || "local-me";
  identity = { room: "OFFLINE", memberId, name, avatar };
  const saved = cached || readCachedState();
  state = { ...emptyState("OFFLINE"), ...(saved || {}) };
  state.code = "OFFLINE";
  for (const key of ["members", "logs", "pets", "pins", "posts", "moodLog", "questClaims"]) {
    if (!Array.isArray(state[key])) state[key] = [];
  }
  if (!state.members.some(m => m.id === memberId)) {
    state.members.push({ id: memberId, name, avatar, joinedAt: Date.now(), lastSeen: Date.now(), mood: null, status: null, sleep: null, location: null, xp: 0, coins: 0 });
  }
  const storedLogs = localLogs();
  if (storedLogs.length) state.logs = storedLogs;
  online = false;
  saveIdentity();
  cacheState();
  enterApp();
  toast("حالت آفلاین فعال شد؛ همه‌چیز روی همین گوشی ذخیره می‌شه 📱");
}
async function startWith(codeRaw) {
  const name = ($("#nameInput").value || "").trim() || "آدرین";
  const code = (codeRaw ?? $("#codeInput").value ?? "").trim().toUpperCase();
  const err = $("#startError"); err.classList.add("hidden");
  try {
    await joinServer(code, name, selectedAvatar, identity && code && identity.room === code ? identity.memberId : "");
    toast(code ? "به اتاق رفیقت وصل شدی 🎉" : "اتاقت ساخته شد! کد رو بده به رفیقت 👯");
  } catch (e) {
    if (!code) { enterOffline(name, selectedAvatar); return; }
    err.textContent = e.message === "اتاقی با این کد پیدا نشد" ? "این کد رو پیدا نکردم. دوباره چک کن 👀" : ("خطا: " + e.message);
    err.classList.remove("hidden");
  }
}

/* ---------- آمار ---------- */
const todayKey = () => tehranDayKey();
const logsOf = (mid, day = null, type = null) => (state?.logs || []).filter(l => l.memberId === mid && (!day || l.day === day) && (!type || l.type === type));
const logAmount = log => {
  const value = Number(log?.amount);
  return Number.isFinite(value) ? Math.max(0, value) : 1;
};
const count = (mid, type, day = todayKey()) => logsOf(mid, day, type).reduce((sum, l) => sum + logAmount(l), 0);
const waterSips = (mid, day = todayKey()) => logsOf(mid, day, "water").reduce((s, l) => s + logAmount(l), 0);
const friendOfMine = () => (state?.members || []).find(m => m.id !== identity?.memberId) || null;
const memberById = (id) => (state?.members || []).find(m => m.id === id);
function dayNumber(day) {
  const match = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(day || ""));
  if (!match) return null;
  return Date.UTC(Number(match[1]), Number(match[2]) - 1, Number(match[3])) / 86400000;
}
function shiftDay(day, amount) {
  const value = dayNumber(day);
  return value === null ? day : new Date((value + amount) * 86400000).toISOString().slice(0, 10);
}
function logDay(log) {
  if (log?.day) return log.day;
  if (!log?.ts) return "";
  try { return tehranDayKey(new Date(log.ts)); } catch { return ""; }
}
function decrementLogEntries(logs, memberId, type, amount, day, logId = "") {
  let remaining = Math.max(1, Math.min(24, Math.floor(Number(amount) || 1)));
  let decremented = 0;
  for (let i = logs.length - 1; i >= 0 && remaining > 0; i--) {
    const log = logs[i];
    if (!log || log.memberId !== memberId || log.type !== type) continue;
    if (logId ? log.id !== logId : logDay(log) !== day) continue;
    const rawAmount = Number(log.amount);
    const current = Math.max(0, Math.floor(Number.isFinite(rawAmount) ? rawAmount : 1));
    if (current <= 0) { logs.splice(i, 1); continue; }
    const take = Math.min(current, remaining);
    const next = current - take;
    if (next <= 0) logs.splice(i, 1);
    else logs[i].amount = next;
    remaining -= take;
    decremented += take;
  }
  return decremented;
}
function streakStats(memberId) {
  const days = new Set((state?.logs || []).filter(log => log.memberId === memberId).map(logDay).filter(day => dayNumber(day) !== null));
  const today = todayKey();
  let cursor = days.has(today) ? today : shiftDay(today, -1);
  let current = 0;
  while (days.has(cursor) && current < 3660) { current++; cursor = shiftDay(cursor, -1); }
  const sorted = [...days].map(dayNumber).filter(Number.isFinite).sort((a, b) => a - b);
  let best = 0, run = 0, previous = null;
  for (const value of sorted) {
    run = previous !== null && value === previous + 1 ? run + 1 : 1;
    best = Math.max(best, run); previous = value;
  }
  return { current, best };
}
function streakDays() { return identity ? streakStats(identity.memberId).current : 0; }
function questContext(memberId = identity?.memberId, day = todayKey()) {
  return {
    day, memberId, member: memberById(memberId),
    logs: state?.logs || [], moodLog: state?.moodLog || [], posts: state?.posts || [], pins: state?.pins || [],
    pets: state?.pets || [], plant: state?.plant,
    dayOf: ts => tehranDayKey(new Date(ts)),
  };
}
function totalXp(member, memberId = identity?.memberId) {
  const ownLogs = (state?.logs || []).filter(log => log.memberId === memberId).length;
  const social = (state?.posts || []).filter(post => post.memberId === memberId).length + (state?.pins || []).filter(pin => pin.fromId === memberId).length;
  return (Number(member?.xp) || 0) + ownLogs.length * 2 + social * 3;
}
function haversineKm(a, b) {
  const R = 6371, dLat = (b.lat - a.lat) * Math.PI / 180, dLng = (b.lng - a.lng) * Math.PI / 180;
  const x = Math.sin(dLat / 2) ** 2 + Math.cos(a.lat * Math.PI / 180) * Math.cos(b.lat * Math.PI / 180) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(x));
}
const petLevel = (p) => Math.floor((p.xp || 0) / 100) + 1;

/* ---------- ماجرای روزانه، استرایک و دستاوردها ---------- */
function renderAdventure() {
  if (!state || !identity || !QuestEngine) return;
  const memberId = identity.memberId;
  const me = memberById(memberId) || {};
  const ownLogs = (state.logs || []).filter(log => log.memberId === memberId);
  const ownPosts = (state.posts || []).filter(post => post.memberId === memberId);
  const ownPins = (state.pins || []).filter(pin => pin.fromId === memberId);
  const stats = streakStats(memberId);
  const xp = totalXp(me, memberId);
  const level = Math.floor(xp / 100) + 1;
  const coins = Number(me.coins) || 0;
  const day = todayKey();
  const claims = (state.questClaims || []).filter(claim => claim.memberId === memberId);
  const set = (id, value) => { const element = document.getElementById(id); if (element) element.textContent = value; };
  const width = (id, value) => { const element = document.getElementById(id); if (element) element.style.width = `${Math.max(0, Math.min(100, value))}%`; };

  set("adventureLevel", `لول ${faNum(level)}`);
  set("adventureXp", faNum(xp));
  set("adventureCoins", faNum(coins));
  set("adventureStreak", faNum(stats.current));
  set("adventureXpHint", `${faNum(xp % 100)}/۱۰۰ XP تا لول ${faNum(level + 1)}`);
  width("adventureXpBar", xp % 100);

  const questBox = $("#questList");
  if (questBox) {
    questBox.innerHTML = QuestEngine.questsForDay(day).map(quest => {
      const rawProgress = QuestEngine.questProgress(quest, questContext(memberId, day));
      const progress = Math.min(quest.target, rawProgress);
      const claimed = claims.some(claim => claim.questId === quest.id && claim.day === day);
      const complete = rawProgress >= quest.target;
      const status = claimed ? "دریافت شده" : complete ? "آماده‌ی جایزه" : "در حال انجام";
      return `<article class="quest-item ${claimed ? "claimed" : ""} ${complete ? "complete" : ""}">
        <div class="quest-emoji">${escapeHtml(quest.emoji)}</div>
        <div class="quest-main"><div class="quest-title"><b>${escapeHtml(quest.title)}</b><span>${status}</span></div>
        <p>${escapeHtml(quest.description)}</p><div class="bar"><i style="width:${progress / quest.target * 100}%"></i></div>
        <small>${faNum(progress)}/${faNum(quest.target)} • +${faNum(quest.rewardXp)} XP و +${faNum(quest.rewardCoins)} سکه</small></div>
        <button class="btn small ${complete && !claimed ? "primary" : "ghost"}" type="button" data-quest-id="${escapeHtml(quest.id)}" ${claimed || !complete ? "disabled" : ""}>${claimed ? "✓ گرفته شد" : complete ? "🎁 دریافت" : "در حال انجام"}</button>
      </article>`;
    }).join("");
  }
  set("questDay", faDayLabel(day));

  const badges = [
    { emoji: "🌱", title: "اولین قدم", description: "اولین ثبت فعالیت", unlocked: ownLogs.length > 0 },
    { emoji: "💧", title: "آب‌رسان", description: "۶ جرعه آب", unlocked: ownLogs.filter(log => log.type === "water").reduce((sum, log) => sum + logAmount(log), 0) >= 6 },
    { emoji: "🔥", title: "۳ روز پیوسته", description: "استرایک ۳ روزه", unlocked: stats.best >= 3 },
    { emoji: "⚡", title: "۷ روز پیوسته", description: "استرایک ۷ روزه", unlocked: stats.best >= 7 },
    { emoji: "💌", title: "رفیق‌یار", description: "اولین پست یا پین", unlocked: ownPosts.length + ownPins.length > 0 },
    { emoji: "🦦", title: "دوست‌یاب", description: "ساخت اولین حیون", unlocked: (state.pets || []).some(pet => pet.createdBy === memberId) },
    { emoji: "🎁", title: "چالش‌جو", description: "۳ جایزه‌ی چالش", unlocked: claims.length >= 3 },
  ];
  const unlockedCount = badges.filter(badge => badge.unlocked).length;
  set("badgeCount", `${faNum(unlockedCount)}/${faNum(badges.length)}`);
  const badgeBox = $("#badgeList");
  if (badgeBox) badgeBox.innerHTML = badges.map(badge => `<div class="badge-item ${badge.unlocked ? "unlocked" : "locked"}"><span>${badge.unlocked ? badge.emoji : "🔒"}</span><div><b>${escapeHtml(badge.title)}</b><small>${escapeHtml(badge.description)}</small></div></div>`).join("");

  const milestones = [3, 7, 14, 30, 100, 365];
  const nextMilestone = milestones.find(value => stats.current < value) || milestones[milestones.length - 1];
  const remaining = Math.max(0, nextMilestone - stats.current);
  set("bestStreak", faNum(stats.best));
  set("nextStreak", faNum(remaining));
  width("streakProgressBar", nextMilestone ? stats.current / nextMilestone * 100 : 100);
  set("streakHint", stats.current ? `استرایک فعلی ${faNum(stats.current)} روزه است؛ با ثبت یه فعالیت امروز آن را حفظ کن.` : "با اولین ثبت امروز، استرایک جدیدت شروع می‌شه.");

  const weekDays = new Set(Array.from({ length: 7 }, (_, index) => shiftDay(day, -index)));
  const inWeek = item => weekDays.has(logDay(item));
  const rows = (state.members || []).map(member => {
    const logs = (state.logs || []).filter(log => log.memberId === member.id && inWeek(log));
    const posts = (state.posts || []).filter(post => post.memberId === member.id && inWeek(post)).length;
    const pins = (state.pins || []).filter(pin => pin.fromId === member.id && inWeek(pin)).length;
    const score = logs.reduce((sum, log) => sum + logAmount(log), 0) + posts * 3 + pins * 3;
    return { member, score, streak: streakStats(member.id).current };
  }).sort((a, b) => b.score - a.score || a.member.name.localeCompare(b.member.name, "fa"));
  const leaderBox = $("#leaderboardList");
  if (leaderBox) leaderBox.innerHTML = rows.length ? rows.map((row, index) => `<div class="leader-row ${row.member.id === memberId ? "me" : ""}"><span class="leader-rank">${faNum(index + 1)}</span><span class="leader-avatar">${escapeHtml(row.member.avatar || "🐼")}</span><div class="leader-main"><b>${escapeHtml(row.member.name)}${row.member.id === memberId ? " (من)" : ""}</b><small>🔥 ${faNum(row.streak)} روز استرایک</small></div><strong>${faNum(row.score)} امتیاز</strong></div>`).join("") : `<p class="muted small">هنوز عضوی در اتاق نیست.</p>`;
}

/* ---------- رندر اصلی ---------- */
function renderAll() {
  if (!state || !identity) return;
  state = { ...emptyState(state.code), ...state };
  for (const key of ["members", "logs", "pets", "pins", "posts", "moodLog", "questClaims"]) {
    if (!Array.isArray(state[key])) state[key] = [];
    state[key] = state[key].filter(Boolean);
  }
  state.posts.forEach(post => {
    if (!Array.isArray(post.likes)) post.likes = [];
    if (!Array.isArray(post.comments)) post.comments = [];
  });
  state.pins.forEach(pin => {
    if (!Array.isArray(pin.reactions)) pin.reactions = [];
    if (!Array.isArray(pin.strokes)) pin.strokes = [];
  });
  const me = identity.memberId, fr = friendOfMine();
  const myName = memberById(me)?.name || identity.name;
  const frName = fr ? fr.name : "رفیقم";
  const welcomeName = $("#welcomeName"); if (welcomeName) welcomeName.textContent = myName;
  $("#onlineChip").textContent = online ? "🟢 آنلاین" : "🔴 آفلاین";
  $("#onlineChip").classList.toggle("off", !online);
  $("#streakChip").textContent = `🔥 ${faNum(streakDays())} روز`;

  const setVs = (type, myEl, frEl, barMe, barFr, totalEl) => {
    const a = count(me, type), b = fr ? count(fr.id, type) : 0;
    $(myEl).textContent = faNum(a); $(frEl).textContent = faNum(b);
    const max = Math.max(a, b, 1);
    $(barMe).style.width = (a / max * 100) + "%"; $(barFr).style.width = (b / max * 100) + "%";
    $(totalEl).textContent = `کلِ همیشه: من ${faNum(count(me, type, null))}${fr ? " • رفیقم " + faNum(count(fr.id, type, null)) : ""}`;
  };
  setVs("poop", "#myPoopToday", "#friendPoopToday", "#poopBarMe", "#poopBarFr", "#poopTotal");
  setVs("fart", "#myFartToday", "#friendFartToday", "#fartBarMe", "#fartBarFr", "#fartTotal");
  $("#myName1").textContent = myName; $("#myName2").textContent = myName;
  $("#friendName1").textContent = frName; $("#friendName2").textContent = frName;
  $("#myMissToday").textContent = faNum(count(me, "missyou"));
  $("#friendMissToday").textContent = faNum(fr ? count(fr.id, "missyou") : 0);

  const sips = waterSips(me), glasses = sips / 6;
  const pct = Math.min(100, Math.round(glasses / WATER_GOAL_GLASSES * 100));
  $("#waterGlasses").textContent = faNum(Math.round(glasses * 10) / 10);
  $("#waterSips").textContent = `${faNum(sips)} جرعه امروز`;
  $("#waterGlassBadge").textContent = `${faNum(Math.round(glasses * 10) / 10)}/${faNum(WATER_GOAL_GLASSES)} لیوان`;
  $("#waterFill").style.height = pct + "%"; $("#waterPct").textContent = faNum(pct) + "٪"; $("#waterBarMe").style.width = pct + "%";

  // مود
  const myMood = memberById(me)?.mood, frMood = fr?.mood;
  $("#moodBubbleEmoji").textContent = myMood?.emoji || "🙂";
  $("#moodBubbleLabel").textContent = myMood ? `${myMood.label} • ${faTime(myMood.ts)}` : "هنوز مودی انتخاب نکردی";
  $("#friendMoodText").textContent = frMood ? `${fr.avatar} ${fr.name}: ${frMood.emoji} ${frMood.label}` : (fr ? "رفیقت هنوز مودش رو نگفته" : "رفیقی توی اتاق نیست");
  const mq = $("#moodQuick");
  if (mq) mq.innerHTML = MOODS.slice(0, 6).map(m => `<button type="button" data-mood="${m.emoji}|${m.label}" class="${myMood?.emoji === m.emoji ? "sel" : ""}" title="${m.label}">${m.emoji}</button>`).join("");

  // خواب و فاصله
  $("#mySleep").textContent = memberById(me)?.sleep ? faHours(memberById(me).sleep.minutes) : "—";
  $("#friendSleep").textContent = fr?.sleep ? faHours(fr.sleep.minutes) : "—";
  const myLoc = memberById(me)?.location;
  $("#clearLocationBtn").classList.toggle("hidden", !myLoc);
  if (myLoc && fr?.location) {
    const km = haversineKm(myLoc, fr.location);
    $("#distanceText").textContent = `${faNum(Math.round(km * 10) / 10)} کیلومتر`;
    $("#distanceHint").textContent = `${myName} ↔ ${frName}`;
  } else {
    $("#distanceText").textContent = "— کیلومتر";
    $("#distanceHint").textContent = myLoc ? "منتظر رفیقته که موقعیتش رو بفرسته…" : "موقعیتت رو به اشتراک بذار تا فاصله‌تون معلوم بشه";
  }

  renderGroupStatus(); renderPetMini(); renderPlantMini();
  renderPets(); renderPlant(); renderSleepSummary(); renderMoodJar();
  renderWeek(); renderTimeline(); renderMembers(); renderPins(); renderFeed();
  const rc = $("#roomCodeText"); if (rc) rc.textContent = state.code === "OFFLINE" ? "آفلاین" : (state.code || "------");
  if (state.themeId && state.themeId !== selectedTheme) applyTheme(state.themeId);
  renderAdventure();
  cacheState();
}

function renderGroupStatus() {
  const box = $("#groupStatus"); if (!box) return;
  box.innerHTML = (state.members || []).map(m => {
    const st = m.status;
    return `<div class="g-member"><span class="g-av">${escapeHtml(m.avatar || "🐼")}</span><b>${escapeHtml(m.name)}${m.id === identity.memberId ? " (من)" : ""}</b>
      <span class="g-st">${st ? escapeHtml(st.emoji + " " + st.label) : "—"}</span>${st?.note ? `<span class="g-note">${escapeHtml(st.note)}</span>` : ""}</div>`;
  }).join("") || `<p class="muted small">هنوز عضوی نیستی؟!</p>`;
}
function escapeHtml(s) { return String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])); }
function safeColor(value) { return /^#[0-9a-f]{6}$/i.test(String(value || "")) ? value : "#ffd9ec"; }

function petBars(p) {
  const row = (label, val, color) => { const value = Math.max(0, Math.min(100, Number(val) || 0)); return `<div class="stat-row"><span>${label}</span><div class="bar pet-bar" style="margin:0"><i style="width:${value}%;background:${color}"></i></div><span>${faNum(value)}٪</span></div>`; };
  return row("🍗 سیری", p.hunger, "#ffb020") + row("😄 خوشحالی", p.happiness, "#ff5c8a") + row("⚡ انرژی", p.energy, "#7c5cff");
}
function renderPetMini() {
  const p = (state.pets || [])[0];
  $("#petMiniEmoji").textContent = p?.species || "🦦";
  $("#petMiniName").textContent = p ? `${p.name} • لول ${faNum(petLevel(p))}` : "حیون ما";
  $("#petMiniText").textContent = p ? `سیری ${faNum(p.hunger)}٪ • خوشحالی ${faNum(p.happiness)}٪ — برو بهش غذا بده!` : "هنوز حیونی ندارید — از تب «حیون و باغ» یه حیون بسازید!";
}
function renderPets() {
  const box = $("#petsList"); if (!box) return;
  if (!(state.pets || []).length) { box.innerHTML = `<p class="muted small" style="margin-top:10px">هنوز حیونی ندارید. اولین حیونتون رو همین پایین بسازید! 🦦</p>`; return; }
  box.innerHTML = state.pets.map(p => `
    <div class="pet-card">
      <div class="pet-top"><span class="pet-face">${escapeHtml(p.species || "🦦")}</span>
        <span><b style="font-size:18px">${escapeHtml(p.name)}</b><br><small class="muted">لول ${faNum(petLevel(p))} • ${faNum((Number(p.xp) || 0) % 100)}/۱۰۰ XP تا لول بعد • ساختِ ${escapeHtml(memberById(p.createdBy)?.name || "؟")}</small></span></div>
      ${petBars(p)}
      <div class="pet-actions">
        <button class="btn poop-bg" data-pet-action="feed" data-pet-id="${escapeHtml(p.id)}" type="button">🍗 غذا</button>
        <button class="btn fart-bg" data-pet-action="play" data-pet-id="${escapeHtml(p.id)}" type="button">🎾 بازی</button>
        <button class="btn water-bg" data-pet-action="clean" data-pet-id="${escapeHtml(p.id)}" type="button">🛁 حموم</button>
        <button class="btn water2-bg" data-pet-action="nap" data-pet-id="${escapeHtml(p.id)}" type="button">🌙 خواب</button>
      </div>
    </div>`).join("");
}
function plantStage(pl) {
  if (!pl) return null;
  const xp = pl.xp || 0;
  if (xp < 20) return { emoji: pl.seed || "🌱", label: "دانه کاشته شد" };
  if (xp < 50) return { emoji: "🌱", label: "جوونه زد!" };
  if (xp < 100) return { emoji: "🌿", label: "بوته شد" };
  if (xp < 180) return { emoji: "🪴", label: "گیاه شد" };
  const fin = { "🌻": "🌻", "🌹": "🌹", "🌷": "🌷", "🌵": "🌵" }[pl.seed] || "🌳";
  return { emoji: fin, label: xp >= 300 ? "درخت/گل کامل شد! 🎉" : "گل/درخت شد!" };
}
function renderPlantMini() {
  const pl = state.plant, st = plantStage(pl);
  $("#plantMiniEmoji").textContent = st?.emoji || "🌱";
  $("#plantMiniName").textContent = pl ? (pl.name || "باغ ما") : "باغ ما";
  $("#plantMiniText").textContent = pl ? `${st.label} • 💧 ${faNum(pl.water)} بار آب • ☀️ ${faNum(pl.sun)} آفتاب` : "هنوز گیاهی نکاشتید — یه بذر انتخاب کنید و باغ رو شروع کنید!";
}
function renderPlant() {
  const box = $("#plantArea"); if (!box) return;
  const pl = state.plant;
  const prevName = $("#plantNameInput")?.value || "";
  if (!pl) {
    box.innerHTML = `<div class="field"><span>یه بذر انتخاب کن</span><div class="avatar-picker" id="seedPicker">
      ${SEEDS.map(s => `<button type="button" class="avatar-opt ${s === selectedSeed ? "selected" : ""}" data-seed="${s}">${s}</button>`).join("")}</div></div>
      <label class="field"><span>اسم گیاه</span><input id="plantNameInput" type="text" maxlength="24" placeholder="مثلاً گل من"></label>
      <button class="btn primary" id="createPlantBtn" type="button" style="width:100%">🌱 بکارش!</button>`;
    const ni = $("#plantNameInput"); if (ni && prevName) ni.value = prevName;
    return;
  }
  selectedSeed = pl.seed || selectedSeed;
  const st = plantStage(pl);
  box.innerHTML = `<div class="plant-stage">${st.emoji}</div>
    <div style="text-align:center"><b>${escapeHtml(pl.name || "گیاه ما")}</b><br><small class="muted">${st.label} • کاشته‌ی ${escapeHtml(memberById(pl.createdBy)?.name || "؟")}</small></div>
    <div class="bar" style="margin-top:10px"><i style="width:${Math.min(100, Math.round((pl.xp || 0) / 3))}%;background:#22c55e"></i></div>
    <p class="muted small" style="text-align:center">رشد: ${faNum(pl.xp)} XP • 💧 آب: ${faNum(pl.water)} • ☀️ آفتاب: ${faNum(pl.sun)}</p>
    <div class="plant-actions">
      <button class="btn water-bg" data-plant-action="water" type="button">💧 آب بده</button>
      <button class="btn" style="background:#ffb020;color:#fff" data-plant-action="sun" type="button">☀️ آفتاب</button>
      <button class="btn miss-bg" data-plant-action="sing" type="button">🎵 آواز بخون</button>
    </div>
    <button class="btn ghost small" id="replacePlantBtn" type="button" style="width:100%;margin-top:8px">🌱 یه گیاه جدید بکار (جایگزین)</button>`;
}
function renderSleepSummary() {
  const el = $("#sleepSummary"); if (!el) return;
  const me = memberById(identity.memberId), fr = friendOfMine();
  const f = (m, s) => s ? `${faHours(s.minutes)} ${s.quality || ""}` : "—";
  el.textContent = `من: ${f(me, me?.sleep)} ${fr ? `• ${fr.name}: ${f(fr, fr.sleep)}` : ""}`;
}
function renderMoodJar() {
  const box = $("#moodJar"); if (!box) return;
  const counts = {};
  for (const l of state.moodLog || []) counts[l.emoji] = (counts[l.emoji] || 0) + 1;
  const entries = MOODS.map(m => ({ ...m, n: counts[m.emoji] || 0 })).filter(x => x.n > 0);
  if (!entries.length) { box.innerHTML = `<p class="muted small">هنوز مودی ثبت نشده. از ویجت «حباب حال من» یه مود انتخاب کن.</p>`; return; }
  const max = Math.max(...entries.map(x => x.n));
  box.innerHTML = entries.map(x => `<div class="jar-item"><span class="j-emoji">${x.emoji}</span><span class="j-count">${faNum(x.n)}</span><small class="muted">${x.label}</small><div class="j-bar"><i style="width:${x.n / max * 100}%"></i></div></div>`).join("");
}
function renderWeek() {
  const box = $("#weekChart"); if (!box) return;
  box.innerHTML = "";
  for (let i = 6; i >= 0; i--) {
    const key = tehranDayKey(new Date(Date.now() - i * 864e5));
    const total = (state.logs || []).filter(l => l.memberId === identity.memberId && l.day === key).reduce((sum, l) => sum + logAmount(l), 0);
    const col = document.createElement("div");
    col.className = "week-col" + (i === 0 ? " today" : "");
    col.innerHTML = `<b>${faNum(total)}</b><div class="week-bar" style="height:${Math.max(4, total * 9)}px"></div><small>${faDayLabel(key)}</small>`;
    box.appendChild(col);
  }
}
function logLabel(l) {
  const type = TYPES[l.type] || { emoji: "•", label: "ثبت" };
  const amount = logAmount(l);
  if (l.type === "water") return amount >= 6 ? `🥛 ${faNum(amount / 6)} لیوان آب` : `💧 ${faNum(amount)} جرعه آب`;
  if (l.type === "missyou") return `💌 دلم برات تنگ شد!${amount > 1 ? ` ×${faNum(amount)}` : ""}`;
  return `${type.emoji} ${type.label}${amount > 1 ? ` ×${faNum(amount)}` : ""}`;
}
function renderTimeline() {
  const box = $("#timeline"); if (!box) return;
  const items = [...(state.logs || [])].slice(-30).reverse();
  if (!items.length) { box.innerHTML = `<p class="muted">هنوز چیزی ثبت نکردی. یه دکمه‌ی بالا رو بزن! 😄</p>`; return; }
  box.innerHTML = "";
  for (const l of items) {
    if (!TYPES[l.type]) continue;
    const m = memberById(l.memberId), mine = l.memberId === identity.memberId;
    const row = document.createElement("div"); row.className = "timeline-item";
    row.innerHTML = `<span class="t-item-icon t-${escapeHtml(l.type)}">${escapeHtml(TYPES[l.type].emoji)}</span>
      <span class="t-main"><b>${escapeHtml(logLabel(l))}${mine ? "" : " — " + escapeHtml(m?.name || "رفیقم")}</b>
      <small>${escapeHtml(m?.avatar || "")} ${escapeHtml(m?.name || "")} • ${escapeHtml(faDayLabel(l.day))} • ساعت ${escapeHtml(faTime(l.ts))}</small></span>`;
    if (mine) {
      const dec = document.createElement("button");
      dec.type = "button"; dec.className = "del-btn decrement-btn"; dec.textContent = "−۱";
      dec.dataset.decrement = l.type; dec.dataset.logId = l.id;
      dec.setAttribute("aria-label", `کم کردن یک واحد ${TYPES[l.type].label}`);
      row.appendChild(dec);
      const del = document.createElement("button"); del.type = "button"; del.className = "del-btn"; del.textContent = "🗑";
      del.setAttribute("aria-label", "پاک کردن کامل این ثبت");
      del.onclick = () => {
        if (!online) { state.logs = state.logs.filter(x => x.id !== l.id); saveLocalLogs(state.logs); renderAll(); return; }
        postAction("/api/delete-log", { logId: l.id }, "ثبت پاک شد 🗑");
      };
      row.appendChild(del);
    }
    box.appendChild(row);
  }
}
function renderMembers() {
  const box = $("#membersList"); if (!box) return;
  const now = Date.now();
  box.innerHTML = (state.members || []).map(m => {
    const isMe = m.id === identity.memberId;
    const isOn = online && (now - (m.lastSeen || 0) < 12000 || isMe);
    return `<div class="member"><span class="av">${escapeHtml(m.avatar || "🐼")}<i class="dot ${isOn ? "on" : ""}"></i></span>
      <span><b>${escapeHtml(m.name)} ${m.mood ? escapeHtml(m.mood.emoji) : ""}</b><small>${m.status ? `${escapeHtml(m.status.emoji)} ${escapeHtml(m.status.label)}` : (isOn ? "آنلاینه 🟢" : "آفلاینه")}</small></span>
      ${isMe ? `<span class="you">من</span>` : ""}</div>`;
  }).join("");
  if ((state.members || []).length < 2) box.innerHTML += `<p class="muted small">هنوز رفیقی توی اتاق نیست. کد بالا رو بفرست براش! 👯</p>`;
}
function drawStrokes(canvas, strokes) {
  const ctx = canvas.getContext("2d");
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.strokeStyle = "#241d3a"; ctx.lineWidth = 4; ctx.lineJoin = "round"; ctx.lineCap = "round";
  for (const s of strokes || []) {
    if (!s.length) continue;
    ctx.beginPath();
    s.forEach((pt, i) => {
      const x = pt[0] * canvas.width, y = pt[1] * canvas.height;
      if (i === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    });
    ctx.stroke();
  }
}
function renderPins() {
  const box = $("#pinsList"); if (!box) return;
  const pins = [...(state.pins || [])].reverse();
  if (!pins.length) { box.innerHTML = `<p class="muted small">هنوز پینی نیست. اولین پین رو تو بزن! 📌</p>`; return; }
  box.innerHTML = pins.map(p => {
    const from = memberById(p.fromId);
    const mine = p.fromId === identity.memberId;
    const hasStrokes = (p.strokes || []).some(s => s.length > 1);
    return `<div class="pin-card" style="background:${safeColor(p.color)}">
      <span class="pin-emoji">${escapeHtml(p.emoji || "💌")}</span>
      ${p.text ? `<div class="pin-text">${escapeHtml(p.text)}</div>` : ""}
      ${hasStrokes ? `<canvas width="520" height="220" data-pin-canvas="${escapeHtml(p.id)}"></canvas>` : ""}
      <div class="pin-meta"><span>${escapeHtml(from?.avatar || "")} ${escapeHtml(from?.name || "؟")} • ${faDayLabel(tehranDayKey(new Date(p.ts)))} ${faTime(p.ts)}</span>
      <button class="pin-react" data-pin-react="${escapeHtml(p.id)}" type="button">❤️ ${faNum((p.reactions || []).length)}</button>
      ${mine ? `<button class="pin-react" data-pin-delete="${escapeHtml(p.id)}" type="button">🗑</button>` : ""}</div></div>`;
  }).join("");
  for (const p of pins) {
    const cv = [...box.querySelectorAll("canvas[data-pin-canvas]")].find(canvas => canvas.dataset.pinCanvas === p.id);
    if (cv) drawStrokes(cv, p.strokes);
  }
}
function renderFeed() {
  const box = $("#feedList"); if (!box) return;
  const draftComments = {};
  $$("input[data-comment-input]", box).forEach(inp => { if (inp.value) draftComments[inp.dataset.commentInput] = inp.value; });
  const posts = [...(state.posts || [])].reverse();
  if (!posts.length) { box.innerHTML = `<p class="muted small">هنوز لحظه‌ای پست نشده.</p>`; return; }
  box.innerHTML = posts.map(p => {
    const m = memberById(p.memberId), mine = p.memberId === identity.memberId;
    const liked = (p.likes || []).includes(identity.memberId);
    return `<div class="post-card">
      <div class="post-head"><span class="post-av">${escapeHtml(m?.avatar || "🐼")}</span>
        <span><b>${escapeHtml(m?.name || "؟")}</b><br><small class="muted">${faDayLabel(tehranDayKey(new Date(p.ts)))} • ${faTime(p.ts)}</small></span>
        <span class="post-emoji">${escapeHtml(p.emoji || "📸")}</span></div>
      ${p.text ? `<div class="post-text">${escapeHtml(p.text)}</div>` : ""}
      <div class="post-actions">
        <button class="like-btn ${liked ? "liked" : ""}" data-post-like="${escapeHtml(p.id)}" type="button">❤️ ${faNum((p.likes || []).length)}</button>
        ${mine ? `<button class="del-btn" data-post-delete="${escapeHtml(p.id)}" type="button">🗑 پست رو پاک کن</button>` : ""}
      </div>
      <div class="comments">
        ${(p.comments || []).map(c => `<div class="comment"><b>${escapeHtml(memberById(c.memberId)?.avatar || "")} ${escapeHtml(memberById(c.memberId)?.name || "؟")}:</b>${escapeHtml(c.text)}</div>`).join("")}
        <div class="comment-input"><input type="text" maxlength="200" placeholder="کامنت بذار…" data-comment-input="${escapeHtml(p.id)}"><button class="btn small primary" data-comment-btn="${escapeHtml(p.id)}" type="button">ارسال</button></div>
      </div></div>`;
  }).join("");
  for (const [pid, val] of Object.entries(draftComments)) {
    const inp = box.querySelector(`input[data-comment-input="${pid}"]`);
    if (inp) inp.value = val;
  }
}

/* ---------- ثبت فعالیت ---------- */
async function doLog(type, amount, ev) {
  if (!identity || !TYPES[type]) return;
  amount = Math.max(1, Math.min(24, parseInt(amount, 10) || 1));
  const meta = TYPES[type];
  if (ev) burst(ev.clientX || innerWidth / 2, (ev.clientY || 120) - 10, type === "missyou" ? "❤️" : meta.emoji);
  if (!online || identity.room === "OFFLINE") {
    const l = { id: localId("log"), memberId: identity.memberId, type, amount, ts: Date.now(), day: todayKey() };
    state.logs.push(l); saveLocalLogs(state.logs); cacheState(); renderAll();
    toast(`${meta.emoji} +${faNum(amount)} ثبت شد — ${meta.verb} 📱 (آفلاین)`);
    return;
  }
  try {
    const j = await api("/api/log", { method: "POST", body: JSON.stringify({ room: identity.room, memberId: identity.memberId, type, amount, day: todayKey() }) });
    state = stateFromResponse(j); renderAll(); toast(`${meta.emoji} +${faNum(amount)} ثبت شد — ${meta.verb}!`);
  } catch (e) {
    if (e.network || (e.status && e.status >= 500)) {
      online = false; cacheState(); renderAll();
      toast("سرور در دسترس نیست؛ ثبت روی همین گوشی ذخیره شد 📱");
      const l = { id: localId("log"), memberId: identity.memberId, type, amount, ts: Date.now(), day: todayKey() };
      state.logs.push(l); saveLocalLogs(state.logs); cacheState(); renderAll();
    } else toast("خطا در ثبت: " + e.message);
  }
}

async function decrementLog(type, amount = 1, logId = "") {
  if (!identity || !state || !TYPES[type]) return null;
  const day = todayKey();
  const ownLog = logId ? state.logs.find(log => log.id === logId && log.memberId === identity.memberId) : null;
  const available = logId
    ? Math.max(0, Number(ownLog?.amount) || 0)
    : Math.max(0, count(identity.memberId, type, day));
  if (!available) {
    toast(`تعداد ${TYPES[type].label} صفر است؛ چیزی برای کم کردن نیست ✅`);
    return null;
  }
  const requested = Math.max(1, Math.min(Math.floor(Number(amount) || 1), Math.max(1, Math.floor(available))));
  const result = await postAction("/api/log/decrement", { type, amount: requested, day, logId }, "");
  if (!result) return null;
  const changed = result.decremented ?? requested;
  if (changed > 0) toast(`−${faNum(changed)} ${TYPES[type].label} کم شد ✅`);
  else toast("ثبتی برای کم کردن نبود 👀");
  return result;
}

/* ---------- سینک ---------- */
function startPolling() {
  clearInterval(pollTimer);
  let lastJson = JSON.stringify(state || {});
  let polling = false;
  const poll = async () => {
    if (!identity || identity.room === "OFFLINE" || document.hidden || polling) return;
    polling = true;
    try {
      const j = await api(`/api/state?room=${encodeURIComponent(identity.room)}&member=${encodeURIComponent(identity.memberId)}`);
      state = { ...emptyState(state?.code), ...stateFromResponse(j) };
      const wasOffline = !online;
      online = true;
      const cur = JSON.stringify(state);
      if (cur !== lastJson) { lastJson = cur; renderAll(); }
      if (wasOffline) toast("دوباره آنلاین شدی ✅");
    } catch {
      if (online) { online = false; renderAll(); }
    } finally { polling = false; }
  };
  poll();
  pollTimer = setInterval(poll, 2500);
}

/* ---------- تب‌ها ---------- */
function switchTab(name) {
  document.body.dataset.tab = name;
  $$(".bottom-nav button").forEach(b => b.classList.toggle("active", b.dataset.tab === name));
  $$(".tab-page").forEach(p => p.classList.toggle("hidden", p.dataset.page !== name));
  // Tab changes should be immediate; smooth scrolling can leave a WebView page blank.
  window.scrollTo(0, 0);
}
$$(".bottom-nav button").forEach(btn => btn.addEventListener("click", () => switchTab(btn.dataset.tab)));

/* ---------- کلیک سراسری ---------- */
document.addEventListener("click", async (e) => {
  const questBtn = e.target.closest("[data-quest-id]");
  if (questBtn) {
    if (!QuestEngine) return;
    const day = todayKey();
    const quest = QuestEngine.questsForDay(day).find(item => item.id === questBtn.dataset.questId);
    if (!quest) return;
    questBtn.disabled = true;
    await postAction("/api/quest/claim", { questId: quest.id, day }, `🎁 ${quest.emoji} ${quest.title} کامل شد! +${faNum(quest.rewardXp)} XP و +${faNum(quest.rewardCoins)} سکه`);
    if (questBtn.isConnected) questBtn.disabled = false;
    return;
  }

  const decrementBtn = e.target.closest("[data-decrement]");
  if (decrementBtn) {
    await decrementLog(decrementBtn.dataset.decrement, parseInt(decrementBtn.dataset.amount || "1", 10), decrementBtn.dataset.logId || "");
    return;
  }

  const logBtn = e.target.closest("[data-log]");
  if (logBtn) { doLog(logBtn.dataset.log, parseInt(logBtn.dataset.amount || "1", 10), e); return; }

  const goto = e.target.closest("[data-goto]");
  if (goto) { switchTab(goto.dataset.goto); return; }

  const pick = e.target.closest("[data-pick]");
  if (pick) {
    const kind = pick.dataset.pick, val = pick.dataset.value;
    if (kind === "avatar") selectedAvatar = val;
    else if (kind === "species") selectedSpecies = val;
    else if (kind === "sleepq") selectedSleepQuality = val;
    else if (kind === "pinemoji") selectedPinEmoji = val;
    else if (kind === "postemoji") selectedPostEmoji = val;
    else if (kind === "pincolor") selectedPinColor = val;
    else if (kind === "wall") { applyWallpaper(val || null); renderPickers(); return; }
    renderPickers(); return;
  }
  const seedBtn = e.target.closest("[data-seed]");
  if (seedBtn) { selectedSeed = seedBtn.dataset.seed; renderPlant(); return; }

  const themeBtn = e.target.closest("[data-theme-id]");
  if (themeBtn) { applyTheme(themeBtn.dataset.themeId); toast("تم عوض شد 🎨 (فقط برای تو؛ برای رفیقت دکمه‌ی تم مشترک رو بزن)"); return; }

  const stBtn = e.target.closest("[data-status-key]");
  if (stBtn) {
    selectedStatus = STATUSES.find(s => s.key === stBtn.dataset.statusKey) || STATUSES[0];
    $$("#statusPicker .status-chip").forEach(b => b.classList.toggle("sel", b.dataset.statusKey === selectedStatus.key));
    return;
  }
  const moodBtn = e.target.closest("[data-mood]");
  if (moodBtn) {
    const [emoji, label] = moodBtn.dataset.mood.split("|");
    await postAction("/api/mood", { emoji, label }, `مودت شد ${emoji} ${label}`);
    return;
  }
  const sleepBtn = e.target.closest("[data-sleep-min]");
  if (sleepBtn) {
    await postAction("/api/sleep", { minutes: parseInt(sleepBtn.dataset.sleepMin, 10), quality: selectedSleepQuality }, "خوابت ثبت شد 🌙");
    return;
  }
  const petBtn = e.target.closest("[data-pet-action]");
  if (petBtn) {
    const labels = { feed: "🍗 غذا دادم به حیون!", play: "🎾 باهاش بازی کردم!", clean: "🛁 تمیزش کردم!", nap: "🌙 خوابوندمش!" };
    await postAction("/api/pet/action", { petId: petBtn.dataset.petId, action: petBtn.dataset.petAction }, labels[petBtn.dataset.petAction]);
    return;
  }
  const plantBtn = e.target.closest("[data-plant-action]");
  if (plantBtn) {
    const labels = { water: "💧 گیاه آب خورد!", sun: "☀️ رفت زیر آفتاب!", sing: "🎵 براش آواز خوندی!" };
    await postAction("/api/plant/action", { action: plantBtn.dataset.plantAction }, labels[plantBtn.dataset.plantAction]);
    return;
  }
  const pinReact = e.target.closest("[data-pin-react]");
  if (pinReact) { await postAction("/api/pin/react", { pinId: pinReact.dataset.pinReact }); return; }
  const pinDel = e.target.closest("[data-pin-delete]");
  if (pinDel) { await postAction("/api/pin/delete", { pinId: pinDel.dataset.pinDelete }, "پین پاک شد 🗑"); return; }

  const postLike = e.target.closest("[data-post-like]");
  if (postLike) { await postAction("/api/post/like", { postId: postLike.dataset.postLike }); return; }
  const postDel = e.target.closest("[data-post-delete]");
  if (postDel) { await postAction("/api/post/delete", { postId: postDel.dataset.postDelete }, "پست پاک شد 🗑"); return; }
  const commentBtn = e.target.closest("[data-comment-btn]");
  if (commentBtn) {
    const input = $(`input[data-comment-input="${commentBtn.dataset.commentBtn}"]`);
    const text = (input?.value || "").trim(); if (!text) return;
    await postAction("/api/post/comment", { postId: commentBtn.dataset.commentBtn, text }, "کامنتت رفت 💬");
    return;
  }
});

/* ---------- دکمه‌های صفحه‌ها ---------- */
$("#startBtn")?.addEventListener("click", () => startWith());
$("#nameInput")?.addEventListener("keydown", (e) => { if (e.key === "Enter") startWith(); });
$("#copyCodeBtn")?.addEventListener("click", async () => {
  if (state?.code === "OFFLINE") { toast("در حالت آفلاین کد اتاق نداریم؛ برای سینک آنلاین دوباره وصل شو 📡"); return; }
  try { await navigator.clipboard.writeText(state?.code || ""); toast("کد اتاق کپی شد 📋"); } catch { toast("کد اتاق: " + (state?.code || "")); }
});
$("#copyInviteBtn")?.addEventListener("click", async () => {
  if (state?.code === "OFFLINE") { toast("برای دعوت آنلاین، ابتدا به سرور وصل شو 📡"); return; }
  const text = `بیا توی ویجتول 💩💨💧🦦🌿 شمارش ریدن، گوز و آب خوردنمون رو با هم آنلاین مقایسه کنیم و یه حیون و باغ مشترک بسازیم!\nکد اتاق ما: ${state?.code}\nتوی ویجتول بزن «پیوستن به اتاق رفیقت» و کد رو وارد کن.`;
  try { await navigator.clipboard.writeText(text); toast("متن دعوت کپی شد ✉️ بفرست براش!"); } catch { toast(text); }
});
$("#joinBtn")?.addEventListener("click", async () => {
  const code = $("#joinCodeInput").value.trim().toUpperCase(); const err = $("#joinError");
  err.classList.add("hidden"); if (!code) return;
  try { await joinServer(code, identity.name, identity.avatar, ""); toast("وصل شدی به رفیقت! 🎉 همه‌چیز آنلاین سینک می‌شه"); $("#joinCodeInput").value = ""; }
  catch (e) { err.textContent = e.message; err.classList.remove("hidden"); }
});
$("#undoBtn")?.addEventListener("click", async () => {
  const mine = [...(state?.logs || [])].reverse().find(l => l.memberId === identity.memberId);
  if (!mine) { toast("ثبتی از تو نیست که پاک کنم 👀"); return; }
  if (!online) { state.logs = state.logs.filter(x => x.id !== mine.id); saveLocalLogs(state.logs); renderAll(); return; }
  await postAction("/api/delete-log", { logId: mine.id }, "آخرین ثبت پاک شد 🗑");
});
$("#createPetBtn")?.addEventListener("click", async () => {
  const name = ($("#petNameInput").value || "").trim() || "حیون ویجتول";
  if (await postAction("/api/pet/create", { name, species: selectedSpecies }, `🦦 «${name}» متولد شد!`)) $("#petNameInput").value = "";
});
document.addEventListener("click", async (e) => {
  if (e.target.id === "createPlantBtn") {
    const name = ($("#plantNameInput")?.value || "").trim() || "گیاه ما";
    await postAction("/api/plant/create", { seed: selectedSeed, name }, "🌱 گیاهت کاشته شد! حالا آبش بده");
  }
  if (e.target.id === "replacePlantBtn") {
    if (confirm("گیاه فعلی جایگزین بشه؟ رشدش از اول شروع می‌شه!")) {
      await postAction("/api/plant/create", { seed: selectedSeed, name: state?.plant?.name || "گیاه ما" }, "🌱 گیاه جدید کاشته شد!");
    }
  }
});
$("#setStatusBtn")?.addEventListener("click", async () => {
  const note = ($("#statusNote").value || "").trim();
  await postAction("/api/status", { key: selectedStatus.key, emoji: selectedStatus.emoji, label: selectedStatus.label, note }, `وضعیتت شد: ${selectedStatus.emoji} ${selectedStatus.label}`);
});
$("#shareLocationBtn")?.addEventListener("click", async () => {
  if (!navigator.geolocation) { toast("مرورگرت موقعیت رو پشتیبانی نمی‌کنه 📍"); return; }
  toast("دارم موقعیتت رو می‌گیرم… 📍");
  navigator.geolocation.getCurrentPosition(
    async (pos) => { await postAction("/api/location", { lat: pos.coords.latitude, lng: pos.coords.longitude }, "موقعیتت فرستاده شد 📍 رفیقت فاصله رو می‌بینه"); },
    () => toast("اجازه‌ی موقعیت رو ندادی 📍 از تنظیمات مرورگر فعالش کن"),
    { enableHighAccuracy: true, timeout: 10000 }
  );
});
$("#clearLocationBtn")?.addEventListener("click", async () => { await postAction("/api/location", { lat: 0, lng: 0, clear: true }, "موقعیتت پاک شد 🔒"); });

/* ----- نقاشی پین ----- */
function initDoodle() {
  const cv = $("#doodleCanvas"); if (!cv) return;
  const ctx = cv.getContext("2d");
  ctx.strokeStyle = "#241d3a"; ctx.lineWidth = 5; ctx.lineJoin = "round"; ctx.lineCap = "round";
  const pos = (e) => { const r = cv.getBoundingClientRect(); const src = e.touches?.[0] || e; return [clamp01((src.clientX - r.left) / r.width), clamp01((src.clientY - r.top) / r.height)]; };
  const clamp01 = (v) => Math.max(0, Math.min(1, v));
  function drawStrokes(c, strokes) {
    c.strokeStyle = "#241d3a"; c.lineWidth = 5; c.lineJoin = "round"; c.lineCap = "round";
    for (const s of strokes || []) { if (s.length < 2) continue; c.beginPath(); s.forEach((pt, i) => { const x = pt[0] * cv.width, y = pt[1] * cv.height; i === 0 ? c.moveTo(x, y) : c.lineTo(x, y); }); c.stroke(); }
  }
  const redraw = () => { ctx.clearRect(0, 0, cv.width, cv.height); drawStrokes(ctx, doodleStrokes); if (doodleCurrent) drawStrokes(ctx, [doodleCurrent]); };
  cv.addEventListener("pointerdown", (e) => { cv.setPointerCapture(e.pointerId); doodleCurrent = [pos(e)]; redraw(); });
  cv.addEventListener("pointermove", (e) => { if (!doodleCurrent) return; doodleCurrent.push(pos(e)); redraw(); });
  const end = () => { if (doodleCurrent) { if (doodleCurrent.length > 1) doodleStrokes.push(doodleCurrent); doodleCurrent = null; redraw(); } };
  cv.addEventListener("pointerup", end); cv.addEventListener("pointercancel", end);
  $("#clearDoodleBtn")?.addEventListener("click", () => { doodleStrokes = []; doodleCurrent = null; redraw(); toast("نقاشی پاک شد 🧹"); });
}
$("#sendPinBtn")?.addEventListener("click", async () => {
  const text = ($("#pinText").value || "").trim();
  const strokes = doodleStrokes;
  if (await postAction("/api/pin", { emoji: selectedPinEmoji, text, color: selectedPinColor, strokes }, "📌 پین شد روی صفحه‌ی رفیقت!")) {
    $("#pinText").value = ""; doodleStrokes = [];
    const cv = $("#doodleCanvas"); if (cv) cv.getContext("2d").clearRect(0, 0, cv.width, cv.height);
  }
});
$("#createPostBtn")?.addEventListener("click", async () => {
  const text = ($("#postText").value || "").trim();
  if (await postAction("/api/post", { emoji: selectedPostEmoji, text }, "📸 لحظه‌ت پست شد!")) $("#postText").value = "";
});

/* ----- تنظیمات و تم ----- */
$("#saveProfileBtn")?.addEventListener("click", async () => {
  const name = ($("#profileName").value || "").trim() || identity.name;
  identity.name = name; identity.avatar = selectedAvatar; saveIdentity();
  const me = memberById(identity.memberId);
  if (me) { me.name = name; me.avatar = selectedAvatar; }
  cacheState(); renderAll();
  if (online && identity.room !== "OFFLINE") await postAction("/api/update-profile", { name, avatar: selectedAvatar }, "پروفایل ذخیره شد ✅");
  else toast("پروفایل ذخیره شد ✅");
});
$("#roomThemeBtn")?.addEventListener("click", async () => { await postAction("/api/room-theme", { themeId: selectedTheme }, "🎨 تم مشترک اتاقتون فعال شد!"); });
$("#testServerBtn")?.addEventListener("click", async () => {
  const base = ($("#serverUrlInput")?.value || "").trim().replace(/\/+$/, "");
  const ctrl = new AbortController(); const t = setTimeout(() => ctrl.abort(), 7000);
  try {
    const r = await fetch(base + "/api/health", { signal: ctrl.signal });
    clearTimeout(t);
    if (!r.ok) throw new Error("پاسخ سرور خطا بود");
    const j = await r.json();
    toast(j.app === "widgetool" ? "اتصال به سرور ویجتول برقراره ✅ آنلاین ثبت می‌شه!" : "این سرور ویجتول نیست 👀");
  } catch { clearTimeout(t); toast("وصل نشد 📡 آدرس سرور رو چک کن (با https:// شروع بشه)"); }
});
$("#saveServerBtn")?.addEventListener("click", () => {
  const base = ($("#serverUrlInput")?.value || "").trim().replace(/\/+$/, "");
  try {
    if (base) localStorage.setItem(LS_SERVER, base); else localStorage.removeItem(LS_SERVER);
  } catch {}
  refreshServerSettingsUI();
  toast("سرور ذخیره شد 🌐 اپ داره راه‌اندازی مجدد می‌شه…");
  setTimeout(() => location.reload(), 900);
});
$("#shareSummaryBtn")?.addEventListener("click", async () => {
  const me = identity.memberId, fr = friendOfMine();
  const pet = (state.pets || [])[0];
  const text = `امروز توی ویجتول 💩💨💧\nمن: 💩 ${faNum(count(me, "poop"))} • 💨 ${faNum(count(me, "fart"))} • 💧 ${faNum(Math.round(waterSips(me) / 6 * 10) / 10)} لیوان آب • 💌 ${faNum(count(me, "missyou"))} دلتنگی` +
    (fr ? `\n${fr.name}: 💩 ${faNum(count(fr.id, "poop"))} • 💨 ${faNum(count(fr.id, "fart"))} • 💧 ${faNum(Math.round(waterSips(fr.id) / 6 * 10) / 10)} لیوان • 💌 ${faNum(count(fr.id, "missyou"))} دلتنگی` : "") +
    (pet ? `\n🦦 حیون ما «${pet.name}» لول ${faNum(petLevel(pet))}ه!` : "") + `\n🔥 استریک من: ${faNum(streakDays())} روز`;
  try { await navigator.clipboard.writeText(text); toast("خلاصه کپی شد 📣"); } catch { toast(text); }
});
$("#exportBtn")?.addEventListener("click", () => {
  const blob = new Blob([JSON.stringify({ app: "widgetool-ویجتول", version: 2, exportedAt: new Date().toISOString(), state }, null, 2)], { type: "application/json" });
  const a = document.createElement("a"); a.href = URL.createObjectURL(blob); a.download = "widgetool-export.json"; a.click();
  URL.revokeObjectURL(a.href); toast("خروجی دانلود شد ⬇");
});
$("#clearMineBtn")?.addEventListener("click", async () => {
  if (!confirm("همه‌ی ثبت‌های خودت پاک بشه؟ برگشتی نداره!")) return;
  if (!online || identity.room === "OFFLINE") { state.logs = state.logs.filter(l => l.memberId !== identity.memberId); saveLocalLogs(state.logs); renderAll(); return; }
  await postAction("/api/clear-mine", {}, "همه‌ی ثبت‌هایت پاک شد 🗑");
});
$("#newRoomBtn")?.addEventListener("click", async () => {
  if (!confirm("بریم یه اتاق جدید بسازیم؟ (اتاق قبلی سر جاش می‌مونه)")) return;
  const name = identity.name, avatar = identity.avatar;
  try { await joinServer("", name, avatar, ""); toast("اتاق جدید ساخته شد 🎉"); }
  catch {
    const fresh = { ...emptyState("OFFLINE"), members: [] };
    try { localStorage.removeItem(LS_CACHE); localStorage.removeItem(LS_LOCAL); } catch {}
    enterOffline(name, avatar, fresh);
  }
});
$("#logoutBtn")?.addEventListener("click", () => {
  if (!confirm("از حساب خارج بشی؟ داده‌ها روی سرور می‌مونه، با کد اتاق می‌تونی یک نسخه‌ی جدید بسازی.")) return;
  try { localStorage.removeItem(LS); localStorage.removeItem(LS_CACHE); localStorage.removeItem(LS_LOCAL); } catch {}
  location.reload();
});
window.addEventListener("beforeinstallprompt", (e) => { e.preventDefault(); deferredInstall = e; $("#installBtn").classList.remove("hidden"); });
$("#installBtn")?.addEventListener("click", async () => {
  if (!deferredInstall) return;
  deferredInstall.prompt(); await deferredInstall.userChoice.catch(() => {});
  deferredInstall = null; $("#installBtn").classList.add("hidden");
});

/* ---------- شروع ---------- */
if ($("#onlineChip") && !state) $("#onlineChip").textContent = navigator.onLine ? "🟢 آنلاین" : "🔴 آفلاین";
applyTheme(selectedTheme);
try { const w = localStorage.getItem(LS_WALL); if (w) applyWallpaper(w); } catch {}
renderPickers();
initDoodle();
if ("serviceWorker" in navigator) window.addEventListener("load", () => navigator.serviceWorker.register("/sw.js").catch(() => {}));
(async function init() {
  if (identity && identity.room && identity.room !== "OFFLINE") {
    try {
      const j = await api(`/api/state?room=${encodeURIComponent(identity.room)}&member=${encodeURIComponent(identity.memberId)}`);
      state = stateFromResponse(j); online = true; enterApp(); return;
    } catch (e) {
      if ((e.network || !e.status || e.status >= 500) && readCachedState()) {
        enterOffline(identity.name, identity.avatar, readCachedState());
        return;
      }
    }
  }
  if (identity && identity.room === "OFFLINE") {
    enterOffline(identity.name, identity.avatar, readCachedState());
    return;
  }
  $("#onboarding").classList.remove("hidden");
})();
