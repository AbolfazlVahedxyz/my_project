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
