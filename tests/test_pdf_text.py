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

def test_page_caches_bounded(tmp_path):
    """Long-session growth fix: per-book page caches are bounded LRU,
    so reading a whole book cannot accumulate every page forever.
    Evicted pages are re-extracted correctly on the next visit."""
    path = tmp_path / "many.pdf"
    doc = fitzz.open()
    for i in range(60):
        pg = doc.new_page(width=595, height=842)
        pg.insert_text((40, 60), f"page {i} achieve goal reading english", fontsize=12)
    doc.save(str(path))
    doc.close()
    book = PdfBook(path)
    try:
        for pno in range(60):
            assert book.page_words(pno)
            book.page_text(pno)
            book._flow_text(pno)
        assert len(book._words_cache) <= 32
        assert len(book._text_cache) <= 32
        assert len(book._flow_cache) <= 32
        hit = book.word_at(59, (45, 55))
        assert hit is not None and hit.word.lower().startswith("page")
        hit0 = book.word_at(0, (45, 55))  # evicted earlier, re-extracted
        assert hit0 is not None and hit0.word.lower().startswith("page")
    finally:
        book.close()


def test_export_annotated_copy_burns_strokes(tmp_path):
    from linguamaster.core.pdf_text import export_annotated_copy

    src = tmp_path / "in.pdf"
    doc = fitzz.open()
    pg = doc.new_page(width=595, height=842)
    pg.insert_text((40, 60), "Hello annotated world", fontsize=12)
    doc.save(str(src))
    doc.close()
    out = tmp_path / "out.pdf"
    grouped = {0: [
        {"kind": "stroke", "points": [[40, 80], [120, 95], [220, 80]],
         "color": "#2563eb", "width": 2.2},
        {"kind": "text", "x": 40, "y": 140, "text": "یادداشت مهم",
         "color": "#b91c1c"},
    ]}
    export_annotated_copy(str(src), grouped, str(out))
    assert out.exists() and out.stat().st_size > 0
    check = fitzz.open(str(out))
    try:
        assert check.page_count == 1
        assert check[0].get_drawings(), "stroke should be burned in as vector art"
    finally:
        check.close()
