"""Side panels: lesson, tutor, translator, vocabulary, review, stats, notes, settings."""
from __future__ import annotations

import csv
import html
import re
from datetime import date, timedelta

from PySide6.QtCore import QTimer, Qt, Signal
from PySide6.QtGui import QColor, QFont, QLinearGradient, QPainter, QPainterPath, QPen
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPlainTextEdit,
    QProgressBar,
    QPushButton,
    QScrollArea,
    QSlider,
    QSpinBox,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextBrowser,
    QToolTip,
    QVBoxLayout,
    QWidget,
)

from ..core.lesson import Lesson
from ..core.quiz import TestSession, build_test_items

# ---------------------------------------------------------------------------
# PyQt-Fluent-Widgets (qfluentwidgets) integration — the real library,
# copied in as a dependency (requirements.txt), used where its Fluent
# components beat our hand-rolled ones: PrimaryPushButton/PushButton
# for primary/secondary actions, ComboBox/SpinBox/CheckBox/CardWidget
# and ProgressRing.  Everything is guarded: without the package the
# app falls back to plain Qt widgets + our QSS design system, so it
# still runs (and stays fast) on a machine where pip hasn't run yet.
# Coloured semantic buttons (danger/grade/option) deliberately stay
# plain QPushButton — the Fluent button paints its own colours and
# would swallow the rose/amber/violet grade scale.
# ---------------------------------------------------------------------------
try:
    from qfluentwidgets import CardWidget as _FluentCard
    from qfluentwidgets import CheckBox as _FluentCheck
    from qfluentwidgets import ComboBox as _FluentCombo
    from qfluentwidgets import PrimaryPushButton as _FluentPrimary
    from qfluentwidgets import ProgressRing as _FluentRing
    from qfluentwidgets import PushButton as _FluentButton
    from qfluentwidgets import SpinBox as _FluentSpin

    HAVE_FLUENT = True
except Exception:  # ImportError or a broken/partial install
    _FluentCard = _FluentCheck = _FluentCombo = None
    _FluentPrimary = _FluentRing = _FluentButton = _FluentSpin = None
    HAVE_FLUENT = False


def _btn(text, cls=""):
    # Fluent components for the two workhorse styles; semantic
    # colours (option/danger/g0/g3/g4/g5) stay Qt + QSS (see above).
    if HAVE_FLUENT and cls == "":
        b = _FluentPrimary(text)
    elif HAVE_FLUENT and cls == "secondary":
        b = _FluentButton(text)
    else:
        b = QPushButton(text)
    if cls:
        b.setProperty("class", cls)
        b.setObjectName(cls)
    return b


def _combo():
    return _FluentCombo() if HAVE_FLUENT else QComboBox()


def _spinbox():
    return _FluentSpin() if HAVE_FLUENT else QSpinBox()


def _checkbox(text):
    return _FluentCheck(text) if HAVE_FLUENT else QCheckBox(text)


def _card_frame(parent=None):
    """Chart/settings card: Fluent CardWidget when available."""
    if HAVE_FLUENT:
        card = _FluentCard(parent)
        try:
            card.setBorderRadius(16)
        except Exception:
            pass
        return card
    frame = QFrame(parent)
    frame.setProperty("class", "card")
    frame.setObjectName("card")
    return frame


def _label(text, word_wrap=True):
    lb = QLabel(text)
    lb.setWordWrap(word_wrap)
    return lb


def _styled_label(text, cls, word_wrap=True):
    lb = QLabel(text)
    lb.setWordWrap(word_wrap)
    lb.setProperty("class", cls)
    lb.setObjectName(cls)
    return lb


# ---------------------------------------------------------------------------
# Lesson panel
# ---------------------------------------------------------------------------
# ---------------------------------------------------------------------------
# Bidi-safe rich text: mixed EN/FA in one paragraph renders scrambled
# (lines reversed, quotes/slashes flipping to the wrong end — the
# tutor-chat disaster in the user screenshot).  Each line becomes its
# own paragraph whose direction follows the dominant script, and runs
# of the other script are wrapped in explicit dir= spans.
# ---------------------------------------------------------------------------
_FA_CHAR = re.compile(r"[\u0600-\u06FF\u0750-\u077F\uFB50-\uFDFD\uFE70-\uFEFF]")
_LATIN_CHAR = re.compile(r"[A-Za-z0-9]")


def _script_runs(text: str) -> list[tuple[str, bool]]:
    runs: list[tuple[str, bool]] = []
    cur = ""
    cur_fa: bool | None = None
    for ch in text:
        fa = bool(_FA_CHAR.match(ch))
        if cur_fa is None or fa == cur_fa:
            cur += ch
            cur_fa = fa
        else:
            runs.append((cur, cur_fa))
            cur, cur_fa = ch, fa
    if cur:
        runs.append((cur, bool(cur_fa)))
    return runs


def dominant_dir(text: str) -> str:
    fa = sum(len(c) for c, f in _script_runs(text or "") if f)
    other = sum(len(c) for c, f in _script_runs(text or "")
                if not f and _LATIN_CHAR.search(c))
    return "rtl" if fa > 0 and fa >= other else "ltr"


def rich_lines_html(text: str) -> str:
    out: list[str] = []
    for line in (text or "").split("\n"):
        if not line.strip():
            out.append("<p></p>")
            continue
        rtl = dominant_dir(line) == "rtl"
        parts: list[str] = []
        for chunk, is_fa in _script_runs(line):
            esc = html.escape(chunk)
            if rtl and not is_fa and _LATIN_CHAR.search(chunk):
                parts.append(f'<span dir="ltr">{esc}</span>')
            elif not rtl and is_fa:
                parts.append(f'<span dir="rtl">{esc}</span>')
            else:
                parts.append(esc)
        out.append(f'<p dir="{"rtl" if rtl else "ltr"}">' + "".join(parts) + "</p>")
    return "".join(out)


class LessonPanel(QWidget):
    saveWord = Signal(str)          # status: "learning"
    speakText = Signal(str)
    lookupWord = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.lesson: Lesson | None = None
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)
        self.title = _styled_label("هنوز چیزی انتخاب نشده است", "titleWord")
        self.meta = QLabel("روی یک کلمه کلیک کنید یا روی یک جمله دابل‌کلیک کنید تا درس همان‌جا باز شود.")
        self.meta.setProperty("class", "hintMuted")
        self.meta.setObjectName("hintMuted")
        self.meta.setWordWrap(True)
        layout.addWidget(self.title)
        layout.addWidget(self.meta)

        row = QHBoxLayout()
        # Only the two actions that earn their space: save to SRS,
        # listen.  (The «می‌دانم» button was removed at the user's
        # request; copy-lesson duplicated selecting the text;
        # highlight still lives on the Ctrl+H menu action.)
        self._save_btn = _btn("ذخیره در واژگان")
        self._speak_btn = _btn("گفتن", "secondary")
        for b in (self._save_btn, self._speak_btn):
            b.setEnabled(False)
            row.addWidget(b)
        layout.addLayout(row)
        self._save_btn.clicked.connect(lambda: self.saveWord.emit("learning"))
        self._speak_btn.clicked.connect(self._speak)

        self.tabs = QTabWidget()
        self.body = QTextBrowser()
        self.body.setOpenExternalLinks(False)
        self.gloss = QTableWidget(0, 5)
        self.gloss.setHorizontalHeaderLabels(["واژه", "ریشه", "نقش", "معنی فارسی", "تعریف انگلیسی"])
        self.gloss.horizontalHeader().setStretchLastSection(True)
        self.gloss.doubleClicked.connect(self._gloss_activated)
        self.tabs.addTab(self.body, "درس")
        self.tabs.addTab(self.gloss, "کلمه‌به‌کلمه")
        layout.addWidget(self.tabs, 1)

        self._set_enabled(False)

    def _set_enabled(self, enabled: bool) -> None:
        for b in (self._save_btn, self._speak_btn):
            b.setEnabled(enabled)

    def _speak(self) -> None:
        if self.lesson is None:
            return
        text = ""
        if self.lesson.entry is not None:
            text = self.lesson.entry.word
        elif self.lesson.sentence:
            # Read the COMPLETE selected text (uncapped), not the
            # one sentence the lesson teaches from.
            text = self.lesson.full_text or self.lesson.sentence
        if text:
            self.speakText.emit(text)

    def _gloss_activated(self, index) -> None:
        if self.lesson is None:
            return
        row = index.row()
        if 0 <= row < len(self.lesson.glosses):
            self.lookupWord.emit(self.lesson.glosses[row].get("token", ""))

    def show_lesson(self, lesson: Lesson) -> None:
        self.lesson = lesson
        self.title.setText(lesson.title)
        meta_bits = []
        if lesson.entry is not None:
            e = lesson.entry
            meta_bits.append(f"/{e.ipa}/" if e.ipa else "")
            meta_bits.append(e.pos or "")
            meta_bits.append(e.cefr or "")
            if e.freq:
                meta_bits.append(f"فرکانس: {e.freq:.1f}")
        self.meta.setText("  •  ".join(b for b in meta_bits if b) or lesson.kind)
        self.body.setHtml(rich_lines_html(lesson.to_text()))
        self.gloss.setRowCount(0)
        for g in lesson.glosses:
            r = self.gloss.rowCount()
            self.gloss.insertRow(r)
            vals = [g.get("token", ""), g.get("lemma", ""), g.get("pos", ""),
                    g.get("fa", ""), g.get("en_def", "")]
            for c, v in enumerate(vals):
                self.gloss.setItem(r, c, QTableWidgetItem(str(v)))
        self.gloss.resizeColumnsToContents()
        self._set_enabled(True)
    def clear(self) -> None:
        self.lesson = None
        self.title.setText("هنوز چیزی انتخاب نشده است")
        self.meta.setText("روی یک کلمه کلیک کنید یا روی یک جمله دابل‌کلیک کنید.")
        self.body.setPlainText("")
        self.gloss.setRowCount(0)
        self._set_enabled(False)


# ---------------------------------------------------------------------------
# Vocabulary panel
# ---------------------------------------------------------------------------
class VocabPanel(QWidget):
    wordActivated = Signal(str)
    reviewSelected = Signal(list)
    backRequested = Signal()

    STATUS_FA = {"": "همه", "new": "جدید", "learning": "در حال یادگیری", "known": "معروف"}
    STATUS_ORDER = ["", "new", "learning", "known"]

    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.rows: list[dict] = []
        layout = QVBoxLayout(self)
        back_row = QHBoxLayout()
        self._back_btn = _btn("بازگشت به کتاب")
        self._back_btn.clicked.connect(self.backRequested.emit)
        back_row.addWidget(self._back_btn)
        back_row.addStretch(1)
        layout.addLayout(back_row)
        row = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("جست‌وجو در واژگان…")
        self.search.textChanged.connect(lambda: self.refresh())
        self.status_combo = _combo()
        self.status_combo.addItems([self.STATUS_FA[s] for s in self.STATUS_ORDER])
        self.status_combo.currentIndexChanged.connect(lambda: self.refresh())
        self.count_label = _styled_label("", "infoPill", word_wrap=False)
        row.addWidget(self.search, 1)
        row.addWidget(self.status_combo)
        row.addWidget(self.count_label)
        layout.addLayout(row)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["کلمه", "معنی فارسی", "سطح", "وضعیت", "تکرار", "سررسید مرور"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.doubleClicked.connect(self._activated)
        layout.addWidget(self.table, 1)
        # Empty-state hint: an empty table alone looks broken.
        self.empty_label = _styled_label(
            "کلمه‌ای در این فهرست نیست — در کتاب روی یک کلمه کلیک کنید و "
            "«ذخیره در واژگان» را بزنید، یا همین‌جا دستی اضافه کنید.",
            "infoPill", word_wrap=True)
        layout.addWidget(self.empty_label)

        btns = QHBoxLayout()
        self._delete_btn = _btn("حذف انتخاب‌شده", "danger")
        self._known_btn = _btn("علامت «می‌دانم»")
        self._learning_btn = _btn("علامت «در حال یادگیری»")
        self._review_btn = _btn("مرور همین‌ها")
        self._export_btn = _btn("خروجی CSV")
        self._delete_btn.clicked.connect(self._delete_selected)
        self._known_btn.clicked.connect(lambda: self._set_status("known"))
        self._learning_btn.clicked.connect(lambda: self._set_status("learning"))
        self._review_btn.clicked.connect(self._review_selected)
        self._export_btn.clicked.connect(self._export)
        for b in (self._delete_btn, self._known_btn, self._learning_btn, self._review_btn, self._export_btn):
            btns.addWidget(b)
        layout.addLayout(btns)

        add_row = QHBoxLayout()
        self._new_word = QLineEdit(); self._new_word.setPlaceholderText("کلمه‌ی جدید (English)")
        self._new_fa = QLineEdit(); self._new_fa.setPlaceholderText("معنی فارسی")
        self._new_en = QLineEdit(); self._new_en.setPlaceholderText("تعریف انگلیسی (اختیاری)")
        add_btn = _btn("افزودن دستی")
        add_btn.clicked.connect(self._add_manual)
        for w in (self._new_word, self._new_fa, self._new_en):
            add_row.addWidget(w, 1)
        add_row.addWidget(add_btn)
        layout.addLayout(add_row)
        self.refresh()

    # -- data ---------------------------------------------------------------------
    def _selected_row(self) -> dict | None:
        r = self.table.currentRow()
        return self.rows[r] if 0 <= r < len(self.rows) else None

    def refresh(self) -> None:
        status = self.STATUS_ORDER[self.status_combo.currentIndex()]
        self.rows = self.db.list_vocab(status=status, query=self.search.text().strip())
        self.count_label.setText(f"{len(self.rows)} کلمه")
        self.empty_label.setVisible(len(self.rows) == 0)
        self.table.setRowCount(0)
        for row in self.rows:
            r = self.table.rowCount(); self.table.insertRow(r)
            due = (row.get("due_at") or "")[:10]
            vals = [row.get("word", ""), row.get("fa_def", ""), row.get("cefr", ""),
                    self.STATUS_FA.get(row.get("status", ""), row.get("status", "")),
                    str(row.get("review_count", 0)), due]
            for c, v in enumerate(vals):
                self.table.setItem(r, c, QTableWidgetItem(str(v)))
        self.table.resizeColumnsToContents()

    def _activated(self, index) -> None:
        row = self._selected_row()
        if row:
            self.wordActivated.emit(row["word"])

    def _delete_selected(self) -> None:
        row = self._selected_row()
        if not row:
            return
        if QMessageBox.question(self, "حذف کلمه", f"«{row['word']}» حذف شود؟") == QMessageBox.StandardButton.Yes:
            self.db.delete_vocab(row["id"])
            self.refresh()

    def _set_status(self, status: str) -> None:
        row = self._selected_row()
        if row:
            self.db.set_vocab_status(row["id"], status)
            self.refresh()

    def _review_selected(self) -> None:
        if self.rows:
            self.reviewSelected.emit(list(self.rows))

    def _export(self) -> None:
        path, _ = QFileDialog.getSaveFileName(self, "خروجی واژگان", "vocabulary.csv", "CSV (*.csv)")
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as fh:
            writer = csv.writer(fh)
            writer.writerow(["word", "lemma", "pos", "ipa", "cefr", "en_def", "fa_def",
                             "en_ex", "fa_ex", "status", "review_count", "due_at"])
            for r in self.db.list_vocab(limit=100000):
                writer.writerow([r.get("word", ""), r.get("lemma", ""), r.get("pos", ""),
                                 r.get("ipa", ""), r.get("cefr", ""), r.get("en_def", ""),
                                 r.get("fa_def", ""), r.get("en_ex", ""), r.get("fa_ex", ""),
                                 r.get("status", ""), r.get("review_count", 0), r.get("due_at", "")])
        QMessageBox.information(self, "خروجی", "فایل CSV ذخیره شد.")

    def _add_manual(self) -> None:
        from ..core.dictionary import Entry

        word = self._new_word.text().strip()
        if not word:
            return
        entry = Entry(word=word.lower(), fa_def=self._new_fa.text().strip(),
                      en_def=self._new_en.text().strip(), source="manual")
        self.db.save_vocab(entry, status="learning")
        self._new_word.clear(); self._new_fa.clear(); self._new_en.clear()
        self.refresh()


# ---------------------------------------------------------------------------
# Review (SRS) panel
# ---------------------------------------------------------------------------
class DictionaryPanel(QWidget):
    """FastDic-style dictionary lookup page.

    Reverse-engineered from FastDic's published feature set — live
    search-as-you-type with spelling suggestions, phonetic
    transcription, part of speech, numbered Persian senses, English
    definition, example sentences with audio, clickable
    synonyms/antonyms/word-family chips, search history, word of
    the day, and a favourites (save-to-vocabulary) action — rebuilt
    on LinguaMaster's own offline dictionary data and local Piper
    voice, so the whole page works without internet.
    """

    speakRequested = Signal(str)
    saveWordRequested = Signal(str)
    backRequested = Signal()

    POS_FA = {
        "v": "فعل", "verb": "فعل", "n": "اسم", "noun": "اسم",
        "adj": "صفت", "adjective": "صفت", "adv": "قید", "adverb": "قید",
        "prep": "حرف اضافه", "preposition": "حرف اضافه",
        "conj": "حرف ربط", "pron": "ضمیر", "article": "حرف تعریف",
        "num": "عدد", "intj": "حرف ندا", "phr": "عبارت", "det": "تعیین‌کننده",
    }

    def __init__(self, dictionary, db, parent=None):
        super().__init__(parent)
        self.dictionary = dictionary
        self.db = db
        self.current_word = ""
        self._entry = None
        self._history: list[str] = []
        self._save_btn = None
        self._card_layout = None

        layout = QVBoxLayout(self)
        back_row = QHBoxLayout()
        self._back_btn = _btn("بازگشت به کتاب")
        self._back_btn.clicked.connect(self.backRequested.emit)
        back_row.addWidget(self._back_btn)
        back_row.addStretch(1)
        layout.addLayout(back_row)
        row = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("کلمه‌ی انگلیسی را بنویسید… مثلاً achieve")
        self.search.returnPressed.connect(self.lookup_current)
        self._debounce = QTimer(self)
        self._debounce.setSingleShot(True)
        self._debounce.setInterval(350)
        self._debounce.timeout.connect(self.lookup_current)
        self.search.textChanged.connect(lambda _t: self._debounce.start())
        search_btn = _btn("جستجو")
        search_btn.clicked.connect(self.lookup_current)
        row.addWidget(self.search, 1)
        row.addWidget(search_btn)
        layout.addLayout(row)

        self._hist_row = QWidget()
        self._hist_layout = QHBoxLayout(self._hist_row)
        self._hist_layout.setContentsMargins(0, 0, 0, 0)
        self._hist_layout.addStretch(1)
        layout.addWidget(self._hist_row)

        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(True)
        self._results = QWidget()
        self._results_layout = QVBoxLayout(self._results)
        self._results_layout.setContentsMargins(6, 6, 6, 6)
        self._scroll.setWidget(self._results)
        layout.addWidget(self._scroll, 1)

        self._show_word_of_the_day()

    # -- public -----------------------------------------------------------
    def focus_search(self) -> None:
        self.search.setFocus()
        self.search.selectAll()

    def lookup_current(self) -> None:
        self.lookup_word(self.search.text())

    def lookup_word(self, word: str) -> None:
        w = (word or "").strip().lower()
        if not w:
            return
        self._debounce.stop()
        entry = self.dictionary.define(w)
        self._entry = entry
        self.current_word = entry.word
        self._add_history(entry.word)
        self._clear_results()

        if entry.source == "none":
            self._add_label(f"«{w}» در دیکشنری آفلاین پیدا نشد.")
            suggestions = self.dictionary.suggest(w)
            if suggestions:
                self._add_heading("کلمه‌های نزدیک:")
                self._add_chip_row(suggestions)
            else:
                self._add_label("املای کلمه را بررسی کنید.")
            self._results_layout.addStretch(1)
            return

        if entry.word != w:
            self._add_label(f"مدخلِ «{entry.word}» نمایش داده شد (جستجو: {w})")

        # Word header: word, pronunciation, part of speech, level.
        head = QWidget()
        head_row = QHBoxLayout(head)
        head_row.setContentsMargins(0, 0, 0, 0)
        title = QLabel(entry.word)
        title_font = QFont()
        title_font.setPointSize(20)
        title_font.setBold(True)
        title.setFont(title_font)
        head_row.addWidget(title)
        if entry.ipa:
            head_row.addWidget(QLabel(f"/{entry.ipa}/"))
        pos_fa = self.POS_FA.get((entry.pos or "").lower(), entry.pos or "")
        if pos_fa:
            head_row.addWidget(QLabel(pos_fa))
        if entry.cefr and entry.cefr != "—":
            head_row.addWidget(QLabel(entry.cefr))
        head_row.addStretch(1)
        self._results_layout.addWidget(head)

        # Actions: hear it (local voice) / favourite (save to vocab).
        actions = QHBoxLayout()
        speak_btn = _btn("گفتن")
        speak_btn.clicked.connect(lambda: self.speakRequested.emit(entry.word))
        actions.addWidget(speak_btn)
        already = self.db is not None and self.db.get_vocab(entry.word) is not None
        self._save_btn = _btn(
            "در واژگان ذخیره شده" if already else "ذخیره در واژگان", "secondary")
        self._save_btn.setEnabled(not already)
        self._save_btn.clicked.connect(lambda: self._save_current())
        actions.addWidget(self._save_btn)
        actions.addStretch(1)
        self._results_layout.addLayout(actions)

        # Persian senses, numbered (FastDic's core results block).
        self._add_heading("معنی فارسی")
        fa_senses = [x.strip() for x in entry.fa_def.split("؛") if x.strip()]
        if fa_senses:
            for i, sense in enumerate(fa_senses[:6], 1):
                self._add_label(f"{i}. {sense}")
        else:
            self._add_label("معنی فارسی در دیکشنری آفلاین موجود نیست.")

        if entry.en_def:
            self._add_heading("تعریف انگلیسی")
            en_senses = [x.strip() for x in entry.en_def.split(";") if x.strip()]
            for i, sense in enumerate(en_senses[:4], 1):
                self._add_label(f"{i}. {sense}")

        if entry.en_ex:
            self._add_heading("مثال")
            self._add_label(entry.en_ex)
            if entry.fa_ex:
                self._add_label(entry.fa_ex)
            ex_btn = _btn("گفتن مثال", "secondary")
            ex_btn.clicked.connect(lambda: self.speakRequested.emit(entry.en_ex))
            self._target().addWidget(ex_btn)

        if entry.syn:
            self._add_heading("مترادف‌ها")
            self._add_chip_row(entry.syn)
        if entry.ant:
            self._add_heading("متضادها")
            self._add_chip_row(entry.ant)
        if entry.family:
            self._add_heading("خانواده‌ی کلمات")
            self._add_chip_row(entry.family)
        if entry.note:
            self._add_label(entry.note)

        self._results_layout.addStretch(1)

    # -- helpers ------------------------------------------------------------
    def _save_current(self) -> None:
        if self._entry is None or self._save_btn is None:
            return
        self.saveWordRequested.emit(self._entry.word)
        self._save_btn.setText("در واژگان ذخیره شده")
        self._save_btn.setEnabled(False)

    def _goto(self, word: str) -> None:
        self.search.setText(word)
        self.lookup_word(word)

    def _add_history(self, word: str) -> None:
        if word in self._history:
            self._history.remove(word)
        self._history.insert(0, word)
        del self._history[10:]
        while self._hist_layout.count():
            item = self._hist_layout.takeAt(0)
            wdg = item.widget()
            if wdg is not None:
                wdg.deleteLater()
        if self._history:
            self._hist_layout.addWidget(QLabel("تاریخچه:"))
            for h in self._history:
                b = _btn(h, "secondary")
                b.clicked.connect(lambda _c=False, h=h: self._goto(h))
                self._hist_layout.addWidget(b)
        self._hist_layout.addStretch(1)

    def _show_word_of_the_day(self) -> None:
        words = sorted(getattr(self.dictionary, "core", {}))
        if not words:
            return
        wotd = words[date.today().toordinal() % len(words)]
        entry = self.dictionary.lookup_raw(wotd)
        self._add_heading("کلمه‌ی روز")
        text = wotd
        if entry is not None and entry.fa_def:
            text = f"{wotd} — {entry.fa_def}"
        self._add_label(text)
        btn = _btn("مشاهده", "secondary")
        btn.clicked.connect(lambda: self._goto(wotd))
        self._target().addWidget(btn)
        self._results_layout.addStretch(1)

    def _clear_results(self) -> None:
        while self._results_layout.count():
            item = self._results_layout.takeAt(0)
            wdg = item.widget()
            if wdg is not None:
                wdg.deleteLater()
        self._card_layout = None

    def _target(self):
        """Current section card layout (or the results column before
        the first heading)."""
        return self._card_layout if self._card_layout is not None else self._results_layout

    def _add_label(self, text: str) -> None:
        lb = QLabel(text)
        lb.setWordWrap(True)
        self._target().addWidget(lb)

    def _add_heading(self, text: str) -> None:
        # Each results section lives in its own card (dictCard in
        # styles.py) — the FastDic results-page look, and a much
        # cleaner scan than a flat label stream.
        card = QFrame()
        card.setProperty("class", "dictCard")
        card.setObjectName("dictCard")
        inner = QVBoxLayout(card)
        inner.setContentsMargins(12, 10, 12, 10)
        inner.setSpacing(6)
        lb = QLabel(text)
        font = QFont()
        font.setBold(True)
        font.setPointSize(12)
        lb.setFont(font)
        lb.setProperty("class", "dictHeading")
        lb.setObjectName("dictHeading")
        inner.addWidget(lb)
        self._results_layout.addWidget(card)
        self._card_layout = inner

    def _add_chip_row(self, words) -> None:
        row = QWidget()
        lay = QHBoxLayout(row)
        lay.setContentsMargins(0, 0, 0, 0)
        for w in words:
            b = _btn(w, "secondary")
            b.clicked.connect(lambda _c=False, w=w: self._goto(w))
            lay.addWidget(b)
        lay.addStretch(1)
        self._target().addWidget(row)


class ReviewPanel(QWidget):
    reviewed = Signal()
    backRequested = Signal()

    def __init__(self, db, dictionary, parent=None):
        super().__init__(parent)
        self.db = db
        self.dictionary = dictionary
        self.queue: list[dict] = []
        self.index = 0
        self.revealed = False
        self.quiz_correct_first_try = True

        layout = QVBoxLayout(self)
        back_row = QHBoxLayout()
        self._back_btn = _btn("بازگشت به کتاب")
        self._back_btn.clicked.connect(self.backRequested.emit)
        back_row.addWidget(self._back_btn)
        back_row.addStretch(1)
        layout.addLayout(back_row)
        top = QHBoxLayout()
        self.mode_combo = _combo()
        self.mode_combo.addItems(["فلش‌کارت", "آزمون چهارگزینه‌ای", "جای خالی"])
        self.mode_combo.currentIndexChanged.connect(lambda: self.restart())
        self.progress = QLabel("—")
        restart_btn = _btn("شروع دوباره")
        restart_btn.clicked.connect(self.restart)
        top.addWidget(self.mode_combo)
        top.addWidget(self.progress)
        top.addStretch(1)
        top.addWidget(restart_btn)
        layout.addLayout(top)

        self.progress_bar = QProgressBar()
        self.progress_bar.setRange(0, 1)
        self.progress_bar.setValue(0)
        self.progress_bar.setTextVisible(True)
        layout.addWidget(self.progress_bar)

        self.prompt = _styled_label("برای شروع مرور، دکمه‌ی «شروع دوباره» را بزنید.", "promptBig")
        self.prompt.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.prompt)

        self.back = QTextBrowser()
        self.back.setMaximumHeight(180)
        layout.addWidget(self.back)

        self.options_box = QVBoxLayout()
        layout.addLayout(self.options_box)
        self.answer_edit = QLineEdit()
        self.answer_edit.setPlaceholderText("پاسخ را اینجا بنویسید و Enter بزنید…")
        self.answer_edit.returnPressed.connect(self._check_text_answer)
        self.answer_edit.hide()
        layout.addWidget(self.answer_edit)

        row = QHBoxLayout()
        self._reveal_btn = _btn("نمایش پاسخ", "secondary")
        self._reveal_btn.clicked.connect(self._reveal)
        self._again_btn = _btn("دوباره ۰", "g0")
        self._hard_btn = _btn("سخت ۳", "g3")
        self._good_btn = _btn("خوب ۴", "g4")
        self._easy_btn = _btn("آسان ۵", "g5")
        for b, g in ((self._again_btn, 0), (self._hard_btn, 3), (self._good_btn, 4), (self._easy_btn, 5)):
            b.clicked.connect(lambda _=False, grade=g: self._grade_current(grade))
            row.addWidget(b)
        row.addStretch(1)
        row.addWidget(self._reveal_btn)
        layout.addLayout(row)
        self.feedback = _label("")
        layout.addWidget(self.feedback)
        layout.addStretch(1)
        self._set_grade_enabled(False)

    # -- queue -----------------------------------------------------------------------
    def restart(self, rows: list[dict] | None = None) -> None:
        if rows:
            self.queue = list(rows)
        else:
            self.queue = self.db.due_vocab(limit=50)
            if not self.queue:
                self.queue = self.db.list_vocab(status="learning", limit=50)
            if not self.queue:
                self.queue = self.db.list_vocab(limit=50)
        self.index = 0
        self._show_current()

    def _current(self) -> dict | None:
        return self.queue[self.index] if 0 <= self.index < len(self.queue) else None

    def _set_grade_enabled(self, enabled: bool) -> None:
        for b in (self._again_btn, self._hard_btn, self._good_btn, self._easy_btn):
            b.setEnabled(enabled)

    def _clear_options(self) -> None:
        while self.options_box.count():
            item = self.options_box.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def _show_current(self) -> None:
        self._clear_options()
        self.answer_edit.clear()
        self.revealed = False
        self.quiz_correct_first_try = True
        self._set_grade_enabled(False)
        self._reveal_btn.setEnabled(True)
        self.feedback.setText("")
        row = self._current()
        if row is None:
            self.prompt.setText("واژه‌ای برای مرور وجود ندارد. از بخش خواندن کلمه‌ای ذخیره کنید.")
            self.back.setPlainText("")
            self.answer_edit.hide()
            self._reveal_btn.setEnabled(False)
            self.progress.setText("—")
            self.progress_bar.setRange(0, 1)
            self.progress_bar.setValue(0)
            return
        self.progress.setText(f"{self.index + 1} از {len(self.queue)}  •  سررسید امروز: {len(self.db.due_vocab(1000))}")
        self.progress_bar.setRange(0, len(self.queue))
        self.progress_bar.setValue(self.index)
        mode = self.mode_combo.currentIndex()
        self.back.setPlainText("")
        if mode == 0:
            self.prompt.setText(row["word"])
            self.answer_edit.hide()
        elif mode == 1:
            self.prompt.setText(f"What does “{row['word']}” mean?")
            self.answer_edit.hide()
            self._build_options(row)
        else:
            ex = row.get("context_sentence") or row.get("en_ex") or ""
            import re

            blanked = re.sub(r"\b" + re.escape(row["word"]) + r"\b", "_____", ex, count=1, flags=re.I) if ex else row["word"]
            self.prompt.setText(blanked + "\n\nکلمه‌ی جاافتاده را بنویسید:")
            self.answer_edit.show()
            self.answer_edit.setFocus()

    def _build_options(self, row: dict) -> None:
        import random

        pool = [r.get("fa_def", "").split("؛")[0].strip() for r in self.db.list_vocab(limit=1000) if r.get("fa_def")]
        answer = row.get("fa_def", "").split("؛")[0].strip() or row.get("fa_def", "")
        distractors = [x for x in pool if x != answer]
        random.shuffle(distractors)
        options = [answer] + distractors[:3]
        random.shuffle(options)
        for opt in options:
            b = _btn(opt)
            b.clicked.connect(lambda _=False, o=opt: self._check_option(o))
            self.options_box.addWidget(b)

    def _check_option(self, chosen: str) -> None:
        row = self._current()
        if row is None or self.revealed:
            return
        answer = row.get("fa_def", "").split("؛")[0].strip() or row.get("fa_def", "")
        self.revealed = True
        if chosen == answer:
            self.feedback.setText("آفرین! درست است. حالا با دکمه‌های پایین امتیاز بدهید: خوب = ۴، آسان = ۵.")
            self._set_grade_enabled(True)
        else:
            self.feedback.setText(f"اشتباه بود. پاسخ درست: {answer}")
            self._grade_current(0)

    def _check_text_answer(self) -> None:
        row = self._current()
        if row is None or self.revealed:
            return
        given = self.answer_edit.text().strip().lower()
        self.revealed = True
        if given == row["word"].lower():
            self.feedback.setText("آفرین! درست است؛ امتیاز بدهید.")
            self._set_grade_enabled(True)
        else:
            self.feedback.setText(f"پاسخ درست: {row['word']}")
            self._grade_current(0)

    def _reveal(self) -> None:
        row = self._current()
        if row is None:
            return
        self.revealed = True
        parts = []
        if row.get("ipa"):
            parts.append(f"/{row['ipa']}/  {row.get('pos','')}  {row.get('cefr','')}")
        if row.get("fa_def"):
            parts.append(f"معنی فارسی: {row['fa_def']}")
        if row.get("en_def"):
            parts.append(f"English: {row['en_def']}")
        if row.get("en_ex"):
            parts.append(f"Example: {row['en_ex']}")
            if row.get("fa_ex"):
                parts.append(row["fa_ex"])
        if row.get("context_sentence"):
            parts.append(f"در کتاب شما: {row['context_sentence']}")
        self.back.setPlainText("\n".join(parts))
        self._set_grade_enabled(True)

    def _grade_current(self, grade: int) -> None:
        row = self._current()
        if row is None:
            return
        mode = {0: "flashcard", 1: "multiple_choice", 2: "fill_blank"}[self.mode_combo.currentIndex()]
        self.db.record_review(row["id"], grade, mode=mode)
        self.reviewed.emit()
        self.index += 1
        if self.index >= len(self.queue):
            self.prompt.setText("مرور این دور تمام شد! آفرین.")
            self.back.setPlainText("")
            self._clear_options()
            self._set_grade_enabled(False)
            self.progress.setText(f"{len(self.queue)} از {len(self.queue)}")
            self.progress_bar.setRange(0, len(self.queue))
            self.progress_bar.setValue(len(self.queue))
            return
        self._show_current()


# ---------------------------------------------------------------------------
# Stats panel
# ---------------------------------------------------------------------------
class _BarChart(QWidget):
    """Simple daily bars; `key` selects the numeric field per day dict."""

    def __init__(self, parent=None, key: str = "reviews"):
        super().__init__(parent)
        self.data: list[dict] = []
        self.key = key
        self.setMinimumHeight(150)

    def set_data(self, data: list[dict]) -> None:
        self.data = list(data or [])
        self.update()

    def paintEvent(self, event):  # noqa: N802
        # Transparent background: the chart sits on a theme card, so it
        # must never paint its own panel colour (the old fixed-white
        # fill rendered as a glaring white box in the dark theme).
        # Colours below are mid-tone brand hues that stay legible on
        # the light, dark and sepia cards alike.
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        if not self.data:
            painter.setPen(QColor("#7c8a99"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "داده‌ای نیست")
            painter.end()
            return
        w, h = self.width(), self.height()
        top, bottom = 26, h - 34
        plot_h = max(20, bottom - top)
        maxv = max([float(d.get(self.key, 0) or 0) for d in self.data] + [1.0]) * 1.15
        # faint horizontal gridlines at quartiles of the scale
        painter.setPen(QPen(QColor(127, 140, 160, 45), 1))
        for frac in (0.25, 0.5, 0.75, 1.0):
            y = int(bottom - plot_h * frac)
            painter.drawLine(10, y, w - 10, y)
        n = len(self.data)
        slot = max(12.0, (w - 20) / n)
        bar_w = max(10.0, min(54.0, slot * 0.62))
        value_font = QFont(painter.font())
        value_font.setPointSize(10)
        value_font.setBold(True)
        painter.setFont(QFont("Segoe UI", 9))
        for i, d in enumerate(self.data):
            v = float(d.get(self.key, 0) or 0)
            bh = plot_h * v / maxv
            cx = 10 + slot * i + slot / 2
            x = cx - bar_w / 2
            y = bottom - bh
            if v > 0:
                grad = QLinearGradient(0, y, 0, bottom)
                grad.setColorAt(0.0, QColor("#818cf8"))
                grad.setColorAt(1.0, QColor("#14b8a6"))
                painter.setBrush(grad)
                painter.setPen(Qt.PenStyle.NoPen)
                painter.drawRoundedRect(x, y, bar_w, max(6.0, bh), 6, 6)
                painter.setFont(value_font)
                painter.setPen(QColor("#0d9488"))
                painter.drawText(int(cx - slot / 2), int(y - 22),
                                 int(slot), 16, Qt.AlignmentFlag.AlignCenter, str(int(v)))
                painter.setFont(QFont("Segoe UI", 9))
            else:
                painter.setBrush(QColor(127, 140, 160, 80))
                painter.setPen(Qt.PenStyle.NoPen)
                painter.drawRoundedRect(x, bottom - 4, bar_w, 4, 2, 2)
            painter.setPen(QColor("#7c8a99"))
            painter.drawText(int(cx - slot / 2), bottom + 8, int(slot), 16,
                             Qt.AlignmentFlag.AlignCenter, str(d.get("day", ""))[5:])
        painter.end()


class _LineChart(QWidget):
    """Percentage-over-attempts line (test scores). Zero-dep QPainter —
    deliberately not QtCharts/matplotlib: nothing extra to install."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.values: list[float] = []
        self.setMinimumHeight(150)

    def set_data(self, values) -> None:
        self.values = [float(v) for v in (values or [])]
        self.update()

    def paintEvent(self, event):  # noqa: N802
        # Same transparent-card rule as _BarChart: no own background,
        # brand-gradient stroke, translucent area fill under the line,
        # and the latest score called out in a solid chip.
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()
        if not self.values:
            painter.setPen(QColor("#7c8a99"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter,
                             "هنوز آزمونی ثبت نشده است")
            painter.end()
            return
        left, right, top, bottom = 46, w - 16, 24, h - 24
        plot_w, plot_h = max(10, right - left), max(10, bottom - top)
        painter.setFont(QFont("Segoe UI", 9))
        for pct in (0, 25, 50, 75, 100):
            y = bottom - int(plot_h * pct / 100)
            painter.setPen(QPen(QColor(127, 140, 160, 45), 1))
            painter.drawLine(left, y, right, y)
            painter.setPen(QColor("#7c8a99"))
            painter.drawText(4, y - 7, 38, 14, Qt.AlignmentFlag.AlignRight, f"{pct}٪")
        n = len(self.values)
        pts = []
        for i, v in enumerate(self.values):
            x = left + (plot_w * i // max(1, n - 1)) if n > 1 else left + plot_w // 2
            y = bottom - int(plot_h * max(0.0, min(100.0, v)) / 100)
            pts.append((x, y))
        if len(pts) > 1:
            area = QPainterPath()
            area.moveTo(pts[0][0], pts[0][1])
            for x, y in pts[1:]:
                area.lineTo(x, y)
            area.lineTo(pts[-1][0], bottom)
            area.lineTo(pts[0][0], bottom)
            area.closeSubpath()
            painter.fillPath(area, QColor(99, 102, 241, 42))
            grad = QLinearGradient(left, 0, right, 0)
            grad.setColorAt(0.0, QColor("#14b8a6"))
            grad.setColorAt(1.0, QColor("#6366f1"))
            pen = QPen(grad, 3)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            pen.setJoinStyle(Qt.PenJoinStyle.RoundJoin)
            painter.setPen(pen)
            painter.setBrush(Qt.BrushStyle.NoBrush)
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                painter.drawLine(x1, y1, x2, y2)
        for x, y in pts:
            painter.setBrush(QColor("#6366f1"))
            painter.setPen(QPen(QColor("#ffffff"), 2))
            painter.drawEllipse(x - 4, y - 4, 8, 8)
        if pts:
            label = f"{self.values[-1]:.0f}٪"
            font = QFont("Segoe UI", 10)
            font.setBold(True)
            painter.setFont(font)
            tw = painter.fontMetrics().horizontalAdvance(label) + 16
            lx = min(max(left, pts[-1][0] - tw // 2), max(left, right - tw))
            ly = max(2, pts[-1][1] - 32)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor("#6366f1"))
            painter.drawRoundedRect(lx, ly, tw, 22, 11, 11)
            painter.setPen(QColor("#ffffff"))
            painter.drawText(lx, ly + 2, tw, 19, Qt.AlignmentFlag.AlignCenter, label)
        painter.end()


class _GoalRing(QWidget):
    """Daily-goal progress ring.

    With PyQt-Fluent-Widgets installed this wraps the library's own
    ProgressRing (the Fluent component) with a centred Persian
    percentage label; without it, a hand-painted arc with identical
    data semantics.  Same set_data(done, goal) either way.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self._done = 0
        self._goal = 20
        self.setMinimumSize(118, 118)
        self.setMaximumSize(134, 134)
        self._ring = None
        self._pct_label = None
        if HAVE_FLUENT and _FluentRing is not None:
            try:
                lay = QVBoxLayout(self)
                lay.setContentsMargins(0, 0, 0, 0)
                self._ring = _FluentRing(self)
                self._ring.setFixedSize(118, 118)
                self._ring.setValue(0)
                try:
                    self._ring.setStrokeWidth(10)
                except Exception:
                    pass
                lay.addWidget(self._ring)
                self._pct_label = QLabel(self._ring)
                self._pct_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            except Exception:
                self._ring = None
                self._pct_label = None

    def set_data(self, done, goal) -> None:
        self._done = max(0, int(done or 0))
        self._goal = max(1, int(goal or 20))
        if self._ring is not None:
            pct = round(100 * min(1.0, self._done / self._goal))
            self._ring.setValue(pct)
            self._pct_label.setText(
                f"<span style='font-size:16pt;font-weight:bold;color:#0d9488'>{pct}٪</span>"
                f"<br><span style='font-size:9pt;color:#8ea2bc'>{self._done} از {self._goal}</span>")
            self._pct_label.setGeometry(
                self._ring.rect().adjusted(10, 28, -10, -28))
        else:
            self.update()

    def paintEvent(self, event):  # noqa: N802
        if self._ring is not None:
            return  # fluent ProgressRing paints itself
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        rect = self.rect().adjusted(9, 9, -9, -9)
        frac = min(1.0, self._done / self._goal)
        pen = QPen(QColor(127, 140, 160, 55), 11)
        pen.setCapStyle(Qt.PenCapStyle.RoundCap)
        painter.setPen(pen)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawArc(rect, 0, 360 * 16)
        if frac > 0:
            grad = QLinearGradient(rect.left(), rect.top(), rect.right(), rect.bottom())
            grad.setColorAt(0.0, QColor("#14b8a6"))
            grad.setColorAt(1.0, QColor("#6366f1"))
            pen = QPen(grad, 11)
            pen.setCapStyle(Qt.PenCapStyle.RoundCap)
            painter.setPen(pen)
            painter.drawArc(rect, 90 * 16, -int(frac * 360 * 16))
        font = QFont("Segoe UI", 16)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor("#0d9488"))
        painter.drawText(self.rect().adjusted(0, -12, 0, 0),
                         Qt.AlignmentFlag.AlignCenter, f"{round(frac * 100)}٪")
        painter.setFont(QFont("Segoe UI", 9))
        painter.setPen(QColor("#7c8a99"))
        painter.drawText(self.rect().adjusted(0, 24, 0, 0),
                         Qt.AlignmentFlag.AlignCenter,
                         f"{self._done} از {self._goal}")
        painter.end()


class _Heatmap(QWidget):
    """Contribution calendar of the last ~13 weeks (one cell per day).

    Pattern borrowed from the Anki *Review Heatmap* add-on (itself
    modelled on GitHub's contribution graph): colour intensity is
    scaled relative to the user's *own* average active day, so the
    calendar stays meaningful for both light and heavy learners.
    Hovering a cell shows that day's exact numbers.  Pure QPainter —
    no JavaScript/webview like the original add-on needs.
    """

    _ALPHAS = (0, 70, 115, 165, 210, 255)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._days: dict[str, dict] = {}
        self._cells: dict[tuple, str] = {}
        self.setMinimumHeight(204)
        self.setMouseTracking(True)

    def set_data(self, rows) -> None:
        self._days = {r.get("day", ""): r for r in (rows or []) if r.get("day")}
        self.update()

    @classmethod
    def _level(cls, reviews: int, seconds: int, avg: float) -> int:
        if reviews <= 0:
            return 1 if seconds > 0 else 0
        if avg <= 0:
            return 5
        ratio = reviews / avg
        if ratio <= 0.375:
            return 1
        if ratio <= 0.625:
            return 2
        if ratio <= 1.0:
            return 3
        if ratio <= 1.75:
            return 4
        return 5

    def paintEvent(self, event):  # noqa: N802
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        w, h = self.width(), self.height()
        today = date.today()
        start = today - timedelta(days=83)
        start -= timedelta(days=(start.weekday() + 1) % 7)  # back to Sunday
        cols = (today - start).days // 7 + 1
        active = [int(r.get("reviews", 0)) for r in self._days.values()
                  if int(r.get("reviews", 0)) > 0]
        avg = (sum(active) / len(active)) if active else 0.0
        top, gap = 20, 3.0
        cell_w = (w - 16) / max(1, cols) - gap
        cell_h = (h - top - 24) / 7 - gap
        cell = max(8.0, min(30.0, cell_w, cell_h))
        grid_w = cols * (cell + gap) - gap
        x0 = (w - grid_w) / 2
        painter.setFont(QFont("Segoe UI", 8))
        self._cells = {}
        prev_month = None
        for col in range(cols):
            col_start = start + timedelta(days=col * 7)
            if col_start.month != prev_month:
                prev_month = col_start.month
                painter.setPen(QColor("#7c8a99"))
                painter.drawText(int(x0 + col * (cell + gap)), 2, 40, 14,
                                 Qt.AlignmentFlag.AlignLeft, f"{col_start.month:02d}")
            for row in range(7):
                day = col_start + timedelta(days=row)
                x = x0 + col * (cell + gap)
                y = top + row * (cell + gap)
                if day > today:
                    painter.setBrush(QColor(127, 140, 160, 20))
                else:
                    rec = self._days.get(day.isoformat(), {})
                    lvl = self._level(int(rec.get("reviews", 0) or 0),
                                      int(rec.get("seconds", 0) or 0), avg)
                    if lvl == 0:
                        painter.setBrush(QColor(127, 140, 160, 42))
                    else:
                        painter.setBrush(QColor(20, 184, 166, self._ALPHAS[lvl]))
                painter.setPen(Qt.PenStyle.NoPen)
                radius = max(2.0, cell * 0.28)
                painter.drawRoundedRect(x, y, cell, cell, radius, radius)
                self._cells[(x, y, cell, cell)] = day.isoformat()
        # legend: empty -> full, bottom-left
        painter.setFont(QFont("Segoe UI", 9))
        painter.setPen(QColor("#7c8a99"))
        lx = int(x0)
        ly = h - 18
        painter.drawText(lx, ly - 2, 44, 16, Qt.AlignmentFlag.AlignLeft, "کمتر")
        lx += 48
        for lvl in range(6):
            if lvl == 0:
                painter.setBrush(QColor(127, 140, 160, 42))
            else:
                painter.setBrush(QColor(20, 184, 166, self._ALPHAS[lvl]))
            painter.drawRoundedRect(lx, ly, 12, 12, 3, 3)
            lx += 16
        painter.drawText(lx + 2, ly - 2, 44, 16, Qt.AlignmentFlag.AlignLeft, "بیشتر")
        painter.end()

    def mouseMoveEvent(self, event):  # noqa: N802
        pos = event.pos()
        hit = ""
        for (x, y, cw, ch), day in self._cells.items():
            if x <= pos.x() <= x + cw and y <= pos.y() <= y + ch:
                hit = day
                break
        if hit:
            rec = self._days.get(hit, {})
            text = (f"{hit}\n{int(rec.get('reviews', 0) or 0)} مرور"
                    f" • {int(rec.get('seconds', 0) or 0) // 60} دقیقه خواندن")
            if int(rec.get("new_words", 0) or 0):
                text += f" • {int(rec.get('new_words', 0))} کلمه جدید"
            QToolTip.showText(self.mapToGlobal(pos), text, self)
        else:
            QToolTip.hideText()
        super().mouseMoveEvent(event)


def _chart_card(title: str, chart: QWidget) -> QFrame:
    """One chart on its own card with a section heading."""
    frame = _card_frame()
    box = QVBoxLayout(frame)
    box.setContentsMargins(16, 12, 16, 14)
    box.setSpacing(6)
    box.addWidget(_styled_label(title, "sectionTitle"))
    box.addWidget(chart)
    return frame


class StatsPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        # The content (8 stat cards + 3 chart cards + history) is
        # taller than a small window: it lives in a scroll area so
        # nothing is ever squeezed/clipped at minimum window height.
        _content = QWidget()
        # Themed backdrop for the scroll content: fluent CardWidgets
        # paint translucent white and need a dark themed surface
        # under them (default Fusion window colour is near-white).
        _content.setProperty("class", "statContent")
        _content.setObjectName("statContent")
        layout = QVBoxLayout(_content)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)
        grid = QHBoxLayout()
        grid.setSpacing(10)
        self.cards = {}
        for key, title in (("streak", "روزهای پیاپی"), ("xp", "مجموع XP"), ("level", "سطح"),
                           ("due", "کلمات سررسید امروز"), ("known", "معروف"), ("learning", "در حال یادگیری"),
                           ("total", "کل واژگان"), ("books", "کتاب‌ها")):
            box = QVBoxLayout()
            box.setContentsMargins(8, 12, 8, 12)
            val = _styled_label("۰", "statVal", word_wrap=False)
            val.setAlignment(Qt.AlignmentFlag.AlignCenter)
            cap = _styled_label(title, "hintMuted")
            cap.setAlignment(Qt.AlignmentFlag.AlignCenter)
            box.addWidget(val); box.addWidget(cap)
            wrap = QFrame(); wrap.setLayout(box); wrap.setObjectName("card"); wrap.setProperty("class", "card")
            grid.addWidget(wrap, 1)
            self.cards[key] = val
        layout.addLayout(grid)
        # Daily-goal card: ProgressRing (Fluent pattern) + today's numbers.
        self.goal_label = _styled_label("هدف روزانه: —", "infoPill")
        self.goal_ring = _GoalRing()
        _goal_box = QVBoxLayout()
        _goal_box.setSpacing(8)
        _goal_box.addWidget(self.goal_label)
        _goal_box.addWidget(_styled_label(
            "حلقه، پیشرفت امروز نسبت به هدف روزانه‌ی مرور را نشان می‌دهد.",
            "hintMuted"))
        _goal_row = QHBoxLayout()
        _goal_row.setSpacing(18)
        _goal_row.addWidget(self.goal_ring)
        _goal_row.addLayout(_goal_box, 1)
        _goal_card = _card_frame()
        _goal_card.setLayout(_goal_row)
        _goal_row.setContentsMargins(18, 12, 18, 12)
        layout.addWidget(_goal_card)
        self.chart = _BarChart(key="reviews")
        layout.addWidget(_chart_card("مرورهای ۷ روز گذشته", self.chart))
        self.read_chart = _BarChart(key="minutes")
        layout.addWidget(_chart_card("دقایق خواندن در ۷ روز گذشته", self.read_chart))
        self.score_chart = _LineChart()
        layout.addWidget(_chart_card("نمره‌ی آزمون‌های اخیر (٪)", self.score_chart))
        self.heatmap = _Heatmap()
        layout.addWidget(_chart_card(
            "نقشه فعالیت ۱۳ هفته اخیر — هر خانه یک روز (روی خانه نگه دارید)", self.heatmap))
        self.history = QListWidget()
        layout.addWidget(self.history, 1)
        layout.addStretch(1)
        _scroll = QScrollArea()
        _scroll.setWidgetResizable(True)
        _scroll.setFrameShape(QFrame.Shape.NoFrame)
        _scroll.setWidget(_content)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.addWidget(_scroll)

    def refresh(self, stats: dict, daily_goal: int = 20) -> None:
        self.cards["streak"].setText(str(stats.get("streak", 0)))
        self.cards["xp"].setText(str(stats.get("xp", 0)))
        self.cards["level"].setText(str(stats.get("level", 1)))
        self.cards["due"].setText(str(stats.get("due", 0)))
        self.cards["known"].setText(str(stats.get("known", 0)))
        self.cards["learning"].setText(str(stats.get("learning", 0)))
        self.cards["total"].setText(str(stats.get("total_words", 0)))
        self.cards["books"].setText(str(stats.get("books", 0)))
        today = stats.get("last7", [{}])[-1] if stats.get("last7") else {}
        self.goal_label.setText(
            f"هدف امروز: {today.get('reviews',0)} از {daily_goal} مرور  •  کلمات جدید امروز: {today.get('new_words',0)}  •  جمله‌های ذخیره‌شده: {stats.get('phrases',0)}")
        self.goal_ring.set_data(stats.get("reviews_today", today.get("reviews", 0)), daily_goal)
        self.heatmap.set_data(stats.get("activity84", []))
        self.chart.set_data(stats.get("last7", []))
        self.read_chart.set_data([
            {"day": d.get("day", ""), "minutes": int(d.get("seconds", 0)) // 60}
            for d in stats.get("last7", [])
        ])
        self.score_chart.set_data([t.get("pct", 0) for t in stats.get("test_scores", [])])
        self.history.clear()
        for d in reversed(stats.get("last7", [])):
            self.history.addItem(
                f"{d.get('day','')}:  {d.get('reviews',0)} مرور، {d.get('new_words',0)} کلمه‌ی جدید، {d.get('xp',0)} XP")


# ---------------------------------------------------------------------------
# Test panel (آزمون): timed-feeling quiz runs over saved vocab with
# instant grading, a final score, per-type analysis, wrong-word retry,
# and attempts persisted for the پیشرفت charts.
# ---------------------------------------------------------------------------
class TestPanel(QWidget):
    _TYPE_FA = {"fa_meaning": "معنی فارسی", "fill_blank": "جای خالی", "dictation": "دیکته"}

    def __init__(self, db, dictionary, lessons, parent=None):
        super().__init__(parent)
        self.db = db
        self.dictionary = dictionary
        self.lessons = lessons
        self.session: TestSession | None = None
        self._pending = False
        self._wrong_words: list[str] = []

        layout = QVBoxLayout(self)
        setup = QHBoxLayout()
        setup.addWidget(_label("تعداد سؤال:"))
        self.count_combo = _combo()
        self.count_combo.addItems(["۱۰", "۲۰", "۳۰"])
        self.count_combo.setCurrentIndex(1)
        setup.addWidget(self.count_combo)
        self.start_btn = _btn("شروع آزمون")
        self.start_btn.clicked.connect(lambda: self.start_test())
        setup.addWidget(self.start_btn)
        self.source_label = _label("")
        setup.addWidget(self.source_label, 1)
        layout.addLayout(setup)

        # -- question view -------------------------------------------------
        self._q = QWidget()
        ql = QVBoxLayout(self._q)
        ql.setSpacing(12)
        self.progress_label = _styled_label("", "infoPill")
        ql.addWidget(self.progress_label)
        self.qbar = QProgressBar()
        self.qbar.setRange(0, 1)
        self.qbar.setValue(0)
        self.qbar.setTextVisible(False)
        ql.addWidget(self.qbar)
        self.prompt_label = _styled_label("", "promptBig")
        self.prompt_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ql.addWidget(self.prompt_label)
        self.prompt_fa_label = _label("")
        ql.addWidget(self.prompt_fa_label)
        self.options_box = QVBoxLayout()
        ql.addLayout(self.options_box)
        self.answer_edit = QLineEdit()
        self.answer_edit.setPlaceholderText("پاسخت را بنویس… (Enter)")
        self.answer_edit.returnPressed.connect(lambda: self._submit(self.answer_edit.text()))
        ql.addWidget(self.answer_edit)
        self.check_btn = _btn("ثبت پاسخ")
        self.check_btn.clicked.connect(lambda: self._submit(self.answer_edit.text()))
        ql.addWidget(self.check_btn)
        self.feedback_label = _label("")
        ql.addWidget(self.feedback_label)
        self.next_btn = _btn("سؤال بعدی ▶")
        self.next_btn.clicked.connect(self._advance)
        ql.addWidget(self.next_btn)
        layout.addWidget(self._q)

        # -- result view -----------------------------------------------------
        self._r = QWidget()
        rl = QVBoxLayout(self._r)
        rl.setSpacing(12)
        self.score_label = _styled_label("", "scoreBanner")
        self.score_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        rl.addWidget(self.score_label)
        self.analysis_label = _label("")
        rl.addWidget(self.analysis_label)
        rl.addWidget(_label("اشتباه‌ها (برای مرور):"))
        self.wrong_list = QListWidget()
        rl.addWidget(self.wrong_list, 1)
        btn_row = QHBoxLayout()
        self.retry_wrong_btn = _btn("تمرین دوباره‌ی اشتباه‌ها", "secondary")
        self.retry_wrong_btn.clicked.connect(
            lambda: self.start_test(only_words=self._wrong_words))
        self.new_test_btn = _btn("آزمون جدید", "secondary")
        self.new_test_btn.clicked.connect(lambda: self.start_test())
        btn_row.addWidget(self.retry_wrong_btn)
        btn_row.addWidget(self.new_test_btn)
        rl.addLayout(btn_row)
        layout.addWidget(self._r, 1)
        layout.addStretch(1)

        self._q.setVisible(False)
        self._r.setVisible(False)
        self.refresh()

    # -- data ---------------------------------------------------------------
    def refresh(self) -> None:
        try:
            n = len(self.db.list_vocab())
        except Exception:
            n = 0
        self.source_label.setText(
            f"واژگان ذخیره‌شده: {n} کلمه" if n else
            "هنوز کلمه‌ای ذخیره نشده؛ آزمون از واژگان عمومی دیکشنری ساخته می‌شود")

    def start_test(self, only_words=None) -> bool:
        count = (10, 20, 30)[self.count_combo.currentIndex()]
        rows = self.db.list_vocab()
        items = build_test_items(self.lessons, self.dictionary, rows,
                                 count=count, only_words=only_words)
        if not items:
            self.source_label.setText(
                "سؤال کافی ساخته نشد؛ اول چند کلمه از کتاب ذخیره کنید "
                "(روی کلمه کلیک کنید ← ذخیره در واژگان).")
            self.session = None
            return False
        if only_words:
            src = "اشتباه‌های آزمون قبلی"
        elif len(rows) >= 3:
            src = "واژگان ذخیره‌شده‌ی شما"
        else:
            src = "واژگان عمومی دیکشنری"
        self.source_label.setText(f"منبع سؤال‌ها: {src} • {len(items)} سؤال")
        self.session = TestSession(items)
        self._pending = False
        self._show_question()
        return True

    # -- flow -----------------------------------------------------------------
    def _show_question(self) -> None:
        if self.session is None or self.session.done:
            self._finish()
            return
        item = self.session.current
        self._pending = False
        answered = len(self.session.answers)
        correct = sum(1 for a in self.session.answers if a["ok"])
        self.progress_label.setText(
            f"سؤال {self.session.index + 1} از {len(self.session.items)}"
            + (f" • درست تا اینجا: {correct}" if answered else ""))
        self.qbar.setRange(0, len(self.session.items))
        self.qbar.setValue(self.session.index)
        self.prompt_label.setText(item.prompt)
        self.prompt_fa_label.setText(item.prompt_fa or "")
        while self.options_box.count():
            w = self.options_box.takeAt(0).widget()
            if w is not None:
                w.deleteLater()
        self.answer_edit.clear()
        self.feedback_label.setText("")
        self.next_btn.setVisible(False)
        self.next_btn.setText("سؤال بعدی ▶")
        if item.is_free_text:
            self.answer_edit.setVisible(True)
            self.check_btn.setVisible(True)
            self.answer_edit.setFocus()
        else:
            self.answer_edit.setVisible(False)
            self.check_btn.setVisible(False)
            for opt in item.options:
                b = _btn(str(opt), "option")
                b.clicked.connect(lambda _=False, o=str(opt): self._submit(o))
                self.options_box.addWidget(b)
        self._q.setVisible(True)
        self._r.setVisible(False)

    def _submit(self, choice: str) -> None:
        if self.session is None or self.session.done or self._pending:
            return
        item = self.session.current
        if item is None:
            return
        ok = self.session.answer(choice or "")
        self._pending = True
        if ok:
            fb = "درست بود ✓ آفرین!"
        else:
            fb = f"غلط بود ✗ — پاسخ درست: {item.answer}"
        explain = (item.explain_fa or item.explain_en or "").strip()
        if explain and explain != item.answer:
            fb += f"\n{explain}"
        # Colour the verdict (fbOk/fbBad in styles.py) and refresh the
        # question progress bar to include this answered question.
        self.feedback_label.setProperty("class", "fbOk" if ok else "fbBad")
        self.feedback_label.style().unpolish(self.feedback_label)
        self.feedback_label.style().polish(self.feedback_label)
        self.qbar.setValue(self.session.index + 1)
        self.feedback_label.setText(fb)
        self.answer_edit.setEnabled(False)
        self.check_btn.setEnabled(False)
        for i in range(self.options_box.count()):
            w = self.options_box.itemAt(i).widget()
            if w is not None:
                w.setEnabled(False)
        self.next_btn.setText("دیدن نتیجه ▶" if self.session.done else "سؤال بعدی ▶")
        self.next_btn.setVisible(True)
        self.next_btn.setFocus()

    def _advance(self) -> None:
        if self.session is None:
            return
        self.answer_edit.setEnabled(True)
        self.check_btn.setEnabled(True)
        if self.session.done:
            self._finish()
        else:
            self._show_question()

    def _finish(self) -> None:
        if self.session is None:
            return
        res = self.session.result()
        try:
            self.db.save_test_attempt(res["total"], res["correct"], {
                "per_type": res["per_type"], "wrong": res["wrong"],
                "seconds": res["seconds"],
            })
        except Exception:
            pass
        self.score_label.setText(
            f"نمره: {res['pct']:.0f}٪   ({res['correct']} از {res['total']} درست)")
        lines = [f"زمان آزمون: {res['seconds']:.0f} ثانیه"]
        for qtype, fa in self._TYPE_FA.items():
            slot = res["per_type"].get(qtype)
            if slot and slot["total"]:
                lines.append(
                    f"{fa}: {slot['correct']}/{slot['total']} ({round(100*slot['correct']/slot['total'])}٪)")
        if res["wrong"]:
            lines.append(
                f"{len(res['wrong'])} اشتباه داشتی؛ روی «تمرین دوباره‌ی اشتباه‌ها» بزن تا فقط همان‌ها را کار کنی.")
        else:
            lines.append("همه درست! همین‌طور ادامه بده.")
        self.analysis_label.setText("\n".join(lines))
        self.wrong_list.clear()
        for w in res["wrong"]:
            self.wrong_list.addItem(f"{w['word']} ← {w['correct_answer']}")
        self._wrong_words = [w["word"] for w in res["wrong"] if w["word"]]
        self.retry_wrong_btn.setEnabled(bool(self._wrong_words))
        self._q.setVisible(False)
        self._r.setVisible(True)


# ---------------------------------------------------------------------------
# Notes panel
# ---------------------------------------------------------------------------
class NotesPanel(QWidget):
    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.current_id: int | None = None
        layout = QVBoxLayout(self)
        row = QHBoxLayout()
        self.list = QListWidget()
        self.list.setMaximumWidth(320)
        self.list.itemClicked.connect(self._load_selected)
        row.addWidget(self.list, 1)
        right = QVBoxLayout()
        self.title_edit = QLineEdit()
        self.title_edit.setPlaceholderText("عنوان یادداشت…")
        self.body_edit = QPlainTextEdit()
        self.body_edit.setPlaceholderText("یادداشت‌هایتان را اینجا بنویسید…")
        btns = QHBoxLayout()
        save = _btn("ذخیره"); save.clicked.connect(self._save)
        new = _btn("یادداشت جدید"); new.clicked.connect(self._new)
        delete = _btn("حذف")
        delete.setProperty("class", "danger"); delete.setObjectName("danger")
        delete.clicked.connect(self._delete)
        for b in (save, new, delete):
            btns.addWidget(b)
        right.addWidget(self.title_edit)
        right.addWidget(self.body_edit, 1)
        right.addLayout(btns)
        row.addLayout(right, 2)
        layout.addLayout(row, 1)
        self.refresh()

    def refresh(self) -> None:
        self.list.clear()
        for note in self.db.list_notes():
            item = QListWidgetItem(note.get("title") or "(بدون عنوان)")
            item.setData(Qt.ItemDataRole.UserRole, note["id"])
            self.list.addItem(item)

    def _load_selected(self, item) -> None:
        note_id = item.data(Qt.ItemDataRole.UserRole)
        for note in self.db.list_notes():
            if note["id"] == note_id:
                self.current_id = note["id"]
                self.title_edit.setText(note.get("title", ""))
                self.body_edit.setPlainText(note.get("body", ""))
                break

    def _new(self) -> None:
        self.current_id = None
        self.title_edit.clear(); self.body_edit.clear()

    def _save(self) -> None:
        saved = self.db.save_note(self.title_edit.text().strip(), self.body_edit.toPlainText(), self.current_id)
        self.current_id = saved["id"]
        self.refresh()

    def _delete(self) -> None:
        if self.current_id and QMessageBox.question(
                self, "حذف", "این یادداشت حذف شود؟") == QMessageBox.StandardButton.Yes:
            self.db.delete_note(self.current_id)
            self._new()
            self.refresh()


# ---------------------------------------------------------------------------
# Settings panel
# ---------------------------------------------------------------------------
class SettingsPanel(QWidget):
    applyRequested = Signal()
    testVoiceRequested = Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        self.online_box = _checkbox("ترجمه و تعریف آنلاین هنگام نیاز (MyMemory / Wiktionary)")
        self.tts_box = _checkbox("گفتن صداها با صدای سیستم (Text-to-Speech)")
        self.tts_box.setChecked(True)
        self.rate_slider = QSlider(Qt.Orientation.Horizontal)
        self.rate_slider.setRange(-10, 10)
        self.rate_label = _label("سرعت گفتار: متوسط")
        self.rate_slider.valueChanged.connect(self._rate_changed)
        # Voice picker, populated lazily on first show (enumerating
        # SAPI voices spawns PowerShell — not at panel construction).
        self.voice_combo = _combo()
        self.voice_combo.addItem("خودکار (طبیعی‌ترین صدای موجود)", "")
        self._voices_loaded = False
        self._pending_voice = ""
        # Natural local voice (Piper) status + one-click test:
        # the user must be able to SEE whether the downloaded
        # model is actually being used (it failed silently once).
        self.piper_status_label = _label("صدای نیچرال Piper: …")
        self.piper_test_btn = _btn("تست گفتار")
        self.piper_test_btn.setToolTip(
            "یک جمله‌ی نمونه با صدای فعلی می‌خواند و موتور پخش را نشان می‌دهد")
        self.piper_test_btn.clicked.connect(self.testVoiceRequested.emit)
        self.goal_spin = _spinbox()
        self.goal_spin.setRange(1, 500)
        self.goal_spin.setValue(20)
        self.theme_combo = _combo()
        self.theme_combo.addItems(["تیره", "روشن", "کِرِمی (سپیا)"])
        self.zoom_spin = _spinbox()
        self.zoom_spin.setRange(50, 300)
        self.zoom_spin.setValue(115)
        self.zoom_spin.setSuffix("٪")

        def _field_row(label, widget):
            row = QHBoxLayout()
            if isinstance(label, str):
                lbl = QLabel(label)
                lbl.setProperty("class", "fieldLabel")
                lbl.setObjectName("fieldLabel")
                row.addWidget(lbl)
            else:
                row.addWidget(label)
            row.addWidget(widget, 1)
            return row

        def _card(title, rows):
            frame = _card_frame()
            box = QVBoxLayout(frame)
            box.setContentsMargins(18, 14, 18, 16)
            box.setSpacing(12)
            box.addWidget(_styled_label(title, "sectionTitle"))
            for lab, wid in rows:
                box.addLayout(_field_row(lab, wid))
            return frame

        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(14)
        _piper_row = QWidget()
        _piper_h = QHBoxLayout(_piper_row)
        _piper_h.setContentsMargins(0, 0, 0, 0)
        _piper_h.setSpacing(8)
        _piper_h.addWidget(self.piper_status_label, 1)
        _piper_h.addWidget(self.piper_test_btn)
        layout.addWidget(_card("ترجمه و صدا", [
            ("ترجمه آنلاین:", self.online_box),
            ("صدای سیستم:", self.tts_box),
            (self.rate_label, self.rate_slider),
            ("صدای گفتار:", self.voice_combo),
            ("Piper نیچرال:", _piper_row),
        ]))
        layout.addWidget(_card("هدف و ظاهر", [
            ("هدف مرور روزانه:", self.goal_spin),
            ("پوسته:", self.theme_combo),
            ("زوم پیش‌فرض خواندن:", self.zoom_spin),
        ]))
        apply_btn = _btn("اعمال تنظیمات")
        apply_btn.clicked.connect(self.applyRequested.emit)
        layout.addWidget(apply_btn)
        layout.addWidget(_label(
            "داده‌ها (واژگان، پیشرفت، کتاب‌های اخیر) به‌صورت محلی روی همین سیستم ذخیره می‌شوند. "
            "ترجمه‌ی آنلاین فقط وقتی فعال است که گزینه‌ی بالا روشن باشد."))
        layout.addStretch(1)

    def _rate_changed(self, value: int) -> None:
        self.rate_label.setText(f"سرعت گفتار: {value}")

    def showEvent(self, event):  # noqa: N802 (Qt naming)
        super().showEvent(event)
        if not self._voices_loaded:
            self._voices_loaded = True
            self._populate_voices()
        self.refresh_piper_status()

    def refresh_piper_status(self) -> None:
        try:
            from ..core.speech import piper_status

            ready, detail = piper_status()
        except Exception:
            ready, detail = False, "unavailable"
        self.piper_status_label.setText(
            "صدای نیچرال Piper: آماده است ✓ (آفلاین)" if ready
            else f"صدای نیچرال Piper: نصب نیست ({detail})")

    def _populate_voices(self) -> None:
        try:
            from ..core.speech import available_voices, rank_voices

            voices = rank_voices(available_voices())
        except Exception:
            voices = []
        self.voice_combo.blockSignals(True)
        self.voice_combo.clear()
        self.voice_combo.addItem("خودکار (طبیعی‌ترین صدای موجود)", "")
        try:
            from ..core.speech import _piper_voice_path

            if _piper_voice_path():
                self.voice_combo.addItem(
                    "Piper — نیچرال زن، آفلاین (لوکال)", "piper")
        except Exception:
            pass
        for v in voices:
            label = v.name + (f" ({v.culture})" if v.culture else "")
            self.voice_combo.addItem(label, v.name)
        try:
            from ..core.speech import EDGE_VOICE_ITEMS, _edge_importable

            if _edge_importable():
                for vid, label in EDGE_VOICE_ITEMS:
                    self.voice_combo.addItem(f"{label} — آنلاین (نیتیو)", f"edge:{vid}")
        except Exception:
            pass
        try:
            from ..core.speech import _KITTEN_VOICES_FEMALE, _kitten_model_paths

            if _kitten_model_paths():
                for vn in _KITTEN_VOICES_FEMALE:
                    self.voice_combo.addItem(
                        f"KittenTTS {vn} — کوچک و سریع (اختیاری)",
                        f"kitten:{vn}")
        except Exception:
            pass
        idx = self.voice_combo.findData(self._pending_voice or "")
        self.voice_combo.setCurrentIndex(idx if idx >= 0 else 0)
        self.voice_combo.blockSignals(False)

    def values(self) -> dict:
        themes = ["dark", "light", "sepia"]
        return {
            "online": self.online_box.isChecked(),
            "tts": self.tts_box.isChecked(),
            "tts_rate": self.rate_slider.value() / 10.0,
            "tts_voice": self.voice_combo.currentData() or "",
            "daily_goal": self.goal_spin.value(),
            "theme": themes[self.theme_combo.currentIndex()],
            "zoom": self.zoom_spin.value() / 100.0,
        }

    def set_values(self, values: dict) -> None:
        self.online_box.setChecked(bool(values.get("online", True)))
        self.tts_box.setChecked(bool(values.get("tts", True)))
        self.rate_slider.setValue(int(float(values.get("tts_rate", -0.4)) * 10))
        self._pending_voice = str(values.get("tts_voice", "") or "")
        if self._voices_loaded:
            idx = self.voice_combo.findData(self._pending_voice)
            if idx >= 0:
                self.voice_combo.setCurrentIndex(idx)
        self.goal_spin.setValue(int(values.get("daily_goal", 20)))
        themes = ["dark", "light", "sepia"]
        theme = values.get("theme", "light")
        if theme in themes:
            self.theme_combo.setCurrentIndex(themes.index(theme))
        self.zoom_spin.setValue(int(float(values.get("zoom", 1.15)) * 100))
        self.refresh_piper_status()
