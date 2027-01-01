import pytest

from linguamaster.core import srs
from linguamaster.core.database import Database
from linguamaster.core.dictionary import Dictionary


@pytest.fixture(scope="module")
def dictionary():
    return Dictionary()


@pytest.fixture()
def db(tmp_path):
    database = Database(tmp_path / "test.db")
    yield database
    database.close()


def test_srs_lapses_reset_reps():
    state = srs.CardState()
    state, _, _ = srs.review_card(state, 4)
    assert state.reps == 1
    state, due, xp = srs.review_card(state, 0)
    assert state.reps == 0 and state.lapses == 1 and xp == 1


def test_srs_intervals_grow():
    state = srs.CardState()
    intervals = []
    for _ in range(4):
        state, _, _ = srs.review_card(state, 5)
        intervals.append(state.interval_days)
    assert intervals == sorted(intervals) and intervals[-1] > intervals[0]


def test_vocab_crud_and_review(db, dictionary):
    entry = dictionary.define("achieve")
    saved = db.save_vocab(entry, context_sentence="You can achieve it.", source_page=2)
    assert saved["word"] == "achieve"
    assert db.get_vocab("achieve") is not None
    reviewed = db.record_review(saved["id"], 4)
    assert reviewed["reps"] == 1 and reviewed["review_count"] == 1
    stats = db.stats()
    assert stats["total_words"] == 1 and stats["reviews_today"] == 1


def test_book_bookmark_highlight_phrase(db, tmp_path):
    book = db.upsert_book(str(tmp_path / "b.pdf"), "Title", "Author", 10)
    db.touch_book_page(book["id"], 3)
    bm_id = db.add_bookmark(book["id"], 3, "page 4")
    assert db.list_bookmarks(book["id"])[0]["id"] == bm_id
    db.add_highlight(book["id"], 3, "some text")
    assert db.list_highlights(book["id"])
    phrase = db.save_phrase("She reads every day.", "او هر روز می‌خواند.")
    assert db.list_phrases()[0]["id"] == phrase["id"]
    assert db.delete_phrase(phrase["id"])


def test_due_vocab_excludes_known(db, dictionary):
    db.save_vocab(dictionary.define("achieve"), status="known")
    assert db.due_vocab(10) == []
    db.save_vocab(dictionary.define("goal"), status="learning")
    due_words = [r["word"] for r in db.due_vocab(10)]
    assert due_words == ["goal"]


def test_settings_and_cache(db):
    db.set_setting("theme", "dark")
    assert db.get_setting("theme") == "dark"
    db.set_lookup("k", "v")
    assert db.get_lookup("k") == "v"
    assert db.get_cache("k") == "v"


def test_ocr_page_cache_roundtrip(db):
    words = [(10.0, 20.0, 30.0, 40.0, "hello"), (35.5, 20.0, 60.0, 40.0, "world.")]
    assert db.get_ocr_words("/books/x.pdf", 3, 1000, 555) is None
    db.set_ocr_words("/books/x.pdf", 3, 1000, 555, words)
    got = db.get_ocr_words("/books/x.pdf", 3, 1000, 555)
    assert got == words
    # A replaced file (different mtime/size) must not reuse stale OCR.
    assert db.get_ocr_words("/books/x.pdf", 3, 1000, 666) is None
    assert db.get_ocr_words("/books/x.pdf", 4, 1000, 555) is None

def test_annotations_roundtrip(db):
    aid = db.add_annotation("/books/a.pdf", 3,
                            {"kind": "stroke", "points": [[1, 2], [3, 4]]})
    assert aid > 0
    rows = db.list_annotations("/books/a.pdf", 3)
    assert len(rows) == 1 and rows[0]["id"] == aid
    assert rows[0]["kind"] == "stroke" and rows[0]["points"] == [[1, 2], [3, 4]]
    assert db.list_annotations("/books/a.pdf", 4) == []
    assert db.list_annotations_for_book("/books/a.pdf")[0]["page"] == 3
    assert db.delete_annotation(aid) is True
    assert db.list_annotations("/books/a.pdf", 3) == []
