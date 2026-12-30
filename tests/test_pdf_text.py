import pytest

fitzz = pytest.importorskip("pymupdf")

from linguamaster.core.pdf_text import PdfBook  # noqa: E402


@pytest.fixture()
def sample_pdf(tmp_path):
    path = tmp_path / "sample.pdf"
    doc = fitzz.open()
    page = doc.new_page(width=595, height=842)
    page.insert_textbox(
        fitzz.Rect(48, 48, 547, 400),
        "Learning English is fun. She reads a book every morning. "
        "Practice makes perfect, so study a little every day.",
        fontsize=12,
    )
    doc.set_metadata({"title": "Sample", "author": "Tester"})
    doc.save(str(path))
    doc.close()
    return path


def test_open_and_metadata(sample_pdf):
    with PdfBook(sample_pdf) as book:
        assert book.page_count == 1
        assert book.metadata["title"] == "Sample"
        assert "Learning" in book.page_text(0)


def test_word_at_and_sentence(sample_pdf):
    with PdfBook(sample_pdf) as book:
        words = book.page_words(0)
        assert words
        w = next(x for x in words if x[4] == "Practice")
        hit = book.word_at(0, ((w[0] + w[2]) / 2, (w[1] + w[3]) / 2))
        assert hit is not None and hit.word == "Practice"
        assert "perfect" in hit.sentence


def test_repeated_word_resolves_to_its_own_sentence(sample_pdf):
    with PdfBook(sample_pdf) as book:
        occurrences = [w for w in book.page_words(0) if w[4] == "every"]
        assert len(occurrences) >= 2
        second = occurrences[1]
        hit = book.word_at(0, ((second[0] + second[2]) / 2, (second[1] + second[3]) / 2))
        assert hit is not None and hit.word == "every"
        assert "Practice makes perfect" in hit.sentence


def test_words_in_rect_and_render(sample_pdf):
    with PdfBook(sample_pdf) as book:
        words = book.page_words(0)
        first = words[0]
        rect = (first[0] - 5, first[1] - 5, first[2] + 5, first[3] + 5)
        text, hits = book.words_in_rect(0, rect)
        assert "Learning" in text and hits
        png = book.render_png(0, 1.0)
        assert png[:4] == b"\x89PNG"
        # Raw-sample rendering (the fast path used by the reader) must agree
        # with the page geometry at zoom 1.
        width, height, channels, stride, data = book.render_rgb(0, 1.0)
        page_w, page_h = book.page_size_pt(0)
        assert (width, height) == (round(page_w), round(page_h))
        assert channels == 3
        assert len(data) == stride * height
