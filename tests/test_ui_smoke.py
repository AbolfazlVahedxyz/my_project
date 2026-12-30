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
        # Jump to the last page before its view exists: must become pending,
        # not crash, and complete once the creation batches run.
        window.reader.go_to_page(59)
        for _ in range(200):
            qapp.processEvents()
            if len(window.reader._pages) >= 60 and window.reader.current_page == 59:
                break
            qapp.sendPostedEvents(None, 0)
        assert len(window.reader._pages) == 60
        assert window.reader.current_page == 59
        # Visible pages eventually rasterise via the deferred render timer.
        for _ in range(50):
            qapp.processEvents()
            if window.reader._pages[59].pixmap is not None:
                break
        assert window.reader._pages[59].pixmap is not None
    finally:
        window.close()
