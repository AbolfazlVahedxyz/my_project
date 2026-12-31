"""LinguaMaster main window: reader + lesson/tutor side panel + study tabs."""
from __future__ import annotations

import re
import time
from pathlib import Path

from PySide6.QtCore import QSize, QTimer
from PySide6.QtGui import QAction, QColor
from PySide6.QtWidgets import (
    QApplication,
    QDialog,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QStackedWidget,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)

from ..core import paths as core_paths
from ..core.database import Database
from ..core.dictionary import Dictionary
from ..core.grammar import GrammarAnalyzer
from ..core.lesson import Lesson, LessonEngine
from ..core.pdf_text import PdfBook
from ..core.speech import SpeechService
from ..core.text_utils import detect_language, normalize_text, sentence_around, words as text_words
from ..core.translator import Translator
from ..core.tutor import OfflineTutor
from .panels import (
    LessonPanel,
    NotesPanel,
    ReviewPanel,
    SettingsPanel,
    StatsPanel,
    TestPanel,
    TranslatorPanel,
    TutorPanel,
    VocabPanel,
)
from .reader import ReaderWidget, pdf_paths_from_mime
from .styles import make_app_icon, reader_background, stylesheet

# PyQt-Fluent-Widgets (qfluentwidgets), same guarded integration as
# panels.py: SegmentedWidget for the side panels + the library's own
# InfoBar for toasts, with plain-Qt fallbacks when the package is
# absent.  Theme is kept in sync in _apply_theme.
try:
    from qfluentwidgets import InfoBar as _FluentInfoBar
    from qfluentwidgets import InfoBarPosition as _FluentInfoBarPosition
    from qfluentwidgets import SegmentedWidget as _FluentSegmented
    from qfluentwidgets import Theme as _FluentTheme
    from qfluentwidgets import setTheme as _fluent_set_theme
    from qfluentwidgets import setThemeColor as _fluent_set_color

    HAVE_FLUENT = True
except Exception:
    _FluentInfoBar = _FluentInfoBarPosition = _FluentSegmented = None
    _FluentTheme = _fluent_set_theme = _fluent_set_color = None
    HAVE_FLUENT = False


class _InfoBar(QFrame):
    """Floating notification bar (the Fluent *InfoBar* pattern, as in
    PyQt-Fluent-Widgets / WinUI): a card that slides in at the top of
    the window with a coloured severity dot, message and close
    button, auto-dismissing after a few seconds.  Replaces relying
    on the status bar alone — users kept missing save/OCR messages
    that only appeared in the thin bottom strip.
    """

    _COLORS = {"success": "#14b8a6", "info": "#818cf8",
               "warn": "#f59e0b", "error": "#f43f5e"}

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setProperty("class", "infoBar")
        self.setObjectName("infoBar")
        layout = QHBoxLayout(self)
        layout.setContentsMargins(14, 9, 10, 9)
        layout.setSpacing(10)
        self._dot = QLabel("●")
        self._dot.setStyleSheet("font-size: 11pt;")
        self._text = QLabel("")
        self._text.setWordWrap(True)
        close_btn = QPushButton("✕")
        close_btn.setProperty("class", "secondary")
        close_btn.setObjectName("secondary")
        close_btn.clicked.connect(self.hide)
        layout.addWidget(self._dot)
        layout.addWidget(self._text, 1)
        layout.addWidget(close_btn)
        self._timer = QTimer(self)
        self._timer.setSingleShot(True)
        self._timer.setInterval(4200)
        self._timer.timeout.connect(self.hide)
        self.hide()

    def show_message(self, text: str, kind: str = "info") -> None:
        if not text:
            return
        self._dot.setStyleSheet(
            f"font-size: 11pt; color: {self._COLORS.get(kind, self._COLORS['info'])};")
        self._text.setText(str(text))
        self._reposition()
        # A parentless-layout overlay doesn't auto-size from its
        # layout: without adjustSize the wrapped text gets clipped
        # to the initial ~22px height (seen in screenshot QA).
        self.setMinimumHeight(46)
        self.adjustSize()
        self.show()
        self.raise_()
        self._timer.start()

    def _reposition(self) -> None:
        parent = self.parentWidget()
        if parent is None:
            return
        w = min(580, max(320, parent.width() - 48))
        self.setFixedWidth(w)
        # Below toolbar + tab strip, floating over the page content.
        self.move((parent.width() - w) // 2, 108)


class MainWindow(QMainWindow):
    def __init__(self, db_path=None, open_path: str | None = None, parent=None):
        super().__init__(parent)
        self.setWindowTitle("LinguaMaster — معلم زبان از روی کتاب شما")
        self.resize(1420, 920)
        self.setMinimumSize(1050, 650)
        _icon = make_app_icon()
        if _icon is not None:
            self.setWindowIcon(_icon)

        self.db = Database(db_path or core_paths.database_path())
        # One-time visual migration: the redesigned dark theme becomes
        # the default on first launch after the update (existing users
        # keep full freedom to switch back in تنظیمات afterwards).
        if self.db.get_setting("ui_v2", "") != "1":
            self.db.set_setting("theme", "dark")
            self.db.set_setting("ui_v2", "1")
        self.settings = {
            "online": self.db.get_setting("online", "0") == "1",
            "tts": self.db.get_setting("tts", "1") == "1",
            "tts_rate": self._float_setting("tts_rate", 0.0),
            "tts_voice": self.db.get_setting("tts_voice", "") or "",
            "daily_goal": int(self._float_setting("daily_goal", 20)),
            "theme": self.db.get_setting("theme", "dark") or "dark",
            "zoom": self._float_setting("zoom", 1.15),
        }
        self.dictionary = Dictionary(cache=self.db, online=self.settings["online"])
        self.translator = Translator(self.dictionary, online=self.settings["online"])
        self.grammar = GrammarAnalyzer(self.dictionary)
        self.lessons = LessonEngine(self.dictionary, self.translator, self.grammar)
        self.tutor = OfflineTutor(self.dictionary, translator=self.translator)
        # Text-to-speech engine/plugin loading can take seconds on Windows;
        # create it lazily on first use instead of at startup.
        self._speech: SpeechService | None = None
        self._vocab_search_pending: tuple[str, int] | None = None
        self._vocab_timer = QTimer(self)
        self._vocab_timer.setInterval(0)
        self._vocab_timer.timeout.connect(self._vocab_search_step)
        # Debounced last-page save: scrolling crosses many pages/sec, and
        # writing each to SQLite on the UI thread added scroll jank.
        self._page_save_timer = QTimer(self)
        self._page_save_timer.setSingleShot(True)
        self._page_save_timer.setInterval(800)
        self._page_save_timer.timeout.connect(self._flush_page_save)
        self._pending_page_save = None
        self.setAcceptDrops(True)

        self.current_book: PdfBook | None = None
        self.current_book_row: dict | None = None
        self.current_lesson: Lesson | None = None
        self.focus_word = ""
        self.focus_sentence = ""
        self.focus_page = 0

        # Fluent theme must be set BEFORE _build_ui creates any
        # qfluentwidgets widgets: CardWidget (and friends) capture
        # their theme stylesheet at creation, so syncing afterwards
        # left chart cards painted light inside the dark theme.
        self._sync_fluent_theme(self.settings["theme"])
        self._build_ui()
        self._info_bar = _InfoBar(self)
        self._connect()
        self._apply_theme(self.settings["theme"])
        self.reading_timer = QTimer(self)
        self.reading_timer.setInterval(30000)
        self.reading_timer.timeout.connect(self._tick_reading_seconds)
        self.reading_timer.start()
        # Warm the lazily-loaded dictionary libraries (lemminflect/CMU/
        # wordfreq) off the startup path so the first click stays instant.
        QTimer.singleShot(600, self._warm_caches)

        initial = open_path or self.db.get_setting("last_book", "")
        if initial and Path(initial).exists():
            try:
                self.open_pdf(initial)
            except Exception as exc:  # reopening last book must never break startup
                self.statusBar().showMessage(f"باز شدن آخرین کتاب ناموفق بود: {exc}", 6000)
        self.refresh_panels()

    # -- settings helpers -------------------------------------------------------
    def _float_setting(self, key: str, default: float) -> float:
        try:
            return float(self.db.get_setting(key, "") or default)
        except (TypeError, ValueError):
            return default

    def _save_setting(self, key: str, value) -> None:
        self.db.set_setting(key, str(value))
        self.settings[key] = value

    @property
    def speech(self) -> SpeechService:
        if self._speech is None:
            self._speech = SpeechService(
                rate=self.settings.get("tts_rate", 0.0),
                voice=self.settings.get("tts_voice", ""))
        return self._speech

    @speech.setter
    def speech(self, value: SpeechService | None) -> None:
        self._speech = value

    def _warm_caches(self) -> None:
        import threading

        def _warm() -> None:
            try:
                self.dictionary.lookup("books")
                self.dictionary.phonetics("hello")
                self.translator.reverse_lookup("کتاب")
            except Exception:
                pass

        threading.Thread(target=_warm, name="linguamaster-warmup", daemon=True).start()

    # -- UI construction ----------------------------------------------------------
    def _build_ui(self) -> None:
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Reading tab: reader + right-hand teaching panel
        reading = QWidget()
        reading_layout = QVBoxLayout(reading)
        reading_layout.setContentsMargins(12, 12, 12, 12)
        reading_layout.setSpacing(10)
        splitter = QSplitter()
        splitter.setHandleWidth(7)
        splitter.setChildrenCollapsible(False)
        self.reader = ReaderWidget()
        self.lesson_panel = LessonPanel()
        self.tutor_panel = TutorPanel()
        self.translator_panel = TranslatorPanel(self.translator, self.dictionary)
        splitter.addWidget(self.reader)
        # Side panels: Fluent SegmentedWidget (the WinUI segmented
        # control) over a QStackedWidget when qfluentwidgets is
        # present; plain QTabWidget otherwise.  self.side_tabs is the
        # stacked widget in both cases' API subset used elsewhere
        # (setCurrentIndex/current stack), so callers don't care.
        self._side_pages = {"lesson": self.lesson_panel,
                            "tutor": self.tutor_panel,
                            "translator": self.translator_panel}
        self.side_segmented = None
        if HAVE_FLUENT and _FluentSegmented is not None:
            side_box = QWidget()
            side_lay = QVBoxLayout(side_box)
            side_lay.setContentsMargins(0, 0, 0, 0)
            side_lay.setSpacing(8)
            self.side_segmented = _FluentSegmented(side_box)
            self.side_segmented.setFixedHeight(38)
            for _key, _title in (("lesson", "درس"), ("tutor", "معلم گفت‌وگویی"),
                                 ("translator", "مترجم")):
                self.side_segmented.addItem(routeKey=_key, text=_title)
            self.side_tabs = QStackedWidget()
            for _pg in (self.lesson_panel, self.tutor_panel, self.translator_panel):
                self.side_tabs.addWidget(_pg)
            # Pivot.currentItemChanged emits the routeKey string.
            # (addItem onClick is *not* used: the library invokes it
            # with the clicked bool, which clobbered a default-arg
            # lambda key — caught by the integration test below.)
            self.side_segmented.currentItemChanged.connect(
                lambda key: self.side_tabs.setCurrentWidget(self._side_pages[key]))
            self.side_segmented.setCurrentItem("lesson")
            side_lay.addWidget(self.side_segmented)
            side_lay.addWidget(self.side_tabs, 1)
            splitter.addWidget(side_box)
        else:
            self.side_tabs = QTabWidget()
            self.side_tabs.addTab(self.lesson_panel, "درس")
            self.side_tabs.addTab(self.tutor_panel, "معلم گفت‌وگویی")
            self.side_tabs.addTab(self.translator_panel, "مترجم")
            splitter.addWidget(self.side_tabs)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)
        splitter.setSizes([920, 500])
        reading_layout.addWidget(splitter)
        self.tabs.addTab(reading, "خواندن و یادگیری")

        self.vocab_panel = VocabPanel(self.db)
        self.tabs.addTab(self.vocab_panel, "واژگان")

        self.review_panel = ReviewPanel(self.db, self.dictionary)
        self.tabs.addTab(self.review_panel, "مرور (SRS)")

        self.test_panel = TestPanel(self.db, self.dictionary, self.lessons)
        self.tabs.addTab(self.test_panel, "آزمون")

        self.stats_panel = StatsPanel()
        self.tabs.addTab(self.stats_panel, "پیشرفت")

        self.notes_panel = NotesPanel(self.db)
        self.tabs.addTab(self.notes_panel, "یادداشت‌ها")

        self.settings_panel = SettingsPanel()
        self.tabs.addTab(self.settings_panel, "تنظیمات")
        self.settings_panel.set_values(self.settings)
        self.translator_panel.set_online(self.settings["online"])

        self._build_toolbar()
        self.status_book = QLabel("کتابی باز نیست")
        self.status_page = QLabel("")
        self.status_stats = QLabel("")
        for _lbl in (self.status_book, self.status_page, self.status_stats):
            _lbl.setProperty("class", "statusPill")
            _lbl.setObjectName("statusPill")
        # Permanent (right-hand) side: plain addWidget shares the left
        # slot with showMessage() and the texts overlapped into mush.
        self.statusBar().addPermanentWidget(self.status_book)
        self.statusBar().addPermanentWidget(self.status_page)
        self.statusBar().addPermanentWidget(self.status_stats)

    def _build_toolbar(self) -> None:
        toolbar = self.addToolBar("ابزارها")
        toolbar.setMovable(False)
        toolbar.setObjectName("mainToolbar")
        toolbar.setIconSize(QSize(18, 18))

        def act(text, slot, shortcut=""):
            a = QAction(text, self)
            a.triggered.connect(slot)
            if shortcut:
                a.setShortcut(shortcut)
            toolbar.addAction(a)
            return a

        act("باز کردن PDF", self._open_dialog, "Ctrl+O")
        act("کتابخانه", self._show_library)
        act("نشانک", self._add_bookmark, "Ctrl+B")
        act("هایلایت انتخاب", self._highlight_current, "Ctrl+H")
        act("ذخیره کلمه", lambda: self._save_current_vocab("learning"), "Ctrl+S")
        act("گفتن", self._speak_focus, "Ctrl+T")
        act("راهنما", self._show_help)
        # find shortcut focuses the reader search box
        find_action = QAction("جست‌وجو در کتاب", self)
        find_action.setShortcut("Ctrl+F")
        find_action.triggered.connect(lambda: self.reader._find_edit.setFocus())
        toolbar.addAction(find_action)

    # -- wiring ---------------------------------------------------------------------
    def _connect(self) -> None:
        self.tutor.book_text_provider = self.reader.book_text
        self.reader.ocr_store = self.db  # persistent OCR cache across sessions
        self.reader.hover_provider = self._hover_text_for
        self.reader.wordSelected.connect(self._on_word_hit)
        self.reader.sentenceSelected.connect(self._on_sentence_hit)
        self.reader.regionSelected.connect(self._on_region)
        self.reader.currentPageChanged.connect(self._on_page_changed)
        self.reader.zoomChanged.connect(lambda z: self._save_setting("zoom", round(float(z), 3)))
        self.reader.searchHit.connect(self._on_search_hit)
        self.reader.pdfDropped.connect(self.open_pdf)
        self.reader.notice.connect(self._show_notice)
        self.reader.searchProgress.connect(self._on_search_progress)

        self.lesson_panel.saveWord.connect(self._save_current_vocab)
        self.lesson_panel.speakText.connect(self._speak)
        self.lesson_panel.lookupWord.connect(self._lookup_word)

        self.tutor_panel.sendMessage.connect(self._ask_tutor)
        self.translator_panel.onlineToggled.connect(self._set_online)

        self.vocab_panel.wordActivated.connect(self._activate_vocab_word)
        self.vocab_panel.reviewSelected.connect(self._review_rows)
        self.review_panel.reviewed.connect(self.refresh_panels)
        self.settings_panel.applyRequested.connect(self._apply_settings)

    # -- book handling ----------------------------------------------------------------
    def _open_dialog(self) -> None:
        path, _ = QFileDialog.getOpenFileName(
            self, "انتخاب کتاب PDF", "", "PDF (*.pdf)")
        if path:
            self.open_pdf(path)

    # -- drag & drop: drop a PDF file anywhere on the window to open it --------
    def dragEnterEvent(self, event):  # noqa: N802
        if pdf_paths_from_mime(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event):  # noqa: N802
        if pdf_paths_from_mime(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):  # noqa: N802
        paths = pdf_paths_from_mime(event.mimeData())
        if paths:
            event.acceptProposedAction()
            if len(paths) > 1:
                self.statusBar().showMessage("فقط اولین فایل PDF باز شد.", 4000)
            self.open_pdf(paths[0])
        else:
            event.ignore()

    def open_pdf(self, path: str | Path, start_page: int | None = None) -> bool:
        path = Path(path)
        if not path.exists():
            QMessageBox.warning(self, "فایل پیدا نشد", f"این فایل وجود ندارد:\n{path}")
            return False
        if self.current_book is not None:
            self.reader.close_book()
            self.current_book.close()
            self.current_book = None
        try:
            book = PdfBook(path)
        except Exception as exc:
            QMessageBox.critical(self, "باز نشدن PDF", f"خطا در باز کردن فایل:\n{exc}")
            return False
        meta = book.metadata
        row = self.db.upsert_book(str(path), meta["title"], meta["author"], book.page_count)
        page = row.get("last_page", 0) if start_page is None else start_page
        self.current_book = book
        self.current_book_row = row
        self.statusBar().showMessage("در حال بارگذاری کتاب…", 8000)
        QApplication.processEvents()  # let the status message paint first
        self.reader.open_book(book, start_page=int(page or 0), zoom=self.settings["zoom"])
        self._save_setting("last_book", str(path))
        self.focus_sentence = ""
        self.focus_word = ""
        self.lesson_panel.clear()
        self.tutor_panel.append_system(self.tutor.greet(row.get("title") or path.stem))
        self.status_book.setText(f"{row.get('title') or path.name}")
        self._update_status_stats()
        self.refresh_panels()
        return True

    def _show_library(self) -> None:
        dialog = QDialog(self)
        dialog.setWindowTitle("کتابخانه")
        dialog.resize(720, 520)
        layout = QVBoxLayout(dialog)
        tabs = QTabWidget()
        books_list = QListWidget()
        for book in self.db.list_books():
            path = book.get("path", "")
            exists = Path(path).exists()
            item = QListWidgetItem(f"{book.get('title') or Path(path).name}  —  {book.get('pages',0)} صفحه  {'✓' if exists else '(فایل موجود نیست)'}")
            item.setData(256, path)  # Qt.UserRole
            books_list.addItem(item)
        if not books_list.count():
            books_list.addItem("(هنوز کتابی باز نشده است)")

        def _open_book_item(item) -> None:
            path = item.data(256)
            if path:
                dialog.accept()
                self.open_pdf(path)

        books_list.itemDoubleClicked.connect(_open_book_item)
        tabs.addTab(books_list, "کتاب‌های اخیر")

        marks_list = QListWidget()
        if self.current_book_row:
            for bm in self.db.list_bookmarks(self.current_book_row["id"]):
                item = QListWidgetItem(f"صفحه {bm['page'] + 1}  {bm.get('label','')}")
                item.setData(256, bm["page"])
                marks_list.addItem(item)
        if not marks_list.count():
            marks_list.addItem("(برای این کتاب نشانکی ثبت نشده است؛ با Ctrl+B نشانک بگذارید)")

        def _open_mark_item(item) -> None:
            page = item.data(256)
            if page is not None:
                dialog.accept()
                self.reader.go_to_page(int(page))

        marks_list.itemDoubleClicked.connect(_open_mark_item)
        tabs.addTab(marks_list, "نشانک‌های این کتاب")

        highlights_list = QListWidget()
        highlights = self.db.list_highlights(self.current_book_row["id"] if self.current_book_row else None)
        for hl in highlights:
            highlights_list.addItem(f"صفحه {hl['page'] + 1}: {hl['selected_text'][:90]}")
        if not highlights:
            highlights_list.addItem("(هنوز هایلایتی ثبت نشده است)")
        tabs.addTab(highlights_list, "هایلایت‌ها")
        layout.addWidget(tabs)
        close_btn = QPushButton("بستن")
        close_btn.clicked.connect(dialog.accept)
        layout.addWidget(close_btn)
        dialog.exec()

    def _add_bookmark(self) -> None:
        if not self.current_book_row or not self.reader.is_open():
            return
        page = self.reader.current_page
        self.db.add_bookmark(self.current_book_row["id"], page, f"صفحه {page + 1}")
        self.statusBar().showMessage(f"نشانک صفحه {page + 1} ثبت شد.", 3000)

    # -- focus / lesson flow ---------------------------------------------------------------
    def _sentence_rects(self, page: int, sentence: str) -> list[tuple]:
        if self.current_book is None:
            return []
        tokens = [w.lower() for w in text_words(sentence)]
        if not tokens:
            return []

        def clean(value) -> str:
            return re.sub(r"^[^\w]+|[^\w]+$", "", str(value).lower())

        page_words = self.current_book.page_words(page)
        texts = [clean(w[4]) for w in page_words]

        def rects(indices) -> list[tuple]:
            return [(float(page_words[i][0]), float(page_words[i][1]),
                     float(page_words[i][2]), float(page_words[i][3])) for i in indices]

        for start in range(len(texts)):
            if texts[start:start + len(tokens)] == tokens:
                return rects(range(start, start + len(tokens)))
        # Fallback: greedily match the token sequence in order (tolerates a
        # word or two of extraction noise) instead of marking every matching
        # word on the whole page.
        for start in range(len(texts)):
            if texts[start] != tokens[0]:
                continue
            indices = [start]
            want = 1
            for idx in range(start + 1, min(len(texts), start + len(tokens) + 8)):
                if want < len(tokens) and texts[idx] == tokens[want]:
                    indices.append(idx)
                    want += 1
            if want >= max(1, len(tokens) - 1):
                return rects(indices)
        return rects([texts.index(tokens[0])]) if tokens[0] in texts else []

    def _show_word(self, word: str, context_sentence: str = "", page: int | None = None) -> None:
        try:
            lesson = self.lessons.word_lesson(word, context_sentence)
        except Exception as exc:  # never fail silently (invisible on Windows)
            self.statusBar().showMessage(f"ساخت درس کلمه ناموفق بود: {exc}", 6000)
            return
        self.current_lesson = lesson
        self.focus_word = lesson.entry.word if lesson.entry else word
        self.focus_sentence = context_sentence
        if page is not None:
            self.focus_page = page
        self.lesson_panel.show_lesson(lesson)
        self._update_status_stats()

    def _show_sentence(self, sentence: str, page: int | None = None, focus_word: str = "") -> None:
        sentence = normalize_text(sentence).strip()
        if not sentence:
            return
        try:
            lesson = self.lessons.sentence_lesson(sentence, focus_word or self.focus_word)
        except Exception as exc:
            self.statusBar().showMessage(f"ساخت درس جمله ناموفق بود: {exc}", 6000)
            return
        self.current_lesson = lesson
        self.focus_sentence = sentence
        if focus_word:
            self.focus_word = focus_word
        if page is not None:
            self.focus_page = page
        self.lesson_panel.show_lesson(lesson)
        if self.current_book is not None and page is not None:
            self.reader.set_overlays(page, self._sentence_rects(page, sentence))
        self._update_status_stats()

    def _on_word_hit(self, hit) -> None:
        self.focus_page = hit.page
        self._show_word(hit.word, hit.sentence, hit.page)
        self.reader.set_overlays(hit.page, [hit.rect])

    def _on_sentence_hit(self, hit) -> None:
        self.focus_page = hit.page
        self._show_sentence(hit.sentence or hit.word, hit.page, hit.word)

    def _on_region(self, text: str, page: int, rect: tuple, _word_rects: list) -> None:
        self.focus_page = page
        toks = text_words(text)
        if len(toks) == 1:
            sentence = ""
            if self.current_book is not None:
                cx, cy = (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
                sentence = self.current_book.sentence_at(page, (cx, cy))
            self._show_word(toks[0], sentence, page)
        else:
            self._show_sentence(text, page, toks[0] if toks else "")

    def _on_search_hit(self, sentence: str, page: int) -> None:
        self.focus_page = page
        self._show_sentence(sentence, page)

    def _hover_text_for(self, word: str) -> str:
        """Hover definition preview for a word — the GoldenDict
        *Scan Popup* pattern: point at any word and its article
        (headword, pronunciation, part of speech, Persian meaning)
        appears right there, before any click.  Rich text, since
        QToolTip renders HTML; falls back to plain when unknown."""
        try:
            gloss = self.translator.gloss_word(word)
        except Exception:
            return ""
        from html import escape

        head = f"<b>{escape(word)}</b>"
        if gloss.ipa:
            head += f" &nbsp;<span style='color:#7dd3fc'>/{escape(gloss.ipa)}/</span>"
        lines = [head]
        meta = " • ".join(b for b in (gloss.pos or "", gloss.cefr or "") if b)
        if meta:
            lines.append(f"<span style='color:#8ea2bc'>{escape(meta)}</span>")
        if gloss.fa:
            lines.append(escape(gloss.fa))
        elif gloss.suggestion:
            lines.append(f"≈ {escape(gloss.suggestion)}")
        elif not gloss.ipa:
            return ""  # nothing known — no empty tooltip flicker
        return "<br>".join(lines)

    def _toast(self, text: str, kind: str = "info") -> None:
        """Notification toast (additive: the status bar keeps its
        message too).  Uses the qfluentwidgets InfoBar component
        when available; falls back to the hand-rolled _InfoBar."""
        if HAVE_FLUENT and _FluentInfoBar is not None:
            try:
                fn = {"success": _FluentInfoBar.success,
                      "warn": _FluentInfoBar.warning,
                      "warning": _FluentInfoBar.warning,
                      "error": _FluentInfoBar.error}.get(kind, _FluentInfoBar.info)
                fn(title="", content=str(text), duration=3200,
                   position=_FluentInfoBarPosition.TOP, parent=self)
                return
            except Exception:
                pass
        try:
            self._info_bar.show_message(text, kind)
        except Exception:
            pass

    def resizeEvent(self, event):  # noqa: N802
        super().resizeEvent(event)
        bar = getattr(self, "_info_bar", None)
        if bar is not None and bar.isVisible():
            bar._reposition()

    def _show_notice(self, msg: str) -> None:
        self.statusBar().showMessage(msg, 8000)
        self._toast(msg, "warn" if "OCR" in msg or "نشد" in msg else "info")
        # The status bar is easy to miss (and may be off-screen); when OCR
        # is simply not installed, say so in a dialog exactly once.
        if "rapidocr-onnxruntime" in msg and not getattr(self, "_ocr_hint_shown", False):
            self._ocr_hint_shown = True
            QMessageBox.information(
                self, "OCR برای PDF اسکن‌شده",
                "این کتاب اسکن تصویری است و متن قابل‌استخراج ندارد؛ برای اینکه کلیک روی "
                "کلمه‌ها و انتخاب متن کار کند، موتور OCR (rapidocr-onnxruntime) لازم است.\n\n"
                "این موتور روی پایتون ۳.۱۲ نصب می‌شود (روی ۳.۱۳ به بالا نصب نمی‌شود).\n"
                "ساده‌ترین راه: توی پوشه‌ی برنامه روی install.bat دابل‌کلیک کنید.\n\n"
                "یا دستی، داخل پوشه‌ی برنامه در cmd:\n"
                "py -3.12 -m pip install -r requirements.txt\n\n"
                "بعد برنامه را با run.bat دوباره باز کنید (خودش پایتون ۳.۱۲ را انتخاب می‌کند). "
                "تشخیص متن هر صفحه چند ثانیه طول می‌کشد و در پس‌زمینه انجام می‌شود.")

    def _on_search_progress(self, scanned: int, total: int, found: int) -> None:
        if total <= 0:
            return
        if scanned < total:
            self.statusBar().showMessage(
                f"در حال جست‌وجو در کتاب… {scanned} از {total} صفحه • {found} نتیجه", 2500)
        elif found == 0:
            self.statusBar().showMessage("نتیجه‌ای در کتاب پیدا نشد.", 4000)

    def _lookup_word(self, word: str) -> None:
        word = (word or "").strip()
        if word:
            self._show_word(word, self.focus_sentence, self.focus_page)

    def _activate_vocab_word(self, word: str) -> None:
        self.tabs.setCurrentIndex(0)
        if self.current_book is None:
            self._show_word(word, "")
            return
        # Scan incrementally (a few pages per tick) instead of freezing on
        # the whole book when the word is absent or near the end.
        self._vocab_search_pending = (word, 0)
        if not self._vocab_timer.isActive():
            self._vocab_timer.start()
        self._vocab_search_step()

    def _vocab_search_step(self) -> None:
        pending = self._vocab_search_pending
        if pending is None or self.current_book is None:
            self._vocab_timer.stop()
            return
        word, page = pending
        pattern = re.compile(r"\b" + re.escape(word) + r"\b", re.I)
        deadline = time.perf_counter() + 0.008
        total = self.current_book.page_count
        while page < total and time.perf_counter() < deadline:
            text = self.current_book.page_text(page)
            m = pattern.search(text)
            if m:
                self._vocab_search_pending = None
                self._vocab_timer.stop()
                context = sentence_around(text, m.start())
                self.reader.go_to_page(page)
                self._show_word(word, context, page)
                return
            page += 1
        if page >= total:
            self._vocab_search_pending = None
            self._vocab_timer.stop()
            self._show_word(word, "")
            return
        self._vocab_search_pending = (word, page)
        if not self._vocab_timer.isActive():
            self._vocab_timer.start()

    # -- saving / speaking / highlighting ------------------------------------------------------
    def _save_current_vocab(self, status: str = "learning") -> None:
        lesson = self.lesson_panel.lesson or self.current_lesson
        entry = None
        if lesson is not None and lesson.entry is not None:
            entry = lesson.entry
        elif self.focus_word:
            entry = self.dictionary.define(self.focus_word)
        if entry is None:
            self.statusBar().showMessage("کلمه‌ای انتخاب نشده است.", 3000)
            return
        source_book = ""
        if self.current_book_row:
            source_book = self.current_book_row.get("title") or self.current_book_row.get("path", "")
        self.db.save_vocab(
            entry,
            context_sentence=self.focus_sentence,
            source_book=source_book,
            source_page=int(self.focus_page) + 1,
            status=status,
        )
        self.statusBar().showMessage(f"«{entry.word}» در واژگان ذخیره شد ({status}).", 4000)
        self._toast(f"«{entry.word}» در واژگان ذخیره شد", "success")
        self.refresh_panels()

    def _highlight_current(self) -> None:
        if not self.current_book_row or not self.reader.is_open():
            return
        text = self.focus_sentence or self.focus_word
        if not text:
            self.statusBar().showMessage("متنی برای هایلایت انتخاب نشده است.", 3000)
            return
        page = self.focus_page if self.focus_sentence or self.focus_word else self.reader.current_page
        self.db.add_highlight(self.current_book_row["id"], page, text)
        self.reader.highlight_text_on_page(page, text)
        if self.focus_sentence:
            self.db.save_phrase(text, self.current_lesson.sentence_fa if self.current_lesson else "",
                                source_book=self.current_book_row.get("path", ""), source_page=page + 1)
        self.statusBar().showMessage("هایلایت ذخیره شد.", 3000)
        self.refresh_panels()

    def _speak(self, text: str) -> None:
        if not self.settings.get("tts", True):
            self.statusBar().showMessage("صدای سیستم در تنظیمات خاموش است.", 3000)
            return
        language = "fa-IR" if detect_language(text) == "fa" else "en-US"
        if self.speech.speak(text, language):
            self.statusBar().showMessage("در حال گفتن…", 2000)
        else:
            self.statusBar().showMessage("گفتن صدا ناموفق بود.", 3000)

    def _speak_focus(self) -> None:
        text = self.focus_sentence or self.focus_word
        if text:
            self._speak(text)

    # -- tutor -----------------------------------------------------------------------------------
    def _ask_tutor(self, text: str) -> None:
        try:
            answer = self.tutor.respond(
                text, context_sentence=self.focus_sentence, focus_word=self.focus_word)
        except Exception as exc:
            answer = f"پاسخ ساخته نشد: {exc}"
        self.tutor_panel.append_exchange(text, answer)

    # -- page / settings ---------------------------------------------------------------------------
    def _on_page_changed(self, page: int) -> None:
        self.status_page.setText(f"صفحه {page + 1} از {self.reader.page_count}")
        if self.current_book_row:
            self._pending_page_save = page
            self._page_save_timer.start()  # restart = debounce while scrolling

    def _flush_page_save(self) -> None:
        if self._pending_page_save is not None and self.current_book_row:
            try:
                self.db.touch_book_page(self.current_book_row["id"], self._pending_page_save)
            except Exception:
                pass
        self._pending_page_save = None

    def _tick_reading_seconds(self) -> None:
        if self.reader.is_open():
            try:
                self.db.log_seconds(30)
            except Exception:
                pass

    def _set_online(self, value: bool) -> None:
        self._save_setting("online", "1" if value else "0")
        self.settings["online"] = bool(value)
        self.dictionary.online = bool(value)
        self.translator.online = bool(value)
        self.translator_panel.set_online(bool(value))
        self.settings_panel.online_box.blockSignals(True)
        self.settings_panel.online_box.setChecked(bool(value))
        self.settings_panel.online_box.blockSignals(False)
        self.statusBar().showMessage("ترجمه آنلاین " + ("فعال" if value else "غیرفعال") + " شد.", 3000)

    @staticmethod
    def _sync_fluent_theme(theme: str) -> None:
        if not HAVE_FLUENT:
            return
        try:
            _fluent_set_theme(_FluentTheme.DARK if theme == "dark" else _FluentTheme.LIGHT)
            _fluent_set_color(QColor("#d97706" if theme == "sepia" else "#0d9488"))
        except Exception:
            pass

    def _apply_theme(self, theme: str) -> None:
        QApplication.instance().setStyleSheet(stylesheet(theme))
        self.reader.set_reader_background(reader_background(theme))
        self._sync_fluent_theme(theme)

    def _apply_settings(self) -> None:
        values = self.settings_panel.values()
        self._save_setting("online", "1" if values["online"] else "0")
        self._save_setting("tts", "1" if values["tts"] else "0")
        self._save_setting("tts_rate", values["tts_rate"])
        self._save_setting("tts_voice", values.get("tts_voice", ""))
        self._save_setting("daily_goal", values["daily_goal"])
        self._save_setting("theme", values["theme"])
        self.settings.update(values)
        self.dictionary.online = bool(values["online"])
        self.translator.online = bool(values["online"])
        self.translator_panel.set_online(bool(values["online"]))
        if self._speech is not None:
            self._speech.set_rate(float(values["tts_rate"]))
            self._speech.set_voice(values.get("tts_voice", ""))
        self._apply_theme(values["theme"])
        if self.reader.is_open():
            self.reader.set_zoom(float(values["zoom"]))
        self.refresh_panels()
        self.statusBar().showMessage("تنظیمات اعمال شد.", 3000)
        self._toast("تنظیمات اعمال شد", "success")

    # -- panels / status --------------------------------------------------------------------------------
    def refresh_panels(self) -> None:
        try:
            self.vocab_panel.refresh()
        except Exception:
            pass
        stats = None
        try:
            stats = self.db.stats()
            self.stats_panel.refresh(stats, int(self.settings.get("daily_goal", 20)))
        except Exception:
            pass
        try:
            self.notes_panel.refresh()
        except Exception:
            pass
        try:
            self.test_panel.refresh()
        except Exception:
            pass
        self._update_status_stats(stats)

    def _update_status_stats(self, stats: dict | None = None) -> None:
        try:
            if stats is None:
                # Called on every word/sentence selection; the aggregate
                # SQL is pointless to re-run more often than every 5s.
                if time.monotonic() - getattr(self, "_stats_at", 0.0) < 5.0:
                    return
                stats = self.db.stats()
                self._stats_at = time.monotonic()
            self.status_stats.setText(
                f"{stats['streak']} روز پیاپی  •  XP {stats['xp']}  •  سررسید: {stats['due']}")
        except Exception:
            pass

    def _review_rows(self, rows: list[dict]) -> None:
        self.tabs.setCurrentIndex(2)
        self.review_panel.restart(rows)

    def _show_help(self) -> None:
        text = (
            "راهنمای سریع LinguaMaster\n\n"
            "۱) با «باز کردن PDF» (Ctrl+O) کتاب انگلیسی‌تان را باز کنید، یا فایل PDF را از Explorer روی پنجره برنامه بکشید و رها کنید (Drag & Drop).\n"
            "۲) روی یک کلمه کلیک کنید: معنی فارسی (دوزبانه)، تعریف انگلیسی (تک‌زبانه)، تلفظ، مثال، مترادف/متضاد و خانواده‌ی کلمه همان‌جا نمایش داده می‌شود.\n"
            "۳) روی یک جمله دابل‌کلیک کنید: ترجمه، جدول کلمه‌به‌کلمه و تحلیل گرامری جمله نمایش داده می‌شود.\n"
            "۴) با کشیدن موس روی صفحه چند کلمه/جمله را انتخاب کنید.\n"
            "۵) کلمه‌ها را با «ذخیره در واژگان» وارد مرور هوشمند (SRS) کنید؛ برای کلمه‌های معروف «می‌دانم» را بزنید.\n"
            "۶) در تب «معلم گفت‌وگویی» از استاد آفلاین سؤال بپرسید: ترجمه، معنی، گرامر، مثال، آزمون.\n"
            "۷) در تب «مرور» فلش‌کارت و آزمون تمرین کنید تا کلمه‌ها در حافظه بمانند.\n"
            "میانبرها: Ctrl+O باز کردن، Ctrl+F جست‌وجو، Ctrl+B نشانک، Ctrl+S ذخیره‌ی کلمه، Ctrl+T گفتن.\n"
            "داده‌ها محلی ذخیره می‌شوند؛ ترجمه آنلاین (MyMemory/Wiktionary) فقط با فعال‌کردن گزینه‌اش در تنظیمات استفاده می‌شود."
        )
        QMessageBox.information(self, "راهنما", text)

    def closeEvent(self, event):  # noqa: N802
        try:
            self._flush_page_save()
        except Exception:
            pass
        try:
            self.reading_timer.stop()
        except Exception:
            pass
        try:
            if self.current_book is not None:
                self.current_book.close()
        except Exception:
            pass
        try:
            self.db.close()
        except Exception:
            pass
        super().closeEvent(event)
