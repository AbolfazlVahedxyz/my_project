"""Spaced-repetition scheduling (a compact SM-2 implementation)."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def iso(dt: datetime) -> str:
    return dt.astimezone(timezone.utc).isoformat(timespec="seconds")


def parse_iso(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


@dataclass
class CardState:
    ease: float = 2.5
    interval_days: float = 0.0
    reps: int = 0
    lapses: int = 0

    @classmethod
    def from_row(cls, row: dict) -> "CardState":
        return cls(
            ease=float(row.get("ease") or 2.5),
            interval_days=float(row.get("interval_days") or 0.0),
            reps=int(row.get("reps") or 0),
            lapses=int(row.get("lapses") or 0),
        )


def _clamp_ease(ease: float) -> float:
    return min(2.8, max(1.3, ease))


def review_card(state: CardState, grade: int, now: datetime | None = None) -> tuple[CardState, datetime, int]:
    """Apply a 0-5 self grade. Returns (new_state, due_datetime, xp_gained).

    Grades: 0 = again (forgot), 3 = hard, 4 = good, 5 = easy.
    """
    now = now or utcnow()
    grade = max(0, min(5, int(grade)))
    ease = state.ease
    reps = state.reps
    lapses = state.lapses
    interval = state.interval_days

    if grade < 3:
        lapses += 1
        reps = 0
        interval = 0.0
        ease = _clamp_ease(ease - 0.2)
        due = now + timedelta(minutes=10)
        xp = 1
    else:
        # SM-2 ease update
        ease = _clamp_ease(ease + (0.1 - (5 - grade) * (0.08 + (5 - grade) * 0.02)))
        reps += 1
        if reps == 1:
            interval = 1.0
        elif reps == 2:
            interval = 6.0
        else:
            interval = min(365.0, max(1.0, interval * ease))
        if grade == 5:
            interval = min(365.0, interval * 1.2)
        due = now + timedelta(days=interval)
        xp = {3: 4, 4: 6, 5: 9}[grade]
    return CardState(ease=ease, interval_days=interval, reps=reps, lapses=lapses), due, xp


def status_for(state: CardState, manual_status: str = "") -> str:
    if manual_status == "known" and state.reps >= 2:
        return "known"
    if state.reps >= 3 and state.interval_days >= 21:
        return "known"
    if state.reps > 0 or state.lapses > 0:
        return "learning"
    return "new"


GRADE_LABELS = {
    0: ("دوباره", "Again"),
    3: ("سخت", "Hard"),
    4: ("خوب", "Good"),
    5: ("آسان", "Easy"),
}
