import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6.QtWidgets")

from PySide6.QtCore import QPoint, Qt  # noqa: E402
from PySide6.QtTest import QTest  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from linguamaster.app import _make_sample_pdf  # noqa: E402
from linguamaster.ui.main_window import MainWindow  # noqa: E402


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
        # tabs exist
        titles = [window.tabs.tabText(i) for i in range(window.tabs.count())]
        assert any("خواندن" in t for t in titles)
        assert any("واژگان" in t for t in titles)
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
        # Visible pages eventually rasterise via the deferred render timer.
        for _ in range(50):
            qapp.processEvents()
            if view.pixmap is not None:
                break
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
