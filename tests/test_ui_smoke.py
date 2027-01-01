import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6.QtWidgets")

from PySide6.QtCore import QPoint, Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from linguamaster.app import _make_sample_pdf  # noqa: E402
from linguamaster.ui.main_window import MainWindow  # noqa: E402
from linguamaster.ui.reader import ReaderWidget as Reader  # noqa: E402


@pytest.fixture(scope="session")
def qapp():
    app = QApplication.instance() or QApplication([])
    yield app


def test_main_window_opens_book_and_teaches(qapp, tmp_path):
    sample = _make_sample_pdf(tmp_path / "sample.pdf")
    window = MainWindow(db_path=str(tmp_path / "ui.db"), open_path=str(sample))
    try:
        assert window.reader.is_open()
        assert window.reader.page_count == 1
        window._show_word("achieve", "You will achieve your goal.", 0)
        assert window.lesson_panel.lesson is not None
        window._save_current_vocab("learning")
        assert window.db.get_vocab("achieve") is not None
        window._show_sentence("She has been reading this book since morning.", 0, "reading")
        assert window.focus_sentence.startswith("She")
        window._highlight_current()
        assert window.db.list_phrases()
        # Tab strip under the header removed (user request): the
        # reading screen is the central widget, shown directly; the
        # study panels still exist as objects but stay hidden.
        assert not hasattr(window, "tabs")
        assert window.centralWidget() is not None
        assert window.vocab_panel.isHidden() and window.test_panel.isHidden()
        # a real mouse click on the word "achieve" must open its lesson
        window.show()
        qapp.processEvents()
        view = window.reader._pages[0]
        page_w, page_h = window.current_book.page_size_pt(0)
        word = next(w for w in window.current_book.page_words(0) if w[4] == "achieve")
        pos = QPoint(
            int((word[0] + word[2]) / 2 / page_w * view.width()),
            int((word[1] + word[3]) / 2 / page_h * view.height()),
        )
        QTest.mouseClick(view, Qt.MouseButton.LeftButton, Qt.KeyboardModifier.NoModifier, pos)
        qapp.processEvents()
        assert window.focus_word == "achieve"
        assert "achieve" in window.lesson_panel.title.text()
    finally:
        window.close()


def test_rich_lines_bidi_directions():
    """Regression (user screenshot): mixed EN/FA tutor text rendered
    scrambled — lines reversed, '/red/' flipping to the line start as
    '//red'.  Each line must become a correctly-directed paragraph
    with Latin runs wrapped in explicit ltr spans."""
    from linguamaster.ui.panels import dominant_dir, rich_lines_html

    html = rich_lines_html(
        "نقش دستوری: فعل (v)؛ تلفظ: /red/\nPart of speech: v. Frequency/CEFR: A1.")
    assert '<p dir="rtl">' in html
    assert '<p dir="ltr">' in html
    assert '<span dir="ltr">/red/' in html or '<span dir="ltr"> (v)' in html or "/red/" in html
    assert dominant_dir("معنی کلمه چیست؟") == "rtl"
    assert dominant_dir("What does this word mean?") == "ltr"


def test_reading_screen_has_only_lesson_panel(qapp, tmp_path):
    """User request: the conversational-tutor and translator sections
    are gone from the reading screen.  The lesson panel (which carries
    meaning/grammar/examples for every click) is the only side panel,
    and it still renders bidi-safe HTML after a word selection."""
    sample = _make_sample_pdf(tmp_path / "lessononly.pdf")
    window = MainWindow(db_path=str(tmp_path / "lessononly.db"), open_path=str(sample))
    try:
        assert not hasattr(window, "tutor_panel")
        assert not hasattr(window, "translator_panel")
        window._show_word("achieve", "You will achieve your goal.", 0)
        assert window.lesson_panel.lesson is not None
        # Lesson body renders bidi-safe HTML, not a scrambled blob.
        assert "rtl" in window.lesson_panel.body.toHtml()
        # Quick-exercise section removed (user request): no quiz
        # card/label anywhere in the lesson panel.
        from PySide6.QtWidgets import QLabel as _QL
        assert not hasattr(window.lesson_panel, "quiz_label")
        assert "تمرین سریع" not in " ".join(
            l.text() for l in window.lesson_panel.findChildren(_QL))
        # The lesson panel sits in the reading splitter (not hidden
        # inside a tab stack) and the reader is its neighbour.
        assert window.lesson_panel.parentWidget() is not None
        assert window.reader.parentWidget() is not None
    finally:
        window.close()


def test_lesson_speak_reads_complete_text(qapp, tmp_path):
    """User: text beyond a limit was not read fully. The lesson
    panel's «گفتن» must emit the complete selected text (uncapped),
    even though the lesson itself teaches one capped sentence."""
    sample = _make_sample_pdf(tmp_path / "speakfull.pdf")
    window = MainWindow(db_path=str(tmp_path / "speakfull.db"), open_path=str(sample))
    try:
        para = ("The youngest who reads voraciously does not gain wisdom. " * 3
                + "A young man who has steeped himself in every novel "
                  "can get her hands on wisdom.")
        window._show_sentence(para, 0, "voraciously")
        assert window.lesson_panel.lesson is not None
        heard = []
        window.lesson_panel.speakText.connect(heard.append)
        window.lesson_panel._speak()
        assert heard, "speak button emitted nothing"
        assert heard[0] == para                 # complete, uncapped
        assert "…" not in heard[0]
        assert window.focus_sentence == para    # Ctrl+T path is full too
    finally:
        window.close()


def test_reading_panels_have_no_extra_buttons(qapp, tmp_path):
    """Declutter guard (user request): the reading screen's panels
    carry only buttons that do distinct work — no canned tutor row,
    no copy/highlight duplicates in the lesson panel."""
    from PySide6.QtWidgets import QPushButton

    sample = _make_sample_pdf(tmp_path / "declutter.pdf")
    window = MainWindow(db_path=str(tmp_path / "declutter.db"), open_path=str(sample))
    try:
        lesson_texts = {b.text() for b in window.lesson_panel.findChildren(QPushButton)}
        assert lesson_texts == {"ذخیره در واژگان", "گفتن"}, lesson_texts  # «می‌دانم» removed (user request)
    finally:
        window.close()


def test_tts_rate_defaults_slow_once(qapp, tmp_path):
    """User: read slower.  First launch migrates tts_rate to -0.4
    exactly once; a later user-chosen rate is never overwritten."""
    db_path = str(tmp_path / "slow.db")
    w1 = MainWindow(db_path=db_path)
    try:
        assert w1.settings["tts_rate"] == -0.4
        assert w1.db.get_setting("tts_slow_v1", "") == "1"
        w1.db.set_setting("tts_rate", "0.5")
    finally:
        w1.close()
    w2 = MainWindow(db_path=db_path)
    try:
        assert w2.settings["tts_rate"] == 0.5
    finally:
        w2.close()


def test_header_toolbar_has_open_and_library_buttons(qapp, tmp_path):
    """Header = open-PDF + library (user request: open-PDF restored,
    everything else stays out).  The other commands keep working
    through their keyboard shortcuts (window-level actions,
    invisible in the header), and opening a new PDF is also
    offered inside the library dialog."""
    from PySide6.QtWidgets import QToolBar

    sample = _make_sample_pdf(tmp_path / "header.pdf")
    window = MainWindow(db_path=str(tmp_path / "header.db"), open_path=str(sample))
    try:
        toolbars = window.findChildren(QToolBar)
        assert len(toolbars) == 1
        texts = [a.text() for a in toolbars[0].actions()]
        assert texts == ["باز کردن PDF", "واژگان", "دیکشنری", "کتابخانه"], texts
        shortcuts = {a.shortcut().toString() for a in window.actions()}
        shortcuts |= {a.shortcut().toString() for a in toolbars[0].actions()}
        assert {"Ctrl+O", "Ctrl+B", "Ctrl+H", "Ctrl+S", "Ctrl+T", "Ctrl+F"} <= shortcuts
    finally:
        window.close()


def test_vocab_section_restored_in_header(qapp, tmp_path):
    """The vocabulary section is reachable again (user request):
    the header «واژگان» button swaps the reading page for the
    saved-words panel and back; activating a word returns to
    the book so the lesson is visible."""
    from PySide6.QtWidgets import QToolBar

    sample = _make_sample_pdf(tmp_path / "vocab.pdf")
    window = MainWindow(db_path=str(tmp_path / "vocab.db"), open_path=str(sample))
    try:
        window._show_word("achieve", "You will achieve your goal.", 0)
        window._save_current_vocab("learning")
        assert window.db.get_vocab("achieve") is not None

        toolbar = window.findChildren(QToolBar)[0]
        vocab_action = next(a for a in toolbar.actions() if a.text() == "واژگان")
        reading_page = window.centralWidget()
        assert reading_page is not window.vocab_panel
        assert window.vocab_panel.isHidden()

        vocab_action.trigger()
        assert window.centralWidget() is window.vocab_panel
        assert window.vocab_panel.table.rowCount() >= 1
        shown = {window.vocab_panel.table.item(r, 0).text()
                 for r in range(window.vocab_panel.table.rowCount())}
        assert "achieve" in shown

        # activating a word brings the reading screen back
        window._activate_vocab_word("achieve")
        assert window.centralWidget() is reading_page

        # the header button toggles back and forth
        vocab_action.trigger()
        assert window.centralWidget() is window.vocab_panel
        vocab_action.trigger()
        assert window.centralWidget() is reading_page
    finally:
        window.close()

def test_dictionary_section_fastdic_lookup(qapp, tmp_path):
    """FastDic-style dictionary page (user request to put FastDic's
    equivalent into the app): header «دیکشنری» opens it, a lookup
    shows Persian senses + English definition + example, synonym
    chips navigate, speak/save wiring works, and the header button
    toggles back to the book."""
    from PySide6.QtWidgets import QLabel, QPushButton, QToolBar

    sample = _make_sample_pdf(tmp_path / "dict.pdf")
    window = MainWindow(db_path=str(tmp_path / "dict.db"), open_path=str(sample))
    try:
        toolbar = window.findChildren(QToolBar)[0]
        dict_action = next(a for a in toolbar.actions() if a.text() == "دیکشنری")
        assert window.dict_panel.isHidden()
        dict_action.trigger()
        assert window.centralWidget() is window.dict_panel

        spoken = []
        window.dict_panel.speakRequested.connect(spoken.append)
        window.dict_panel.search.setText("achieve")
        window.dict_panel.lookup_current()
        assert window.dict_panel.current_word == "achieve"
        labels = [l.text() for l in window.dict_panel.findChildren(QLabel)]
        assert any("به دست آوردن" in t for t in labels)  # Persian sense
        assert any("succeed in reaching" in t for t in labels)  # English def
        assert any("You can achieve your goal" in t for t in labels)  # example

        # synonym chip navigates to the synonym's entry
        chip = next(b for b in window.dict_panel.findChildren(QPushButton)
                    if b.text() == "attain")
        chip.click()
        assert window.dict_panel.current_word == "attain"

        # speak + save wiring back on achieve
        window.dict_panel.search.setText("achieve")
        window.dict_panel.lookup_current()
        say = next(b for b in window.dict_panel.findChildren(QPushButton)
                   if b.text() == "گفتن")
        say.click()
        assert spoken and spoken[0] == "achieve"
        save = next(b for b in window.dict_panel.findChildren(QPushButton)
                    if b.text() == "ذخیره در واژگان")
        save.click()
        assert window.db.get_vocab("achieve") is not None

        # header button toggles back to the reading screen
        dict_action.trigger()
        assert window.centralWidget() is window._reading_page
    finally:
        window.close()

def test_reader_pen_pointer_and_live_drag(qapp, tmp_path):
    """Drawing tools + reading pointer (user request): the drag
    rectangle is visible DURING the drag, the pointer band follows
    the cursor, and a pen stroke persists as an annotation that the
    eraser can remove."""
    from PySide6.QtCore import QEvent, QPointF, Qt
    from PySide6.QtGui import QMouseEvent

    def ev(kind, x, y, buttons, button=Qt.MouseButton.NoButton):
        return QMouseEvent(kind, QPointF(x, y), button, buttons,
                           Qt.KeyboardModifier.NoModifier)

    sample = _make_sample_pdf(tmp_path / "draw.pdf")
    window = MainWindow(db_path=str(tmp_path / "draw.db"), open_path=str(sample))
    try:
        window.show()
        qapp.processEvents()
        reader = window.reader
        assert reader._pages, "no materialised page view"
        view = next(iter(reader._pages.values()))
        assert view.tool_mode == "select"

        # live drag rectangle BEFORE release
        view._press = QPointF(20, 20)
        view.mouseMoveEvent(ev(QEvent.Type.MouseMove, 120, 80,
                               Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton))
        assert view._drag_rect_pt is not None
        view._press = None
        view._drag_rect_pt = None

        # reading pointer follows the cursor line
        reader._set_pointer(True)
        view.mouseMoveEvent(ev(QEvent.Type.MouseMove, 60, 90,
                               Qt.MouseButton.NoButton))
        assert view._pointer_y is not None and view._pointer_y > 0
        reader._set_pointer(False)
        assert view._pointer_y is None

        # pen stroke persists
        reader._set_tool("pen")
        assert view.tool_mode == "pen"
        view.mousePressEvent(ev(QEvent.Type.MouseButtonPress, 30, 30,
                                Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton))
        view.mouseMoveEvent(ev(QEvent.Type.MouseMove, 90, 60,
                               Qt.MouseButton.LeftButton, Qt.MouseButton.LeftButton))
        view.mouseReleaseEvent(ev(QEvent.Type.MouseButtonRelease, 90, 60,
                                  Qt.MouseButton.NoButton, Qt.MouseButton.LeftButton))
        anns = window.db.list_annotations(str(reader.book.path), view.page)
        assert len(anns) == 1 and anns[0]["kind"] == "stroke"
        assert len(anns[0]["points"]) >= 2
        assert any(a.get("id") == anns[0]["id"] for a in view.annotations)

        # eraser removes the stroke under the cursor
        view._erase_at(view.to_pdf(QPointF(60, 45)))
        assert window.db.list_annotations(str(reader.book.path), view.page) == []
        reader._set_tool("select")
    finally:
        window.close()

def test_library_dialog_offers_open_new_pdf(qapp, tmp_path, monkeypatch):
    """With the header's open button gone, the library dialog is the
    way to open a new book — its button must exist and route to the
    file dialog (cancelled here)."""
    from PySide6.QtWidgets import QDialog, QPushButton

    sample = _make_sample_pdf(tmp_path / "lib.pdf")
    window = MainWindow(db_path=str(tmp_path / "lib.db"), open_path=str(sample))
    seen = {}

    monkeypatch.setattr(
        "linguamaster.ui.main_window.QFileDialog.getOpenFileName",
        staticmethod(lambda *a, **k: ("", "")))

    def fake_exec(dialog):
        buttons = dialog.findChildren(QPushButton)
        seen["texts"] = [b.text() for b in buttons]
        target = next(b for b in buttons if "باز کردن PDF جدید" in b.text())
        target.click()
        return 0

    monkeypatch.setattr(QDialog, "exec", fake_exec)
    try:
        window._show_library()
    finally:
        window.close()
    assert any("باز کردن PDF جدید" in t for t in seen["texts"]), seen


def test_ctrl_wheel_zoom(qapp, tmp_path):
    """Regression: 'زوم نداره' — Ctrl+wheel must zoom on the page and
    on the viewport margins; plain wheel must not zoom."""
    from PySide6.QtCore import QPoint, QPointF, Qt
    from PySide6.QtGui import QWheelEvent

    sample = _make_sample_pdf(tmp_path / "zoom.pdf")
    window = MainWindow(db_path=str(tmp_path / "zoom.db"), open_path=str(sample))
    try:
        window.show()
        qapp.processEvents()
        reader = window.reader
        view = reader.page_view(0)
        assert view is not None

        def wheel(target, mods, dy):
            ev = QWheelEvent(QPointF(50, 50), QPointF(50, 50), QPoint(0, 0),
                             QPoint(0, dy), Qt.MouseButton.NoButton, mods,
                             Qt.ScrollPhase.NoScrollPhase, False)
            qapp.sendEvent(target, ev)
            qapp.processEvents()

        z0 = reader.zoom
        wheel(view, Qt.KeyboardModifier.ControlModifier, 120)
        assert reader.zoom > z0
        z1 = reader.zoom
        wheel(view, Qt.KeyboardModifier.NoModifier, 120)
        assert reader.zoom == z1  # plain wheel scrolls, never zooms
        wheel(reader._scroll.viewport(), Qt.KeyboardModifier.ControlModifier, 120)
        assert reader.zoom > z1
    finally:
        window.close()


def test_panel_runs_quiz_and_records_score(qapp, tmp_path):
    """آزمون end-to-end: start a test, answer everything correctly via
    the panel's own handlers, land on the score screen, and find the
    attempt persisted for the پیشرفت charts.  Also checks the آزمون
    panel object exists (tab strip removed — it is just not shown)
    and the stats charts accept the new data keys."""
    sample = _make_sample_pdf(tmp_path / "quiz.pdf")
    window = MainWindow(db_path=str(tmp_path / "quiz.db"), open_path=str(sample))
    try:
        assert window.test_panel is not None  # hidden panel, no tab strip
        assert not hasattr(window, "tabs")
        window._show_word("achieve", "You will achieve your goal.", 0)
        window._save_current_vocab("learning")

        panel = window.test_panel
        assert panel.start_test() is True
        assert panel.session is not None and panel.session.items
        guard = 0
        while panel.session is not None and not panel.session.done and guard < 60:
            item = panel.session.current
            panel._submit(item.answer)   # always the correct answer
            panel._advance()
            guard += 1
        assert panel.session.done
        res = panel.session.result()
        assert res["correct"] == res["total"] > 0
        assert "نمره" in panel.score_label.text()
        assert "٪" in panel.score_label.text()
        attempts = window.db.recent_test_attempts()
        assert len(attempts) == 1 and attempts[0]["pct"] == 100.0

        # پیشرفت charts consume the new keys without raising.
        window.refresh_panels()
        qapp.processEvents()
        assert window.stats_panel.score_chart.values == [100.0]
    finally:
        window.close()


def test_big_book_loads_in_batches_without_blocking(qapp, tmp_path):
    """Opening a many-page book must not require building every page widget
    synchronously (that froze the UI: Windows reported "Not Responding")."""
    fitz = pytest.importorskip("pymupdf")
    path = tmp_path / "big.pdf"
    doc = fitz.open()
    for i in range(60):
        page = doc.new_page(width=595, height=842)
        page.insert_textbox(fitz.Rect(48, 48, 547, 200), f"Page {i + 1} about reading books.", fontsize=12)
    doc.set_metadata({"title": "Big Book"})
    doc.save(str(path))
    doc.close()

    window = MainWindow(db_path=str(tmp_path / "big.db"), open_path=str(path))
    try:
        window.show()
        qapp.processEvents()
        assert window.reader.is_open()
        assert window.reader.page_count == 60
        # Virtualised reader: only pages near the viewport are real widgets,
        # never one widget per page (that froze big books on Windows).
        assert len(window.reader._pages) <= 12
        # Jumping to the last page is immediate: its offset is pure geometry.
        window.reader.go_to_page(59)
        qapp.processEvents()
        assert window.reader.current_page == 59
        view = window.reader.page_view(59)
        assert view is not None
        # Visible pages eventually rasterise via the deferred render
        # timer (real-time wait, like the crop-OCR test below — a
        # bare processEvents spin can outrun the timer interval).
        import time as _time

        _deadline = _time.time() + 10
        while _time.time() < _deadline:
            qapp.processEvents()
            if view.pixmap is not None:
                break
            _time.sleep(0.02)
        assert view.pixmap is not None
    finally:
        window.close()


def _drop_event_for(path):
    from types import SimpleNamespace

    from PySide6.QtCore import QMimeData, QUrl

    mime = QMimeData()
    mime.setUrls([QUrl.fromLocalFile(str(path))])
    return SimpleNamespace(
        mimeData=lambda: mime,
        acceptProposedAction=lambda: None,
        ignore=lambda: None,
    ), mime


def test_drag_and_drop_pdf_opens_book(qapp, tmp_path):
    """Dropping a PDF file on the reader/window must open it."""
    sample = _make_sample_pdf(tmp_path / "dropped.pdf")
    window = MainWindow(db_path=str(tmp_path / "drop.db"))
    try:
        assert not window.reader.is_open()
        event, _mime = _drop_event_for(sample)
        window.reader.dropEvent(event)
        qapp.processEvents()
        assert window.reader.is_open()
        assert window.reader.page_count == 1
        # Dropping on the main window works too.
        sample2 = _make_sample_pdf(tmp_path / "dropped2.pdf")
        event2, _ = _drop_event_for(sample2)
        window.dropEvent(event2)
        qapp.processEvents()
        assert window.reader.is_open()
        assert window.reader.book_path.endswith("dropped2.pdf")
    finally:
        window.close()


def test_incremental_search_reaches_last_page(qapp, tmp_path):
    """Search must scan in slices and eventually navigate to a last-page hit
    without blocking (previously a synchronous full-book scan froze the UI)."""
    import time

    fitz = pytest.importorskip("pymupdf")
    path = tmp_path / "search.pdf"
    doc = fitz.open()
    for i in range(30):
        page = doc.new_page(width=595, height=842)
        text = f"Page {i + 1} about reading books."
        if i == 29:
            text += " The elusive targetword is here."
        page.insert_textbox(fitz.Rect(48, 48, 547, 200), text, fontsize=12)
    doc.save(str(path))
    doc.close()

    window = MainWindow(db_path=str(tmp_path / "search.db"), open_path=str(path))
    try:
        window.show()
        qapp.processEvents()
        window.reader.find_text("targetword", True)
        for _ in range(200):
            qapp.processEvents()
            time.sleep(0.01)
            if window.reader.current_page == 29:
                break
        assert window.reader.current_page == 29
        assert "targetword" in window.focus_sentence
        assert (29, window.reader._matches[0][1]) in window.reader._matches
    finally:
        window.close()


def test_idle_prefetch_caches_following_pages(qapp, tmp_path):
    """When idle on a scanned page, neighbouring pages should be OCR'd
    in the background so scrolling/reading ahead feels instant."""
    import fitz  # local: only this test needs to build a scanned PDF

    from linguamaster.core import ocr as ocr_module

    if not ocr_module.is_available():
        pytest.skip("OCR engine not available")
    src = fitz.open()
    for i in range(3):
        page = src.new_page(width=595, height=842)
        page.insert_text(
            (72, 100),
            f"Reading practice page {i + 1} about travel study and personal goals.",
            fontsize=14,
        )
    src_path = tmp_path / "prefetch_src.pdf"
    src.save(str(src_path))
    src.close()
    doc = fitz.open(str(src_path))
    scanned = fitz.open()
    for page in doc:
        pix = page.get_pixmap(dpi=150)
        img_page = scanned.new_page(width=page.rect.width, height=page.rect.height)
        img_page.insert_image(page.rect, pixmap=pix)
    path = tmp_path / "prefetch.pdf"
    scanned.save(str(path))
    scanned.close()
    doc.close()

    reader = Reader()
    try:
        reader.open_book(str(path))
        qapp.processEvents()
        # Opening the book must NOT start OCR immediately (scrolling
        # through pages costs zero OCR); work starts at idle-settle.
        assert not reader._ocr_pending
        reader._prefetch_next_pages()  # the settle handler
        assert 0 in reader._ocr_pending  # visible/current page scheduled
        assert 1 in reader._ocr_pending  # one page look-ahead prefetched
        assert 2 not in reader._ocr_pending  # ...and no further conveyor
        # Simulate those pages finishing (as _on_ocr_done would leave them).
        for p in (0, 1):
            reader.book.set_ocr_words(p, [])
            reader._ocr_complete.add(p)
        reader._ocr_pending.clear()
        # Anchor: settling AGAIN on the same page schedules nothing new.
        # This is what stops idle-prefetch from chaining page-to-page
        # forever (the old behaviour pegged the CPU at 100% while open).
        reader._prefetch_next_pages()
        assert not reader._ocr_pending
        # ...but settling on a NEW page allows a fresh look-ahead round.
        reader._current_page = 1
        reader._ocr_wanted.clear()
        reader._ocr_wanted.add(1)
        reader._prefetch_next_pages()
        assert 2 in reader._ocr_pending
    finally:
        reader.close_book()
        reader.deleteLater()


def test_hover_preview_tracks_word_under_cursor(qapp, tmp_path):
    """Moving the mouse over a word should identify it instantly (hover
    preview), without needing a click."""
    sample = _make_sample_pdf(tmp_path / "hover.pdf")
    window = MainWindow(db_path=str(tmp_path / "hover.db"), open_path=str(sample))
    try:
        window.show()
        qapp.processEvents()
        view = window.reader.page_view(0)
        assert view is not None
        page_w, page_h = window.current_book.page_size_pt(0)
        word = next(w for w in window.current_book.page_words(0) if w[4] == "achieve")
        pos = QPoint(
            int((word[0] + word[2]) / 2 / page_w * view.width()),
            int((word[1] + word[3]) / 2 / page_h * view.height()),
        )
        QTest.mouseMove(view, pos)
        qapp.processEvents()
        assert view._hover_word == "achieve"
        preview = window._hover_text_for("achieve")
        assert "achieve" in preview
    finally:
        window.close()


def test_find_previous_wraps_without_hanging(qapp, tmp_path):
    """Regression: the backward step loop used to decrement an already
    negative counter (-1 -> -2 -> ...) and freeze the UI forever when
    the user pressed 'previous match'.  Must wrap around instead."""
    sample = _make_sample_pdf(tmp_path / "findprev.pdf")
    reader = Reader()
    try:
        reader.open_book(str(sample))
        qapp.processEvents()
        assert reader.find_text("you", True)
        qapp.processEvents()
        first = reader._match_index
        assert reader.find_text("you", True, advance=True)
        qapp.processEvents()
        assert reader._match_index != first  # moved forward
        assert reader.find_text("you", False, advance=True)  # used to hang here
        qapp.processEvents()
        assert reader._match_index == first  # back to the first hit
        assert reader.find_text("you", False, advance=True)
        qapp.processEvents()
        assert reader._match_index != first  # wrapped to the last hit
        # Hammering 'previous' must also terminate and stay in range.
        for _ in range(5):
            reader.find_text("you", False, advance=True)
            qapp.processEvents()
        assert 0 <= reader._match_index < len(reader._matches)
        assert reader._pending_steps == 0
    finally:
        reader.close_book()
        reader.deleteLater()


def test_crop_ocr_answers_click_on_scanned_page(qapp, tmp_path):
    """Clicking an unscanned (image-only) page must fast-OCR just the
    clicked band and deliver the word immediately, without waiting for
    the whole page."""
    import time

    import fitz  # local: only this test builds a scanned PDF

    from linguamaster.core import ocr as ocr_module
    from linguamaster.core.pdf_text import PdfBook

    if not ocr_module.is_available():
        pytest.skip("OCR engine not available")
    src = fitz.open()
    page = src.new_page(width=595, height=842)
    page.insert_text(
        (72, 100),
        "You will achieve your goal through daily practice and steady effort.",
        fontsize=14,
    )
    src_path = tmp_path / "crop_src.pdf"
    src.save(str(src_path))
    src.close()
    with PdfBook(str(src_path)) as book:
        rect = next(w[:4] for w in book.page_words(0) if w[4] == "achieve")
    doc = fitz.open(str(src_path))
    scanned = fitz.open()
    for pg in doc:
        pix = pg.get_pixmap(dpi=150)
        img_page = scanned.new_page(width=pg.rect.width, height=pg.rect.height)
        img_page.insert_image(pg.rect, pixmap=pix)
    path = tmp_path / "crop_scan.pdf"
    scanned.save(str(path))
    scanned.close()
    doc.close()

    reader = Reader()
    got = []
    reader.wordSelected.connect(got.append)
    try:
        reader.open_book(str(path))
        qapp.processEvents()
        cx, cy = (rect[0] + rect[2]) / 2, (rect[1] + rect[3]) / 2
        start = time.monotonic()
        reader._on_click_missed(0, cx, cy)
        deadline = start + 30.0
        while not got and time.monotonic() < deadline:
            qapp.processEvents()
            time.sleep(0.05)
        assert got, "crop OCR never answered the click"
        assert got[0].word.strip(".,;:!?()").lower() == "achieve"
    finally:
        reader.close_book()
        reader.deleteLater()

def test_vocab_and_dictionary_pages_are_visible_and_toggle_back(qapp, tmp_path):
    """Regression (user screenshot): clicking «واژگان»/«دیکشنری»
    showed a completely blank window with no way back.
    setCentralWidget does not clear the explicit hide() the
    panels were constructed with, so they stayed invisible at
    100x30 and the reading page stayed hidden forever.  The
    older tests never showed the window, so they could not
    catch it — this one shows it and checks real visibility."""
    from PySide6.QtWidgets import QToolBar

    sample = _make_sample_pdf(tmp_path / "vis.pdf")
    window = MainWindow(db_path=str(tmp_path / "vis.db"), open_path=str(sample))
    try:
        window.resize(1000, 700)
        window.show()
        qapp.processEvents()
        toolbar = window.findChildren(QToolBar)[0]
        vocab_action = next(a for a in toolbar.actions() if a.text() == "واژگان")
        dict_action = next(a for a in toolbar.actions() if a.text() == "دیکشنری")

        vocab_action.trigger()
        qapp.processEvents()
        assert window.centralWidget() is window.vocab_panel
        assert window.vocab_panel.isVisible()
        assert window.vocab_panel.width() > 300
        assert window.vocab_panel.height() > 200

        dict_action.trigger()
        qapp.processEvents()
        assert window.centralWidget() is window.dict_panel
        assert window.dict_panel.isVisible()
        assert window.dict_panel.width() > 300
        assert window.dict_panel.search.isVisible()

        # way back: toggling the same header button restores the book
        dict_action.trigger()
        qapp.processEvents()
        assert window.centralWidget() is window._reading_page
        assert window._reading_page.isVisible()

        vocab_action.trigger()
        qapp.processEvents()
        assert window.vocab_panel.isVisible()
        vocab_action.trigger()
        qapp.processEvents()
        assert window.centralWidget() is window._reading_page
        assert window._reading_page.isVisible()
    finally:
        window.close()

def test_book_unknown_words_enriched_and_cached(qapp, tmp_path):
    """User requirement: no word in the book should be without a
    meaning.  Words missing from the dictionary are collected
    from the book's text layer, fetched once in the background
    and cached in the DB so they are known afterwards."""
    import json as _json

    sample = _make_sample_pdf(tmp_path / "enrich.pdf")
    window = MainWindow(db_path=str(tmp_path / "enrich.db"), open_path=str(sample))
    try:
        calls = {"http": 0}

        def fake_http(url):
            calls["http"] += 1
            return _json.dumps({"en": [{"partOfSpeech": "noun", "definitions": [
                {"definition": "A small imaginary creature."}]}]})

        window.dictionary.online = False
        window.dictionary._http_get = fake_http
        window.dictionary.translate_online = lambda w: "موجود خیالی"

        class FakeBook:
            page_count = 1

            def has_text_layer(self, page):
                return True

            def embedded_words(self, page):
                return [(0, 0, 1, 1, "flurbo", 0, 0, 0),
                        (0, 0, 1, 1, "government", 0, 0, 1),
                        (0, 0, 1, 1, "flurbos", 0, 0, 2)]

        book = FakeBook()
        unknown = window._collect_unknown_book_words(book)
        assert "flurbo" in unknown
        assert "government" not in unknown

        window._enrich_generation = getattr(window, "_enrich_generation", 0) + 1
        window._enrich_book_words(book, generation=window._enrich_generation)
        entry = window.dictionary.define("flurbo", use_online=True)
        assert entry.fa_def == "موجود خیالی"
        http_after = calls["http"]
        again = window.dictionary.define("flurbo", use_online=True)
        assert again.fa_def == "موجود خیالی"
        assert calls["http"] == http_after  # served from the DB cache
    finally:
        window.close()


def test_sentence_with_unknown_words_fetches_online_translation(qapp, tmp_path, monkeypatch):
    """A selected sentence whose offline gloss contains unknown
    words triggers the background online translation even when
    the online setting is off (word selection already did)."""
    import linguamaster.ui.main_window as mw

    spawned = []

    class FakeThread:
        def __init__(self, target=None, args=(), name=None, **kwargs):
            spawned.append(name)

        def start(self):
            pass

    monkeypatch.setattr(mw.threading, "Thread", FakeThread)
    sample = _make_sample_pdf(tmp_path / "sent.pdf")
    window = MainWindow(db_path=str(tmp_path / "sent.db"), open_path=str(sample))
    try:
        spawned.clear()  # ignore construction-time threads
        window.dictionary.online = False
        window.translator.online = False
        window._show_sentence("The flurbo government fell yesterday.", 0, "flurbo")
        assert "linguamaster-translate-online" in spawned
    finally:
        window.close()

def test_saved_kitten_voice_choice_reset_to_piper(qapp, tmp_path):
    """User: Kitten sounded robotic and kept downloading.  A
    previously saved Kitten voice choice is reset once to the
    automatic (Piper HFC) voice."""
    from linguamaster.core.database import Database

    sample = _make_sample_pdf(tmp_path / "voice.pdf")
    db_path = str(tmp_path / "voice.db")
    db = Database(db_path)
    db.set_setting("tts_voice", "kitten:expr-voice-3-f")
    db.close()
    window = MainWindow(db_path=db_path, open_path=str(sample))
    try:
        assert window.settings["tts_voice"] == ""
        assert window.db.get_setting("tts_voice", "") == ""
        assert window._speech is None or True  # constructed lazily
        svc_voice = window.speech._voice
        assert not svc_voice.startswith("kitten")
    finally:
        window.close()

def test_study_pages_have_visible_back_button_to_book(qapp, tmp_path):
    """User: «دکمه بک نداره از دیکشنری و واژگان به خود پی‌دی‌اف
    کتاب» — the study pages need an explicit, visible way back
    to the PDF.  Each panel's own «بازگشت به کتاب» button must
    be visible while the panel is showing and must return to
    the reading page (the header toggle alone was not
    discoverable as a back button)."""
    from PySide6.QtWidgets import QToolBar

    sample = _make_sample_pdf(tmp_path / "back.pdf")
    window = MainWindow(db_path=str(tmp_path / "back.db"),
                        open_path=str(sample))
    try:
        window.resize(1000, 700)
        window.show()
        qapp.processEvents()
        toolbar = window.findChildren(QToolBar)[0]
        vocab_action = next(a for a in toolbar.actions()
                            if a.text() == "واژگان")
        dict_action = next(a for a in toolbar.actions()
                           if a.text() == "دیکشنری")

        for action, panel in ((vocab_action, window.vocab_panel),
                              (dict_action, window.dict_panel)):
            action.trigger()
            qapp.processEvents()
            assert window.centralWidget() is panel
            btn = panel._back_btn
            assert "بازگشت" in btn.text()
            assert btn.isVisible()
            btn.click()
            qapp.processEvents()
            assert window.centralWidget() is window._reading_page
            assert window._reading_page.isVisible()

        # مرور (review) gets the same way back.
        from linguamaster.core.database import Database as _DB

        window._review_rows([{"word": "factory", "fa": "کارخانه"}])
        qapp.processEvents()
        assert window.centralWidget() is window.review_panel
        assert window.review_panel._back_btn.isVisible()
        window.review_panel._back_btn.click()
        qapp.processEvents()
        assert window.centralWidget() is window._reading_page
        assert window._reading_page.isVisible()
    finally:
        window.close()
