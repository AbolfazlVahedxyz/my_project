/* Learn TOEFL app — vanilla JS, progress saved in localStorage. */
(function () {
  "use strict";
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const KEY = "learnToeflV1";
  let state = { vocabKnown: [], quizzes: {}, planDone: [], target: "100", testDate: "", writing: {}, speakingChecks: {} };
  try { state = Object.assign(state, JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { /* fresh start */ }
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };
  const esc = (t) => String(t).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  /* ---------- Navigation ---------- */
  function goto(tab) {
    $$(".tabs button").forEach((b) => b.classList.toggle("active", b.dataset.tab === tab));
    $$(".panel").forEach((p) => p.classList.toggle("active", p.id === "tab-" + tab));
    window.scrollTo({ top: 0, behavior: "smooth" });
  }
  $$(".tabs button").forEach((b) => b.addEventListener("click", () => goto(b.dataset.tab)));
  document.addEventListener("click", (e) => {
    const g = e.target.closest("[data-goto]");
    if (g) goto(g.dataset.goto);
  });

  /* ---------- Speech (TTS) ---------- */
  function speak(text, rate, onend) {
    if (!("speechSynthesis" in window)) { alert("Sorry — this browser has no text-to-speech voice. Try Chrome or Edge."); return; }
    window.speechSynthesis.cancel();
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "en-US"; u.rate = rate || 1;
    const voices = window.speechSynthesis.getVoices();
    const v = voices.find((x) => /^en[-_]US/i.test(x.lang)) || voices.find((x) => /^en/i.test(x.lang));
    if (v) u.voice = v;
    u.onend = onend || null;
    window.speechSynthesis.speak(u);
  }
  const stopSpeak = () => { if ("speechSynthesis" in window) window.speechSynthesis.cancel(); };
  if ("speechSynthesis" in window) window.speechSynthesis.getVoices();

  /* ---------- Timers ---------- */
  function makeTimer(el, seconds, doneLabel) {
    let remaining = seconds, int = null;
    const fmt = (s) => Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
    const render = () => { el.textContent = fmt(Math.max(0, remaining)); el.classList.toggle("danger", remaining <= 10 && remaining > 0); };
    render();
    return {
      start(cb) {
        this.stop();
        remaining = seconds; render();
        int = setInterval(() => { remaining--; render(); if (remaining <= 0) { this.stop(); el.textContent = doneLabel || "⏰ Time!"; if (cb) cb(); } }, 1000);
      },
      stop() { if (int) { clearInterval(int); int = null; } },
      reset() { this.stop(); remaining = seconds; el.classList.remove("danger"); render(); }
    };
  }

  /* ---------- Quiz rendering (shared: reading, listening, paraphrase) ---------- */
  function renderQuiz(container, item, idPrefix) {
    const wrap = document.createElement("div");
    wrap.className = "card";
    let html = "";
    if (item.tag) html += '<div class="tag">' + esc(item.tag) + "</div>";
    html += "<h2>" + esc(item.title || "") + "</h2>";
    if (item.body) html += '<div class="passage">' + item.body.map((p) => "<p>" + esc(p) + "</p>").join("") + "</div>";
    if (item.script) {
      html += '<div class="row"><button class="btn primary" data-act="play">▶ Play audio</button>' +
        '<button class="btn" data-act="stop">⏹ Stop</button>' +
        '<label style="margin:0">Speed <select data-act="rate" style="width:auto;display:inline-block"><option value="0.85">0.85× slow</option><option value="1" selected>1× normal</option><option value="1.15">1.15× fast</option></select></label></div>';
      html += '<label>Your notes (write while you listen)<textarea data-act="notes" placeholder="Main idea… key names/numbers… examples…"></textarea></label>';
    }
    item.questions.forEach((qn, qi) => {
      html += '<div class="q" data-q="' + qi + '"><p>' + (qi + 1) + ". " + esc(qn.q) + "</p>";
      qn.opts.forEach((o, oi) => {
        html += '<button class="opt" data-opt="' + oi + '">' + esc(String.fromCharCode(65 + oi)) + ". " + esc(o) + "</button>";
      });
      html += '<div class="why"></div></div>';
    });
    html += '<div class="score-line"></div>';
    if (item.script) {
      html += '<div class="row"><button class="btn" data-act="transcript">Show transcript</button></div>' +
        '<div class="transcript">' + item.script.map((p) => esc(p)).join("\n\n") + "</div>";
    }
    wrap.innerHTML = html;
    container.appendChild(wrap);

    let answered = new Set();
    wrap.addEventListener("click", (e) => {
      const opt = e.target.closest(".opt");
      if (opt && !opt.disabled) {
        const qEl = opt.closest(".q"), qi = +qEl.dataset.q, oi = +opt.dataset.opt;
        const qn = item.questions[qi], why = $(".why", qEl);
        $$(".opt", qEl).forEach((b) => { b.disabled = true; });
        const correct = oi === qn.a;
        opt.classList.add(correct ? "correct" : "wrong");
        if (!correct) $('.opt[data-opt="' + qn.a + '"]', qEl).classList.add("correct");
        why.textContent = (correct ? "✓ Correct. " : "✗ Not quite. ") + qn.why;
        why.classList.add("show");
        answered.add(qi);
        if (answered.size === item.questions.length) {
          let score = 0;
          $$(".q", wrap).forEach((el) => { if ($(".opt.correct", el) && !$(".opt.wrong", el)) score++; });
          $(".score-line", wrap).textContent = "Score: " + score + " / " + item.questions.length +
            (score === item.questions.length ? " — perfect! 🎉" : " — review the explanations above, then try again next week.");
          state.quizzes[idPrefix + item.id] = Math.max(state.quizzes[idPrefix + item.id] || 0, score);
          save(); refreshStats();
        }
        return;
      }
      const actBtn = e.target.closest("[data-act]");
      if (actBtn) {
        const act = actBtn.dataset.act;
        if (act === "play") {
          const rate = parseFloat($('[data-act="rate"]', wrap).value) || 1;
          speak(item.script.join("\n\n"), rate);
        } else if (act === "stop") stopSpeak();
        else if (act === "transcript") { $(".transcript", wrap).classList.toggle("show"); actBtn.textContent = $(".transcript", wrap).classList.contains("show") ? "Hide transcript" : "Show transcript"; }
      }
    });
    return wrap;
  }

  READING.forEach((r) => renderQuiz($("#readingList"), r, "r:"));
  LISTENING.forEach((l) => renderQuiz($("#listeningList"), l, "l:"));

  /* ---------- Speaking ---------- */
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  $("#speechSupport").innerHTML = SR
    ? "🎙️ <strong>Voice recognition available:</strong> press “Start speaking” and your words will be transcribed in the box below — great for checking fluency. (Chrome/Edge; needs microphone permission.)"
    : "💬 <strong>No voice recognition in this browser:</strong> use the timer and speak aloud anyway, noting your answer in the box. Try Chrome or Edge for live transcription.";

  SPEAKING.forEach((sp, idx) => {
    const card = document.createElement("div"); card.className = "card";
    let html = '<div class="tag">' + esc(sp.type) + "</div><h2>Prompt " + (idx + 1) + "</h2>";
    html += "<p><strong>" + esc(sp.prompt) + "</strong></p>";
    if (sp.read) html += '<details class="readbox" open><summary>📄 Reading (you have 45 seconds — the timer below is your prep time)</summary><p>' + esc(sp.read) + "</p></details>";
    if (sp.listen) {
      html += '<div class="row"><button class="btn primary" data-act="playlisten">▶ Listen to the student</button><button class="btn" data-act="stoplisten">⏹ Stop</button></div>';
      html += '<details class="readbox"><summary>Transcript (check after you answer)</summary><p>' + esc(sp.listen) + "</p></details>";
    }
    html += '<div class="row"><span>⏱ <span class="timer" data-role="prep">0:45</span></span>' +
      '<button class="btn" data-act="prep">Start 45s prep</button>' +
      '<span>🎤 <span class="timer" data-role="speak">1:00</span></span>' +
      '<button class="btn primary" data-act="speak">Start 60s speaking</button>' +
      (SR ? '<button class="btn good" data-act="mic">🎙 Start voice</button>' : "") +
      '<button class="btn warn" data-act="reset">Reset</button></div>';
    html += '<label>Notes &amp; transcript<textarea data-role="transcript" placeholder="Outline your points here during prep… your spoken words appear here too (if voice is on)."></textarea></label>';
    html += '<p class="muted small">💡 <strong>Structure:</strong> ' + esc(sp.tips) + "</p>";
    const checks = ["Clear position/opinion in the first sentence", "Two reasons or examples (not just one)", "Signposts used: firstly, furthermore, for example, in conclusion", "Used most of the time without long pauses", "Spoke aloud at natural speed (not reading)"] ;
    html += '<ul class="checklist">' + checks.map((c, ci) => '<li><label style="display:inline;font-weight:400"><input type="checkbox" data-check="' + ci + '"> ' + esc(c) + "</label></li>").join("") + "</ul>";
    card.innerHTML = html;
    $("#speakingList").appendChild(card);

    const prepTimer = makeTimer($('[data-role="prep"]', card), 45, "⏰ Prep over — speak!");
    const speakTimer = makeTimer($('[data-role="speak"]', card), 60, "⏰ Time!");
    let recog = null;
    const savedChecks = state.speakingChecks[sp.id] || [];
    $$("[data-check]", card).forEach((cb, ci) => {
      cb.checked = savedChecks.includes(ci);
      cb.addEventListener("change", () => {
        const cur = $$("[data-check]", card).filter((x) => x.checked).map((x) => +x.dataset.check);
        state.speakingChecks[sp.id] = cur; save();
      });
    });

    card.addEventListener("click", (e) => {
      const b = e.target.closest("[data-act]"); if (!b) return;
      const act = b.dataset.act;
      if (act === "prep") prepTimer.start();
      else if (act === "speak") speakTimer.start();
      else if (act === "reset") { prepTimer.reset(); speakTimer.reset(); if (recog) { try { recog.stop(); } catch (err) {} } }
      else if (act === "playlisten") speak(sp.listen, 1);
      else if (act === "stoplisten") stopSpeak();
      else if (act === "mic" && SR) {
        if (recog) { recog.stop(); return; }
        recog = new SR(); recog.lang = "en-US"; recog.interimResults = true; recog.continuous = true;
        const tx = $('[data-role="transcript"]', card);
        recog.onresult = (ev) => {
          let interim = "";
          for (let i = ev.resultIndex; i < ev.results.length; i++) {
            if (ev.results[i].isFinal) tx.value += ev.results[i][0].transcript + " ";
            else interim = ev.results[i][0].transcript;
          }
          tx.dataset.interim = interim;
        };
        recog.onend = () => { recog = null; b.textContent = "🎙 Start voice"; };
        recog.onerror = () => { recog = null; b.textContent = "🎙 Start voice"; };
        try { recog.start(); b.textContent = "⏹ Stop voice"; } catch (err) { recog = null; }
      }
    });
  });

  /* ---------- Writing ---------- */
  WRITING.forEach((wr, idx) => {
    const card = document.createElement("div"); card.className = "card";
    const mins = wr.type.includes("Integrated") ? 20 : 30;
    const target = wr.type.includes("Integrated") ? [150, 225] : [300, 9999];
    let html = '<div class="tag">' + esc(wr.type) + "</div><h2>Task " + (idx + 1) + "</h2>";
    html += "<p><strong>" + esc(wr.prompt) + "</strong></p>";
    if (wr.read) html += '<details class="readbox" open><summary>📄 Reading</summary><p>' + esc(wr.read) + "</p></details>";
    if (wr.listen) {
      html += '<div class="row"><button class="btn primary" data-act="playlisten">▶ Listen to the professor</button><button class="btn" data-act="stoplisten">⏹ Stop</button></div>';
      html += '<details class="readbox"><summary>Transcript (check after writing)</summary><p>' + esc(wr.listen) + "</p></details>";
    }
    html += '<div class="row"><span>⏱ <span class="timer" data-role="timer">' + mins + ":00</span></span>" +
      '<button class="btn" data-act="start">Start timer</button><button class="btn warn" data-act="reset">Reset</button>' +
      '<span class="wordcount" data-role="wc">0 words</span></div>';
    html += '<label>Your essay<textarea data-role="essay" style="min-height:220px" placeholder="Write here… your draft auto-saves in this browser."></textarea></label>';
    html += '<p class="muted small">💡 <strong>Structure:</strong> ' + esc(wr.tips) + "</p>";
    const checks = wr.type.includes("Integrated")
      ? ["Paraphrased the reading (didn't copy sentences)", "Lecture point 1 linked to the reading", "Lecture point 2 linked to the reading", "150–225 words", "Re-read for grammar and transitions"]
      : ["Thesis states my position clearly", "Each body paragraph: point → explanation → example", "Transitions link ideas (however, furthermore, for instance)", "Conclusion restates position in new words", "Re-read aloud once for grammar"];
    html += '<ul class="checklist">' + checks.map((c) => '<li><label style="display:inline;font-weight:400"><input type="checkbox"> ' + esc(c) + "</label></li>").join("") + "</ul>";
    card.innerHTML = html;
    $("#writingList").appendChild(card);

    const timer = makeTimer($('[data-role="timer"]', card), mins * 60, "⏰ Time! Stop and review with the checklist.");
    const essayBox = $('[data-role="essay"]', card);
    essayBox.value = state.writing[wr.id] || "";
    const wcEl = $('[data-role="wc"]', card);
    function updateWC() {
      const n = essayBox.value.trim() === "" ? 0 : essayBox.value.trim().split(/\s+/).length;
      wcEl.textContent = n + " words" + (target[1] < 9000 ? " (target " + target[0] + "–" + target[1] + ")" : " (aim 300+)");
      wcEl.classList.toggle("ok", n >= target[0]);
      state.writing[wr.id] = essayBox.value; save();
    }
    essayBox.addEventListener("input", updateWC); updateWC();
    card.addEventListener("click", (e) => {
      const b = e.target.closest("[data-act]"); if (!b) return;
      if (b.dataset.act === "start") timer.start();
      else if (b.dataset.act === "reset") timer.reset();
      else if (b.dataset.act === "playlisten") speak(wr.listen, 1);
      else if (b.dataset.act === "stoplisten") stopSpeak();
    });
  });

  /* ---------- Vocabulary flashcards ---------- */
  let order = VOCAB.map((_, i) => i), pos = 0;
  function renderCard() {
    const v = VOCAB[order[pos]];
    $("#fcWord").textContent = v.w; $("#fcWord2").textContent = v.w;
    $("#fcPos").textContent = v.p;
    $("#fcDef").textContent = v.d; $("#fcEx").textContent = "“" + v.e + "”";
    $("#flashcard").classList.remove("flipped");
    const known = state.vocabKnown.length;
    $("#fcStatus").textContent = "Card " + (pos + 1) + " of " + VOCAB.length + " · " + known + "/" + VOCAB.length + " marked known" + (state.vocabKnown.includes(v.w) ? " · ✓ you marked this known" : "");
    $("#fcBar").style.width = Math.round((known / VOCAB.length) * 100) + "%";
  }
  $("#flashcard").addEventListener("click", () => $("#flashcard").classList.toggle("flipped"));
  $("#flashcard").addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); $("#flashcard").classList.toggle("flipped"); } });
  $("#fcNext").addEventListener("click", () => { pos = (pos + 1) % order.length; renderCard(); });
  $("#fcPrev").addEventListener("click", () => { pos = (pos - 1 + order.length) % order.length; renderCard(); });
  $("#fcShuffle").addEventListener("click", () => {
    order = VOCAB.map((_, i) => i);
    for (let i = order.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [order[i], order[j]] = [order[j], order[i]]; }
    pos = 0; renderCard();
  });
  function mark(dir) {
    const w = VOCAB[order[pos]].w;
    state.vocabKnown = state.vocabKnown.filter((x) => x !== w);
    if (dir === "known") state.vocabKnown.push(w);
    save(); refreshStats(); renderCard();
    if (dir === "known") { pos = (pos + 1) % order.length; renderCard(); }
  }
  $("#fcKnow").addEventListener("click", () => mark("known"));
  $("#fcDont").addEventListener("click", () => mark("dont"));
  renderCard();

  /* ---------- Paraphrase + Summary ---------- */
  PARAPHRASE.forEach((p, i) => {
    const item = { id: "p" + i, title: "", body: null, questions: [{ q: "Original: “" + p.s + "” — Which sentence restates it with the same meaning?", opts: p.opts, a: p.a, why: p.why }] };
    renderQuiz($("#paraphraseList"), item, "pp:");
  });
  $("#summaryInstruction").textContent = SUMMARY_ORDER.instruction;
  let chosen = [];
  function renderSummary() {
    const pool = $("#summaryPool"); pool.innerHTML = "";
    // deterministic shuffled display: sort by hash of text
    const display = SUMMARY_ORDER.items.slice().sort((a, b) => (a.t.charCodeAt(0) * 7 + a.t.length) % 11 - ((b.t.charCodeAt(0) * 7 + b.t.length) % 11));
    display.forEach((it) => {
      const b = document.createElement("button");
      b.className = "sum-item" + (chosen.includes(it.key) ? " sum-chosen" : "");
      const n = chosen.indexOf(it.key);
      b.textContent = (n >= 0 ? n + 1 + ". " : "") + it.t;
      b.disabled = n >= 0;
      b.addEventListener("click", () => { chosen.push(it.key); renderSummary(); });
      pool.appendChild(b);
    });
  }
  renderSummary();
  $("#summaryCheck").addEventListener("click", () => {
    const ok = chosen.length === SUMMARY_ORDER.items.length && chosen.every((k, i) => k === i);
    $("#summaryResult").textContent = chosen.length < SUMMARY_ORDER.items.length
      ? "Pick all " + SUMMARY_ORDER.items.length + " sentences first (" + chosen.length + " picked)."
      : ok ? "✓ Perfect order — main idea first, then support. That's a real summary." : "✗ Not quite — aim: hook main idea → benefits (2) → condition/result. Reset and try again.";
    $("#summaryResult").style.color = ok ? "var(--good)" : "var(--bad)";
    if (ok) { state.quizzes["summary"] = 1; save(); refreshStats(); }
  });
  $("#summaryReset").addEventListener("click", () => { chosen = []; $("#summaryResult").textContent = ""; renderSummary(); });

  /* ---------- Study plan ---------- */
  const PLAN = [
    ["Week 1 — Diagnostic", "Take Model Test 1 (Barron's) or one timed mini-test in each app section. Write baseline scores in your error log. Try 10 flashcards a day from now on."],
    ["Week 2 — Reading", "Chapter 2 Reading strategies. Practice: main-idea questions, inference, and 'except' questions. Review every wrong answer the same day."],
    ["Week 3 — Listening", "Chapter 2 Listening strategies + note-taking system. One lecture + one conversation daily. Always notes first, answers second."],
    ["Week 4 — Speaking", "Chapter 2 Speaking strategies. One recorded/timed answer daily. Listen back and re-record your weakest attempt."],
    ["Week 5 — Writing", "Chapter 2 Writing strategies. Two timed essays this week (one independent, one integrated). Audit each with the checklist."],
    ["Week 6 — Academic Skills", "Chapter 3: paraphrasing, summarising, synthesising. These power integrated speaking/writing — drill paraphrase daily."],
    ["Week 7 — Full Model Tests", "One full timed Model Test (Barron's Tests 2–5). Score it (Chapter 6 method), log top 2 errors per section, drill those errors."],
    ["Week 8 — Final Tests & Rest", "One more full Model Test early in the week. Final days: vocabulary glossary only, confirm ID/documents, sleep well before test day."],
  ];
  const planList = $("#planList");
  PLAN.forEach((wk, i) => {
    const div = document.createElement("div"); div.className = "card plan-week";
    div.innerHTML = "<h3>" + esc(wk[0]) + '</h3><label style="font-weight:400"><input type="checkbox" data-plan="' + i + '" ' +
      (state.planDone.includes(i) ? "checked" : "") + "> " + esc(wk[1]) + "</label>";
    planList.appendChild(div);
  });
  planList.addEventListener("change", (e) => {
    const cb = e.target.closest("[data-plan]"); if (!cb) return;
    const i = +cb.dataset.plan;
    state.planDone = state.planDone.filter((x) => x !== i);
    if (cb.checked) state.planDone.push(i);
    save(); refreshPlan(); refreshStats();
  });
  function refreshPlan() {
    const pct = Math.round((state.planDone.length / PLAN.length) * 100);
    $("#planBar").style.width = pct + "%";
    $("#planPct").textContent = state.planDone.length + " of " + PLAN.length + " weeks done (" + pct + "%)" + (pct === 100 ? " — plan complete! 🎉" : "");
  }
  $("#planReset").addEventListener("click", () => {
    if (!confirm("Reset all plan progress?")) return;
    state.planDone = []; save();
    $$("[data-plan]").forEach((cb) => (cb.checked = false));
    refreshPlan(); refreshStats();
  });
  refreshPlan();

  /* ---------- Home stats / goal ---------- */
  const targetSel = $("#targetScore"), dateIn = $("#testDate");
  targetSel.value = state.target || "100";
  dateIn.value = state.testDate || "";
  targetSel.addEventListener("change", () => { state.target = targetSel.value; save(); updateDays(); });
  dateIn.addEventListener("change", () => { state.testDate = dateIn.value; save(); updateDays(); });
  function updateDays() {
    const el = $("#daysLeft");
    if (!state.testDate) { el.textContent = "Add a test date and we'll count down with you."; return; }
    const days = Math.ceil((new Date(state.testDate + "T00:00:00") - new Date(new Date().toDateString())) / 86400000);
    el.textContent = days > 0 ? "⏳ " + days + " day" + (days === 1 ? "" : "s") + " until your test — target " + (state.target || 100) + ". One session a day."
      : days === 0 ? "🎯 Your test is today — good luck!"
      : "That date has passed — pick your next test date.";
  }
  function refreshStats() {
    const scores = Object.values(state.quizzes);
    $("#statQuizzes").textContent = Object.keys(state.quizzes).length;
    $("#statScore").textContent = scores.length ? Math.max.apply(null, scores) + " pts best" : "–";
    $("#statVocab").textContent = state.vocabKnown.length + "/" + VOCAB.length;
    $("#statPlan").textContent = Math.round((state.planDone.length / PLAN.length) * 100) + "%";
    const doneR = READING.filter((r) => state.quizzes["r:" + r.id] !== undefined).length;
    $("#readingProgress").textContent = doneR + "/" + READING.length + " passages done";
    renderCard();
  }
  updateDays(); refreshStats();
})();
