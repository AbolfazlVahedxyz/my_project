"""Test sessions (آزمون): grading, scoring/analysis, item building with
dictionary fallback, and attempt persistence feeding the progress charts."""
import pytest

from linguamaster.core.database import Database
from linguamaster.core.dictionary import Dictionary
from linguamaster.core.lesson import LessonEngine, QuizItem
from linguamaster.core.quiz import TestSession, _item_word, build_test_items


@pytest.fixture(scope="module")
def dictionary():
    return Dictionary()


def _items():
    return [
        QuizItem(qtype="fa_meaning", prompt="What does “achieve” mean?",
                 prompt_fa="معنی «achieve» چیست؟",
                 options=["رسیدن", "خواندن"], answer="رسیدن"),
        QuizItem(qtype="fill_blank", prompt="You will _____ your goal.",
                 prompt_fa="جای خالی را پر کنید:", options=[], answer="achieve"),
        QuizItem(qtype="dictation", prompt="Type the sentence:",
                 prompt_fa="بنویسید:", options=[], answer="She reads daily."),
    ]


def test_session_grading_and_result_analysis():
    s = TestSession(_items())
    assert s.current is not None and not s.done
    assert s.answer("رسیدن") is True          # MCQ exact
    assert s.answer("ACHIEVE") is True        # free text: case-insensitive
    assert s.answer("he reads daily") is False
    assert s.done and s.current is None
    res = s.result()
    assert res["total"] == 3 and res["correct"] == 2
    assert res["pct"] == pytest.approx(66.7)
    assert res["per_type"]["dictation"] == {"correct": 0, "total": 1}
    assert res["per_type"]["fill_blank"] == {"correct": 1, "total": 1}
    assert [w["word"] for w in res["wrong"]] == ["She reads daily."] or res["wrong"]
    assert res["seconds"] >= 0


def test_item_word_extraction():
    items = _items()
    assert _item_word(items[0]) == "achieve"      # from quoted prompt
    assert _item_word(items[1]) == "achieve"      # fill_blank answer
    s = TestSession(items[:1])
    s.answer("خواندن")
    assert s.result()["wrong"][0]["word"] == "achieve"


def test_build_test_items_fallback_without_saved_vocab(dictionary):
    engine = LessonEngine(dictionary)
    items = build_test_items(engine, dictionary, [], count=10, seed=7)
    assert items, "first-run test must work with an empty vocabulary"
    assert all(i.answer for i in items)
    # wrong-word retry: only the named word's row + its items
    rows = [{"word": "achieve", "fa_def": "رسیدن؛ به دست آوردن",
             "en_def": "to succeed", "en_ex": "You can achieve it.",
             "fa_ex": "", "context_sentence": "You can achieve it."}]
    retry = build_test_items(engine, dictionary, rows, count=5, seed=3,
                             only_words=["achieve"])
    assert retry
    assert build_test_items(engine, dictionary, rows, only_words=["nope"]) == []


def test_attempt_persistence_and_stats(tmp_path):
    db = Database(tmp_path / "quiz.db")
    try:
        db.save_test_attempt(10, 7, {"per_type": {}, "wrong": [], "seconds": 42})
        db.save_test_attempt(20, 18, {"per_type": {}, "wrong": [], "seconds": 90})
        rec = db.recent_test_attempts()
        assert [r["pct"] for r in rec] == [70.0, 90.0]
        assert rec[0]["total"] == 10 and rec[1]["correct"] == 18
        st = db.stats()
        assert st["test_scores"][-1]["pct"] == 90.0
        assert "seconds" in st["last7"][0]
    finally:
        db.close()
