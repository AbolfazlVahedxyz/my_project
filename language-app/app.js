/* ============================================================
   زبان‌یار | LinguaBook
   ترکیب قابلیت‌های: Read Frog + LLPlayer + LibreLingo + freelingo + lector
   ============================================================ */
'use strict';

/* ---------------- State ---------------- */
const LS_KEY = 'linguabook_v1';
let storageWarningShown = false;
let lastSaveSucceeded = true;
const $ = id => document.getElementById(id);
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2,7);
const todayStr = () => new Date().toDateString();
const asArray = value => Array.isArray(value) ? value : [];
const asObject = value => value && typeof value === 'object' && !Array.isArray(value) ? value : {};
const finiteNumber = (value, fallback) => Number.isFinite(Number(value)) ? Number(value) : fallback;

let state = loadState();

function defaultState(){
  return {
    cards: [],            // {id, word, trans, ex, ease, interval, reps, lapses, due, createdAt, status}
    settings: {
      srcLang:'en', tgtLang:'fa', apiBase:'', apiKey:'', apiModel:'gpt-4o-mini',
      online:false, theme:'dark', speechRate:1, dailyGoal:100
    },
    book: { title:'', text:'', bilingual:false, big:false },
    xp: 0, streak: 0, lastDay: '', activity: {},
    reviewedToday: { date:'', count:0 },
    plan: null,           // {level, minutes, days:[{title, tasks:[{text, mins, done}]}]}
    chat: [], notes: [], library: [], bookmarks: [], lmTutor: [],
    lmBook: null, lmContext: ''
  };
}
function normaliseCard(card){
  if(!card || typeof card !== 'object') return null;
  const word = String(card.word || '').trim();
  if(!word) return null;
  const status = ['new','learning','known'].includes(card.status) ? card.status : 'new';
  return {
    ...card,
    id: String(card.id || uid()), word,
    trans: String(card.trans || card.fa_def || ''),
    ex: String(card.ex || card.en_ex || ''),
    ease: Math.min(2.8, Math.max(1.3, finiteNumber(card.ease, 2.5))),
    interval: Math.max(0, finiteNumber(card.interval, 0)),
    reps: Math.max(0, finiteNumber(card.reps, 0)),
    lapses: Math.max(0, finiteNumber(card.lapses, 0)),
    due: finiteNumber(card.due, Date.now()),
    createdAt: finiteNumber(card.createdAt, Date.now()),
    status
  };
}
function normalisePlan(plan){
  if(!plan || typeof plan !== 'object' || !Array.isArray(plan.days)) return null;
  return {
    ...plan,
    days: plan.days.map(day => ({
      ...asObject(day),
      name: String(day && day.name || ''),
      tasks: asArray(day && day.tasks).map(task => ({
        ...asObject(task),
        text: String(task && task.text || ''),
        mins: Math.max(0, finiteNumber(task && task.mins, 0)),
        done: !!(task && task.done),
        rewarded: !!(task && (task.rewarded || task.done))
      }))
    }))
  };
}
function loadState(){
  const base = defaultState();
  try{
    const s = JSON.parse(localStorage.getItem(LS_KEY));
    if(!s || typeof s !== 'object' || Array.isArray(s)) return base;
    const settings = {...base.settings, ...asObject(s.settings)};
    settings.srcLang = String(settings.srcLang || 'en');
    settings.tgtLang = String(settings.tgtLang || 'fa');
    settings.apiBase = String(settings.apiBase || '');
    settings.apiKey = String(settings.apiKey || '');
    settings.apiModel = String(settings.apiModel || 'gpt-4o-mini');
    settings.online = !!settings.online;
    settings.theme = ['dark','light','sepia'].includes(settings.theme) ? settings.theme : 'dark';
    settings.speechRate = Math.min(1.5, Math.max(0.5, finiteNumber(settings.speechRate, 1)));
    settings.dailyGoal = Math.min(10000, Math.max(10, finiteNumber(settings.dailyGoal, 100)));
    const activity = asObject(s.activity);
    Object.keys(activity).forEach(key => { activity[key] = Math.max(0, finiteNumber(activity[key], 0)); });
    return {
      ...base, ...asObject(s), settings,
      cards: asArray(s.cards).map(normaliseCard).filter(Boolean),
      book: {
        ...base.book, ...asObject(s.book),
        title: String(s.book && s.book.title || ''),
        text: String(s.book && s.book.text || ''),
        bilingual: !!(s.book && s.book.bilingual), big: !!(s.book && s.book.big)
      },
      xp: Math.max(0, finiteNumber(s.xp, 0)), streak: Math.max(0, finiteNumber(s.streak, 0)),
      lastDay: String(s.lastDay || ''), activity,
      reviewedToday: {
        date: String(s.reviewedToday && s.reviewedToday.date || ''),
        count: Math.max(0, finiteNumber(s.reviewedToday && s.reviewedToday.count, 0))
      },
      plan: normalisePlan(s.plan),
      chat: asArray(s.chat).filter(m => m && (m.role === 'user' || m.role === 'ai')).map(m => ({role:m.role, text:String(m.text || '')})),
      notes: asArray(s.notes).filter(n => n && typeof n === 'object'),
      library: asArray(s.library).filter(b => b && typeof b === 'object'),
      bookmarks: asArray(s.bookmarks).filter(b => b && typeof b === 'object'),
      lmTutor: asArray(s.lmTutor).filter(m => m && (m.role === 'user' || m.role === 'ai')).map(m => ({role:m.role, text:String(m.text || '')})),
      lmBook: s.lmBook && typeof s.lmBook === 'object' ? {...s.lmBook, pages:Array.isArray(s.lmBook.pages) ? s.lmBook.pages : undefined} : null,
      lmContext: String(s.lmContext || '')
    };
  }catch(e){ return base; }
}
function saveState(){
  try{
    localStorage.setItem(LS_KEY, JSON.stringify(state));
    lastSaveSucceeded = true;
    storageWarningShown = false;
    return true;
  }catch(e){
    // Keep the app usable in private mode or when a large book exceeds quota.
    console.warn('Could not persist language-app state', e);
    if(!storageWarningShown && typeof toast === 'function'){
      storageWarningShown = true;
      toast('⚠️ ذخیره در مرورگر ممکن نشد؛ داده‌ها فقط در همین جلسه می‌مانند.');
    }
    lastSaveSucceeded = false;
    return false;
  }
}

function toast(msg){
  const t = $('toast'); t.textContent = msg; t.hidden = false;
  clearTimeout(t._h); t._h = setTimeout(()=> t.hidden = true, 2600);
}

/* ---------------- XP / streak ---------------- */
function addXP(n){
  n = Math.max(0, Number(n) || 0);
  state.xp += n;
  const today = todayStr();
  state.activity = state.activity || {};
  state.activity[today] = (state.activity[today] || 0) + n;
  if(state.lastDay !== today){
    const yest = new Date(Date.now()-864e5).toDateString();
    state.streak = (state.lastDay === yest) ? state.streak + 1 : 1;
    state.lastDay = today;
  }
  saveState(); renderTopStats();
  if(typeof renderProgress === 'function') renderProgress();
}
function renderTopStats(){
  $('xpVal').textContent = state.xp;
  $('streakVal').textContent = state.streak;
  const level = Math.floor(state.xp / 500) + 1;
  if($('levelVal')) $('levelVal').textContent = level;
}

/* ---------------- Tabs ---------------- */
document.querySelectorAll('.tab').forEach(btn=>{
  btn.addEventListener('click', ()=>{
    document.querySelectorAll('.tab').forEach(b=>b.classList.remove('active'));
    document.querySelectorAll('.panel').forEach(p=>p.classList.remove('active'));
    btn.classList.add('active');
    $('tab-'+btn.dataset.tab).classList.add('active');
    if(btn.dataset.tab === 'cards') renderCards();
  });
});

/* ---------------- Translation (MyMemory, free) ---------------- */
const transCache = {};
async function translate(text){
  text = String(text || '').trim();
  if(!text) return '';
  const s = state.settings;
  const key = s.srcLang+'|'+s.tgtLang+'|'+text;
  if(transCache[key]) return transCache[key];
  const url = 'https://api.mymemory.translated.net/get?q='+encodeURIComponent(text)+'&langpair='+s.srcLang+'|'+s.tgtLang;
  const controller = typeof AbortController === 'function' ? new AbortController() : null;
  const timeout = controller ? setTimeout(()=>controller.abort(), 8000) : null;
  try{
    const r = await fetch(url, controller ? {signal:controller.signal} : undefined);
    if(r.ok === false) return '';
    const j = await r.json();
    const t = (j.responseData && j.responseData.translatedText) || '';
    if(t) transCache[key] = t;
    return t;
  }catch(e){ return ''; }
  finally{ if(timeout) clearTimeout(timeout); }
}

/* ---------------- TTS ---------------- */
function speak(text, lang){
  try{
    speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = lang || state.settings.srcLang + '-US';
    u.rate = Number(state.settings.speechRate) || 1;
    speechSynthesis.speak(u);
  }catch(e){}
}

/* ============================================================
   1) BOOK READER  (lector + Read Frog)
   ============================================================ */
const SAMPLE_BOOK = {
  title: 'The Little Fox and the River',
  text: `Once upon a time, there was a little fox who lived near a big river. Every morning, the fox walked to the river to drink fresh water and to watch the birds.

One sunny day, the fox saw a beautiful white bird singing on a tall tree. The bird's song was so sweet that the fox stopped and listened for a long time.

"Hello, little bird," said the fox. "Your song makes me happy. Can you teach me to sing?"

The bird laughed and said, "Of course! But you must practice every day. Singing is not easy, but it is fun."

So every morning, the fox and the bird practiced together. The fox was not a good singer at first, but day by day, his voice became stronger and more beautiful.

After many weeks, all the animals in the forest came to listen to the fox. They were surprised and happy. The fox smiled and said, "Thank you, my friend. You taught me that practice makes everything better."

And from that day, the little fox sang every morning by the river, and the whole forest was full of music and joy.`
};

$('sampleBookBtn').addEventListener('click', ()=>{
  state.book.title = SAMPLE_BOOK.title;
  state.book.text = SAMPLE_BOOK.text;
  saveState(); renderBook();
  if(typeof syncReaderBook === 'function') syncReaderBook(state.book);
  toast('📖 کتاب نمونه باز شد — روی کلمات کلیک کن!');
});

$('bookFile').addEventListener('change', async e=>{
  const f = e.target.files[0]; if(!f) return;
  try{
    let text;
    if(f.name.toLowerCase().endsWith('.epub')) text = await parseEPUB(f);
    else text = await f.text();
    state.book.title = f.name.replace(/\.(epub|txt|md)$/i,'');
    state.book.text = text;
    saveState(); renderBook();
    if(typeof syncReaderBook === 'function') syncReaderBook(state.book);
    toast('✅ کتاب «'+state.book.title+'» باز شد');
  }catch(err){ toast('❌ خطا در خواندن کتاب: '+err.message); }
  e.target.value = '';
});

function resolveEpubPath(base, href){
  const raw = String(href || '').split('#')[0].split('?')[0];
  const absolute = raw.startsWith('/');
  const clean = raw.replace(/^\/+/, '');
  const parts = (absolute ? clean : base + clean).split('/');
  const output = [];
  parts.forEach(part=>{
    if(!part || part === '.') return;
    if(part === '..') output.pop();
    else output.push(part);
  });
  return output.join('/');
}
function extractXhtmlText(xhtml){
  const doc = new DOMParser().parseFromString(xhtml, 'text/html');
  if(!doc.body) return doc.textContent || '';
  const blockTags = new Set(['p','div','section','article','header','footer','aside','main','nav','h1','h2','h3','h4','h5','h6','li','ul','ol','blockquote','pre','table','tr']);
  function walk(node){
    if(node.nodeType === 3) return node.nodeValue || '';
    if(node.nodeType !== 1 && node.nodeType !== 9 && node.nodeType !== 11) return '';
    const tag = node.tagName ? node.tagName.toLowerCase() : '';
    if(tag === 'script' || tag === 'style') return '';
    let text = Array.from(node.childNodes || []).map(walk).join('');
    if(tag === 'br') text += '\n';
    if(blockTags.has(tag)) text += '\n';
    return text;
  }
  return walk(doc.body).replace(/[ \t]+/g, ' ').replace(/ *\n */g, '\n').replace(/\n{3,}/g, '\n\n').trim();
}
async function parseEPUB(file){
  const zip = await JSZip.loadAsync(new Uint8Array(await file.arrayBuffer()));
  const opfPath = Object.keys(zip.files).find(p=>p.toLowerCase().endsWith('.opf'));
  if(!opfPath) throw new Error('فایل EPUB معتبر نیست');
  const opfText = await zip.file(opfPath).async('text');
  const doc = new DOMParser().parseFromString(opfText,'text/xml');
  if(doc.querySelector('parsererror')) throw new Error('فایل OPF معتبر نیست');
  const manifest = {};
  doc.querySelectorAll('item').forEach(i=> manifest[i.getAttribute('id')] = i.getAttribute('href'));
  const spine = [...doc.querySelectorAll('itemref')].map(r=> manifest[r.getAttribute('idref')]).filter(Boolean);
  const base = opfPath.includes('/') ? opfPath.slice(0, opfPath.lastIndexOf('/')+1) : '';
  const chapters = [];
  for(const href of spine){
    let decoded = href;
    try{ decoded = decodeURIComponent(href); }catch(e){}
    const entry = zip.file(resolveEpubPath(base, href)) || zip.file(resolveEpubPath(base, decoded)) || zip.file(decoded) || zip.file(href);
    if(!entry) continue;
    const text = extractXhtmlText(await entry.async('text'));
    if(text) chapters.push(text);
  }
  if(!chapters.length) throw new Error('متن قابل خواندن در EPUB پیدا نشد');
  return chapters.join('\n\n');
}

$('bilingualBtn').addEventListener('click', ()=>{
  state.book.bilingual = !state.book.bilingual;
  saveState(); renderBook();
});
$('fontBtn').addEventListener('click', ()=>{
  state.book.big = !state.book.big;
  saveState(); renderBook();
});
$('clearBookBtn').addEventListener('click', ()=>{
  state.book.title = ''; state.book.text = '';
  saveState(); renderBook();
  if(typeof syncReaderBook === 'function') syncReaderBook(state.book);
  toast('🗑 کتاب پاک شد');
});

let bookRenderToken = 0;
function renderBook(){
  const token = ++bookRenderToken;
  const area = $('bookArea');
  const b = state.book;
  $('bilingualBtn').textContent = '🌐 حالت دوزبانه: ' + (b.bilingual ? 'روشن' : 'خاموش');
  if(!b.text){
    area.innerHTML = '<div class="empty-state"><div class="empty-emoji">📚</div><h3>هنوز کتابی باز نکردی</h3><p>یه کتاب EPUB یا TXT آپلود کن، یا «کتاب نمونه» رو بزن تا همین الان شروع کنی.</p></div>';
    return;
  }
  area.classList.toggle('big', !!b.big);
  const savedWords = new Set(state.cards.map(c=>c.word.toLowerCase()));
  const paras = String(b.text || '').split(/\n\s*\n|\n/).map(p=>p.trim()).filter(Boolean);
  let html = '<h2 class="book-title">'+escapeHtml(b.title || 'کتاب')+'</h2>';
  for(const p of paras){
    html += '<p>' + p.split(/\s+/).map(w=>{
      const clean = w.replace(/^[^A-Za-zÀ-ÿ']+|[^A-Za-zÀ-ÿ']+$/g,'');
      if(!clean) return escapeHtml(w)+' ';
      const isSaved = savedWords.has(clean.toLowerCase());
      return '<span class="w'+(isSaved?' saved':'')+'" data-w="'+escapeHtml(clean)+'">'+escapeHtml(w)+'</span> ';
    }).join('') + '</p>';
    if(b.bilingual) html += '<span class="trans-line" data-src="'+escapeHtml(p)+'">…</span>';
  }
  area.innerHTML = html;
  area.querySelectorAll('.w').forEach(el=>{
    el.addEventListener('click', ()=> openWordPopup(el.dataset.w));
  });
  if(b.bilingual){
    area.querySelectorAll('.trans-line').forEach(async el=>{
      const translated = await translate(el.dataset.src);
      if(token === bookRenderToken && el.isConnected) el.textContent = translated || '(ترجمه در دسترس نیست)';
    });
  }
}

function escapeHtml(s){
  return String(s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

/* ---------------- Word popup ---------------- */
let popupWord = '';
let popupRequest = 0;
async function openWordPopup(word){
  const cleanWord = String(word || '').trim();
  if(cleanWord.length < 2) return;
  const request = ++popupRequest;
  popupWord = cleanWord;
  $('popupWord').textContent = cleanWord;
  $('popupExample').hidden = true;
  $('popupExample').textContent = '';
  $('wordPopup').hidden = false;
  let lmEntry = null;
  if(typeof decorateWordPopup === 'function') lmEntry = decorateWordPopup(cleanWord) || null;
  const hasOfflineMeaning = !!(lmEntry && lmEntry.fa_def);
  $('popupTrans').textContent = hasOfflineMeaning ? lmEntry.fa_def : 'در حال ترجمه…';
  if(lmEntry && lmEntry.en_ex){
    $('popupExample').textContent = lmEntry.en_ex + (lmEntry.fa_ex ? ' — ' + lmEntry.fa_ex : '');
    $('popupExample').hidden = false;
  }

  // The offline dictionary is immediate. Online translation is only needed for
  // unknown words, or when the user explicitly enabled online mode.
  if(!hasOfflineMeaning || state.settings.online){
    const translated = await translate(cleanWord);
    if(request !== popupRequest || popupWord !== cleanWord) return;
    if(translated){
      $('popupTrans').textContent = translated;
      if(!(lmEntry && lmEntry.en_ex)){
        const example = await translate('Example: I use the word "'+cleanWord+'" every day.');
        if(request !== popupRequest || popupWord !== cleanWord) return;
        if(example){
          $('popupExample').textContent = example;
          $('popupExample').hidden = false;
        }
      }
    }else if(!hasOfflineMeaning){
      $('popupTrans').textContent = '(ترجمه پیدا نشد)';
    }
  }
}
$('popupClose').addEventListener('click', ()=>{ popupRequest++; $('wordPopup').hidden = true; });
$('popupSpeak').addEventListener('click', ()=> speak(popupWord));
$('popupSave').addEventListener('click', ()=>{
  const trans = $('popupTrans').textContent.trim();
  if(!trans || /در حال|پیدا نشد|ثبت نشده|در دسترس/.test(trans) || trans === '؟'){
    toast('اول یک ترجمه‌ی معتبر بگیر ⏳');
    return;
  }
  const added = addCard(popupWord, trans, $('popupExample').hidden ? '' : $('popupExample').textContent);
  if(!added){ toast('این کلمه قبلاً در فهرست است ✅'); return; }
  const cardSaved = lastSaveSucceeded !== false;
  popupRequest++;
  $('wordPopup').hidden = true;
  renderBook();
  addXP(5);
  if(cardSaved && lastSaveSucceeded !== false) toast('💾 «'+popupWord+'» ذخیره شد — آفرین! +5 XP');
  else toast('کلمه و XP فقط در این جلسه ماندند؛ ذخیره‌ی دائمی ممکن نشد.');
});

/* ============================================================
   2) VIDEO + DUAL SUBTITLES  (LLPlayer)
   ============================================================ */
let cues = [];           // {start, end, text, trans, pending, translationFailed}
let videoURL = null;
let activeSubtitleIndex = -1;

function clearDualSubtitles(){
  $('subOrig').textContent = 'زیرنویس اینجا نمایش داده می‌شه…';
  $('subTrans').textContent = '';
}
$('videoFile').addEventListener('change', e=>{
  const f = e.target.files[0]; if(!f) return;
  if(videoURL) URL.revokeObjectURL(videoURL);
  videoURL = URL.createObjectURL(f);
  $('player').src = videoURL;
  $('player').playbackRate = parseFloat($('speedSel').value) || 1;
  cues = []; activeSubtitleIndex = -1;
  renderSubList(); clearDualSubtitles();
  toast('🎥 ویدیو بارگذاری شد');
  e.target.value = '';
});
$('srtFile').addEventListener('change', async e=>{
  const f = e.target.files[0]; if(!f) return;
  try{
    cues = parseSRT(await f.text());
    activeSubtitleIndex = -1;
    renderSubList(); clearDualSubtitles();
    toast('💬 '+cues.length+' زیرنویس بارگذاری شد');
  }catch(err){ toast('❌ خطا در خواندن زیرنویس: '+err.message); }
  e.target.value = '';
});
$('speedSel').addEventListener('change', e=>{ $('player').playbackRate = parseFloat(e.target.value); });

function parseSRT(text){
  const toSec = t=>{
    const m = String(t || '').trim().match(/(\d+):(\d{1,2}):(\d{1,2})(?:[,.](\d{1,3}))?/);
    if(!m) return NaN;
    const milliseconds = String(m[4] || '0').padEnd(3, '0').slice(0, 3);
    return (+m[1])*3600 + (+m[2])*60 + (+m[3]) + (+milliseconds)/1000;
  };
  return String(text || '').trim().split(/\r?\n\r?\n/).map(block=>{
    const lines = block.split(/\r?\n/);
    const tl = lines.find(l=>l.includes('-->'));
    if(!tl) return null;
    const [s,en] = tl.split('-->');
    const start = toSec(s), end = toSec(en);
    if(!Number.isFinite(start) || !Number.isFinite(end) || end < start) return null;
    return { start, end, text: lines.slice(lines.indexOf(tl)+1).join(' ').trim(), trans:'', pending:null, translationFailed:false };
  }).filter(Boolean);
}
function fmtTime(s){
  const hours = Math.floor(s/3600), m = Math.floor((s%3600)/60), sec = Math.floor(s%60);
  return (hours ? String(hours).padStart(2,'0')+':' : '')+String(m).padStart(2,'0')+':'+String(sec).padStart(2,'0');
}
function renderSubList(){
  const list = $('subList');
  if(!cues.length){ list.innerHTML = '<p class="muted">اول ویدیو و فایل SRT رو آپلود کن.</p>'; return; }
  list.innerHTML = cues.map((c,i)=>
    '<div class="sub-item" data-i="'+i+'"><span class="t">'+fmtTime(c.start)+'</span> '+escapeHtml(c.text)+'<span class="tr" data-tr="'+i+'"></span></div>'
  ).join('');
  list.querySelectorAll('.sub-item').forEach(el=>{
    el.addEventListener('click', ()=>{
      const cue = cues[+el.dataset.i];
      if(!cue) return;
      $('player').currentTime = cue.start;
      const playing = $('player').play();
      if(playing && playing.catch) playing.catch(()=>{});
    });
  });
}
$('player').addEventListener('timeupdate', ()=>{
  const v = $('player');
  if(!cues.length){ activeSubtitleIndex = -1; clearDualSubtitles(); return; }
  const idx = cues.findIndex(c=> v.currentTime >= c.start && v.currentTime <= c.end);
  activeSubtitleIndex = idx;
  document.querySelectorAll('.sub-item').forEach(el=> el.classList.toggle('now', +el.dataset.i === idx));
  if(idx < 0){ clearDualSubtitles(); return; }
  const c = cues[idx];
  $('subOrig').textContent = c.text;
  if(c.trans || c.translationFailed){
    $('subTrans').textContent = c.trans || '(ترجمه در دسترس نیست)';
    const trEl = document.querySelector('[data-tr="'+idx+'"]');
    if(trEl) trEl.textContent = c.trans;
    return;
  }
  $('subTrans').textContent = 'در حال ترجمه…';
  if(c.pending) return;
  c.pending = translate(c.text).then(translated=>{
    c.trans = translated || '';
    c.translationFailed = !c.trans;
    c.pending = null;
    // A response for an old cue must never overwrite the current subtitle.
    if(activeSubtitleIndex === idx && cues[idx] === c){
      $('subTrans').textContent = c.trans || '(ترجمه در دسترس نیست)';
      const trEl = document.querySelector('[data-tr="'+idx+'"]');
      if(trEl) trEl.textContent = c.trans;
    }
  }).catch(()=>{
    c.pending = null; c.translationFailed = true;
    if(activeSubtitleIndex === idx && cues[idx] === c) $('subTrans').textContent = '(ترجمه در دسترس نیست)';
  });
});

/* ============================================================
   3) FLASHCARDS + SM-2  (Read Frog + freelingo)
   ============================================================ */
function addCard(word, trans, ex){
  const cleanWord = String(word || '').trim();
  const cleanTrans = String(trans || '').trim();
  const cleanEx = String(ex || '').trim();
  if(!cleanWord || !cleanTrans) return false;
  const w = cleanWord.toLowerCase();
  const existing = state.cards.find(c => String(c.word || '').trim().toLowerCase() === w);
  if(existing){
    // Do not create a duplicate or award XP twice; fill missing details if possible.
    let changed = false;
    if(!existing.trans && cleanTrans){ existing.trans = cleanTrans; changed = true; }
    if(!existing.ex && cleanEx){ existing.ex = cleanEx; changed = true; }
    if(changed) saveState();
    return false;
  }
  state.cards.unshift({ id:uid(), word:cleanWord, trans:cleanTrans, ex:cleanEx, ease:2.5, interval:0, reps:0, lapses:0, status:'new', due:Date.now(), createdAt:Date.now() });
  saveState();
  if(typeof refreshSavedWords === 'function') refreshSavedWords();
  return true;
}
function sm2(card, q){ // q: 0..5 — compact SM-2, compatible with LinguaMaster
  q = Math.max(0, Math.min(5, Number(q) || 0));
  card.ease = Number(card.ease) || 2.5;
  card.interval = Number(card.interval) || 0;
  card.reps = Number(card.reps) || 0;
  card.lapses = Number(card.lapses) || 0;
  let xp = 1;
  if(q < 3){
    card.lapses++;
    card.reps = 0;
    card.interval = 0;
    card.ease = Math.max(1.3, card.ease - 0.2);
    card.due = Date.now() + 10 * 60 * 1000;
    card.status = 'learning';
  }else{
    card.ease = Math.min(2.8, Math.max(1.3, card.ease + (0.1 - (5-q)*(0.08 + (5-q)*0.02))));
    card.reps++;
    if(card.reps === 1) card.interval = 1;
    else if(card.reps === 2) card.interval = 6;
    else card.interval = Math.min(365, Math.max(1, card.interval * card.ease));
    if(q === 5) card.interval = Math.min(365, card.interval * 1.2);
    card.due = Date.now() + card.interval * 864e5;
    card.status = (card.reps >= 3 && card.interval >= 21) ? 'known' : 'learning';
    xp = {3:4, 4:6, 5:9}[q] || 4;
  }
  return { xp };
}
function dueCards(){ return state.cards.filter(c => c && Number.isFinite(Number(c.due)) && Number(c.due) <= Date.now()); }
function cardStatus(card){
  if(!card) return 'new';
  if(card.reps >= 3 && card.interval >= 21) return 'known';
  if(card.reps || card.lapses || card.interval > 0) return 'learning';
  return 'new';
}

function renderCards(){
  const due = dueCards().length;
  $('statDue').textContent = due;
  $('statTotal').textContent = state.cards.length;
  $('statMastered').textContent = state.cards.filter(c=>cardStatus(c) === 'known').length;
  $('statReviewed').textContent = state.reviewedToday.date === todayStr() ? state.reviewedToday.count : 0;
  const badge = $('dueBadge');
  badge.hidden = due === 0; badge.textContent = due;

  const list = $('cardList');
  if(!state.cards.length){
    list.innerHTML = '<p class="muted" style="grid-column:1/-1">هنوز فلش‌کارتی نداری. از کتاب‌خوان روی کلمات کلیک کن و ذخیره کن 👆</p>';
    return;
  }
  list.innerHTML = state.cards.map(c=>
    '<div class="mini-card">'+
      '<button class="del" data-del="'+escapeHtml(c.id)+'" title="حذف">🗑</button>'+
      '<button class="speak" data-spk="'+escapeHtml(c.word)+'" title="تلفظ">🔊</button>'+
      '<div class="mw">'+escapeHtml(c.word)+'</div>'+
      '<div class="mt">'+escapeHtml(c.trans)+'</div>'+
      (c.ex ? '<div class="me">'+escapeHtml(c.ex)+'</div>' : '')+
      '<div class="md">مرور بعدی: '+new Date(c.due).toLocaleDateString('fa-IR')+' · ضریب: '+c.interval+' روز · وضعیت: '+({'new':'جدید',learning:'در حال یادگیری','known':'معروف'}[cardStatus(c)] || 'جدید')+'</div>'+
    '</div>'
  ).join('');
  list.querySelectorAll('[data-del]').forEach(b=> b.addEventListener('click', ()=>{
    state.cards = state.cards.filter(c=>c.id !== b.dataset.del); saveState(); renderCards();
  }));
  list.querySelectorAll('[data-spk]').forEach(b=> b.addEventListener('click', ()=> speak(b.dataset.spk)));
}

/* --- Review session --- */
let reviewQueue = [], reviewIdx = 0, reviewFlipped = false, reviewSession = 0;
function renderReviewIdle(message){
  const box = $('reviewBox');
  box.innerHTML = '<div class="empty-state"><div class="empty-emoji">🃏</div><h3>مرور فلش‌کارت</h3><p>'+escapeHtml(message)+'</p><button class="btn primary" id="startReviewBtn">▶ شروع مرور</button></div>';
  $('startReviewBtn').addEventListener('click', startReview);
}
function startReview(){
  reviewSession++;
  reviewQueue = dueCards().sort((a,b)=>a.due-b.due);
  reviewIdx = 0;
  reviewFlipped = false;
  if(!reviewQueue.length){ renderReviewIdle('🎉 امروز همه رو مرور کردی!'); return; }
  showReviewCard();
}
$('startReviewBtn').addEventListener('click', startReview);
function showReviewCard(){
  const session = reviewSession;
  const box = $('reviewBox');
  // A card can be deleted from the list while a review session is open.
  while(reviewIdx < reviewQueue.length && !state.cards.some(card => card.id === reviewQueue[reviewIdx].id)) reviewIdx++;
  if(reviewIdx >= reviewQueue.length){
    renderReviewIdle('آفرین! مرور تموم شد — '+reviewQueue.length+' کلمه مرور کردی و XP گرفتی.');
    renderCards();
    return;
  }
  reviewFlipped = false;
  const questionIndex = reviewIdx;
  const c = reviewQueue[reviewIdx];
  box.innerHTML =
    '<div class="review-progress">کارت '+(reviewIdx+1)+' از '+reviewQueue.length+'</div>'+
    '<p class="hint review-shortcuts">Space برای رو کردن کارت · کلیدهای ۱ تا ۴ برای امتیاز</p>'+
    '<div class="flashcard" id="fc" tabindex="0" role="button" aria-label="فلش‌کارت؛ برای رو کردن Space یا Enter بزن">'+
      '<div class="fc-word">'+escapeHtml(c.word)+'</div>'+
      (reviewFlipped ? '' : '<div class="fc-hint">برای دیدن معنی کلیک کن 👆</div>')+
    '</div>'+
    '<div class="grade-row" id="gradeRow" hidden>'+
      '<button class="btn danger" data-q="0">❌ دوباره</button>'+
      '<button class="btn" data-q="3">😕 سخت</button>'+
      '<button class="btn primary" data-q="4">✅ خوب</button>'+
      '<button class="btn" data-q="5">😎 راحت</button>'+
    '</div>';
  $('fc').addEventListener('click', ()=>{
    if(reviewFlipped) return;
    reviewFlipped = true;
    $('fc').innerHTML = '<div class="fc-word">'+escapeHtml(c.word)+'</div><div class="fc-trans">'+escapeHtml(c.trans)+'</div>'+(c.ex?'<div class="fc-ex">'+escapeHtml(c.ex)+'</div>':'')+'<button class="btn" id="fcSpeak">🔊 تلفظ</button>';
    $('fcSpeak').addEventListener('click', ev=>{ ev.stopPropagation(); speak(c.word); });
    $('gradeRow').hidden = false;
  });
  box.querySelectorAll('[data-q]').forEach(b=> b.addEventListener('click', ()=>{
    if(session !== reviewSession || questionIndex !== reviewIdx || reviewQueue[questionIndex] !== c || !reviewFlipped) return;
    if(!state.cards.some(card => card.id === c.id)){
      reviewIdx++;
      showReviewCard();
      return;
    }
    const result = sm2(c, +b.dataset.q);
    addXP(result.xp);
    if(state.reviewedToday.date !== todayStr()) state.reviewedToday = { date: todayStr(), count:0 };
    state.reviewedToday.count++;
    saveState();
    reviewIdx++; showReviewCard();
  }));
}
$('clearCardsBtn').addEventListener('click', ()=>{
  if(confirm('همه‌ی فلش‌کارت‌ها حذف بشن؟')){
    state.cards = [];
    reviewSession++;
    reviewQueue = []; reviewIdx = 0; reviewFlipped = false;
    saveState(); renderCards(); renderReviewIdle('همه‌ی فلش‌کارت‌ها حذف شدن.');
  }
});

/* --- Anki CSV/TSV export/import (lector) --- */
function parseDelimited(text, delimiter){
  const rows = [];
  let row = [], field = '', quoted = false;
  const input = String(text || '');
  for(let i=0; i<input.length; i++){
    const ch = input[i];
    if(quoted){
      if(ch === '"'){
        if(input[i+1] === '"'){ field += '"'; i++; }
        else quoted = false;
      }else field += ch;
    }else if(ch === '"' && field === '') quoted = true;
    else if(ch === delimiter){ row.push(field); field = ''; }
    else if(ch === '\n' || ch === '\r'){
      if(ch === '\r' && input[i+1] === '\n') i++;
      row.push(field); field = '';
      if(row.some(cell => cell.trim() !== '')) rows.push(row);
      row = [];
    }else field += ch;
  }
  if(field !== '' || row.length){
    row.push(field);
    if(row.some(cell => cell.trim() !== '')) rows.push(row);
  }
  return rows;
}
function parseAnkiImport(text){
  const input = String(text || '');
  const firstContentLine = input.split(/\r?\n/).find(line => line.trim() && !line.trim().startsWith('#')) || '';
  const delimiter = firstContentLine.includes('\t') ? '\t' : firstContentLine.includes(';') ? ';' : ',';
  const rows = parseDelimited(input, delimiter).filter(row => {
    const first = String(row[0] || '').trim();
    return first && !first.startsWith('#') && row.some(cell => String(cell).trim() !== '');
  });
  if(rows.length && /^word$/i.test(rows[0][0].trim()) && /trans|meaning|back/i.test(rows[0][1] || '')) rows.shift();
  return rows;
}
$('exportAnkiBtn').addEventListener('click', ()=>{
  if(!state.cards.length){ toast('فلش‌کارتی برای خروجی نیست'); return; }
  const clean = value => String(value || '').replace(/[\t\r\n]+/g, ' ').trim();
  const csv = '#separator:Tab\n#html:false\n' + state.cards.map(c=> clean(c.word)+'\t'+clean(c.trans)).join('\n');
  const url = URL.createObjectURL(new Blob([csv], {type:'text/csv;charset=utf-8'}));
  const a = document.createElement('a');
  a.href = url; a.download = 'linguabook-anki.csv'; a.click();
  setTimeout(()=> URL.revokeObjectURL(url), 1000);
  toast('📤 فایل Anki دانلود شد');
});
$('importAnkiFile').addEventListener('change', async e=>{
  const f = e.target.files[0]; if(!f) return;
  try{
    const rows = parseAnkiImport(await f.text());
    let added = 0, duplicates = 0;
    rows.forEach(row=>{
      const parts = row.map(cell => String(cell || '').trim());
      if(parts.length < 2 || !parts[0] || !parts[1]) return;
      if(addCard(parts[0], parts[1], parts[2] || '')) added++;
      else duplicates++;
    });
    const saved = saveState(); renderCards(); renderBook();
    toast('📥 '+added+' کلمه اضافه شد'+(duplicates ? ' · '+duplicates+' تکراری نادیده گرفته شد' : '')+(saved ? '' : ' · فقط در این جلسه ماند'));
  }catch(err){ toast('❌ خطا در خواندن فایل Anki: '+err.message); }
  e.target.value = '';
});

/* ============================================================
   4) LESSONS  (LibreLingo) — CEFR word lists + question engine
   ============================================================ */
const LEVELS = {
  A1:{ name:'A1', desc:'مبتدی', words:[
    ['hello','سلام','Hello! How are you?'],['thank you','متشکرم','Thank you very much.'],
    ['water','آب','I drink water every day.'],['house','خانه','My house is big.'],
    ['friend','دوست','She is my best friend.'],['book','کتاب','This book is interesting.'],
    ['school','مدرسه','I go to school by bus.'],['food','غذا','The food is delicious.'],
    ['day','روز','Today is a beautiful day.'],['family','خانواده','My family is happy.'],
    ['good','خوب','You are a good student.'],['big','بزرگ','The elephant is big.'],
    ['small','کوچک','The cat is small and cute.'],['happy','خوشحال','I am happy today.'],
    ['go','رفتن','We go to the park.'],['eat','خوردن','They eat lunch at noon.'],
    ['drink','نوشیدن','She drinks tea in the morning.'],['see','دیدن','I see a bird in the tree.'],
    ['want','خواستن','I want a new car.'],['like','دوست داشتن','I like music.']
  ]},
  A2:{ name:'A2', desc:'مقدماتی', words:[
    ['journey','سفر','The journey was long.'],['weather','آب‌وهوا','The weather is nice today.'],
    ['market','بازار','We buy fruit at the market.'],['doctor','پزشک','The doctor helps sick people.'],
    ['morning','صبح','I wake up early in the morning.'],['evening','عصر','We walk in the evening.'],
    ['because','چون','I stayed home because it rained.'],['before','قبل از','Wash your hands before eating.'],
    ['after','بعد از','After lunch, we rest.'],['together','با هم','We study together.'],
    ['always','همیشه','I always drink coffee.'],['sometimes','گاهی اوقات','Sometimes I go to the gym.'],
    ['important','مهم','Water is important for life.'],['different','متفاوت','These two shirts are different.'],
    ['beautiful','زیبا','The sunset is beautiful.'],['difficult','دشوار','This exam is difficult.'],
    ['arrive','رسیدن','We arrive at 5 o\'clock.'],['leave','ترک کردن','I leave home at 7.'],
    ['remember','به یاد آوردن','I remember my childhood.'],['easy','آسان','This question is easy.']
  ]},
  B1:{ name:'B1', desc:'متوسط', words:[
    ['achievement','دستاورد','Winning the prize was a great achievement.'],['environment','محیط زیست','We must protect the environment.'],
    ['opportunity','فرصت','This job is a great opportunity.'],['experience','تجربه','She has ten years of experience.'],
    ['knowledge','دانش','Knowledge is power.'],['decision','تصمیم','I made a difficult decision.'],
    ['improve','بهبود دادن','I want to improve my English.'],['develop','توسعه دادن','The city is developing fast.'],
    ['include','شامل شدن','The price includes tax.'],['explain','توضیح دادن','Can you explain this rule?'],
    ['suggest','پیشنهاد دادن','I suggest a short break.'],['agree','موافقت کردن','I agree with you.'],
    ['refuse','رد کردن','He refused to answer.'],['imagine','تصور کردن','Imagine a world without war.'],
    ['believe','باور کردن','I believe in you.'],['achieve','دست یافتن','You can achieve your goals.'],
    ['compare','مقایسه کردن','Compare the two prices.'],['describe','توصیف کردن','Describe your hometown.'],
    ['introduce','معرفی کردن','Let me introduce my friend.'],['increase','افزایش دادن','The cost will increase soon.']
  ]},
  B2:{ name:'B2', desc:'متوسط رو به بالا', words:[
    ['ambitious','بلندپروازانه','She is an ambitious young manager.'],['consequence','پیامد','Every action has a consequence.'],
    ['essential','ضروری','Sleep is essential for health.'],['flexible','انعطاف‌پذیر','Be flexible with your plans.'],
    ['significant','قابل توجه','There was a significant change.'],['undoubtedly','بدون شک','He will undoubtedly succeed.'],
    ['nevertheless','با این حال','It rained; nevertheless, we went out.'],['furthermore','علاوه بر این','Furthermore, it is very cheap.'],
    ['therefore','بنابراین','It is late; therefore, we should go.'],['although','اگرچه','Although it was hard, he finished.'],
    ['whereas','در حالی که','I like tea, whereas he prefers coffee.'],['despite','با وجود','Despite the rain, the match continued.'],
    ['efficient','کارآمد','This method is more efficient.'],['effective','مؤثر','The new law is very effective.'],
    ['complicated','پیچیده','The problem is quite complicated.'],['straightforward','سرراست','The instructions are straightforward.'],
    ['remarkable','قابل توجه','She made a remarkable recovery.'],['tremendous','عظیم','They showed tremendous courage.'],
    ['eventually','در نهایت','Eventually, everything worked out.'],['meanwhile','در همین حین','Meanwhile, the others were waiting.']
  ]}
};
let selLevel = 'A1';
const levelGrid = $('levelGrid');
levelGrid.innerHTML = Object.values(LEVELS).map(l=>
  '<div class="level-card'+(l.name===selLevel?' sel':'')+'" data-lv="'+l.name+'"><div class="lv">'+l.name+'</div><div class="ld">'+l.desc+' · '+l.words.length+' کلمه</div></div>'
).join('');
levelGrid.querySelectorAll('.level-card').forEach(el=> el.addEventListener('click', ()=>{
  selLevel = el.dataset.lv;
  levelGrid.querySelectorAll('.level-card').forEach(x=>x.classList.toggle('sel', x===el));
  $('lessonHint').textContent = 'سطح '+selLevel+' انتخاب شد — درس ۸ سؤالی ساخته می‌شه.';
}));

function shuffle(a){ a=[...a]; for(let i=a.length-1;i>0;i--){ const j=Math.floor(Math.random()*(i+1)); [a[i],a[j]]=[a[j],a[i]]; } return a; }
function pick(arr,n,exclude){ return shuffle(arr.filter(x=>x!==exclude)).slice(0,n); }

let lesson = null; // {qs:[], i, score, xp}
function normaliseLessonWords(words){
  return asArray(words).map(item=>{
    if(Array.isArray(item)) return [String(item[0] || '').trim(), String(item[1] || '').trim(), String(item[2] || '').trim()];
    if(item && typeof item === 'object') return [String(item.word || '').trim(), String(item.trans || item.fa_def || '').trim(), String(item.ex || item.en_ex || '').trim()];
    return ['', '', ''];
  }).filter(w => w[0] && w[1]);
}
function uniqueOptions(answer, candidates){
  const seen = new Set([answer]);
  const options = [answer];
  shuffle(candidates).forEach(value=>{
    const clean = String(value || '').trim();
    if(clean && !seen.has(clean)){ seen.add(clean); options.push(clean); }
  });
  return shuffle(options);
}
function blankExample(word){
  if(!word[2]) return '';
  const escaped = word[0].replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const pattern = new RegExp('\\b'+escaped+'\\b', 'i');
  if(!pattern.test(word[2])) return '';
  return word[2].replace(pattern, '______');
}
function buildQuestions(words){
  const valid = normaliseLessonWords(words);
  if(valid.length < 2) return [];
  const qs = [];
  const types = ['mc-trans','mc-word','fill','listen','match','mc-trans','fill','mc-word'];
  for(let k=0;k<8;k++){
    const w = valid[Math.floor(Math.random()*valid.length)];
    const other = valid.filter(v => v[0] !== w[0] || v[1] !== w[1]);
    let type = types[k % types.length];
    const example = blankExample(w);
    if(type === 'fill' && !example) type = k % 2 ? 'mc-word' : 'mc-trans';
    if(type === 'match' && valid.length < 2) type = 'mc-trans';
    if(type === 'mc-trans' || type === 'listen'){
      qs.push({
        type,
        title:type === 'listen' ? 'به کلمه گوش کن و معنی‌ش رو انتخاب کن 🔊' : 'معنی «'+w[0]+'» چیست؟',
        answer:w[1], opts:uniqueOptions(w[1], other.map(x=>x[1])), word:w[0]
      });
    }else if(type === 'mc-word'){
      qs.push({ type, title:'ترجمه‌ی «'+w[1]+'» چیست؟', answer:w[0], opts:uniqueOptions(w[0], other.map(x=>x[0])) });
    }else if(type === 'fill'){
      qs.push({ type, title:'جای خالی رو با کلمه‌ی درست پر کن:', sentence:example, answer:w[0], opts:uniqueOptions(w[0], other.map(x=>x[0])) });
    }else{
      const set = shuffle(valid).slice(0, Math.min(4, valid.length));
      qs.push({ type:'match', title:'کلمات رو با معنی‌شون تطبیق بده:', pairs:set.map(x=>[x[0],x[1]]) });
    }
  }
  return qs;
}

function startLesson(words, label){
  const valid = normaliseLessonWords(words);
  if(valid.length < 2){ toast('برای ساختن درس به حداقل ۲ کلمه‌ی معتبر نیاز هست'); return; }
  const questions = buildQuestions(valid);
  if(!questions.length){ toast('سوال‌های این مجموعه ساخته نشد'); return; }
  if(lesson && lesson.speechTimer) clearTimeout(lesson.speechTimer);
  lesson = { qs:questions, i:0, score:0, xp:0, label:String(label || 'درس'), answered:false, completed:false, speechTimer:null };
  $('lessonHome').hidden = true;
  $('lessonRunner').hidden = false;
  showQuestion();
}
$('startLessonBtn').addEventListener('click', ()=> startLesson(LEVELS[selLevel].words, 'سطح '+selLevel));
$('startMyLessonBtn').addEventListener('click', ()=>{
  if(state.cards.length < 4){ toast('اول حداقل ۴ کلمه از کتاب‌خوان ذخیره کن 🃏'); return; }
  startLesson(state.cards.map(c=>[c.word, c.trans, c.ex||c.word]), 'کلمات من');
});

function showQuestion(){
  if(!lesson) return;
  if(lesson.i >= lesson.qs.length){ showLessonResult(); return; }
  if(lesson.speechTimer){ clearTimeout(lesson.speechTimer); lesson.speechTimer = null; }
  lesson.answered = false;
  const q = lesson.qs[lesson.i];
  const currentLesson = lesson;
  const questionIndex = lesson.i;
  const canAnswer = () => lesson === currentLesson && lesson.i === questionIndex && !lesson.answered && !lesson.completed;
  $('lessonProgress').style.width = (questionIndex/currentLesson.qs.length*100)+'%';
  const body = $('lessonBody');
  let html = '<div class="q-title">'+escapeHtml(q.title)+'</div>';
  if(q.sentence) html += '<div class="q-sentence" dir="ltr">'+escapeHtml(q.sentence)+'</div>';
  if(q.type === 'listen'){
    html += '<div style="text-align:center;margin-bottom:16px"><button class="btn primary" id="listenBtn">🔊 پخش کلمه</button></div>';
    currentLesson.speechTimer = setTimeout(()=>{
      if(lesson === currentLesson && lesson.i === questionIndex) speak(q.word);
    }, 400);
  }
  if(q.type === 'match'){
    const items = shuffle(q.pairs.map((p,i)=>({t:p[0], i})));
    const trans = shuffle(q.pairs.map((p,i)=>({t:p[1], i})));
    html += '<div class="match-grid" id="matchGrid">'+
      items.map(x=>'<button class="match-item" data-side="w" data-i="'+x.i+'">'+escapeHtml(x.t)+'</button>').join('')+
      '<span style="flex-basis:100%"></span>'+
      trans.map(x=>'<button class="match-item" data-side="t" data-i="'+x.i+'">'+escapeHtml(x.t)+'</button>').join('')+
    '</div>';
  }else{
    html += '<div class="opts">'+ q.opts.map(o=>'<button class="opt" data-v="'+escapeHtml(o)+'">'+escapeHtml(o)+'</button>').join('') +'</div>';
  }
  html += '<div class="q-feedback" id="qFeed"></div><div style="text-align:center;margin-top:10px"><button class="btn primary" id="nextQBtn" hidden>سؤال بعدی ➜</button></div>';
  body.innerHTML = html;

  const listenBtn = $('listenBtn');
  if(listenBtn) listenBtn.addEventListener('click', ()=> speak(q.word));

  if(q.type === 'match'){
    let selected = null, matched = 0, mistakes = 0;
    body.querySelectorAll('.match-item').forEach(el=> el.addEventListener('click', ()=>{
      if(!canAnswer() || el.classList.contains('done')) return;
      if(!selected){ selected = el; el.classList.add('sel'); return; }
      if(selected === el){ el.classList.remove('sel'); selected = null; return; }
      if(selected.dataset.side === el.dataset.side){
        selected.classList.remove('sel'); selected = el; el.classList.add('sel'); return;
      }
      const first = selected;
      if(first.dataset.i === el.dataset.i){
        first.classList.add('done'); el.classList.add('done');
        first.classList.remove('sel'); el.classList.remove('sel');
        matched++; selected = null;
        if(matched === q.pairs.length) finishQuestion(mistakes === 0, currentLesson, questionIndex);
      }else{
        mistakes++;
        [first, el].forEach(item=>{
          item.classList.add('wrong');
          setTimeout(()=>item.classList.remove('wrong'), 600);
        });
        first.classList.remove('sel'); selected = null;
      }
    }));
  }else{
    body.querySelectorAll('.opt').forEach(el=> el.addEventListener('click', ()=>{
      if(!canAnswer()) return;
      const ok = el.dataset.v === q.answer;
      body.querySelectorAll('.opt').forEach(o=>{ o.disabled = true; if(o.dataset.v === q.answer) o.classList.add('correct'); });
      if(!ok) el.classList.add('wrong');
      finishQuestion(ok, currentLesson, questionIndex);
    }));
  }
  $('nextQBtn').addEventListener('click', event=>{
    const button = event.currentTarget;
    if(button.disabled || lesson !== currentLesson || currentLesson.completed) return;
    button.disabled = true;
    if(currentLesson.i >= currentLesson.qs.length - 1) showLessonResult();
    else { currentLesson.i++; showQuestion(); }
  });
}
function finishQuestion(ok, expectedLesson = lesson, expectedIndex = lesson && lesson.i){
  if(!lesson || lesson !== expectedLesson || lesson.i !== expectedIndex || lesson.answered || lesson.completed) return;
  lesson.answered = true;
  const feed = $('qFeed');
  if(ok){ lesson.score++; lesson.xp += 10; feed.textContent = '✅ آفرین! +10 XP'; feed.className = 'q-feedback ok'; }
  else{ feed.textContent = '❌ اشتباه بود — ادامه بده!'; feed.className = 'q-feedback bad'; }
  $('nextQBtn').hidden = false;
  if(lesson.i === lesson.qs.length - 1) $('nextQBtn').textContent = 'مشاهده‌ی نتیجه 🏁';
}
function showLessonResult(){
  if(!lesson || lesson.completed) return;
  lesson.completed = true;
  if(lesson.speechTimer){ clearTimeout(lesson.speechTimer); lesson.speechTimer = null; }
  $('lessonProgress').style.width = '100%';
  const pct = Math.round(lesson.score/lesson.qs.length*100);
  $('lessonBody').innerHTML =
    '<div class="lesson-done"><div class="big">'+(pct>=80?'🏆':pct>=50?'👍':'💪')+'</div>'+
    '<h2>درس «'+escapeHtml(lesson.label)+'» تموم شد!</h2>'+
    '<p class="muted">'+lesson.score+' از '+lesson.qs.length+' درست · '+pct+'٪ · '+lesson.xp+' XP</p>'+
    '<button class="btn primary" id="backHomeBtn">↩ برگشت به درس‌ها</button></div>';
  if(lesson.xp > 0) addXP(lesson.xp);
  $('backHomeBtn').addEventListener('click', ()=>{
    $('lessonRunner').hidden = true; $('lessonHome').hidden = false;
    lesson = null;
  });
}

/* ============================================================
   5) AI TUTOR  (freelingo)
   ============================================================ */
const SYS_PROMPT = 'You are a friendly English tutor for a Persian (Farsi) speaker. Explain grammar and vocabulary in Persian with English examples. Correct the student\'s mistakes kindly and clearly. Keep answers practical, concise, and encouraging. Use simple formatting.';
let chatBusy = false;

function renderChat(){
  const area = $('chatArea');
  area.innerHTML = state.chat.length
    ? state.chat.map(m=>'<div class="msg '+(m.role === 'user' ? 'user' : 'ai')+'">'+escapeHtml(m.text)+'</div>').join('')
    : '<div class="msg ai">سلام! 👋 من معلم زبان توام. هر چی دوست داری بپرس — اصلاح متن، مکالمه، گرامر یا کلمات جدید.</div>';
  area.scrollTop = area.scrollHeight;
}
async function aiReply(messages){
  const s = state.settings;
  let response;
  if(s.apiBase && s.apiKey){
    response = await fetch(s.apiBase.replace(/\/$/,'')+'/chat/completions', {
      method:'POST', headers:{'Content-Type':'application/json','Authorization':'Bearer '+s.apiKey},
      body: JSON.stringify({ model: s.apiModel || 'gpt-4o-mini', messages })
    });
  }else{
    response = await fetch('https://text.pollinations.ai/openai', {
      method:'POST', headers:{'Content-Type':'application/json'},
      body: JSON.stringify({ model:'openai', messages })
    });
  }
  if(response.ok === false) throw new Error('AI request failed ('+response.status+')');
  const data = await response.json();
  const content = data && data.choices && data.choices[0] && data.choices[0].message && data.choices[0].message.content;
  if(!content) throw new Error('AI returned an empty response');
  return content;
}
async function sendChat(text){
  text = String(text || '').trim();
  if(chatBusy){ toast('درخواست قبلی هنوز در حال انجام است…'); return; }
  if(!text) return;
  chatBusy = true;
  state.chat.push({ role:'user', text }); saveState(); renderChat();
  const area = $('chatArea');
  const typing = document.createElement('div');
  typing.className = 'msg ai typing'; typing.textContent = 'در حال فکر کردن… 🤔';
  area.appendChild(typing); area.scrollTop = area.scrollHeight;
  try{
    const context = state.lmContext ? '\n\nCurrent book page context (use it when relevant):\n' + state.lmContext.slice(0, 6000) : '';
    const history = [{ role:'system', content: SYS_PROMPT + context },
      ...state.chat.slice(-10).map(m=>({ role: m.role === 'user' ? 'user' : 'assistant', content: m.text }))];
    const reply = await aiReply(history);
    state.chat.push({ role:'ai', text: reply }); saveState();
  }catch(e){
    const fallback = typeof lmOfflineReply === 'function'
      ? lmOfflineReply(text)
      : '⚠️ اتصال به هوش مصنوعی برقرار نشد. اینترنت رو چک کن یا از تنظیمات کلید API بذار.';
    state.chat.push({ role:'ai', text: fallback });
    saveState();
  }finally{
    typing.remove(); chatBusy = false; renderChat();
  }
}
function submitChat(){
  const input = $('chatInput');
  const text = input.value.trim();
  if(chatBusy){ toast('درخواست قبلی هنوز در حال انجام است…'); return; }
  if(!text) return;
  input.value = '';
  sendChat(text);
}
$('sendChatBtn').addEventListener('click', submitChat);
$('chatInput').addEventListener('keydown', e=>{ if(e.key === 'Enter'){ e.preventDefault(); submitChat(); } });
document.querySelectorAll('.chip').forEach(ch=> ch.addEventListener('click', ()=> sendChat(ch.dataset.prompt)));

/* ============================================================
   6) STUDY PLAN  (freelingo CEFR)
   ============================================================ */
$('genPlanBtn').addEventListener('click', ()=>{
  const level = $('planLevel').value, mins = +$('planTime').value;
  const dayNames = ['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه'];
  const base = [
    { title:'📚 خواندن', tasks:[['۱۰ کلمه‌ی جدید از کتاب‌خوان ذخیره کن',10],['مرور فلش‌کارت‌های امروز',5]] },
    { title:'🎓 درس تعاملی', tasks:[['یک درس از سطح '+level+' کامل کن',10],['کلمات اشتباه رو دوباره تمرین کن',5]] },
    { title:'🤖 مکالمه با معلم AI', tasks:[['۵ دقیقه مکالمه‌ی انگلیسی با معلم AI',5],['یک متن کوتاه بنویس و اصلاح کن',10]] },
    { title:'🎬 ویدیو + زیرنویس', tasks:[['۵ دقیقه ویدیو با زیرنویس دوزبانه ببین',5],['۳ کلمه‌ی جدید از زیرنویس ذخیره کن',5]] },
    { title:'🃏 مرور عمیق فلش‌کارت', tasks:[['همه‌ی فلش‌کارت‌های سررسیده رو مرور کن',10],['کلمات سخت رو با صدای بلند تکرار کن',5]] },
    { title:'📖 خواندن دوزبانه', tasks:[['۲ صفحه از کتاب رو با حالت دوزبانه بخون',10],['جمله‌های جدید رو یادداشت کن',5]] },
    { title:'🏁 مرور هفته', tasks:[['یک درس از سطح '+level+' بزن',10],['پیشرفت هفته رو بررسی کن و هدف هفته‌ی بعد رو بنویس',5]] }
  ];
  const scale = mins/15;
  state.plan = {
    level, minutes: mins,
    days: base.map((d,i)=>({
      name: dayNames[i],
      tasks: d.tasks.map(t=>({ text:t[0], mins: Math.max(2, Math.round(t[1]*scale)), done:false, rewarded:false }))
    }))
  };
  saveState(); renderPlan();
  toast('📅 برنامه‌ی ۷ روزه ساخته شد!');
});
function renderPlan(){
  const area = $('planArea');
  if(!state.plan){ area.innerHTML = '<div class="card empty-state"><div class="empty-emoji">🗓</div><h3>هنوز برنامه‌ای نداری</h3><p>سطح و زمان روزانه‌ت رو انتخاب کن و «ساخت برنامه» رو بزن.</p></div>'; return; }
  area.innerHTML = state.plan.days.map((d,di)=>
    '<div class="card day-card"><h3><span class="day-num">روز '+(di+1)+'</span> '+escapeHtml(d.name)+'</h3>'+
    d.tasks.map((t,ti)=>
      '<label class="task'+(t.done?' done':'')+'"><input type="checkbox" data-d="'+di+'" data-t="'+ti+'" '+(t.done?'checked':'')+'> <span>'+escapeHtml(t.text)+'</span><span class="mins">'+t.mins+' دقیقه</span></label>'
    ).join('')+'</div>'
  ).join('');
  area.querySelectorAll('input[type=checkbox]').forEach(cb=> cb.addEventListener('change', ()=>{
    const day = state.plan.days[+cb.dataset.d];
    const task = day && day.tasks[+cb.dataset.t];
    if(!task) return;
    const wasDone = task.done;
    task.done = cb.checked;
    if(task.done && !wasDone && !task.rewarded){
      task.rewarded = true;
      addXP(3);
    }
    saveState();
    renderPlan();
  }));
}

/* ============================================================
   Settings
   ============================================================ */
$('settingsBtn').addEventListener('click', ()=>{
  $('setSrc').value = state.settings.srcLang;
  $('setTgt').value = state.settings.tgtLang;
  $('setApiBase').value = state.settings.apiBase;
  $('setApiKey').value = state.settings.apiKey;
  $('setApiModel').value = state.settings.apiModel;
  if($('setOnline')) $('setOnline').checked = !!state.settings.online;
  if($('setTheme')) $('setTheme').value = state.settings.theme || 'dark';
  if($('setSpeechRate')) $('setSpeechRate').value = state.settings.speechRate || 1;
  if($('speechRateLabel')) $('speechRateLabel').textContent = Number(state.settings.speechRate || 1).toFixed(1)+'×';
  if($('setDailyGoal')) $('setDailyGoal').value = state.settings.dailyGoal || 100;
  $('settingsModal').hidden = false;
});
$('closeSettingsBtn').addEventListener('click', ()=> $('settingsModal').hidden = true);
$('saveSettingsBtn').addEventListener('click', ()=>{
  state.settings.srcLang = $('setSrc').value;
  state.settings.tgtLang = $('setTgt').value;
  state.settings.apiBase = $('setApiBase').value.trim();
  state.settings.apiKey = $('setApiKey').value.trim();
  state.settings.apiModel = $('setApiModel').value.trim() || 'gpt-4o-mini';
  if($('setOnline')) state.settings.online = $('setOnline').checked;
  if($('setTheme')) state.settings.theme = $('setTheme').value;
  if($('setSpeechRate')) state.settings.speechRate = Math.min(1.5, Math.max(0.5, Number($('setSpeechRate').value) || 1));
  if($('setDailyGoal')) state.settings.dailyGoal = Math.min(10000, Math.max(10, Number($('setDailyGoal').value) || 100));
  if($('speechRateLabel')) $('speechRateLabel').textContent = state.settings.speechRate.toFixed(1)+'×';
  const saved = saveState();
  $('settingsModal').hidden = true;
  if(typeof applyTheme === 'function') applyTheme();
  if(typeof renderProgress === 'function') renderProgress();
  renderBook();
  if(saved) toast('💾 تنظیمات ذخیره شد');
  else toast('تنظیمات فقط در این جلسه ماند؛ ذخیره‌ی دائمی ممکن نشد.');
});

/* ---------------- Keyboard and accessibility shortcuts ---------------- */
function isTypingTarget(target){
  return !!(target && (target.isContentEditable || (target.matches && target.matches('input, textarea, select'))));
}
document.addEventListener('keydown', event=>{
  if(event.key === 'Escape'){
    if(!$('settingsModal').hidden){ $('settingsModal').hidden = true; return; }
    if(!$('noteModal').hidden){ $('noteModal').hidden = true; return; }
    if(!$('wordPopup').hidden){ popupRequest++; $('wordPopup').hidden = true; }
    return;
  }
  if(event.ctrlKey || event.metaKey || event.altKey || isTypingTarget(event.target)) return;
  const target = event.target;
  const onButton = target && target.closest && target.closest('button');
  const cardsActive = $('tab-cards').classList.contains('active');
  const flashcard = $('fc');
  if(cardsActive && flashcard && !reviewFlipped && (event.key === ' ' || event.key === 'Enter') && !onButton){
    event.preventDefault();
    flashcard.click();
    return;
  }
  const gradeRow = $('gradeRow');
  if(!cardsActive || !gradeRow || gradeRow.hidden) return;
  const gradeKeys = {'1':'0','2':'3','3':'4','4':'5','۱':'0','۲':'3','۳':'4','۴':'5'};
  const grade = gradeKeys[event.key] && gradeRow.querySelector('[data-q="'+gradeKeys[event.key]+'"]');
  if(grade){ event.preventDefault(); grade.click(); }
});

/* ---------------- Init ---------------- */
renderTopStats();
renderBook();
renderCards();
renderChat();
renderPlan();
