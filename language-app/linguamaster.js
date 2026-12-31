/* ============================================================
   LinguaMaster web edition
   Offline-first dictionary, grammar, PDF reader, notes and progress.
   Adapted from the user's LinguaMaster GitHub project.
   ============================================================ */
(() => {
  'use strict';

  const el = id => document.getElementById(id);
  const esc = value => String(value == null ? '' : value).replace(/[&<>"']/g, c => ({
    '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'
  }[c]));
  const makeId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 8);
  const DAY = 86400000;
  const faDigits = value => String(value).replace(/\d/g, d => '۰۱۲۳۴۵۶۷۸۹'[+d]);
  const notify = message => {
    if (typeof toast === 'function') toast(message);
    else console.log(message);
  };

  if (typeof state === 'undefined') {
    console.error('LinguaMaster: app state was not initialised.');
    return;
  }

  /* ---------- Backward-compatible state ---------- */
  state.settings = Object.assign({
    online: false, theme: 'dark', speechRate: 1, dailyGoal: 100
  }, state.settings || {});
  state.activity = state.activity || {};
  state.notes = Array.isArray(state.notes) ? state.notes : [];
  state.library = Array.isArray(state.library) ? state.library : [];
  state.bookmarks = Array.isArray(state.bookmarks) ? state.bookmarks : [];
  state.lmTutor = Array.isArray(state.lmTutor) ? state.lmTutor : [];
  state.cards = Array.isArray(state.cards) ? state.cards : [];

  function persist() {
    try { saveState(); }
    catch (error) {
      notify('حجم داده‌های محلی زیاد شده؛ کتاب بزرگ رو دوباره باز کن یا بخشی رو پاک کن.');
      console.warn(error);
    }
  }

  /* ---------- Offline dictionary ---------- */
  const rawDictionary = window.LINGUA_DICTIONARY_DATA || { core: '', basic: '' };
  const coreEntries = new Map();
  const basicEntries = new Map();
  let dictionaryReady = false;

  const splitList = value => String(value || '').split(/[,;|]/).map(x => x.trim()).filter(Boolean);
  const normaliseWord = value => String(value || '')
    .replace(/^[^A-Za-z]+|[^A-Za-z'-]+$/g, '')
    .replace(/[’]/g, "'")
    .toLowerCase();

  function parseDictionary() {
    coreEntries.clear();
    basicEntries.clear();
    String(rawDictionary.core || '').split(/\r?\n/).forEach(line => {
      if (!line.trim() || line.startsWith('#')) return;
      const p = line.split('|');
      if (p.length < 5 || !p[0]) return;
      const word = normaliseWord(p[0]);
      coreEntries.set(word, {
        word: p[0], pos: p[1] || '', cefr: p[2] || '',
        en_def: p[3] || '', fa_def: p[4] || '',
        en_ex: p[5] || '', fa_ex: p[6] || '',
        syn: splitList(p[7]), ant: splitList(p[8]), family: splitList(p[9]),
        note: p[10] || '', ipa: '', source: 'core'
      });
    });
    String(rawDictionary.basic || '').split(/\r?\n/).forEach(line => {
      if (!line.trim() || line.startsWith('#')) return;
      const p = line.split('|');
      if (p.length < 3 || !p[0]) return;
      const word = normaliseWord(p[0]);
      basicEntries.set(word, {
        word: p[0], pos: p[1] || '', fa_def: p[2] || '', cefr: p[3] || '',
        en_def: '', en_ex: '', fa_ex: '', syn: [], ant: [], family: [],
        note: '', ipa: '', source: 'basic'
      });
    });
    dictionaryReady = coreEntries.size > 0;
  }
  parseDictionary();

  // A small IPA supplement; the rest can be pronounced with the browser TTS.
  const IPA = {
    hello:'/həˈloʊ/', water:'/ˈwɔːtər/', house:'/haʊs/', friend:'/frend/',
    book:'/bʊk/', school:'/skuːl/', food:'/fuːd/', day:'/deɪ/',
    family:'/ˈfæməli/', happy:'/ˈhæpi/', go:'/ɡoʊ/', eat:'/iːt/',
    drink:'/drɪŋk/', see:'/siː/', want:'/wɒnt/', like:'/laɪk/',
    journey:'/ˈdʒɜːni/', weather:'/ˈweðər/', market:'/ˈmɑːkɪt/',
    doctor:'/ˈdɒktər/', morning:'/ˈmɔːnɪŋ/', evening:'/ˈiːvnɪŋ/',
    important:'/ɪmˈpɔːrtənt/', beautiful:'/ˈbjuːtɪfl/', difficult:'/ˈdɪfɪkəlt/',
    achieve:'/əˈtʃiːv/', improve:'/ɪmˈpruːv/', environment:'/ɪnˈvaɪrənmənt/',
    opportunity:'/ˌɑːpərˈtuːnəti/', experience:'/ɪkˈspɪriəns/',
    knowledge:'/ˈnɑːlɪdʒ/', decision:'/dɪˈsɪʒən/', fox:'/fɒks/',
    bird:'/bɜːrd/', river:'/ˈrɪvər/', song:'/sɔːŋ/', practice:'/ˈpræktɪs/',
    forest:'/ˈfɒrɪst/', animal:'/ˈænɪml/', music:'/ˈmjuːzɪk/', joy:'/dʒɔɪ/'
  };

  const POS_FA = {
    n:'اسم', noun:'اسم', v:'فعل', verb:'فعل', adj:'صفت', adjective:'صفت',
    adv:'قید', adverb:'قید', prep:'حرف اضافه', preposition:'حرف اضافه',
    conj:'حرف ربط', conjunction:'حرف ربط', pron:'ضمیر', pronoun:'ضمیر',
    modal:'فعل وجهی', article:'حرف تعریف', det:'تعیین‌کننده', determiner:'تعیین‌کننده',
    interj:'عبارت تعجبی', interjection:'عبارت تعجبی', phrase:'عبارت'
  };
  const posFa = pos => POS_FA[String(pos || '').toLowerCase()] || pos || '—';

  const IRREGULAR_LEMMAS = {
    children:'child', men:'man', women:'woman', people:'person', mice:'mouse',
    geese:'goose', feet:'foot', teeth:'tooth', ran:'run', went:'go', saw:'see',
    wrote:'write', wrote:'write', taken:'take', gave:'give', made:'make',
    found:'find', left:'leave', knew:'know', grew:'grow', thought:'think',
    brought:'bring', bought:'buy', caught:'catch', taught:'teach', felt:'feel'
  };

  function lemmaCandidates(word) {
    const out = [];
    if (IRREGULAR_LEMMAS[word]) out.push(IRREGULAR_LEMMAS[word]);
    if (word.endsWith('ies') && word.length > 4) out.push(word.slice(0, -3) + 'y');
    if (word.endsWith('ing') && word.length > 5) {
      const base = word.slice(0, -3);
      out.push(base, base + 'e');
      if (/([b-df-hj-np-tv-z])\1$/.test(base)) out.push(base.slice(0, -1));
    }
    if (word.endsWith('ed') && word.length > 4) {
      const base = word.slice(0, -2);
      out.push(base, base + 'e');
      if (/([b-df-hj-np-tv-z])\1$/.test(base)) out.push(base.slice(0, -1));
    }
    if (word.endsWith('es') && word.length > 3) out.push(word.slice(0, -2), word.slice(0, -1));
    if (word.endsWith('s') && word.length > 3 && !word.endsWith('ss')) out.push(word.slice(0, -1));
    return [...new Set(out)];
  }

  function levenshtein(a, b) {
    if (a === b) return 0;
    if (!a.length) return b.length;
    if (!b.length) return a.length;
    let previous = Array.from({ length: b.length + 1 }, (_, i) => i);
    for (let i = 1; i <= a.length; i++) {
      const current = [i];
      for (let j = 1; j <= b.length; j++) {
        current[j] = Math.min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      }
      previous = current;
    }
    return previous[b.length];
  }

  function closestWord(word) {
    let best = '', distance = 3;
    const keys = [...coreEntries.keys(), ...basicEntries.keys()];
    for (const candidate of keys) {
      if (Math.abs(candidate.length - word.length) > 2 || candidate[0] !== word[0]) continue;
      const d = levenshtein(word, candidate);
      if (d < distance) { best = candidate; distance = d; }
    }
    return distance <= 2 ? best : '';
  }

  function lookup(rawWord) {
    const word = normaliseWord(rawWord);
    if (!word) return { word:'', known:false, fa_def:'', en_def:'', pos:'', cefr:'', syn:[], ant:[], family:[] };
    let entry = coreEntries.get(word) || basicEntries.get(word);
    let lemma = word;
    if (!entry) {
      for (const candidate of lemmaCandidates(word)) {
        const found = coreEntries.get(candidate) || basicEntries.get(candidate);
        if (found) { entry = found; lemma = candidate; break; }
      }
    }
    if (!entry) {
      return {
        word, known:false, lemma:word, fa_def:'', en_def:'', en_ex:'', fa_ex:'',
        pos:'', cefr:'', syn:[], ant:[], family:[], note:'', ipa:'',
        suggestion:closestWord(word)
      };
    }
    return {
      ...entry, known:true, word:entry.word || word, lemma,
      ipa: IPA[entry.word.toLowerCase()] || IPA[word] || entry.ipa || ''
    };
  }

  function reverseLookup(persian) {
    const query = String(persian || '').replace(/[؛،,.!?"'()\[\]{}]/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();
    if (!query) return [];
    const result = [];
    for (const entry of [...coreEntries.values(), ...basicEntries.values()]) {
      const meaning = String(entry.fa_def || '').replace(/[؛،,.!?"'()\[\]{}]/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();
      if (meaning && (meaning === query || meaning.includes(query) || query.includes(meaning))) {
        result.push(entry.word);
        if (result.length >= 4) break;
      }
    }
    return [...new Set(result)];
  }

  function dictionaryWords(text, limit = 100) {
    const words = String(text || '').match(/[A-Za-z]+(?:['’-][A-Za-z]+)*/g) || [];
    const seen = new Set();
    const result = [];
    for (const raw of words) {
      const word = normaliseWord(raw);
      if (!word || seen.has(word)) continue;
      const entry = lookup(word);
      if (entry.known && entry.fa_def) {
        seen.add(word);
        result.push([entry.word, entry.fa_def, entry.en_ex || '']);
        if (result.length >= limit) break;
      }
    }
    return result;
  }

  /* ---------- Rule-based grammar ---------- */
  const AUX = new Set(['am','is','are','was','were','be','been','being','have','has','had','do','does','did','will','would','shall','should','can','could','may','might','must']);
  const PRONOUNS = new Set(['i','you','he','she','it','we','they','this','that','these','those']);

  function analyzeSentence(sentence) {
    const text = String(sentence || '').trim();
    const words = text.match(/[A-Za-z]+(?:['’-][A-Za-z]+)*/g) || [];
    const lower = words.map(w => w.toLowerCase());
    const joined = ' ' + lower.join(' ') + ' ';
    const hints = [];
    const add = (title, explanation, example) => hints.push({ title, explanation, example });

    if (/\b(?:am|is|are)\s+[a-z]+ing\b/.test(joined)) {
      add('حال استمراری', 'فعل به همراه am/is/are و -ing یعنی کاری که الآن یا در همین بازه در حال انجام است.', 'She is reading a book.');
    }
    if (/\b(?:has|have|had)\s+(?:[a-z]+ed|gone|seen|done|been|written|eaten|taken)\b/.test(joined)) {
      add('حال کامل / گذشته کامل', 'have/has + شکل سوم فعل برای تجربه تا الآن یا نتیجه‌ی فعلی تا زمان دیگر به کار می‌ره.', 'I have finished my homework.');
    }
    if (/\b(?:am|is|are|was|were|be|been)\s+[a-z]+ed\b/.test(joined)) {
      add('مجهول', 'مفعول جمله به جای فاعل می‌شینه: be + شکل سوم فعل.', 'The book was written by her.');
    }
    if (/\b(?:if|unless)\b/.test(joined)) {
      add('شرطی', 'جمله‌ی if/unless شرط و نتیجه رو به هم وصل می‌کنه.', 'If it rains, we stay home.');
    }
    if (/\b(?:more|less|most|least|better|best|worse|worst)\b/.test(joined)) {
      add('مقایسه', 'more/less برای مقایسه‌ی دو چیز و most/least برای مقایسه‌ی چند چیز استفاده می‌شه.', 'This book is more interesting.');
    }
    if (/\b(?:can|could|may|might|must|shall|should|will|would)\b/.test(joined)) {
      add('فعل وجهی', 'بعد از فعل وجهی معمولاً شکل ساده‌ی فعل می‌آید: can + verb.', 'You should practice every day.');
    }
    if (/^(?:what|when|where|who|whom|whose|which|why|how)\b/.test(text.trim().toLowerCase()) || text.endsWith('?')) {
      add('سؤال', 'کلمه‌ی سؤالی یا ترتیب کمکی + فاعل + فعل، جمله رو سؤالی می‌کنه.', 'Where do you live?');
    }
    if (!hints.length) {
      const past = lower.some(w => /(?:ed)$/.test(w) || ['went','saw','ate','came','wrote','took'].includes(w));
      add(past ? 'گذشته‌ی ساده' : 'الگوی جمله', past ? 'فعل در زمان گذشته و معمولاً با -ed یا شکل نامنظم می‌آید.' : 'ترتیب معمول فاعل + فعل + مفعول/بقیه‌ی جمله.', past ? 'I visited my friend.' : 'I read a book.');
    }

    let verbIndex = lower.findIndex(w => AUX.has(w));
    if (verbIndex < 0) verbIndex = lower.findIndex(w => !['a','an','the','and','but','or','of','to','in','on','at','for','with'].includes(w));
    if (verbIndex < 0) verbIndex = 0;
    const subject = lower.slice(0, verbIndex).find(w => PRONOUNS.has(w)) || lower.slice(0, verbIndex).join(' ') || '—';
    const verbPhrase = lower.slice(verbIndex, verbIndex + 2).join(' ') || '—';
    const objectPhrase = lower.slice(verbIndex + 2).join(' ') || '—';
    const wordPos = words.map((word, i) => {
      const entry = lookup(word);
      let pos = posFa(entry.pos);
      if (pos === '—') {
        const w = lower[i];
        if (PRONOUNS.has(w)) pos = 'ضمیر';
        else if (w.endsWith('ing')) pos = 'فعل (ing)';
        else if (w.endsWith('ed')) pos = 'فعل گذشته';
        else if (['a','an','the'].includes(w)) pos = 'حرف تعریف';
        else if (['and','but','or'].includes(w)) pos = 'حرف ربط';
        else pos = 'کلمه';
      }
      return { word, pos };
    });
    return { text, hints, subject, verbPhrase, objectPhrase, wordPos };
  }

  /* ---------- Offline glossing and optional online translation ---------- */
  function glossText(text) {
    const tokens = String(text || '').match(/[A-Za-z]+(?:['’-][A-Za-z]+)*|[\u0600-\u06FF]+|[^\s]+/g) || [];
    return tokens.map(token => {
      if (/^[A-Za-z]+(?:['’-][A-Za-z]+)*$/.test(token)) {
        const entry = lookup(token);
        return {
          token, lemma:entry.lemma, fa:entry.fa_def || '', en_def:entry.en_def || '',
          known:entry.known, ipa:entry.ipa || '', cefr:entry.cefr || '', pos:entry.pos || ''
        };
      }
      if (/^[\u0600-\u06FF]+$/.test(token)) {
        const equivalents = reverseLookup(token);
        return { token, lemma:equivalents[0] || '', fa:'', en_def:equivalents.join('، '), known:equivalents.length > 0, ipa:'', cefr:'', pos:'' };
      }
      return { token, lemma:'', fa:'', en_def:'', known:false, punctuation:true, ipa:'', cefr:'', pos:'' };
    });
  }

  function offlineGlossString(glosses) {
    return glosses.filter(g => !g.punctuation && /[A-Za-z\u0600-\u06FF]/.test(g.token))
      .map(g => g.fa || g.en_def || '؟').join(' ');
  }

  const onlineCache = new Map();
  async function onlineTranslate(text, source, target) {
    const key = source + '|' + target + '|' + text;
    if (onlineCache.has(key)) return onlineCache.get(key);
    const url = 'https://api.mymemory.translated.net/get?q=' + encodeURIComponent(text) + '&langpair=' + source + '|' + target;
    const response = await fetch(url);
    const data = await response.json();
    const translated = data && data.responseData && data.responseData.translatedText;
    if (!translated) throw new Error('translation unavailable');
    onlineCache.set(key, translated);
    return translated;
  }

  async function translateLM(text) {
    const source = /[\u0600-\u06FF]/.test(text) ? 'fa' : 'en';
    const target = source === 'fa' ? 'en' : 'fa';
    const glosses = glossText(text);
    if (state.settings.online && text.trim()) {
      try {
        const translated = await onlineTranslate(text, source, target);
        return { text:translated, source:'online', glosses };
      } catch (error) {
        // Offline glossing remains available when the network is unavailable.
      }
    }
    return { text:offlineGlossString(glosses), source:'offline', glosses };
  }

  function glossTable(glosses, limit = 80) {
    const rows = glosses.filter(g => !g.punctuation && /[A-Za-z\u0600-\u06FF]/.test(g.token)).slice(0, limit);
    if (!rows.length) return '<p class="muted">کلمه‌ای برای ترجمه پیدا نشد.</p>';
    return '<div class="table-scroll"><table class="gloss-table"><thead><tr><th>کلمه</th><th>معنی / معادل</th><th>سطح</th></tr></thead><tbody>' +
      rows.map(g => '<tr><td dir="ltr">' + esc(g.token) + (g.lemma && g.lemma !== g.token.toLowerCase() ? ' <small>← ' + esc(g.lemma) + '</small>' : '') + '</td><td>' + esc(g.fa || g.en_def || 'ثبت نشده') + '</td><td>' + esc(g.cefr || '—') + '</td></tr>').join('') +
      '</tbody></table></div>';
  }

  /* ---------- Lessons ---------- */
  const savedLmBook = state.lmBook;
  const savedLibraryBook = savedLmBook && state.library.find(item => item.id === savedLmBook.id && Array.isArray(item.pages));
  let currentBook = null;
  if (savedLmBook && Array.isArray(savedLmBook.pages)) currentBook = savedLmBook;
  else if (savedLibraryBook) currentBook = { ...savedLibraryBook, ...savedLmBook, pages:savedLibraryBook.pages };
  let currentPage = currentBook ? Math.max(0, Math.min(currentBook.currentPage || 0, currentBook.pages.length - 1)) : 0;
  let pdfDoc = null;
  let pdfScale = 1;
  let lessonToken = 0;
  let pdfRenderToken = 0;
  let popupContext = '';

  function currentPageText() {
    if (currentBook && currentBook.pages && currentBook.pages[currentPage] != null) return currentBook.pages[currentPage] || '';
    return state.book && state.book.text ? state.book.text : '';
  }

  function sentenceContaining(text, word) {
    const source = String(text || '');
    if (!source) return '';
    const sentences = source.match(/[^.!?]+[.!?]+(?:\s+|$)|[^.!?]+$/g) || [source];
    const normalized = normaliseWord(word);
    return (sentences.find(s => s.toLowerCase().includes(normalized)) || source).trim();
  }

  function sentenceForWord(container, word) {
    return sentenceContaining(container ? container.textContent : '', word);
  }

  function wordLessonHTML(word, context = '') {
    const entry = lookup(word);
    const display = entry.word || word;
    const example = entry.en_ex || sentenceContaining(context, word);
    const meta = [posFa(entry.pos) !== '—' ? 'نقش: ' + posFa(entry.pos) : '', entry.cefr ? 'سطح: ' + entry.cefr : '', entry.ipa ? 'IPA: ' + entry.ipa : ''].filter(Boolean);
    let html = '<div class="lm-word-head" dir="ltr"><strong>' + esc(display) + '</strong>' + (entry.ipa ? ' <span>' + esc(entry.ipa) + '</span>' : '') + '</div>';
    if (meta.length) html += '<div class="lm-meta">' + esc(meta.join(' · ')) + '</div>';
    if (entry.known) {
      html += '<div class="lm-lesson-section"><h4>معنی فارسی</h4><p>' + esc(entry.fa_def || 'معنی ثبت نشده') + '</p></div>';
      if (entry.en_def) html += '<div class="lm-lesson-section" dir="ltr"><h4>English definition</h4><p>' + esc(entry.en_def) + '</p></div>';
      if (example) html += '<div class="lm-lesson-section" dir="ltr"><h4>Example</h4><p>' + esc(example) + '</p>' + (entry.fa_ex ? '<p class="muted">' + esc(entry.fa_ex) + '</p>' : '') + '</div>';
      if (entry.syn.length) html += '<div class="lm-lesson-section"><h4>مترادف</h4><p dir="ltr">' + esc(entry.syn.join('، ')) + '</p></div>';
      if (entry.ant.length) html += '<div class="lm-lesson-section"><h4>متضاد</h4><p dir="ltr">' + esc(entry.ant.join('، ')) + '</p></div>';
      if (entry.family.length) html += '<div class="lm-lesson-section"><h4>خانواده‌ی کلمه</h4><p dir="ltr">' + esc(entry.family.join('، ')) + '</p></div>';
      if (context) {
        const analysis = analyzeSentence(context);
        html += '<div class="lm-lesson-section"><h4>گرامر جمله‌ی کتاب</h4><p>' + esc(analysis.hints[0].title) + ': ' + esc(analysis.hints[0].explanation) + '</p></div>';
      }
      html += '<div class="lm-lesson-actions"><button class="btn primary" data-lm-save="' + esc(display) + '">💾 ذخیره در واژگان</button><button class="btn" data-lm-speak="' + esc(display) + '">🔊 تلفظ</button><button class="btn" data-lm-quiz="' + esc(display) + '">🎓 آزمون از این کلمه</button></div>';
    } else {
      html += '<div class="lm-unknown"><p>این کلمه در دیکشنری آفلاین ثبت نشده است.</p>' + (entry.suggestion ? '<p>شاید منظورت <button class="link-btn" data-lm-word="' + esc(entry.suggestion) + '">' + esc(entry.suggestion) + '</button> باشد.</p>' : '') + '<p class="muted">می‌تونی ترجمه‌ی آنلاین رو از تنظیمات فعال کنی یا این کلمه رو با یادداشت صفحه ذخیره کنی.</p></div>';
    }
    return html;
  }

  function showWordLesson(word, context = '') {
    popupContext = context || popupContext;
    const text = popupContext || currentPageText();
    state.lmContext = String(text || '').slice(0, 6000);
    persist();
    el('lmLesson').innerHTML = wordLessonHTML(word, popupContext);
  }

  function sentenceLessonHTML(sentence, translation, analysis, glosses) {
    const sourceLabel = translation.source === 'online' ? 'ترجمه‌ی روان آنلاین' : 'معنی کلمه‌به‌کلمه (آفلاین)';
    return '<div class="lm-sentence" dir="ltr">' + esc(sentence) + '</div>' +
      '<div class="lm-lesson-section"><h4>' + sourceLabel + '</h4><p>' + esc(translation.text || 'ترجمه در دسترس نیست') + '</p>' + (translation.source === 'offline' ? '<small class="muted">برای ترجمه‌ی روان جمله، ترجمه‌ی آنلاین رو در تنظیمات فعال کن.</small>' : '') + '</div>' +
      '<div class="lm-lesson-section"><h4>اجزای جمله</h4><p>فاعل: <bdi>' + esc(analysis.subject) + '</bdi> · فعل: <bdi>' + esc(analysis.verbPhrase) + '</bdi> · بقیه: <bdi>' + esc(analysis.objectPhrase) + '</bdi></p></div>' +
      '<div class="lm-lesson-section"><h4>نکات گرامر</h4>' + analysis.hints.map(h => '<div class="grammar-hint"><b>' + esc(h.title) + '</b><p>' + esc(h.explanation) + '</p><small dir="ltr">' + esc(h.example) + '</small></div>').join('') + '</div>' +
      '<div class="lm-lesson-section"><h4>کلمه‌به‌کلمه</h4>' + glossTable(glosses) + '</div>' +
      '<div class="lm-lesson-actions"><button class="btn" data-lm-speak="' + esc(sentence) + '">🔊 خواندن جمله</button><button class="btn primary" data-lm-page-quiz>🎓 آزمون از صفحه</button></div>';
  }

  async function showSentenceLesson(sentence) {
    if (!sentence || !sentence.trim()) return;
    const token = ++lessonToken;
    const analysis = analyzeSentence(sentence);
    const glosses = glossText(sentence);
    el('lmLesson').innerHTML = '<p class="muted">در حال آماده‌سازی درس جمله…</p>';
    state.lmContext = currentPageText().slice(0, 6000) || sentence.slice(0, 6000);
    persist();
    const translation = await translateLM(sentence);
    if (token !== lessonToken) return;
    el('lmLesson').innerHTML = sentenceLessonHTML(sentence, translation, analysis, glosses);
  }

  function decorateWordPopup(word) {
    const entry = lookup(word);
    if (!el('popupMeta')) return;
    const bits = [];
    if (entry.pos) bits.push(posFa(entry.pos));
    if (entry.cefr) bits.push('CEFR ' + entry.cefr);
    if (entry.ipa) bits.push(entry.ipa);
    if (entry.lemma && entry.lemma !== normaliseWord(word)) bits.push('ریشه: ' + entry.lemma);
    el('popupMeta').innerHTML = bits.length ? esc(bits.join(' · ')) : '';
    if (entry.en_ex && el('popupExample').hidden) {
      el('popupExample').textContent = entry.en_ex + (entry.fa_ex ? ' — ' + entry.fa_ex : '');
      el('popupExample').hidden = false;
    }
    return entry;
  }

  /* ---------- Clickable text rendering ---------- */
  function renderClickableText(container, text) {
    if (!container) return;
    const saved = new Set(state.cards.map(c => normaliseWord(c.word)));
    if (!String(text || '').trim()) {
      container.innerHTML = '<div class="empty-state"><div class="empty-emoji">🔍</div><h3>متن لایه‌ای روی این صفحه نیست</h3><p>تصویر صفحه هنوز قابل دیده شدن است؛ برای ویرایش/یادداشت از دکمه‌ی یادداشت استفاده کن.</p></div>';
      container.hidden = false;
      return;
    }
    const blocks = String(text).split(/\n\s*\n|\n/).map(x => x.trim()).filter(Boolean);
    container.innerHTML = blocks.map(block => '<p>' + block.split(/([A-Za-z]+(?:['’-][A-Za-z]+)*)/g).map(part => {
      if (/^[A-Za-z]+(?:['’-][A-Za-z]+)*$/.test(part)) {
        const word = normaliseWord(part);
        return '<span class="w' + (saved.has(word) ? ' saved' : '') + '" data-w="' + esc(part) + '">' + esc(part) + '</span>';
      }
      return esc(part);
    }).join('') + '</p>').join('');
    container.hidden = false;
    bindTextInteractions(container);
  }

  function bindTextInteractions(container) {
    if (!container || container.dataset.lmBound) return;
    container.dataset.lmBound = '1';
    container.addEventListener('click', event => {
      const word = event.target.closest('.w');
      if (!word) return;
      const paragraph = word.closest('p');
      popupContext = sentenceForWord(paragraph, word.dataset.w);
      showWordLesson(word.dataset.w, popupContext);
    });
    container.addEventListener('dblclick', event => {
      const word = event.target.closest('.w');
      if (!word) return;
      event.preventDefault();
      showSentenceLesson(sentenceForWord(word.closest('p'), word.dataset.w));
    });
    container.addEventListener('mouseup', () => {
      const selected = window.getSelection ? window.getSelection().toString().trim() : '';
      if (selected && el('lmTranslateInput')) el('lmTranslateInput').value = selected;
    });
  }

  /* ---------- PDF reader ---------- */
  const LM_SAMPLE_PAGES = [
    'Once upon a time, there was a little fox who lived near a big river. Every morning, the fox walked to the river to drink fresh water and to watch the birds.',
    'One sunny day, the fox saw a beautiful white bird singing on a tall tree. The bird song was so sweet that the fox stopped and listened for a long time.',
    'Hello, little bird, said the fox. Your song makes me happy. Can you teach me to sing? The bird laughed and said, Of course! But you must practice every day. Singing is not easy, but it is fun.',
    'So every morning, the fox and the bird practiced together. The fox was not a good singer at first, but day by day, his voice became stronger and more beautiful. After many weeks, all the animals in the forest came to listen to the fox. They were surprised and happy.'
  ];

  function updatePageLabel() {
    if (!el('lmPageLabel')) return;
    el('lmPageLabel').textContent = currentBook ? 'صفحه ' + faDigits(currentPage + 1) + ' از ' + faDigits(currentBook.pageCount || currentBook.pages.length) : 'بدون PDF';
    el('lmZoomLabel').textContent = faDigits(Math.round(pdfScale * 100)) + '٪';
  }

  function addLibraryBook(book) {
    const index = state.library.findIndex(item => item.id === book.id);
    // Keep extracted text for offline reading after a reload, but cap very
    // large books so localStorage remains usable. PDF binaries are never stored.
    const copy = { ...book };
    if (Array.isArray(copy.pages)) {
      let characters = 0;
      copy.pages = copy.pages.map(text => {
        if (characters > 400000) return '';
        characters += String(text || '').length;
        return text;
      });
    }
    if (index >= 0) state.library[index] = { ...state.library[index], ...copy, lastOpened:Date.now() };
    else state.library.unshift({ ...copy, lastOpened:Date.now() });
    state.lmBook = { ...book, pages:undefined };
    persist();
    renderLibrary();
  }

  async function renderPdfPage() {
    if (!currentBook) return;
    state.lmContext = String(currentBook.pages[currentPage] || '').slice(0, 6000);
    updatePageLabel();
    if (pdfDoc) {
      const token = ++pdfRenderToken;
      try {
        const page = await pdfDoc.getPage(currentPage + 1);
        if (token !== pdfRenderToken || !el('lmCanvas')) return;
        const viewport = page.getViewport({ scale:pdfScale });
        const canvas = el('lmCanvas');
        const ratio = window.devicePixelRatio || 1;
        canvas.width = Math.floor(viewport.width * ratio);
        canvas.height = Math.floor(viewport.height * ratio);
        canvas.style.width = Math.floor(viewport.width) + 'px';
        canvas.style.height = Math.floor(viewport.height) + 'px';
        const context = canvas.getContext('2d');
        context.setTransform(ratio, 0, 0, ratio, 0, 0);
        el('lmPdfViewer').hidden = false;
        el('lmPdfEmpty').hidden = true;
        await page.render({ canvasContext:context, viewport }).promise;
      } catch (error) {
        console.warn('PDF render failed', error);
        notify('رندر صفحه‌ی PDF ناموفق بود؛ متن استخراج‌شده همچنان در دسترسه.');
      }
    } else {
      el('lmPdfViewer').hidden = true;
      el('lmPdfEmpty').hidden = true;
    }
    renderClickableText(el('lmPdfText'), currentBook.pages[currentPage] || '');
  }

  async function openPdf(file) {
    if (!file) return;
    notify('در حال باز کردن PDF و استخراج متن…');
    try {
      if (!window.pdfjsLib) throw new Error('PDF reader is not loaded');
      window.pdfjsLib.GlobalWorkerOptions.workerSrc = 'vendor/pdf.worker.min.js';
      const data = await file.arrayBuffer();
      const document = await window.pdfjsLib.getDocument({ data }).promise;
      pdfDoc = document;
      pdfScale = 1;
      const pages = [];
      for (let number = 1; number <= document.numPages; number++) {
        const page = await document.getPage(number);
        const content = await page.getTextContent();
        let text = '';
        content.items.forEach(item => {
          text += item.str || '';
          text += item.hasEOL ? '\n' : ' ';
        });
        pages.push(text.replace(/[ \t]+/g, ' ').replace(/ *\n */g, '\n').trim());
        if (number % 5 === 0 || number === document.numPages) {
          el('lmPageLabel').textContent = 'استخراج ' + faDigits(number) + ' از ' + faDigits(document.numPages);
          await new Promise(resolve => setTimeout(resolve, 0));
        }
      }
      currentBook = {
        id:makeId(), title:file.name.replace(/\.pdf$/i, ''), type:'pdf', pages,
        pageCount:document.numPages, currentPage:0, addedAt:Date.now()
      };
      currentPage = 0;
      addLibraryBook(currentBook);
      el('lmDrop').hidden = true;
      el('lmPdfEmpty').hidden = true;
      await renderPdfPage();
      notify('✅ PDF «' + currentBook.title + '» باز شد (' + faDigits(document.numPages) + ' صفحه)');
    } catch (error) {
      console.error(error);
      notify('خطا در باز کردن PDF: ' + error.message);
    }
  }

  function openSample() {
    pdfDoc = null;
    currentBook = {
      id:'sample', title:'The Little Fox and the River', type:'sample', pages:LM_SAMPLE_PAGES,
      pageCount:LM_SAMPLE_PAGES.length, currentPage:0, addedAt:Date.now()
    };
    currentPage = 0;
    addLibraryBook(currentBook);
    el('lmDrop').hidden = true;
    el('lmPdfEmpty').hidden = true;
    renderPdfPage();
    showWordLesson('fox', LM_SAMPLE_PAGES[0]);
    notify('📖 صفحه‌ی نمونه‌ی LinguaMaster باز شد');
  }

  function goToPage(number) {
    if (!currentBook) return;
    currentPage = Math.max(0, Math.min(Number(number) || 0, currentBook.pages.length - 1));
    currentBook.currentPage = currentPage;
    const libraryEntry = state.library.find(item => item.id === currentBook.id);
    if (libraryEntry) {
      libraryEntry.currentPage = currentPage;
      if (!Array.isArray(libraryEntry.pages) && Array.isArray(currentBook.pages)) libraryEntry.pages = currentBook.pages;
    }
    state.lmBook = { ...currentBook, pages:undefined };
    persist();
    renderPdfPage();
  }

  function searchPdf() {
    if (!currentBook) { notify('اول یک PDF یا صفحه‌ی نمونه باز کن.'); return; }
    const query = el('lmSearch').value.trim().toLowerCase();
    if (!query) { el('lmSearchResults').textContent = ''; return; }
    const results = [];
    currentBook.pages.forEach((text, index) => {
      const at = text.toLowerCase().indexOf(query);
      if (at >= 0) results.push({ page:index, snippet:text.slice(Math.max(0, at - 45), at + query.length + 75) });
    });
    el('lmSearchResults').innerHTML = results.length
      ? results.slice(0, 20).map(result => '<button class="search-result" data-page="' + result.page + '">صفحه ' + faDigits(result.page + 1) + ': ' + esc(result.snippet) + '</button>').join('')
      : '<span class="muted">نتیجه‌ای پیدا نشد.</span>';
  }

  /* ---------- Library, bookmarks and notes ---------- */
  function renderLibrary() {
    if (!el('lmLibrary')) return;
    const books = state.library || [];
    const bookmarks = state.bookmarks || [];
    el('lmLibrary').innerHTML =
      '<div class="lm-library-list">' + (books.length ? books.map(book => '<button class="library-item" data-book="' + esc(book.id) + '"><b>' + esc(book.title) + '</b><small>' + (book.type === 'pdf' ? 'PDF' : 'متن') + ' · ' + faDigits(book.pageCount || (book.pages && book.pages.length) || 0) + ' صفحه</small></button>').join('') : '<p class="muted">هنوز کتابی در کتابخانه نیست.</p>') + '</div>' +
      '<h4>نشانک‌ها</h4><div class="lm-bookmarks">' + (bookmarks.length ? bookmarks.map(mark => '<button class="bookmark-item" data-mark-book="' + esc(mark.bookId) + '" data-mark-page="' + mark.page + '">🔖 ' + esc(mark.title) + ' · صفحه ' + faDigits(mark.page) + '</button>').join('') : '<p class="muted">نشانکی ذخیره نشده.</p>') + '</div>';
  }

  function openLibraryBook(id) {
    let book = state.library.find(item => item.id === id);
    if (id === 'sample') book = { ...currentBook, id:'sample', title:'The Little Fox and the River', type:'sample', pages:LM_SAMPLE_PAGES, pageCount:LM_SAMPLE_PAGES.length };
    if (!book) return false;
    if (id === currentBook?.id && pdfDoc) { goToPage(book.currentPage || 0); return true; }
    // The PDF binary is deliberately not put in localStorage. Extracted text is
    // enough to continue learning after a reload; choose the PDF again for canvas.
    const pages = id === 'sample' ? LM_SAMPLE_PAGES : (Array.isArray(book.pages) ? book.pages : (currentBook?.id === id && currentBook.pages ? currentBook.pages : []));
    if (!pages.length) {
      notify('برای رندر دوباره‌ی این PDF، فایلش رو از دکمه‌ی «باز کردن PDF» انتخاب کن.');
      return false;
    }
    pdfDoc = null;
    currentBook = { ...book, pages, pageCount:pages.length, currentPage:book.currentPage || 0 };
    currentPage = currentBook.currentPage;
    state.lmBook = { ...currentBook, pages:undefined };
    persist();
    el('lmDrop').hidden = true;
    el('lmPdfEmpty').hidden = true;
    renderPdfPage();
    return true;
  }

  function renderNotes() {
    if (!el('lmNotes')) return;
    el('lmNotes').innerHTML = state.notes.length
      ? state.notes.map(note => '<div class="note-item"><p>' + esc(note.text) + '</p><small>' + esc(note.bookTitle || 'یادداشت') + (note.page ? ' · صفحه ' + faDigits(note.page) : '') + '</small><button class="link-btn" data-note-delete="' + esc(note.id) + '">حذف</button></div>').join('')
      : '<p class="muted">هنوز یادداشتی نداری.</p>';
  }

  function openNoteEditor() {
    if (!currentBook) { notify('اول یک صفحه یا PDF باز کن.'); return; }
    el('noteContext').textContent = currentBook.title + ' · صفحه ' + faDigits(currentPage + 1);
    el('noteText').value = '';
    el('noteModal').hidden = false;
    setTimeout(() => el('noteText').focus(), 50);
  }

  /* ---------- Progress dashboard ---------- */
  function renderProgress() {
    if (!el('progressLevel')) return;
    const level = Math.floor((state.xp || 0) / 500) + 1;
    const goal = Math.max(10, Number(state.settings.dailyGoal) || 100);
    const today = new Date().toDateString();
    const todayXp = (state.activity && state.activity[today]) || 0;
    const due = state.cards.filter(card => (card.due || 0) <= Date.now()).length;
    el('progressLevel').textContent = faDigits(level);
    el('progressXp').textContent = faDigits(state.xp || 0);
    el('progressStreak').textContent = faDigits(state.streak || 0);
    el('progressDue').textContent = faDigits(due);
    el('goalInput').value = goal;
    const percent = Math.min(100, Math.round(todayXp / goal * 100));
    el('goalBar').style.width = percent + '%';
    el('goalText').textContent = faDigits(todayXp) + ' از ' + faDigits(goal) + ' XP امروز · ' + faDigits(percent) + '٪';

    const days = [];
    for (let i = 6; i >= 0; i--) {
      const date = new Date(Date.now() - i * DAY);
      days.push({ date, key:date.toDateString(), xp:(state.activity && state.activity[date.toDateString()]) || 0 });
    }
    const max = Math.max(goal, ...days.map(d => d.xp), 1);
    el('activityChart').innerHTML = days.map(day => '<div class="activity-day"><div class="activity-bar-wrap"><div class="activity-bar' + (day.key === today ? ' today' : '') + '" style="height:' + Math.max(4, Math.round(day.xp / max * 120)) + 'px" title="' + esc(day.xp + ' XP') + '"></div></div><span>' + faDigits(day.xp) + '</span><small>' + esc(day.date.toLocaleDateString('fa-IR', { weekday:'short' })) + '</small></div>').join('');

    const counts = { new:0, learning:0, known:0 };
    state.cards.forEach(card => {
      const status = card.status || ((card.reps >= 3 && card.interval >= 21) ? 'known' : card.reps || card.lapses ? 'learning' : 'new');
      counts[status] = (counts[status] || 0) + 1;
    });
    el('vocabStatus').innerHTML = [
      ['new','جدید'], ['learning','در حال یادگیری'], ['known','معروف'], ['total','کل واژگان']
    ].map(([key, label]) => '<div class="card stat"><span class="stat-num">' + faDigits(key === 'total' ? state.cards.length : counts[key]) + '</span><span class="stat-label">' + label + '</span></div>').join('');
  }

  /* ---------- Offline tutor grounded in the open page ---------- */
  function lmOfflineReply(question) {
    const text = currentPageText() || state.book?.text || '';
    const q = String(question || '').trim();
    if (!text) return 'برای استفاده‌ی آفلاین از معلم صفحه، اول یک PDF یا صفحه‌ی نمونه باز کن. دیکشنری هم بدون اینترنت کار می‌کنه.';
    const lower = q.toLowerCase();
    if (/آزمون|quiz|test/.test(lower)) {
      const words = dictionaryWords(text, 12);
      return words.length >= 4 ? 'از ' + words.length + ' کلمه‌ی این صفحه می‌تونم آزمون بسازم. دکمه‌ی «🎓 درس از این صفحه» رو بزن.' : 'کلمات شناخته‌شده‌ی کافی روی این صفحه نیست؛ صفحه‌ی دیگری رو امتحان کن.';
    }
    if (/گرامر|grammar/.test(lower)) {
      const sentence = (text.match(/[^.!?]+[.!?]+|[^.!?]+$/) || [text])[0].trim();
      const analysis = analyzeSentence(sentence);
      return 'جمله: «' + sentence + '»\n' + analysis.hints.map(h => '• ' + h.title + ': ' + h.explanation + ' (' + h.example + ')').join('\n');
    }
    if (/معنی|meaning|translate|ترجمه|define/.test(lower)) {
      const quoted = q.match(/["«“]([^"»”]+)["»”]/);
      const candidate = quoted ? quoted[1] : (q.match(/[A-Za-z]+(?:['’-][A-Za-z]+)*/) || [''])[0];
      if (candidate) {
        const entry = lookup(candidate);
        if (entry.known) return '«' + entry.word + '» ' + (entry.fa_def || '') + (entry.en_ex ? '\nمثال: ' + entry.en_ex : '') + (entry.ipa ? '\nIPA: ' + entry.ipa : '');
        return '«' + candidate + '» در دیکشنری آفلاین نیست.' + (entry.suggestion ? ' شاید «' + entry.suggestion + '» باشی.' : '');
      }
    }
    const queryWords = (q.match(/[A-Za-z]+/g) || []).map(x => x.toLowerCase()).filter(x => x.length > 2);
    const sentences = text.match(/[^.!?]+[.!?]+|[^.!?]+$/g) || [text];
    const relevant = sentences.filter(sentence => queryWords.some(word => sentence.toLowerCase().includes(word))).slice(0, 2);
    const selected = relevant.length ? relevant : sentences.slice(0, 2);
    return 'از صفحه‌ی باز:\n' + selected.map(s => '• ' + s.trim()).join('\n') + '\n\nمی‌تونی روی هر کلمه کلیک کنی یا «گرامر» و «معنی …» بپرسی.';
  }

  function renderLmTutor() {
    if (!el('lmTutorOutput')) return;
    el('lmTutorOutput').innerHTML = state.lmTutor.length
      ? state.lmTutor.slice(-8).map(item => '<div class="lm-tutor-message ' + (item.role === 'user' ? 'user' : 'ai') + '"><b>' + (item.role === 'user' ? 'تو:' : 'معلم:') + '</b> ' + esc(item.text) + '</div>').join('')
      : '<span class="muted">هنوز سؤالی نپرسیدی.</span>';
  }

  function askLmTutor() {
    const input = el('lmTutorInput');
    const question = input.value.trim();
    if (!question) return;
    const answer = lmOfflineReply(question);
    state.lmTutor.push({ role:'user', text:question }, { role:'ai', text:answer });
    input.value = '';
    persist();
    renderLmTutor();
  }

  /* ---------- Theme and global UI hooks ---------- */
  function applyTheme() {
    const theme = state.settings.theme || 'dark';
    document.body.dataset.theme = theme;
    if (el('themeBtn')) el('themeBtn').textContent = theme === 'light' ? '☀️' : theme === 'sepia' ? '🕯️' : '🌙';
    if (el('setTheme')) el('setTheme').value = theme;
  }

  function activateTab(name) {
    document.querySelectorAll('.tab').forEach(button => button.classList.toggle('active', button.dataset.tab === name));
    document.querySelectorAll('.panel').forEach(panel => panel.classList.toggle('active', panel.id === 'tab-' + name));
    if (name === 'progress') renderProgress();
    if (name === 'lm') { renderLibrary(); renderNotes(); renderLmTutor(); }
  }

  /* ---------- Event wiring ---------- */
  el('pdfFile').addEventListener('change', event => {
    const file = event.target.files[0];
    openPdf(file);
    event.target.value = '';
  });
  el('lmSampleBtn').addEventListener('click', openSample);
  el('lmDrop').addEventListener('dragover', event => { event.preventDefault(); el('lmDrop').classList.add('dragging'); });
  el('lmDrop').addEventListener('dragleave', () => el('lmDrop').classList.remove('dragging'));
  el('lmDrop').addEventListener('drop', event => {
    event.preventDefault();
    el('lmDrop').classList.remove('dragging');
    const file = event.dataTransfer.files[0];
    if (file && /\.pdf$/i.test(file.name)) openPdf(file);
    else notify('فقط فایل PDF رو رها کن.');
  });
  el('lmDrop').addEventListener('click', () => el('pdfFile').click());
  document.addEventListener('dragover', event => {
    if (event.dataTransfer && Array.from(event.dataTransfer.types || []).includes('Files')) event.preventDefault();
  });
  document.addEventListener('drop', event => {
    if (event.defaultPrevented) return;
    const file = event.dataTransfer && event.dataTransfer.files[0];
    if (file && /\.pdf$/i.test(file.name)) {
      event.preventDefault();
      openPdf(file);
    }
  });
  el('lmZoomIn').addEventListener('click', () => { pdfScale = Math.min(3, pdfScale + 0.2); renderPdfPage(); });
  el('lmZoomOut').addEventListener('click', () => { pdfScale = Math.max(0.5, pdfScale - 0.2); renderPdfPage(); });
  el('lmPrevPage').addEventListener('click', () => goToPage(currentPage - 1));
  el('lmNextPage').addEventListener('click', () => goToPage(currentPage + 1));
  el('lmBookmark').addEventListener('click', () => {
    if (!currentBook) { notify('اول یک صفحه باز کن.'); return; }
    if (state.bookmarks.some(mark => mark.bookId === currentBook.id && mark.page === currentPage + 1)) { notify('این صفحه قبلاً نشانک شده.'); return; }
    state.bookmarks.push({ id:makeId(), bookId:currentBook.id, title:currentBook.title, page:currentPage + 1, createdAt:Date.now() });
    persist(); renderLibrary(); notify('🔖 نشانک ذخیره شد');
  });
  el('lmSearchBtn').addEventListener('click', searchPdf);
  el('lmSearch').addEventListener('keydown', event => { if (event.key === 'Enter') searchPdf(); });
  el('lmSearchResults').addEventListener('click', event => {
    const button = event.target.closest('[data-page]');
    if (button) goToPage(Number(button.dataset.page));
  });
  el('lmLibrary').addEventListener('click', event => {
    const book = event.target.closest('[data-book]');
    const mark = event.target.closest('[data-mark-book]');
    if (book) openLibraryBook(book.dataset.book);
    if (mark) {
      const opened = openLibraryBook(mark.dataset.markBook);
      if (opened) setTimeout(() => goToPage(Number(mark.dataset.markPage) - 1), 30);
    }
  });
  el('lmNotes').addEventListener('click', event => {
    const button = event.target.closest('[data-note-delete]');
    if (!button) return;
    state.notes = state.notes.filter(note => note.id !== button.dataset.noteDelete);
    persist(); renderNotes();
  });
  el('lmAddNote').addEventListener('click', openNoteEditor);
  el('closeNoteBtn').addEventListener('click', () => { el('noteModal').hidden = true; });
  el('saveNoteBtn').addEventListener('click', () => {
    const text = el('noteText').value.trim();
    if (!text || !currentBook) return;
    state.notes.unshift({ id:makeId(), text, bookId:currentBook.id, bookTitle:currentBook.title, page:currentPage + 1, createdAt:Date.now() });
    persist(); renderNotes(); el('noteModal').hidden = true; notify('📝 یادداشت ذخیره شد');
  });
  el('lmTranslateBtn').addEventListener('click', async () => {
    const text = el('lmTranslateInput').value.trim();
    if (!text) { notify('متن رو وارد کن.'); return; }
    el('lmTranslateOutput').innerHTML = '<p class="muted">در حال ترجمه…</p>';
    const result = await translateLM(text);
    el('lmTranslateOutput').innerHTML = '<div class="lm-translation-result"><b>' + (result.source === 'online' ? 'ترجمه‌ی روان آنلاین' : 'معنی کلمه‌به‌کلمه آفلاین') + ':</b><p dir="' + (result.source === 'online' && /[\u0600-\u06FF]/.test(text) ? 'rtl' : 'ltr') + '">' + esc(result.text) + '</p>' + glossTable(result.glosses) + '</div>';
  });
  el('lmSpeakSelection').addEventListener('click', () => {
    const selection = (window.getSelection ? window.getSelection().toString().trim() : '') || el('lmTranslateInput').value.trim();
    if (selection && typeof speak === 'function') speak(selection);
    else notify('اول متن رو انتخاب یا وارد کن.');
  });
  el('lmLessonBtn').addEventListener('click', () => {
    const words = dictionaryWords(currentPageText(), 16);
    if (words.length < 4) { notify('کلمات شناخته‌شده‌ی کافی روی این صفحه نیست؛ یک صفحه‌ی دیگر رو باز کن.'); return; }
    if (typeof startLesson === 'function') {
      activateTab('lessons');
      startLesson(words, 'LinguaMaster · ' + (currentBook?.title || 'صفحه‌ی باز'));
    }
  });
  el('lmLesson').addEventListener('click', event => {
    const save = event.target.closest('[data-lm-save]');
    const speakButton = event.target.closest('[data-lm-speak]');
    const word = event.target.closest('[data-lm-word]');
    const quiz = event.target.closest('[data-lm-quiz]');
    const pageQuiz = event.target.closest('[data-lm-page-quiz]');
    if (save) {
      const entry = lookup(save.dataset.lmSave);
      if (!entry.fa_def) { notify('برای این کلمه معنی آفلاین وجود ندارد.'); return; }
      addCard(entry.word, entry.fa_def, entry.en_ex || popupContext || '');
      addXP(5); renderCards(); notify('💾 کلمه به واژگان اضافه شد');
    }
    if (speakButton && typeof speak === 'function') speak(speakButton.dataset.lmSpeak);
    if (word) showWordLesson(word.dataset.lmWord, popupContext);
    if (quiz) {
      const entry = lookup(quiz.dataset.lmQuiz);
      const words = dictionaryWords((entry.en_ex || '') + ' ' + currentPageText(), 12);
      if (words.length >= 4 && typeof startLesson === 'function') { activateTab('lessons'); startLesson(words, 'تمرین «' + entry.word + '»'); }
      else notify('برای ساخت آزمون به حداقل ۴ کلمه‌ی شناخته‌شده نیاز هست.');
    }
    if (pageQuiz) el('lmLessonBtn').click();
  });
  el('lmTutorSend').addEventListener('click', askLmTutor);
  el('lmTutorInput').addEventListener('keydown', event => { if (event.key === 'Enter') askLmTutor(); });
  el('themeBtn').addEventListener('click', () => {
    const themes = ['dark', 'light', 'sepia'];
    state.settings.theme = themes[(themes.indexOf(state.settings.theme) + 1) % themes.length];
    persist(); applyTheme(); notify('پوسته عوض شد: ' + state.settings.theme);
  });
  el('saveGoalBtn').addEventListener('click', () => {
    state.settings.dailyGoal = Math.max(10, Number(el('goalInput').value) || 100);
    persist(); renderProgress(); notify('🎯 هدف روزانه ذخیره شد');
  });
  el('setSpeechRate').addEventListener('input', event => {
    el('speechRateLabel').textContent = faDigits(Number(event.target.value).toFixed(1)) + '×';
  });
  document.querySelectorAll('.tab').forEach(button => button.addEventListener('click', () => {
    if (button.dataset.tab === 'progress') renderProgress();
    if (button.dataset.tab === 'lm') { renderLibrary(); renderNotes(); renderLmTutor(); }
  }));

  // Existing EPUB/TXT reader gets sentence lessons on double-click too.
  const bookArea = el('bookArea');
  if (bookArea) {
    bookArea.addEventListener('dblclick', event => {
      const word = event.target.closest('.w');
      if (!word) return;
      event.preventDefault();
      showSentenceLesson(sentenceForWord(word.closest('p'), word.dataset.w));
      activateTab('lm');
    });
  }
  if (el('popupLesson')) el('popupLesson').addEventListener('click', () => {
    if (!popupWord) return;
    const paragraph = [...document.querySelectorAll('#bookArea .w')].find(item => item.dataset.w === popupWord);
    const context = paragraph ? sentenceForWord(paragraph.closest('p'), popupWord) : currentPageText();
    showWordLesson(popupWord, context);
    el('wordPopup').hidden = true;
    activateTab('lm');
  });

  // Expose hooks used by app.js (classic scripts share the window object).
  window.decorateWordPopup = decorateWordPopup;
  window.applyTheme = applyTheme;
  window.renderProgress = renderProgress;
  window.lmOfflineReply = lmOfflineReply;

  /* ---------- Init ---------- */
  applyTheme();
  renderProgress();
  renderLibrary();
  renderNotes();
  renderLmTutor();
  updatePageLabel();
  if (currentBook) {
    el('lmDrop').hidden = true;
    el('lmPdfEmpty').hidden = true;
    renderPdfPage();
  }
  if (el('setSpeechRate')) el('speechRateLabel').textContent = faDigits(Number(state.settings.speechRate || 1).toFixed(1)) + '×';
})();
