/* ============================================================
   زبان‌یار | LinguaBook
   ترکیب قابلیت‌های: Read Frog + LLPlayer + LibreLingo + freelingo + lector
   ============================================================ */
'use strict';

/* ---------------- State ---------------- */
const LS_KEY = 'linguabook_v1';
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
    chat: [], notes: [], library: [], bookmarks: [], lmBook: null, lmContext: ''
  };
}
function loadState(){
  const base = defaultState();
  try{
    const s = JSON.parse(localStorage.getItem(LS_KEY));
    if(!s) return base;
    return {
      ...base, ...s,
      settings: {...base.settings, ...(s.settings || {})},
      book: {...base.book, ...(s.book || {})},
      reviewedToday: {...base.reviewedToday, ...(s.reviewedToday || {})},
      activity: s.activity || {}, notes: s.notes || [], library: s.library || [],
      bookmarks: s.bookmarks || [], lmBook: s.lmBook || null, lmContext: s.lmContext || ''
    };
  }catch(e){ return base; }
}
function saveState(){ localStorage.setItem(LS_KEY, JSON.stringify(state)); }
const $ = id => document.getElementById(id);
const uid = () => Date.now().toString(36) + Math.random().toString(36).slice(2,7);
const todayStr = () => new Date().toDateString();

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
  const s = state.settings;
  const key = s.srcLang+'|'+s.tgtLang+'|'+text;
  if(transCache[key]) return transCache[key];
  const url = 'https://api.mymemory.translated.net/get?q='+encodeURIComponent(text)+'&langpair='+s.srcLang+'|'+s.tgtLang;
  try{
    const r = await fetch(url);
    const j = await r.json();
    const t = (j.responseData && j.responseData.translatedText) || '';
    transCache[key] = t;
    return t;
  }catch(e){ return ''; }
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
    toast('✅ کتاب «'+state.book.title+'» باز شد');
  }catch(err){ toast('❌ خطا در خواندن کتاب: '+err.message); }
  e.target.value = '';
});

async function parseEPUB(file){
  const zip = await JSZip.loadAsync(new Uint8Array(await file.arrayBuffer()));
  const opfPath = Object.keys(zip.files).find(p=>p.toLowerCase().endsWith('.opf'));
  if(!opfPath) throw new Error('فایل EPUB معتبر نیست');
  const opfText = await zip.file(opfPath).async('text');
  const doc = new DOMParser().parseFromString(opfText,'text/xml');
  const manifest = {};
  doc.querySelectorAll('item').forEach(i=> manifest[i.getAttribute('id')] = i.getAttribute('href'));
  const spine = [...doc.querySelectorAll('itemref')].map(r=> manifest[r.getAttribute('idref')]).filter(Boolean);
  const base = opfPath.slice(0, opfPath.lastIndexOf('/')+1);
  let full = '';
  for(const href of spine){
    const entry = zip.file(base+href) || zip.file(href);
    if(!entry) continue;
    const xhtml = await entry.async('text');
    const d = new DOMParser().parseFromString(xhtml,'text/html');
    full += (d.body ? d.body.textContent : d.textContent) + '\n\n';
  }
  return full.trim();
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
  saveState(); renderBook(); toast('🗑 کتاب پاک شد');
});

function renderBook(){
  const area = $('bookArea');
  const b = state.book;
  $('bilingualBtn').textContent = '🌐 حالت دوزبانه: ' + (b.bilingual ? 'روشن' : 'خاموش');
  if(!b.text){
    area.innerHTML = '<div class="empty-state"><div class="empty-emoji">📚</div><h3>هنوز کتابی باز نکردی</h3><p>یه کتاب EPUB یا TXT آپلود کن، یا «کتاب نمونه» رو بزن تا همین الان شروع کنی.</p></div>';
    return;
  }
  area.classList.toggle('big', !!b.big);
  const savedWords = new Set(state.cards.map(c=>c.word.toLowerCase()));
  const paras = b.text.split(/\n\s*\n/).map(p=>p.trim()).filter(Boolean);
  let html = '<h2 class="book-title">'+escapeHtml(b.title || 'کتاب')+'</h2>';
  for(const p of paras){
    html += '<p>' + p.split(/\s+/).map(w=>{
      const clean = w.replace(/^[^A-Za-zÀ-ÿ']+|[^A-Za-zÀ-ÿ']+$/g,'');
      const isSaved = clean && savedWords.has(clean.toLowerCase());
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
      el.textContent = await translate(el.dataset.src) || '(ترجمه در دسترس نیست)';
    });
  }
}

function escapeHtml(s){
  return String(s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
}

/* ---------------- Word popup ---------------- */
let popupWord = '';
async function openWordPopup(word){
  if(!word || word.length < 2) return;
  popupWord = word;
  $('popupWord').textContent = word;
  $('popupExample').hidden = true;
  $('wordPopup').hidden = false;
  let lmEntry = null;
  if(typeof decorateWordPopup === 'function') lmEntry = decorateWordPopup(word) || null;
  $('popupTrans').textContent = lmEntry && lmEntry.fa_def ? lmEntry.fa_def : 'در حال ترجمه…';
  const t = await translate(word);
  if(t) $('popupTrans').textContent = t;
  else if(!lmEntry || !lmEntry.fa_def) $('popupTrans').textContent = '(ترجمه پیدا نشد)';
  else $('popupTrans').textContent = '(معنی آفلاین ثبت نشده)';
  if(lmEntry && lmEntry.en_ex){
    $('popupExample').textContent = lmEntry.en_ex + (lmEntry.fa_ex ? ' — ' + lmEntry.fa_ex : '');
    $('popupExample').hidden = false;
  }else if(t){
    const ex = await translate('Example: I use the word "'+word+'" every day.');
    $('popupExample').textContent = ex;
    $('popupExample').hidden = false;
  }
  if(typeof decorateWordPopup === 'function') decorateWordPopup(word);
}
$('popupClose').addEventListener('click', ()=> $('wordPopup').hidden = true);
$('popupSpeak').addEventListener('click', ()=> speak(popupWord));
$('popupSave').addEventListener('click', async ()=>{
  const trans = $('popupTrans').textContent;
  if(!trans || trans.includes('در حال') || trans.includes('پیدا نشد')){ toast('اول صبر کن ترجمه بیاد ⏳'); return; }
  addCard(popupWord, trans, $('popupExample').hidden ? '' : $('popupExample').textContent);
  $('wordPopup').hidden = true;
  renderBook();
  toast('💾 «'+popupWord+'» ذخیره شد — آفرین! +5 XP');
  addXP(5);
});

/* ============================================================
   2) VIDEO + DUAL SUBTITLES  (LLPlayer)
   ============================================================ */
let cues = [];           // {start, end, text, trans}
let videoURL = null;

$('videoFile').addEventListener('change', e=>{
  const f = e.target.files[0]; if(!f) return;
  if(videoURL) URL.revokeObjectURL(videoURL);
  videoURL = URL.createObjectURL(f);
  $('player').src = videoURL;
  toast('🎥 ویدیو بارگذاری شد');
  e.target.value = '';
});
$('srtFile').addEventListener('change', async e=>{
  const f = e.target.files[0]; if(!f) return;
  cues = parseSRT(await f.text());
  renderSubList();
  toast('💬 '+cues.length+' زیرنویس بارگذاری شد');
  e.target.value = '';
});
$('speedSel').addEventListener('change', e=>{ $('player').playbackRate = parseFloat(e.target.value); });

function parseSRT(text){
  const toSec = t=>{
    const m = t.trim().match(/(\d+):(\d+):(\d+)[,.](\d+)/);
    return m ? (+m[1])*3600 + (+m[2])*60 + (+m[3]) + (+m[4])/1000 : 0;
  };
  return text.trim().split(/\r?\n\r?\n/).map(block=>{
    const lines = block.split(/\r?\n/);
    const tl = lines.find(l=>l.includes('-->'));
    if(!tl) return null;
    const [s,en] = tl.split('-->');
    return { start: toSec(s), end: toSec(en), text: lines.slice(lines.indexOf(tl)+1).join(' ').trim(), trans:'' };
  }).filter(Boolean);
}
function fmtTime(s){
  const m = Math.floor(s/60), sec = Math.floor(s%60);
  return String(m).padStart(2,'0')+':'+String(sec).padStart(2,'0');
}
function renderSubList(){
  const list = $('subList');
  if(!cues.length){ list.innerHTML = '<p class="muted">اول ویدیو و فایل SRT رو آپلود کن.</p>'; return; }
  list.innerHTML = cues.map((c,i)=>
    '<div class="sub-item" data-i="'+i+'"><span class="t">'+fmtTime(c.start)+'</span> '+escapeHtml(c.text)+'<span class="tr" data-tr="'+i+'"></span></div>'
  ).join('');
  list.querySelectorAll('.sub-item').forEach(el=>{
    el.addEventListener('click', ()=>{ $('player').currentTime = cues[+el.dataset.i].start; $('player').play(); });
  });
}
$('player').addEventListener('timeupdate', async ()=>{
  const v = $('player'); if(!cues.length) return;
  const idx = cues.findIndex(c=> v.currentTime >= c.start && v.currentTime <= c.end);
  document.querySelectorAll('.sub-item').forEach(el=> el.classList.toggle('now', +el.dataset.i === idx));
  if(idx >= 0){
    const c = cues[idx];
    $('subOrig').textContent = c.text;
    if(!c.trans){
      c.trans = await translate(c.text) || '';
      const trEl = document.querySelector('[data-tr="'+idx+'"]');
      if(trEl) trEl.textContent = c.trans;
    }
    $('subTrans').textContent = c.trans;
  }
});

/* ============================================================
   3) FLASHCARDS + SM-2  (Read Frog + freelingo)
   ============================================================ */
function addCard(word, trans, ex){
  const w = word.toLowerCase();
  if(state.cards.some(c=>c.word.toLowerCase() === w)){ toast('این کلمه قبلاً ذخیره شده ✅'); return; }
  state.cards.unshift({ id:uid(), word, trans, ex: ex||'', ease:2.5, interval:0, reps:0, lapses:0, status:'new', due:Date.now(), createdAt:Date.now() });
  saveState();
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
function dueCards(){ return state.cards.filter(c=> c.due <= Date.now()); }
function cardStatus(card){
  return card.status || ((card.reps >= 3 && card.interval >= 21) ? 'known' : (card.reps || card.lapses ? 'learning' : 'new'));
}

function renderCards(){
  const due = dueCards().length;
  $('statDue').textContent = due;
  $('statTotal').textContent = state.cards.length;
  $('statMastered').textContent = state.cards.filter(c=>c.interval >= 21).length;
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
      '<button class="del" data-del="'+c.id+'" title="حذف">🗑</button>'+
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
let reviewQueue = [], reviewIdx = 0, reviewFlipped = false;
$('startReviewBtn').addEventListener('click', ()=>{
  reviewQueue = dueCards().sort((a,b)=>a.due-b.due);
  reviewIdx = 0;
  if(!reviewQueue.length){ toast('🎉 امروز همه رو مرور کردی!'); return; }
  showReviewCard();
});
function showReviewCard(){
  const box = $('reviewBox');
  if(reviewIdx >= reviewQueue.length){
    box.innerHTML = '<div class="empty-state"><div class="empty-emoji">🎉</div><h3>آفرین! مرور تموم شد</h3><p>'+reviewQueue.length+' کلمه مرور کردی و XP گرفتی.</p><button class="btn primary" id="againBtn">مرور دوباره</button></div>';
    $('againBtn').addEventListener('click', ()=> location.reload());
    renderCards();
    return;
  }
  reviewFlipped = false;
  const c = reviewQueue[reviewIdx];
  box.innerHTML =
    '<div class="review-progress">کارت '+(reviewIdx+1)+' از '+reviewQueue.length+'</div>'+
    '<div class="flashcard" id="fc">'+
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
    const result = sm2(c, +b.dataset.q);
    addXP(result.xp);
    if(state.reviewedToday.date !== todayStr()) state.reviewedToday = { date: todayStr(), count:0 };
    state.reviewedToday.count++;
    saveState();
    reviewIdx++; showReviewCard();
  }));
}
$('clearCardsBtn').addEventListener('click', ()=>{
  if(confirm('همه‌ی فلش‌کارت‌ها حذف بشن؟')){ state.cards = []; saveState(); renderCards(); }
});

/* --- Anki CSV export/import (lector) --- */
$('exportAnkiBtn').addEventListener('click', ()=>{
  if(!state.cards.length){ toast('فلش‌کارتی برای خروجی نیست'); return; }
  const csv = '#separator:Tab\n#html:false\n' + state.cards.map(c=> c.word+'\t'+c.trans).join('\n');
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([csv], {type:'text/csv'}));
  a.download = 'linguabook-anki.csv'; a.click();
  toast('📤 فایل Anki دانلود شد');
});
$('importAnkiFile').addEventListener('change', async e=>{
  const f = e.target.files[0]; if(!f) return;
  const text = await f.text();
  let added = 0;
  text.split(/\r?\n/).forEach(line=>{
    if(!line.trim() || line.startsWith('#')) return;
    const parts = line.split(/\t|;|,/).map(x=>x.trim()).filter(Boolean);
    if(parts.length >= 2){ addCard(parts[0], parts[1], ''); added++; }
  });
  saveState(); renderCards();
  toast('📥 '+added+' کلمه اضافه شد');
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
function buildQuestions(words){
  const qs = [];
  const types = ['mc-trans','mc-word','fill','listen','match','mc-trans','fill','mc-word'];
  for(let k=0;k<8;k++){
    const type = types[k % types.length];
    const w = words[Math.floor(Math.random()*words.length)];
    if(type === 'mc-trans'){
      const opts = shuffle([w[1], ...pick(words.map(x=>x[1]),3,w[1])]);
      qs.push({ type, title:'معنی «'+w[0]+'» چیست؟', answer:w[1], opts, word:w[0] });
    }else if(type === 'mc-word'){
      const opts = shuffle([w[0], ...pick(words.map(x=>x[0]),3,w[0])]);
      qs.push({ type, title:'ترجمه‌ی «'+w[1]+'» چیست؟', answer:w[0], opts });
    }else if(type === 'fill'){
      const blanked = w[2].replace(new RegExp(w[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&'),'i'), '______');
      const opts = shuffle([w[0], ...pick(words.map(x=>x[0]),3,w[0])]);
      qs.push({ type, title:'جای خالی رو با کلمه‌ی درست پر کن:', sentence:blanked, answer:w[0], opts });
    }else if(type === 'listen'){
      const opts = shuffle([w[1], ...pick(words.map(x=>x[1]),3,w[1])]);
      qs.push({ type, title:'به کلمه گوش کن و معنی‌ش رو انتخاب کن 🔊', answer:w[1], opts, word:w[0] });
    }else{ // match
      const set = shuffle(words).slice(0,4);
      qs.push({ type, title:'کلمات رو با معنی‌شون تطبیق بده:', pairs:set.map(x=>[x[0],x[1]]) });
    }
  }
  return qs;
}

function startLesson(words, label){
  if(!words.length){ toast('کلمه‌ای برای درس نیست'); return; }
  lesson = { qs: buildQuestions(words), i:0, score:0, xp:0, label };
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
  const q = lesson.qs[lesson.i];
  $('lessonProgress').style.width = (lesson.i/lesson.qs.length*100)+'%';
  const body = $('lessonBody');
  let html = '<div class="q-title">'+q.title+'</div>';
  if(q.sentence) html += '<div class="q-sentence" dir="ltr">'+escapeHtml(q.sentence)+'</div>';
  if(q.type === 'listen'){
    html += '<div style="text-align:center;margin-bottom:16px"><button class="btn primary" id="listenBtn">🔊 پخش کلمه</button></div>';
    setTimeout(()=> speak(q.word), 400);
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
    let selW = null, matched = 0;
    body.querySelectorAll('.match-item').forEach(el=> el.addEventListener('click', ()=>{
      if(el.classList.contains('done')) return;
      if(el.dataset.side === 'w'){ selW = el; el.classList.add('sel'); }
      else if(selW){
        if(selW.dataset.i === el.dataset.i){
          selW.classList.add('done'); el.classList.add('done'); selW.classList.remove('sel');
          matched++; selW = null;
          if(matched === q.pairs.length) finishQuestion(true);
        }else{
          el.classList.add('wrong'); setTimeout(()=>el.classList.remove('wrong'),600);
          selW.classList.remove('sel'); selW = null;
        }
      }
    }));
  }else{
    body.querySelectorAll('.opt').forEach(el=> el.addEventListener('click', ()=>{
      const ok = el.dataset.v === q.answer;
      body.querySelectorAll('.opt').forEach(o=>{ o.disabled = true; if(o.dataset.v === q.answer) o.classList.add('correct'); });
      if(!ok) el.classList.add('wrong');
      finishQuestion(ok);
    }));
  }
  $('nextQBtn').addEventListener('click', ()=>{
    if(lesson.i >= lesson.qs.length - 1) showLessonResult();
    else { lesson.i++; showQuestion(); }
  });
}
function finishQuestion(ok){
  const feed = $('qFeed');
  if(ok){ lesson.score++; lesson.xp += 10; feed.textContent = '✅ آفرین! +10 XP'; feed.className = 'q-feedback ok'; }
  else{ feed.textContent = '❌ اشتباه بود — ادامه بده!'; feed.className = 'q-feedback bad'; }
  $('nextQBtn').hidden = false;
  if(lesson.i === lesson.qs.length - 1) $('nextQBtn').textContent = 'مشاهده‌ی نتیجه 🏁';
}
function showLessonResult(){
  $('lessonProgress').style.width = '100%';
  const pct = Math.round(lesson.score/lesson.qs.length*100);
  $('lessonBody').innerHTML =
    '<div class="lesson-done"><div class="big">'+(pct>=80?'🏆':pct>=50?'👍':'💪')+'</div>'+
    '<h2>درس «'+escapeHtml(lesson.label)+'» تموم شد!</h2>'+
    '<p class="muted">'+lesson.score+' از '+lesson.qs.length+' درست · '+pct+'٪ · '+lesson.xp+' XP</p>'+
    '<button class="btn primary" id="backHomeBtn">↩ برگشت به درس‌ها</button></div>';
  addXP(lesson.xp);
  $('backHomeBtn').addEventListener('click', ()=>{
    $('lessonRunner').hidden = true; $('lessonHome').hidden = false;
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
    ? state.chat.map(m=>'<div class="msg '+m.role+'">'+escapeHtml(m.text)+'</div>').join('')
    : '<div class="msg ai">سلام! 👋 من معلم زبان توام. هر چی دوست داری بپرس — اصلاح متن، مکالمه، گرامر یا کلمات جدید.</div>';
  area.scrollTop = area.scrollHeight;
}
async function aiReply(messages){
  const s = state.settings;
  if(s.apiBase && s.apiKey){
    const r = await fetch(s.apiBase.replace(/\/$/,'')+'/chat/completions', {
      method:'POST', headers:{'Content-Type':'application/json','Authorization':'Bearer '+s.apiKey},
      body: JSON.stringify({ model: s.apiModel || 'gpt-4o-mini', messages })
    });
    const j = await r.json();
    return j.choices[0].message.content;
  }
  const r = await fetch('https://text.pollinations.ai/openai', {
    method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({ model:'openai', messages })
  });
  const j = await r.json();
  return j.choices[0].message.content;
}
async function sendChat(text){
  if(chatBusy || !text.trim()) return;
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
  }
  typing.remove(); renderChat(); chatBusy = false;
}
$('sendChatBtn').addEventListener('click', ()=>{ sendChat($('chatInput').value); $('chatInput').value=''; });
$('chatInput').addEventListener('keydown', e=>{ if(e.key === 'Enter'){ sendChat(e.target.value); e.target.value=''; } });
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
      tasks: d.tasks.map(t=>({ text:t[0], mins: Math.max(2, Math.round(t[1]*scale)), done:false }))
    }))
  };
  saveState(); renderPlan();
  toast('📅 برنامه‌ی ۷ روزه ساخته شد!');
});
function renderPlan(){
  const area = $('planArea');
  if(!state.plan){ area.innerHTML = '<div class="card empty-state"><div class="empty-emoji">🗓</div><h3>هنوز برنامه‌ای نداری</h3><p>سطح و زمان روزانه‌ت رو انتخاب کن و «ساخت برنامه» رو بزن.</p></div>'; return; }
  area.innerHTML = state.plan.days.map((d,di)=>
    '<div class="card day-card"><h3><span class="day-num">روز '+(di+1)+'</span> '+d.name+'</h3>'+
    d.tasks.map((t,ti)=>
      '<label class="task'+(t.done?' done':'')+'"><input type="checkbox" data-d="'+di+'" data-t="'+ti+'" '+(t.done?'checked':'')+'> <span>'+escapeHtml(t.text)+'</span><span class="mins">'+t.mins+' دقیقه</span></label>'
    ).join('')+'</div>'
  ).join('');
  area.querySelectorAll('input[type=checkbox]').forEach(cb=> cb.addEventListener('change', ()=>{
    state.plan.days[+cb.dataset.d].tasks[+cb.dataset.t].done = cb.checked;
    saveState();
    if(cb.checked) addXP(3);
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
  if($('setSpeechRate')) state.settings.speechRate = Number($('setSpeechRate').value) || 1;
  if($('setDailyGoal')) state.settings.dailyGoal = Math.max(10, Number($('setDailyGoal').value) || 100);
  saveState();
  $('settingsModal').hidden = true;
  if(typeof applyTheme === 'function') applyTheme();
  if(typeof renderProgress === 'function') renderProgress();
  renderBook();
  toast('💾 تنظیمات ذخیره شد');
});

/* ---------------- Init ---------------- */
renderTopStats();
renderBook();
renderCards();
renderChat();
renderPlan();
