import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

from linguamaster.core import ocr as ocr_module
from linguamaster.core.pdf_text import PdfBook

pytestmark = pytest.mark.skipif(
    not ocr_module.is_available(), reason="no OCR backend installed")


def build_scanned_pdf(path, pages_text):
    """Create an image-only PDF (like a photographed book): each page's
    text is rasterised and embedded as a full-page image, so the PDF has
    no text layer at all."""
    fitz = pytest.importorskip("pymupdf")
    out = fitz.open()
    for text in pages_text:
        src = fitz.open()
        p = src.new_page(width=595, height=842)
        p.insert_textbox(fitz.Rect(48, 48, 547, 420), text, fontsize=14)
        png = p.get_pixmap(matrix=fitz.Matrix(3, 3), alpha=False).tobytes("png")
        src.close()
        page = out.new_page(width=595, height=842)
        page.insert_image(fitz.Rect(0, 0, 595, 842), stream=png)
    out.save(str(path))
    out.close()
    return path


PAGE1 = ("She has been reading this book since morning. "
         "If you practice every day, you will achieve your goal.")
PAGE2 = "The library is a quiet place to study new words about gardens."


def test_ocr_recovers_words_sentences_and_selection(tmp_path):
    path = build_scanned_pdf(tmp_path / "scan.pdf", [PAGE1, PAGE2])
    with PdfBook(path) as book:
        assert book.page_count == 2
        # A photographed page has no text layer: clicks found nothing before OCR.
        assert not book.has_text_layer(0)
        assert book.page_words(0) == []
        assert book.word_at(0, (300, 100)) is None

        engine = ocr_module.get_engine()
        words = book.ocr_page(0, engine)
        texts = [str(w[4]).strip(".,").lower() for w in words]
        assert "achieve" in texts, texts
        # Glued-token regression: "achieve your" must not stay one token.
        assert "achieveyour" not in texts and "your" in texts, texts

        achieve = next(w for w in words if str(w[4]).strip(".,").lower() == "achieve")
        hit = book.word_at(0, ((achieve[0] + achieve[2]) / 2, (achieve[1] + achieve[3]) / 2))
        assert hit is not None and hit.word.strip(".,").lower() == "achieve"
        assert "practice" in hit.sentence and "achieve" in hit.sentence

        # Drag-selection geometry works on recognised boxes too.
        first = words[0]
        last = next(w for w in words if str(w[4]).strip(".,").lower() == "morning")
        text, hits = book.words_in_rect(0, (first[0], first[1], last[2], last[3]))
        assert "reading" in text and hits
        assert "She has been reading" in book.page_text(0)


def test_ui_click_and_doubleclick_on_scanned_page(tmp_path):
    import time

    pytest.importorskip("PySide6.QtWidgets")
    from PySide6.QtCore import QPoint, Qt
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QApplication

    from linguamaster.ui.main_window import MainWindow

    app = QApplication.instance() or QApplication([])
    path = build_scanned_pdf(tmp_path / "scan_ui.pdf", [PAGE1, PAGE2])
    window = MainWindow(db_path=str(tmp_path / "scan.db"), open_path=str(path))
    try:
        window.show()
        app.processEvents()
        # Visible scanned page is OCR'd in the background; wait for it.
        deadline = time.time() + 60
        while time.time() < deadline:
            app.processEvents()
            time.sleep(0.05)
            if window.current_book and window.current_book.ocr_words(0):
                break
        assert window.current_book.ocr_words(0), "OCR never completed for page 0"

        def click_on(word_text, double=False):
            view = window.reader.page_view(0)
            assert view is not None
            pw, ph = window.current_book.page_size_pt(0)
            wobj = next(w for w in window.current_book.page_words(0)
                        if str(w[4]).strip(".,").lower() == word_text)
            pos = QPoint(int((wobj[0] + wobj[2]) / 2 / pw * view.width()),
                         int((wobj[1] + wobj[3]) / 2 / ph * view.height()))
            if double:
                QTest.mouseDClick(view, Qt.MouseButton.LeftButton,
                                  Qt.KeyboardModifier.NoModifier, pos)
            else:
                QTest.mouseClick(view, Qt.MouseButton.LeftButton,
                                 Qt.KeyboardModifier.NoModifier, pos)
            app.processEvents()

        click_on("achieve")
        assert window.focus_word.strip(".,").lower() == "achieve", window.focus_word
        assert window.lesson_panel.lesson is not None

        click_on("reading", double=True)
        assert window.focus_sentence.startswith("She"), window.focus_sentence
    finally:
        window.close()


def test_ocr_region_wide_short_strip_returns_words(tmp_path):
    """Regression: RapidOCR's detector returns NOTHING for wide/short
    strips (a one-line drag selection is ~15:1).  ocr_region pads the
    clip to a detectable aspect — a thin line strip must still OCR."""
    path = build_scanned_pdf(tmp_path / "strip.pdf", [PAGE1])
    with PdfBook(path) as book:
        engine = ocr_module.get_engine()
        # ~510x35pt strip over the first text line (aspect ~15:1).
        words = book.ocr_region(0, (40.0, 40.0, 550.0, 75.0), engine, dpi=150.0)
        texts = [str(w[4]).strip(".,").lower() for w in words]
        assert texts, "wide/short strip OCR returned no words"
        assert "reading" in texts, texts


def test_words_in_rect_overlap_fallback_for_merged_boxes(tmp_path):
    """Regression: when OCR merges two lines into one tall box, its
    centre falls between the lines — outside a thin drag rect.
    words_in_rect must fall back to box/rect overlap instead of
    silently returning nothing."""
    path = build_scanned_pdf(tmp_path / "merged.pdf", [PAGE1])
    with PdfBook(path) as book:
        # One tall "merged" box spanning two lines: centre y=65.
        book.set_ocr_words(0, [(48.0, 40.0, 300.0, 90.0, "merged words here")])
        # Thin rect over the TOP line only: box centre (65) is outside
        # [44, 58], so the centre rule misses; overlap must rescue it.
        text, hits = book.words_in_rect(0, (50.0, 44.0, 290.0, 58.0))
        assert "merged" in text and hits
