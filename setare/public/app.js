/* ستاره NG — front-end */
const $ = (sel, root = document) => root.querySelector(sel);
const $$ = (sel, root = document) => [...root.querySelectorAll(sel)];

const FA = ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹'];
const fa = (n) => String(n ?? '').replace(/\d/g, (d) => FA[+d]);

const S = {
  profiles: [],
  subscriptions: [],
  settings: {},
  selectedId: null,
  connection: { status: 'disconnected' },
  core: {},
  platform: {},
  filter: 'all',
  search: '',
  sort: 'default',
  logSeq: 0,
  busy: false,
};

/* ------------------------------------------------------------------ api -- */
async function api(path, { method = 'GET', body } = {}) {
  const res = await fetch(path, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : undefined,
    body: body ? JSON.stringify(body) : undefined,
  });
  let data = {};
  try { data = await res.json(); } catch { /* empty */ }
  if (!res.ok && !data.error) data.error = `خطا (${res.status})`;
  return { ok: res.ok, ...data };
}

function applyState(payload) {
  if (!payload) return;
  if (payload.settings) S.settings = payload.settings;
  if (payload.profiles) S.profiles = payload.profiles;
  if (payload.subscriptions) S.subscriptions = payload.subscriptions;
  if ('selectedId' in payload) S.selectedId = payload.selectedId;
  if (payload.connection) S.connection = payload.connection;
  if (payload.core) S.core = payload.core;
  if (payload.platform) S.platform = payload.platform;
}

function toast(msg, kind = '') {
  const el = document.createElement('div');
  el.className = `toast ${kind}`;
  el.textContent = msg;
  $('#toasts').append(el);
  setTimeout(() => {
    el.style.transition = 'opacity .3s ease, transform .3s ease';
    el.style.opacity = '0';
    el.style.transform = 'translateY(8px)';
    setTimeout(() => el.remove(), 320);
  }, 3600);
}

/* --------------------------------------------------------------- render -- */
const protoOf = (p) => (p.protocol === 'vless' ? 'VLESS' : p.protocol.toUpperCase());

function pingClass(v) {
  if (v == null) return 'none';
  if (v < 300) return 'good';
  if (v < 800) return 'mid';
  return 'bad';
}
const pingText = (v) => (v == null ? '—' : `${v} ms`);

function selectedProfile() {
  return S.profiles.find((p) => p.id === S.selectedId) || S.profiles.find((p) => p.id === S.connection.profileId) || null;
}

function renderHome() {
  const c = S.connection || { status: 'disconnected' };
  const profile = selectedProfile();
  const orb = $('#orb');
  const connected = c.status === 'connected';
  const connecting = c.status === 'connecting' || S.busy;

  orb.dataset.state = connecting ? 'connecting' : (c.status === 'error' ? 'error' : (connected ? 'connected' : 'idle'));

  const titles = { connected: 'متصل', connecting: 'در حال اتصال…', error: 'خطا در اتصال', disconnected: 'آماده' };
  $('#statusText').textContent = titles[connecting ? 'connecting' : c.status] || 'آماده';

  if (c.status === 'error' && c.error) {
    $('#statusSub').textContent = c.error.slice(0, 140);
  } else if (connected) {
    $('#statusSub').textContent = c.profileName || profile?.name || 'اتصال برقرار است';
  } else if (profile) {
    $('#statusSub').textContent = `${protoOf(profile)} · ${profile.address}:${profile.port}`;
  } else {
    $('#statusSub').textContent = 'یک سرور انتخاب کنید';
  }

  $('#chipPing').textContent = profile?.ping != null ? `پینگ ${fa(profile.ping)}` : 'پینگ —';
  $('#chipProto').textContent = profile ? protoOf(profile) : '—';

  const uptimeChip = $('#chipUptime');
  uptimeChip.hidden = !connected;

  // current server card
  const card = $('#currentServer');
  if (profile) {
    card.innerHTML = `
      <div class="sc-row">
        <div class="sc-badge">${protoOf(profile)}</div>
        <div class="sc-main">
          <b>${escapeHtml(profile.name)}</b>
          <span>${escapeHtml(profile.address)}:${profile.port} · ${profile.network}/${profile.security}</span>
        </div>
        <span class="ping ${pingClass(profile.ping)}">${pingText(profile.ping)}</span>
      </div>`;
  } else {
    card.innerHTML = `<div class="sc-empty"><p>هنوز سروری انتخاب نشده</p>
      <button class="btn btn-ghost btn-sm" data-goto="servers">انتخاب سرور</button></div>`;
  }

  // stats
  const stats = $('#statsCard');
  stats.hidden = !connected;
  if (connected) {
    $('#statSocks').textContent = `127.0.0.1:${c.socksPort}`;
    $('#statHttp').textContent = `127.0.0.1:${c.httpPort}`;
    tickUptime();
  }

  // core notice
  $('#coreNotice').hidden = Boolean(S.core.available);
  const badge = $('#coreBadge');
  badge.textContent = S.core.available
    ? `${S.core.version || 'Xray'} · ${fa(S.profiles.length)} سرور`
    : 'هسته نصب نیست · فقط تست پینگ';
}

function tickUptime() {
  const c = S.connection;
  if (c.status !== 'connected' || !c.startedAt) {
    $('#statUptime').textContent = '—';
    $('#chipUptime').textContent = '۰۰:۰۰';
    return;
  }
  const secs = Math.max(0, Math.floor((Date.now() - c.startedAt) / 1000));
  const h = Math.floor(secs / 3600);
  const m = Math.floor((secs % 3600) / 60);
  const s = secs % 60;
  const txt = (h ? `${h}:` : '') + `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  $('#statUptime').textContent = txt;
  $('#chipUptime').textContent = txt;
}

function escapeHtml(str) {
  return String(str ?? '').replace(/[&<>"']/g, (ch) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[ch]));
}

function renderServers() {
  const list = $('#serverList');
  let items = S.profiles.slice();

  if (S.filter === 'favorite') items = items.filter((p) => p.favorite);
  else if (S.filter !== 'all') items = items.filter((p) => p.protocol === S.filter);

  if (S.search) {
    const q = S.search.toLowerCase();
    items = items.filter((p) => `${p.name} ${p.address} ${p.protocol}`.toLowerCase().includes(q));
  }

  if (S.sort === 'ping') {
    items.sort((a, b) => (a.ping == null ? 9e9 : a.ping) - (b.ping == null ? 9e9 : b.ping));
  } else if (S.sort === 'name') {
    items.sort((a, b) => String(a.name).localeCompare(String(b.name), 'fa'));
  } else if (S.sort === 'proto') {
    items.sort((a, b) => a.protocol.localeCompare(b.protocol));
  } else if (S.filter === 'all') {
    items.sort((a, b) => Number(b.favorite) - Number(a.favorite));
  }

  $('#serverCount').textContent = fa(S.profiles.length);
  $('#serversEmpty').hidden = S.profiles.length > 0;

  list.innerHTML = items.map((p) => {
    const isSel = p.id === S.selectedId;
    const isConn = p.id === S.connection.profileId && S.connection.status === 'connected';
    return `
      <li class="server-item ${isSel ? 'is-selected' : ''} ${isConn ? 'is-connected' : ''}" data-id="${p.id}">
        <div class="si-badge">${protoOf(p)}</div>
        <button class="si-main" data-act="select">
          <b>${escapeHtml(p.name)}</b>
          <span>${escapeHtml(p.address)}:${p.port}</span>
        </button>
        <div class="si-actions">
          <span class="ping ${pingClass(p.ping)}" data-ping="${p.id}">${pingText(p.ping)}</span>
          <button class="mini-btn ${p.favorite ? 'is-fav' : ''}" data-act="fav" title="ستاره">
            <svg viewBox="0 0 24 24" fill="${p.favorite ? 'currentColor' : 'none'}" stroke="currentColor" stroke-width="1.6"><path d="M12 3.6l2.5 5.2 5.7.8-4.1 4 1 5.7-5.1-2.8-5.1 2.8 1-5.7-4.1-4 5.7-.8L12 3.6z"/></svg>
          </button>
          <button class="mini-btn is-del" data-act="del" title="حذف">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>
          </button>
        </div>
      </li>`;
  }).join('');

  if (!items.length && S.profiles.length) {
    list.innerHTML = `<li class="empty">موردی با این فیلتر پیدا نشد.</li>`;
  }
}

function renderSubs() {
  const list = $('#subList');
  $('#subsEmpty').hidden = S.subscriptions.length > 0;
  list.innerHTML = S.subscriptions.map((s) => `
    <li class="sub-item" data-id="${s.id}">
      <div class="sub-main">
        <b>${escapeHtml(s.name)}</b>
        <p>${escapeHtml(s.url)}</p>
        <p class="small ${s.error ? 'err-line' : 'muted'}">
          ${s.error ? escapeHtml(s.error) : `${fa(s.count)} کانفیگ · ${s.updatedAt ? new Date(s.updatedAt).toLocaleString('fa-IR') : 'به‌روزرسانی نشده'}`}
        </p>
      </div>
      <div class="si-actions">
        <button class="mini-btn" data-act="refresh" title="به‌روزرسانی">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M21 12a9 9 0 11-3-6.7"/><path d="M21 4v5h-5"/></svg>
        </button>
        <button class="mini-btn is-del" data-act="del" title="حذف">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></svg>
        </button>
      </div>
    </li>`).join('');
}

function renderSettings() {
  const st = S.settings;
  $('#setCorePath').value = st.corePath || '';
  $('#setSocks').value = st.socksPort ?? 10808;
  $('#setHttp').value = st.httpPort ?? 10809;
  $('#setRouting').value = st.routing || 'global';
  $('#setTestUrl').value = st.testUrl || '';

  $('#coreName').textContent = S.core.available ? (S.core.version || 'Xray (نصب‌شده)') : 'پیدا نشد';
  $('#corePathText').textContent = S.core.path || 'برای نصب، دکمهٔ «دانلود هسته» را بزنید';
  const dot = $('#coreDot');
  dot.className = `dot ${S.core.available ? 'ok' : 'warn'}`;

  if (S.platform?.platform) {
    $('#platformText').textContent = `${S.platform.platform}/${S.platform.arch} · node ${S.platform.node}`;
  }
}

function renderAll() {
  renderHome();
  renderServers();
  renderSubs();
  renderSettings();
}

/* ---------------------------------------------------------------- tabs --- */
function goto(tab) {
  $$('.tab').forEach((el) => el.classList.toggle('is-active', el.dataset.tab === tab));
  $$('.tabbtn').forEach((el) => el.classList.toggle('is-active', el.dataset.goto === tab));
  $('.content').scrollTo?.({ top: 0 });
  window.scrollTo({ top: 0, behavior: 'smooth' });
  if (tab === 'logs') refreshLogs(true);
}

document.addEventListener('click', (e) => {
  const nav = e.target.closest('[data-goto]');
  if (nav) {
    goto(nav.dataset.goto);
    return;
  }
  const close = e.target.closest('[data-close]');
  if (close) closeModal();
});

/* ------------------------------------------------------------- connect --- */
async function toggleConnect() {
  if (S.busy) return;
  const st = S.connection.status;
  if (st === 'connected' || st === 'connecting') {
    S.busy = true;
    renderHome();
    const r = await api('/api/disconnect', { method: 'POST' });
    S.busy = false;
    applyState(r.state);
    renderAll();
    if (r.ok) toast('اتصال قطع شد');
    return;
  }

  const profile = selectedProfile();
  if (!profile) {
    toast('اول یک سرور انتخاب کنید', 'err');
    goto('servers');
    return;
  }
  S.busy = true;
  renderHome();
  const r = await api('/api/connect', { method: 'POST', body: { id: profile.id } });
  S.busy = false;
  applyState(r.state);
  renderAll();
  if (r.ok) {
    toast(`متصل شد: ${profile.name}`, 'ok');
    setTimeout(runRealTest, 900);
  } else {
    toast(r.error || 'اتصال ناموفق بود', 'err');
    if (/هسته/.test(r.error || '')) goto('settings');
  }
}

$('#connectBtn').addEventListener('click', toggleConnect);

/* ----------------------------------------------------------------- ping -- */
async function pingProfiles(ids) {
  const btn = $('#btnPingAll');
  btn.classList.add('is-busy');
  if (ids) ids.forEach((id) => {
    const el = document.querySelector(`[data-ping="${id}"]`);
    if (el) { el.className = 'ping none is-loading'; el.textContent = '…'; }
  });
  const r = await api('/api/ping', { method: 'POST', body: { ids } });
  btn.classList.remove('is-busy');
  if (!r.ok) return toast(r.error || 'تست پینگ ناموفق بود', 'err');
  S.profiles = r.profiles || S.profiles;
  renderAll();
  const total = (r.results || []).length;
  const ok = (r.results || []).filter((x) => x.ping != null).length;
  if (ok) toast(`پینگ ${fa(ok)} از ${fa(total)} سرور اندازه‌گیری شد`, 'ok');
  else toast('هیچ سروری پاسخ نداد — سرور خاموش است یا شبکهٔ شما اجازهٔ اتصال خروجی به آن پورت را نمی‌دهد', 'err');
}

async function runRealTest() {
  const r = await api('/api/test', { method: 'POST', body: {} });
  if (r.ok) toast(`تست واقعی موفق · ${r.status} در ${r.ms} ms`, 'ok');
  else if (r.error) toast(`تست واقعی: ${r.error}`, 'err');
}

/* ------------------------------------------------------------- handlers -- */
$('#btnPingAll').addEventListener('click', () => pingProfiles(null));
$('#btnRealTest').addEventListener('click', runRealTest);
$('#btnRefreshHome').addEventListener('click', () => refreshState(true));

$('#btnTheme').addEventListener('click', () => {
  const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
  setTheme(next);
  api('/api/settings', { method: 'POST', body: { theme: next } });
});

function setTheme(theme) {
  document.documentElement.dataset.theme = theme;
  document.querySelector('meta[name="theme-color"]').setAttribute('content', theme === 'light' ? '#eef1fa' : '#05060f');
}

$('#btnHelp').addEventListener('click', () => {
  openModal('راهنمای سریع', `
    <div class="card" style="margin-top:0">
      <p class="small" style="line-height:2">
        <b>۱.</b> از تب «سرورها» یا دکمهٔ «افزودن»، لینک‌های <span dir="ltr">vless / vmess / trojan / ss</span> یا آدرس یک اشتراک را وارد کنید.<br>
        <b>۲.</b> اگر هستهٔ Xray نصب نیست، از تنظیمات یا کارت هشدار، یک‌بار «دانلود هسته» را بزنید.<br>
        <b>۳.</b> یک سرور انتخاب کنید و دکمهٔ وسط را بزنید. پس از اتصال، یک پروکسی محلی روی
        <span dir="ltr">127.0.0.1:10808 (SOCKS)</span> و <span dir="ltr">127.0.0.1:10809 (HTTP)</span> بالا می‌آید.<br>
        <b>۴.</b> مرورگر یا سیستم را به این پروکسی وصل کنید (یا از افزونه‌ای مثل Proxy SwitchyOmega استفاده کنید).<br>
        <b>۵.</b> «تست واقعی» یک درخواست HTTPS از داخل تونل می‌فرستد تا مطمئن شوید کانفیگ کار می‌کند.
      </p>
    </div>
    <p class="muted small">داده‌ها فقط روی همین دستگاه می‌مانند. برای حساب‌های حساس از کانفیگ‌های عمومی استفاده نکنید.</p>
    <button class="btn btn-ghost" data-close style="width:100%;margin-top:14px">فهمیدم</button>
  `);
});

/* ------------------------------------------------------------ server list */
$('#searchInput').addEventListener('input', (e) => { S.search = e.target.value.trim(); renderServers(); });
$('#sortSelect').addEventListener('change', (e) => { S.sort = e.target.value; renderServers(); });
$('#filterRow').addEventListener('click', (e) => {
  const pill = e.target.closest('.pill');
  if (!pill) return;
  S.filter = pill.dataset.filter;
  $$('#filterRow .pill').forEach((p) => p.classList.toggle('is-active', p === pill));
  renderServers();
});

$('#serverList').addEventListener('click', async (e) => {
  const item = e.target.closest('.server-item');
  if (!item) return;
  const id = item.dataset.id;
  const act = e.target.closest('[data-act]')?.dataset.act;
  const profile = S.profiles.find((p) => p.id === id);
  if (!profile) return;

  if (act === 'fav') {
    const r = await api(`/api/profiles/${id}/favorite`, { method: 'POST', body: {} });
    if (r.ok) {
      profile.favorite = r.favorite;
      renderServers();
    }
    return;
  }

  if (act === 'del') {
    openModal('حذف سرور', `
      <p class="small">«${escapeHtml(profile.name)}» حذف شود؟</p>
      <div class="row">
        <button class="btn btn-danger btn-sm" id="confirmDel">حذف</button>
        <button class="btn btn-ghost btn-sm" data-close>انصراف</button>
      </div>`);
    $('#confirmDel').addEventListener('click', async () => {
      const r = await api(`/api/profiles/${id}`, { method: 'DELETE' });
      closeModal();
      applyState(r.state);
      renderAll();
      toast('حذف شد');
    });
    return;
  }

  // select (and reconnect when already connected)
  await selectProfile(id);
});

async function selectProfile(id) {
  const wasConnected = S.connection.status === 'connected';
  const r = await api(`/api/profiles/${id}/select`, { method: 'POST', body: {} });
  if (!r.ok) return toast(r.error || 'انتخاب ناموفق', 'err');
  S.selectedId = id;
  renderAll();
  if (wasConnected) {
    const c = await api('/api/connect', { method: 'POST', body: { id } });
    applyState(c.state);
    renderAll();
    toast(c.ok ? 'به سرور جدید وصل شد' : (c.error || 'اتصال ناموفق'), c.ok ? 'ok' : 'err');
  } else {
    toast('سرور انتخاب شد — دکمهٔ اتصال را بزنید');
    goto('home');
  }
}

/* --------------------------------------------------------------- import --- */
function openModal(title, html) {
  $('#modalTitle').textContent = title;
  $('#modalBody').innerHTML = html;
  $('#modal').hidden = false;
}
function closeModal() { $('#modal').hidden = true; }
$('#btnModalClose').addEventListener('click', closeModal);
$('#modal').addEventListener('click', (e) => { if (e.target.id === 'modal') closeModal(); });

function importModal(initial = 'links') {
  openModal('افزودن کانفیگ', `
    <div class="seg" id="importSeg">
      <button data-mode="links" class="${initial === 'links' ? 'is-active' : ''}">لینک‌ها</button>
      <button data-mode="sub" class="${initial === 'sub' ? 'is-active' : ''}">اشتراک</button>
      <button data-mode="file" class="${initial === 'file' ? 'is-active' : ''}">فایل</button>
    </div>
    <div id="importBody"></div>
  `);
  const bodies = {
    links: `
      <label class="field">
        <span>لینک‌ها را بچسبانید (هر تعداد، جدا با خط جدید)</span>
        <textarea id="linksInput" dir="ltr" placeholder="vless://...&#10;vmess://...&#10;trojan://..."></textarea>
      </label>
      <p class="muted small">می‌توانید یک ساب base64 یا حتی یک صفحهٔ وب کامل را هم بچسبانید؛ لینک‌ها خودکار جدا می‌شوند.</p>
      <button class="btn btn-primary" id="btnImportLinks" style="width:100%;margin-top:14px">افزودن</button>`,
    sub: `
      <label class="field"><span>آدرس اشتراک</span><input id="subUrlModal" type="url" dir="ltr" placeholder="https://..."/></label>
      <label class="field"><span>نام (اختیاری)</span><input id="subNameModal" type="text" placeholder="اشتراک من"/></label>
      <button class="btn btn-primary" id="btnImportSub" style="width:100%">افزودن اشتراک</button>`,
    file: `
      <label class="field"><span>فایل متنی یا ساب (.txt / .json / .conf)</span>
        <input id="fileInput" type="file" accept=".txt,.json,.conf,text/plain" />
      </label>
      <p class="muted small">فایل فقط در همین مرورگر خوانده می‌شود.</p>`,
  };
  const mount = (mode) => {
    $('#importBody').innerHTML = bodies[mode];
    if (mode === 'links') bindImportLinks();
    if (mode === 'sub') bindImportSub();
    if (mode === 'file') bindImportFile();
  };
  $('#importSeg').addEventListener('click', (e) => {
    const b = e.target.closest('button[data-mode]');
    if (!b) return;
    $$('#importSeg button').forEach((x) => x.classList.toggle('is-active', x === b));
    mount(b.dataset.mode);
  });
  mount(initial);

  function afterImport(r, label) {
    if (!r.ok) return toast(r.error || 'افزودن ناموفق بود', 'err');
    applyState(r.state);
    renderAll();
    closeModal();
    const extra = r.skipped ? ` (${fa(r.skipped)} مورد رد شد)` : '';
    toast(`${label}: ${fa(r.added)} جدید، ${fa(r.updated)} تکراری${extra}`, 'ok');
    goto('servers');
  }

  function bindImportLinks() {
    $('#btnImportLinks').addEventListener('click', async () => {
      const text = $('#linksInput').value.trim();
      if (!text) return toast('چیزی وارد نشده', 'err');
      const btn = $('#btnImportLinks');
      btn.disabled = true;
      btn.textContent = 'در حال پردازش…';
      const r = await api('/api/import', { method: 'POST', body: { text, source: 'manual' } });
      btn.disabled = false;
      btn.textContent = 'افزودن';
      afterImport(r, 'کانفیگ');
    });
  }

  function bindImportSub() {
    $('#btnImportSub').addEventListener('click', async () => {
      const url = $('#subUrlModal').value.trim();
      const name = $('#subNameModal').value.trim();
      if (!url) return toast('آدرس اشتراک را وارد کنید', 'err');
      const btn = $('#btnImportSub');
      btn.disabled = true;
      btn.textContent = 'در حال دریافت…';
      const r = await api('/api/subscriptions', { method: 'POST', body: { url, name } });
      btn.disabled = false;
      btn.textContent = 'افزودن اشتراک';
      applyState(r.state);
      renderAll();
      if (!r.ok) return toast(r.error || 'دریافت اشتراک ناموفق بود', 'err');
      closeModal();
      toast(`اشتراک اضافه شد · ${fa(r.subscription.count)} کانفیگ`, 'ok');
      goto('servers');
    });
  }

  function bindImportFile() {
    $('#fileInput').addEventListener('change', async (e) => {
      const file = e.target.files?.[0];
      if (!file) return;
      const text = await file.text();
      const r = await api('/api/import', { method: 'POST', body: { text, source: `file:${file.name}` } });
      afterImport(r, 'فایل');
    });
  }
}

$('#btnImportHome').addEventListener('click', () => importModal('links'));
$('#btnImportServers').addEventListener('click', () => importModal('links'));
$('#btnImportEmpty').addEventListener('click', () => importModal('links'));

/* ----------------------------------------------------------------- subs --- */
$('#btnAddSub').addEventListener('click', async () => {
  const url = $('#subUrl').value.trim();
  const name = $('#subName').value.trim();
  if (!url) return toast('آدرس اشتراک را وارد کنید', 'err');
  const btn = $('#btnAddSub');
  btn.disabled = true;
  btn.textContent = 'در حال دریافت…';
  const r = await api('/api/subscriptions', { method: 'POST', body: { url, name } });
  btn.disabled = false;
  btn.textContent = 'افزودن و به‌روزرسانی';
  if (!r.ok) return toast(r.error || 'دریافت ناموفق بود', 'err');
  $('#subUrl').value = '';
  $('#subName').value = '';
  applyState(r.state);
  renderAll();
  toast(`اشتراک اضافه شد · ${fa(r.subscription.count)} کانفیگ`, 'ok');
});

$('#subList').addEventListener('click', async (e) => {
  const item = e.target.closest('.sub-item');
  if (!item) return;
  const act = e.target.closest('[data-act]')?.dataset.act;
  const id = item.dataset.id;
  if (act === 'refresh') {
    const btn = e.target.closest('.mini-btn');
    btn.classList.add('is-loading');
    const r = await api(`/api/subscriptions/${id}/refresh`, { method: 'POST' });
    btn.classList.remove('is-loading');
    applyState(r.state);
    renderSubs();
    toast(r.ok ? `به‌روزرسانی شد · ${fa(r.subscription.count)} کانفیگ` : (r.error || 'ناموفق'), r.ok ? 'ok' : 'err');
    if (r.ok) renderServers();
  } else if (act === 'del') {
    const r = await api(`/api/subscriptions/${id}`, { method: 'DELETE' });
    applyState(r.state);
    renderAll();
    toast(r.ok ? `اشتراک و ${fa(r.removedProfiles)} کانفیگ حذف شد` : (r.error || 'ناموفق'), r.ok ? '' : 'err');
  }
});

$('#btnCopyB64').addEventListener('click', async () => {
  const res = await fetch('/api/export/base64');
  const text = await res.text();
  try {
    await navigator.clipboard.writeText(text);
    toast('ساب base64 کپی شد', 'ok');
  } catch {
    toast('کپی نشد — دستی از /api/export/base64 بردارید', 'err');
  }
});

/* ----------------------------------------------------------------- logs --- */
async function refreshLogs(reset = false) {
  if (reset) { S.logSeq = 0; $('#logView').innerHTML = ''; }
  const r = await api(`/api/logs?since=${S.logSeq}`);
  if (!r.logs?.length) return;
  const view = $('#logView');
  view.innerHTML += r.logs.map((l) => {
    const t = new Date(l.at).toLocaleTimeString('fa-IR', { hour12: false });
    const line = escapeHtml(l.line);
    let cls = 'log-line';
    if (l.stream === 'app') cls += ' app';
    if (/error|failed|refused/i.test(l.line)) cls += ' error';
    else if (/warn/i.test(l.line)) cls += ' warn';
    return `<div class="${cls}"><span class="t">${t}</span>  ${line}</div>`;
  }).join('');
  S.logSeq = r.seq;
  view.scrollTop = view.scrollHeight;
}

$('#btnLogClear').addEventListener('click', () => { $('#logView').innerHTML = ''; S.logSeq = 0; });

/* ------------------------------------------------------------- settings --- */
$('#btnSaveSettings').addEventListener('click', async () => {
  const body = {
    corePath: $('#setCorePath').value.trim(),
    socksPort: Number($('#setSocks').value),
    httpPort: Number($('#setHttp').value),
    routing: $('#setRouting').value,
    testUrl: $('#setTestUrl').value.trim(),
  };
  const r = await api('/api/settings', { method: 'POST', body });
  if (!r.ok) return toast(r.error || 'ذخیره نشد', 'err');
  applyState(r.state);
  renderAll();
  toast('تنظیمات ذخیره شد', 'ok');
});

$('#btnDetectCore').addEventListener('click', async () => {
  const r = await api('/api/core');
  S.core = r;
  renderSettings();
  renderHome();
  toast(r.available ? `پیدا شد: ${r.version || r.path}` : 'هسته پیدا نشد', r.available ? 'ok' : 'err');
});

async function downloadCore(btn) {
  const label = btn.textContent;
  btn.disabled = true;
  btn.textContent = 'در حال دانلود…';
  const r = await api('/api/core/download', { method: 'POST' });
  btn.disabled = false;
  btn.textContent = label;
  if (!r.ok) return toast(`دانلود هسته ناموفق: ${r.error}`, 'err');
  applyState(r.state);
  renderAll();
  toast(`هسته نصب شد · ${r.version || ''}`, 'ok');
}
$('#btnDownloadCore').addEventListener('click', (e) => downloadCore(e.currentTarget));
$('#btnDownloadCoreSettings').addEventListener('click', (e) => downloadCore(e.currentTarget));

async function copyText(text, label) {
  try {
    await navigator.clipboard.writeText(text);
    toast(`${label} کپی شد`, 'ok');
  } catch {
    toast('کپی نشد — دستی بردارید: ' + text, 'err');
  }
}

$('#btnCopySocks').addEventListener('click', () => {
  const port = S.connection.socksPort || S.settings.socksPort || 10808;
  copyText(`127.0.0.1:${port}`, 'آدرس SOCKS');
});
$('#btnCopyHttp').addEventListener('click', () => {
  const port = S.connection.httpPort || S.settings.httpPort || 10809;
  copyText(`127.0.0.1:${port}`, 'آدرس HTTP');
});

$('#btnReset').addEventListener('click', () => {
  openModal('پاک کردن همهٔ داده‌ها', `
    <p class="small">همهٔ کانفیگ‌ها، اشتراک‌ها و تنظیمات پاک می‌شوند. مطمئن هستید؟</p>
    <div class="row">
      <button class="btn btn-danger btn-sm" id="confirmReset">بله، پاک کن</button>
      <button class="btn btn-ghost btn-sm" data-close>انصراف</button>
    </div>`);
  $('#confirmReset').addEventListener('click', async () => {
    const r = await api('/api/reset', { method: 'POST', body: { confirm: 'delete-all' } });
    closeModal();
    applyState(r.state);
    renderAll();
    toast('همهٔ داده‌ها پاک شد');
  });
});

/* ----------------------------------------------------------------- init -- */
async function refreshState(verbose = false) {
  const r = await api('/api/state');
  if (!r.ok) return;
  applyState(r);
  renderAll();
  if (verbose) toast('به‌روزرسانی شد');
}

async function pollStatus() {
  const r = await api('/api/status');
  if (!r.ok) return;
  const prev = S.connection.status;
  S.connection = r.connection;
  S.core = { ...S.core, ...r.core };
  if (prev !== r.connection.status) {
    renderAll();
    if (r.connection.status === 'error' && r.connection.error) toast(r.connection.error, 'err');
  } else {
    renderHome();
    if ($('.tab[data-tab="logs"]').classList.contains('is-active')) refreshLogs();
  }
}

setInterval(pollStatus, 2500);
setInterval(tickUptime, 1000);
setInterval(() => {
  if ($('.tab[data-tab="logs"]').classList.contains('is-active')) refreshLogs();
}, 2000);

(async function boot() {
  const saved = localStorage.getItem('setare-theme');
  setTheme(saved || 'dark');
  await refreshState();
  const st = S.settings;
  if (st.theme) setTheme(st.theme);
  if (st.autoPing && S.profiles.length && S.profiles.every((p) => p.ping == null)) {
    setTimeout(() => pingProfiles(null), 1200);
  }
  tickUptime();
})();

window.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeModal(); });
