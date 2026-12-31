"""Side panels: lesson, tutor, translator, vocabulary, review, stats, notes, settings."""
from __future__ import annotations

import csv
import html
import re

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QPainter, QColor
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QFileDialog,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSlider,
    QSpinBox,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from ..core.lesson import Lesson
from ..core.quiz import TestSession, build_test_items


def _btn(text, cls=""):
    b = QPushButton(text)
    if cls:
        b.setProperty("class", cls)
        b.setObjectName(cls)
    return b


def _label(text, word_wrap=True):
    lb = QLabel(text)
    lb.setWordWrap(word_wrap)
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
    saveWord = Signal(str)          # status: learning | known
    speakText = Signal(str)
    lookupWord = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.lesson: Lesson | None = None
        layout = QVBoxLayout(self)
        self.title = QLabel("هنوز چیزی انتخاب نشده است")
        self.title.setWordWrap(True)
        self.title.setStyleSheet("font-size: 16pt; font-weight: bold;")
        self.meta = QLabel("روی یک کلمه کلیک کنید یا روی یک جمله دابل‌کلیک کنید تا درس همان‌جا باز شود.")
        self.meta.setWordWrap(True)
        layout.addWidget(self.title)
        layout.addWidget(self.meta)

        row = QHBoxLayout()
        # Only the three actions that earn their space: save to SRS,
        # mark known, listen.  (Copy-lesson duplicated selecting the
        # text; highlight still lives on the Ctrl+H menu action.)
        self._save_btn = _btn("ذخیره در واژگان")
        self._known_btn = _btn("می‌دانم ✓", "secondary")
        self._speak_btn = _btn("گفتن", "secondary")
        for b in (self._save_btn, self._known_btn, self._speak_btn):
            b.setEnabled(False)
            row.addWidget(b)
        layout.addLayout(row)
        self._save_btn.clicked.connect(lambda: self.saveWord.emit("learning"))
        self._known_btn.clicked.connect(lambda: self.saveWord.emit("known"))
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

        self.quiz_box = QVBoxLayout()
        self.quiz_label = _label("آزمون این درس پس از انتخاب متن نمایش داده می‌شود.")
        self.quiz_box.addWidget(self.quiz_label)
        layout.addLayout(self.quiz_box)
        self._set_enabled(False)

    def _set_enabled(self, enabled: bool) -> None:
        for b in (self._save_btn, self._known_btn, self._speak_btn):
            b.setEnabled(enabled)

    def _speak(self) -> None:
        if self.lesson is None:
            return
        text = ""
        if self.lesson.entry is not None:
            text = self.lesson.entry.word
        elif self.lesson.sentence:
            text = self.lesson.sentence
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
        # first quiz item, if any
        if lesson.quiz:
            q = lesson.quiz[0]
            prompt_disp = q.prompt if len(q.prompt) <= 180 else q.prompt[:177].rstrip() + "…"
            self.quiz_label.setText(f"تمرین سریع: {prompt_disp}\n{q.prompt_fa}\n(پاسخ در بخش «مرور» تمرین می‌شود)")
        else:
            self.quiz_label.setText("تمرین سریع برای این انتخاب ثبت نشده است؛ در تب «مرور» تمرین کنید.")

    def clear(self) -> None:
        self.lesson = None
        self.title.setText("هنوز چیزی انتخاب نشده است")
        self.meta.setText("روی یک کلمه کلیک کنید یا روی یک جمله دابل‌کلیک کنید.")
        self.body.setPlainText("")
        self.gloss.setRowCount(0)
        self._set_enabled(False)


# ---------------------------------------------------------------------------
# Tutor panel
# ---------------------------------------------------------------------------
class TutorPanel(QWidget):
    sendMessage = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        self.chat = QTextBrowser()
        self.chat.setMinimumHeight(200)
        layout.addWidget(self.chat, 1)
        # No quick-action button row (removed at the user's request:
        # five canned buttons crowded the panel and duplicated the
        # lesson/translator tabs).  Type the question, or click a word
        # in the book — the tutor answers from that context.
        row = QHBoxLayout()
        self.input = QLineEdit()
        self.input.setPlaceholderText("سؤال بپرسید؛ مثلاً: معنی achieve چیست؟ یا جمله‌ای انگلیسی بنویسید تا تصحیح کنم…")
        self.input.returnPressed.connect(self._send)
        send = _btn("ارسال")
        send.clicked.connect(self._send)
        row.addWidget(self.input, 1)
        row.addWidget(send)
        layout.addLayout(row)

    def _send(self) -> None:
        text = self.input.text().strip()
        if text:
            self.sendMessage.emit(text)
            self.input.clear()

    def append_exchange(self, user: str, assistant: str) -> None:
        self.chat.append(
            f'<p dir="{dominant_dir(user)}"><b>شما:</b> {html.escape(user)}</p>')
        self.chat.append("<p><b>معلم:</b></p>")
        self.chat.append(rich_lines_html(assistant))
        self.chat.append("")

    def append_system(self, text: str) -> None:
        self.chat.append(
            f'<p dir="{dominant_dir(text)}"><i>{html.escape(text)}</i></p>')


# ---------------------------------------------------------------------------
# Translator panel
# ---------------------------------------------------------------------------
class TranslatorPanel(QWidget):
    onlineToggled = Signal(bool)

    def __init__(self, translator, dictionary, parent=None):
        super().__init__(parent)
        self.translator = translator
        self.dictionary = dictionary
        layout = QVBoxLayout(self)
        row = QHBoxLayout()
        self.direction = QComboBox()
        self.direction.addItems(["انگلیسی ← فارسی", "فارسی ← انگلیسی"])
        self.online_box = QCheckBox("ترجمه‌ی آنلاین (MyMemory) — نیازمند اینترنت")
        self.online_box.toggled.connect(self.onlineToggled.emit)
        row.addWidget(self.direction)
        row.addWidget(self.online_box)
        row.addStretch(1)
        layout.addLayout(row)
        self.source = QPlainTextEdit()
        self.source.setPlaceholderText("متن انگلیسی یا فارسی را اینجا بنویسید…")
        self.source.setMinimumHeight(110)
        layout.addWidget(self.source)
        go = _btn("ترجمه کن")
        go.clicked.connect(self._translate)
        layout.addWidget(go)
        self.output = QTextBrowser()
        layout.addWidget(self.output, 1)
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels(["متن", "ریشه / معادل‌ها", "نقش", "معنی فارسی"])
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table, 1)

    def set_online(self, value: bool) -> None:
        self.online_box.blockSignals(True)
        self.online_box.setChecked(bool(value))
        self.online_box.blockSignals(False)

    def _translate(self) -> None:
        text = self.source.toPlainText().strip()
        if not text:
            return
        online = self.online_box.isChecked()
        self.table.setRowCount(0)
        if self.direction.currentIndex() == 0:
            tr = self.translator.translate_sentence(text, use_online=online)
            src = {"offline": "آفلاین (دیکشنری داخلی)", "online": "آنلاین (MyMemory)", "cache": "حافظه"}.get(tr.source, tr.source)
            self.output.setHtml(rich_lines_html(
                f"ترجمه ({src}):\n{tr.persian}\n\nترجمه‌ی کلمه‌به‌کلمه‌ی آفلاین:\n{tr.persian_offline}"))
            for g in tr.glosses:
                r = self.table.rowCount(); self.table.insertRow(r)
                for c, v in enumerate([g.token, g.lemma, g.pos, g.fa]):
                    self.table.setItem(r, c, QTableWidgetItem(str(v)))
        else:
            tr = self.translator.translate_sentence(text)
            self.output.setHtml(rich_lines_html(
                "معادل‌های پیشنهادی (آفلاین):\n" + tr.persian))
            for g in tr.glosses:
                r = self.table.rowCount(); self.table.insertRow(r)
                for c, v in enumerate([g.token, g.lemma, g.pos, g.fa]):
                    self.table.setItem(r, c, QTableWidgetItem(str(v)))
        self.table.resizeColumnsToContents()


# ---------------------------------------------------------------------------
# Vocabulary panel
# ---------------------------------------------------------------------------
class VocabPanel(QWidget):
    wordActivated = Signal(str)
    reviewSelected = Signal(list)

    STATUS_FA = {"": "همه", "new": "جدید", "learning": "در حال یادگیری", "known": "معروف"}
    STATUS_ORDER = ["", "new", "learning", "known"]

    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.rows: list[dict] = []
        layout = QVBoxLayout(self)
        row = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("جست‌وجو در واژگان…")
        self.search.textChanged.connect(lambda: self.refresh())
        self.status_combo = QComboBox()
        self.status_combo.addItems([self.STATUS_FA[s] for s in self.STATUS_ORDER])
        self.status_combo.currentIndexChanged.connect(lambda: self.refresh())
        row.addWidget(self.search, 1)
        row.addWidget(self.status_combo)
        layout.addLayout(row)

        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["کلمه", "معنی فارسی", "سطح", "وضعیت", "تکرار", "سررسید مرور"])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.doubleClicked.connect(self._activated)
        layout.addWidget(self.table, 1)

        btns = QHBoxLayout()
        self._delete_btn = _btn("حذف انتخاب‌شده")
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
class ReviewPanel(QWidget):
    reviewed = Signal()

    def __init__(self, db, dictionary, parent=None):
        super().__init__(parent)
        self.db = db
        self.dictionary = dictionary
        self.queue: list[dict] = []
        self.index = 0
        self.revealed = False
        self.quiz_correct_first_try = True

        layout = QVBoxLayout(self)
        top = QHBoxLayout()
        self.mode_combo = QComboBox()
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

        self.prompt = QLabel("برای شروع مرور، دکمه‌ی «شروع دوباره» را بزنید.")
        self.prompt.setWordWrap(True)
        self.prompt.setStyleSheet("font-size: 18pt; font-weight: bold; padding: 16px;")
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
        self._reveal_btn = _btn("نمایش پاسخ")
        self._reveal_btn.clicked.connect(self._reveal)
        self._again_btn = _btn("دوباره ۰")
        self._hard_btn = _btn("سخت ۳")
        self._good_btn = _btn("خوب ۴")
        self._easy_btn = _btn("آسان ۵")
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
            return
        self.progress.setText(f"{self.index + 1} از {len(self.queue)}  •  سررسید امروز: {len(self.db.due_vocab(1000))}")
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
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#ffffff"))
        if not self.data:
            painter.setPen(QColor("#71808d"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, "داده‌ای نیست")
            painter.end()
            return
        maxv = max([d.get(self.key, 0) for d in self.data] + [1])
        w, h = self.width(), self.height()
        bar_w = max(18, (w - 40) // max(1, len(self.data)))
        for i, d in enumerate(self.data):
            v = int(d.get(self.key, 0))
            bh = int((h - 55) * v / maxv)
            x = 20 + i * bar_w + 4
            y = h - 30 - bh
            painter.setBrush(QColor("#0f766e"))
            painter.setPen(QColor("#0f766e"))
            painter.drawRect(x, y, bar_w - 8, max(2, bh))
            painter.setPen(QColor("#17202a"))
            painter.drawText(x, h - 12, d.get("day", "")[5:])
            if v:
                painter.drawText(x, y - 6, str(v))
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
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#ffffff"))
        w, h = self.width(), self.height()
        if not self.values:
            painter.setPen(QColor("#71808d"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter,
                             "هنوز آزمونی ثبت نشده است")
            painter.end()
            return
        left, right, top, bottom = 44, w - 14, 14, h - 26
        plot_w, plot_h = max(10, right - left), max(10, bottom - top)
        painter.setPen(QColor("#d5dde4"))
        for pct in (0, 25, 50, 75, 100):
            y = bottom - int(plot_h * pct / 100)
            painter.drawLine(left, y, right, y)
            painter.setPen(QColor("#71808d"))
            painter.drawText(6, y + 4, f"{pct}٪")
            painter.setPen(QColor("#d5dde4"))
        n = len(self.values)
        pts = []
        for i, v in enumerate(self.values):
            x = left + (plot_w * i // max(1, n - 1)) if n > 1 else left + plot_w // 2
            y = bottom - int(plot_h * max(0.0, min(100.0, v)) / 100)
            pts.append((x, y))
        painter.setPen(QPen(QColor("#0f766e"), 2))
        for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
            painter.drawLine(x1, y1, x2, y2)
        painter.setBrush(QColor("#0f766e"))
        painter.setPen(QColor("#0f766e"))
        for x, y in pts:
            painter.drawEllipse(x - 3, y - 3, 6, 6)
        if pts:
            painter.setPen(QColor("#17202a"))
            painter.drawText(pts[-1][0] - 30, pts[-1][1] - 8,
                             f"{self.values[-1]:.0f}٪")
        painter.end()


class StatsPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        grid = QHBoxLayout()
        self.cards = {}
        for key, title in (("streak", "روزهای پیاپی"), ("xp", "مجموع XP"), ("level", "سطح"),
                           ("due", "کلمات سررسید امروز"), ("known", "معروف"), ("learning", "در حال یادگیری"),
                           ("total", "کل واژگان"), ("books", "کتاب‌ها")):
            box = QVBoxLayout()
            val = QLabel("۰"); val.setStyleSheet("font-size: 20pt; font-weight: bold; color: #0f766e;")
            val.setAlignment(Qt.AlignmentFlag.AlignCenter)
            cap = _label(title); cap.setAlignment(Qt.AlignmentFlag.AlignCenter)
            box.addWidget(val); box.addWidget(cap)
            wrap = QWidget(); wrap.setLayout(box); wrap.setObjectName("card"); wrap.setProperty("class", "card")
            grid.addWidget(wrap, 1)
            self.cards[key] = val
        layout.addLayout(grid)
        self.goal_label = _label("هدف روزانه: —")
        layout.addWidget(self.goal_label)
        layout.addWidget(_label("مرورهای ۷ روز گذشته:"))
        self.chart = _BarChart(key="reviews")
        layout.addWidget(self.chart)
        layout.addWidget(_label("دقایق خواندن در ۷ روز گذشته:"))
        self.read_chart = _BarChart(key="minutes")
        layout.addWidget(self.read_chart)
        layout.addWidget(_label("نمره‌ی آزمون‌های اخیر (٪):"))
        self.score_chart = _LineChart()
        layout.addWidget(self.score_chart)
        self.history = QListWidget()
        layout.addWidget(self.history, 1)
        layout.addStretch(1)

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
        self.count_combo = QComboBox()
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
        self.progress_label = _label("")
        ql.addWidget(self.progress_label)
        self.prompt_label = QLabel("")
        self.prompt_label.setWordWrap(True)
        self.prompt_label.setStyleSheet("font-size: 15pt; font-weight: bold;")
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
        self.score_label = QLabel("")
        self.score_label.setWordWrap(True)
        self.score_label.setStyleSheet("font-size: 20pt; font-weight: bold; color: #0f766e;")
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
                b = _btn(str(opt), "secondary")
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

    def __init__(self, parent=None):
        super().__init__(parent)
        layout = QVBoxLayout(self)
        self.online_box = QCheckBox("ترجمه و تعریف آنلاین هنگام نیاز (MyMemory / Wiktionary)")
        self.tts_box = QCheckBox("گفتن صداها با صدای سیستم (Text-to-Speech)")
        self.tts_box.setChecked(True)
        self.rate_slider = QSlider(Qt.Orientation.Horizontal)
        self.rate_slider.setRange(-10, 10)
        self.rate_label = _label("سرعت گفتار: متوسط")
        self.rate_slider.valueChanged.connect(self._rate_changed)
        # Voice picker, populated lazily on first show (enumerating
        # SAPI voices spawns PowerShell — not at panel construction).
        self.voice_combo = QComboBox()
        self.voice_combo.addItem("خودکار (طبیعی‌ترین صدای موجود)", "")
        self._voices_loaded = False
        self._pending_voice = ""
        self.goal_spin = QSpinBox()
        self.goal_spin.setRange(1, 500)
        self.goal_spin.setValue(20)
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(["روشن", "تیره", "کِرِمی (سپیا)"])
        self.zoom_spin = QSpinBox()
        self.zoom_spin.setRange(50, 300)
        self.zoom_spin.setValue(115)
        self.zoom_spin.setSuffix("٪")

        form_rows = [
            ("ترجمه آنلاین:", self.online_box),
            ("صدای سیستم:", self.tts_box),
            (self.rate_label, self.rate_slider),
            ("صدای گفتار:", self.voice_combo),
            ("هدف مرور روزانه:", self.goal_spin),
            ("پوسته:", self.theme_combo),
            ("زوم پیش‌فرض خواندن:", self.zoom_spin),
        ]
        for label, widget in form_rows:
            row = QHBoxLayout()
            if isinstance(label, str):
                row.addWidget(QLabel(label))
            else:
                row.addWidget(label)
            row.addWidget(widget, 1)
            layout.addLayout(row)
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

    def _populate_voices(self) -> None:
        try:
            from ..core.speech import available_voices, rank_voices

            voices = rank_voices(available_voices())
        except Exception:
            voices = []
        self.voice_combo.blockSignals(True)
        self.voice_combo.clear()
        self.voice_combo.addItem("خودکار (طبیعی‌ترین صدای موجود)", "")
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
        idx = self.voice_combo.findData(self._pending_voice or "")
        self.voice_combo.setCurrentIndex(idx if idx >= 0 else 0)
        self.voice_combo.blockSignals(False)

    def values(self) -> dict:
        themes = ["light", "dark", "sepia"]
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
        self.online_box.setChecked(bool(values.get("online", False)))
        self.tts_box.setChecked(bool(values.get("tts", True)))
        self.rate_slider.setValue(int(float(values.get("tts_rate", 0.0)) * 10))
        self._pending_voice = str(values.get("tts_voice", "") or "")
        if self._voices_loaded:
            idx = self.voice_combo.findData(self._pending_voice)
            if idx >= 0:
                self.voice_combo.setCurrentIndex(idx)
        self.goal_spin.setValue(int(values.get("daily_goal", 20)))
        themes = ["light", "dark", "sepia"]
        theme = values.get("theme", "light")
        if theme in themes:
            self.theme_combo.setCurrentIndex(themes.index(theme))
        self.zoom_spin.setValue(int(float(values.get("zoom", 1.15)) * 100))
