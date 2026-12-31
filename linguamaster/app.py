"""Application entry point for LinguaMaster."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .core import paths as core_paths
from .ui.styles import make_app_icon, stylesheet

APP_NAME = "LinguaMaster"
ORG = "LinguaMaster"


def _make_sample_pdf(path: Path) -> Path:
    import pymupdf as fitz

    doc = fitz.open()
    page = doc.new_page(width=595, height=842)
    text = (
        "Learning English from Your Book\n\n"
        "She has been reading this book since morning. "
        "If you practice every day, you will achieve your goal. "
        "The library is a quiet place to study new words.\n\n"
        "Click any word in this sample page. The teacher will explain it here, "
        "in English and in Persian, and save it for review."
    )
    page.insert_textbox(fitz.Rect(48, 48, 547, 760), text, fontsize=13)
    doc.set_metadata({"title": "Sample English Lesson", "author": "LinguaMaster"})
    doc.save(str(path))
    doc.close()
    return path


def run_self_test(db_path: str | None = None) -> int:
    """Headless smoke test: engine → UI construction → open PDF → select → save → review."""
    from PySide6.QtWidgets import QApplication

    from .core.dictionary import Dictionary
    from .core.pdf_text import PdfBook
    from .core.translator import Translator
    from .ui.main_window import MainWindow

    app = QApplication.instance() or QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName(ORG)

    dictionary = Dictionary()
    assert len(dictionary) >= 1500, f"dictionary too small: {len(dictionary)}"
    entry = dictionary.lookup("books")
    assert entry is not None and entry.word == "book", entry
    tr = Translator(dictionary)
    sentence = tr.translate_sentence("She has been reading this book since morning.")
    assert sentence.glosses, "no glosses produced"
    assert any(g.fa for g in sentence.glosses), "no Persian glosses produced"

    import tempfile

    tmpdir = Path(tempfile.mkdtemp(prefix="linguamaster-selftest-"))
    sample = _make_sample_pdf(tmpdir / "sample.pdf")
    with PdfBook(sample) as book:
        assert book.page_count == 1
        _x0, _y0, _x1, _y1 = book.page_words(0)[3][:4]
        hit = book.word_at(0, ((_x0 + _x1) / 2, (_y0 + _y1) / 2))
        assert hit is not None and hit.word, hit
        assert hit.sentence, "sentence extraction failed"

    window = MainWindow(db_path=db_path or str(tmpdir / "test.db"), open_path=str(sample))
    try:
        assert window.reader.is_open(), "reader did not open the sample PDF"
        assert window.dictionary.coverage()["core"] >= 1500
        # simulate a word selection through the real lesson path
        page_text = window.current_book.page_text(0)
        assert "achieve" in page_text.lower()
        window._show_word("achieve", "If you practice every day, you will achieve your goal.", 0)
        assert window.lesson_panel.lesson is not None
        window._save_current_vocab("learning")
        saved = window.db.get_vocab("achieve")
        assert saved is not None, "vocab save failed"
        window.db.record_review(saved["id"], 4, mode="flashcard")
        stats = window.db.stats()
        assert stats["reviews_today"] >= 1, stats
        window._show_sentence("She has been reading this book since morning.", 0, "reading")
        assert window.focus_sentence.startswith("She"), window.focus_sentence
        print("SELF-TEST OK")
        print(f"dictionary entries: {len(window.dictionary)}")
        print(f"stats: total={stats['total_words']} xp={stats['xp']} streak={stats['streak']}")
        return 0
    finally:
        window.close()
        app.quit()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="linguamaster", description="LinguaMaster — learn English from your PDF books")
    parser.add_argument("--open", dest="open_path", help="PDF book to open at startup")
    parser.add_argument("--db", dest="db_path", help="path to the SQLite database file")
    parser.add_argument("--self-test", action="store_true", help="run the built-in headless smoke test and exit")
    parser.add_argument("--make-sample", dest="sample_path", help="write a small sample lesson PDF and exit")
    args = parser.parse_args(argv)

    if args.sample_path:
        _make_sample_pdf(Path(args.sample_path))
        print(f"sample written to {args.sample_path}")
        return 0

    from PySide6.QtWidgets import QApplication

    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName(ORG)
    # Fusion + our QSS renders identically (and much more crisply) on
    # every platform — in particular it avoids the dated Windows-classic
    # combo/scrollbar chrome under the custom stylesheet.
    try:
        app.setStyle("Fusion")
    except Exception:
        pass
    icon = make_app_icon()
    if icon is not None:
        app.setWindowIcon(icon)
    app.setStyleSheet(stylesheet("dark"))

    if args.self_test:
        return run_self_test(db_path=args.db_path)

    from .ui.main_window import MainWindow

    window = MainWindow(
        db_path=args.db_path or str(core_paths.database_path()),
        open_path=args.open_path,
    )
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
