"""Interactive test sessions built on the existing lesson quiz items.

Shortcut-first design: question generation reuses
``LessonEngine.build_review`` (fa_meaning / fill_blank / dictation);
this module only adds
  * source selection — the user's saved vocab, wrong-word retries, or
    a dictionary fallback so the very first test works with zero saved
    words,
  * ``TestSession`` — the run/grade state machine (answer-by-answer
    checking reusing ``QuizItem.check``),
  * ``result()`` — score %, per-type accuracy, wrong-word list and
    elapsed time for the analysis screen and the attempt history.
"""
from __future__ import annotations

import re
import time

from .lesson import QuizItem


def _item_word(item: QuizItem) -> str:
    """The vocabulary word a quiz item is testing (for wrong lists)."""
    if item.qtype in ("fill_blank", "dictation"):
        ans = (item.answer or "").strip()
        if ans and len(ans.split()) == 1:
            return ans
    m = re.search(r"[“\"]([^”\"]+)[”\"]", item.prompt or "")
    if m:
        return m.group(1).strip()
    return (item.answer or "").strip()


class TestSession:
    """One run through a list of QuizItems with immediate grading."""

    def __init__(self, items: list[QuizItem]):
        self.items: list[QuizItem] = list(items or [])
        self.answers: list[dict] = []
        self.index = 0
        self._started = time.monotonic()

    @property
    def current(self) -> QuizItem | None:
        return self.items[self.index] if self.index < len(self.items) else None

    @property
    def done(self) -> bool:
        return self.index >= len(self.items)

    def answer(self, choice: str) -> bool:
        """Grade the current question and advance. Returns correctness."""
        item = self.current
        if item is None:
            return False
        ok = bool(item.check(choice or ""))
        self.answers.append({
            "qtype": item.qtype,
            "word": _item_word(item),
            "choice": choice or "",
            "correct_answer": item.answer,
            "ok": ok,
        })
        self.index += 1
        return ok

    def result(self) -> dict:
        total = len(self.answers)
        correct = sum(1 for a in self.answers if a["ok"])
        per_type: dict[str, list[int]] = {}
        for a in self.answers:
            slot = per_type.setdefault(a["qtype"], [0, 0])
            slot[1] += 1
            slot[0] += 1 if a["ok"] else 0
        wrong = [
            {"word": a["word"], "correct_answer": a["correct_answer"],
             "qtype": a["qtype"]}
            for a in self.answers if not a["ok"]
        ]
        return {
            "total": total,
            "correct": correct,
            "pct": round(100.0 * correct / total, 1) if total else 0.0,
            "seconds": round(time.monotonic() - self._started, 1),
            "per_type": {k: {"correct": v[0], "total": v[1]}
                         for k, v in per_type.items()},
            "wrong": wrong,
        }


def fallback_rows(dictionary, limit: int = 400) -> list[dict]:
    """Vocab-shaped rows from the bundled dictionary — lets a brand-new
    user (nothing saved yet) take a first test immediately."""
    rows: list[dict] = []
    for e in getattr(dictionary, "core", {}).values():
        if e.fa_def:
            rows.append({
                "word": e.word, "lemma": e.word, "pos": e.pos,
                "fa_def": e.fa_def, "en_def": e.en_def,
                "en_ex": e.en_ex, "fa_ex": e.fa_ex, "context_sentence": "",
            })
        if len(rows) >= limit:
            break
    return rows


def build_test_items(lessons_engine, dictionary, vocab_rows,
                     count: int = 20, seed: int | None = None,
                     only_words: list[str] | None = None) -> list[QuizItem]:
    """Generate test items from saved vocab (or dictionary fallback,
    or just the given words for a wrong-word retry)."""
    rows = list(vocab_rows or [])
    if only_words:
        keep = set(only_words)
        rows = [r for r in rows if (r.get("word") or "") in keep]
    elif len(rows) < 3:
        rows = fallback_rows(dictionary)
    if not rows:
        return []
    return lessons_engine.build_review(rows, count=count, seed=seed)
