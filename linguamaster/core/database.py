"""SQLite storage: vocabulary/SRS, books, notes, cache, activity stats."""
from __future__ import annotations

import json
import sqlite3
from datetime import date, timedelta
from pathlib import Path
from typing import Any

from . import srs
from .dictionary import Entry
from .text_utils import normalize_text

SCHEMA = """
CREATE TABLE IF NOT EXISTS settings (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS cache (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    path TEXT NOT NULL UNIQUE,
    title TEXT DEFAULT '',
    author TEXT DEFAULT '',
    pages INTEGER DEFAULT 0,
    last_page INTEGER DEFAULT 0,
    opened_at TEXT DEFAULT '',
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS bookmarks (
    id INTEGER PRIMARY KEY,
    book_id INTEGER NOT NULL REFERENCES books(id) ON DELETE CASCADE,
    page INTEGER NOT NULL,
    label TEXT DEFAULT '',
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS highlights (
    id INTEGER PRIMARY KEY,
    book_id INTEGER REFERENCES books(id) ON DELETE CASCADE,
    page INTEGER NOT NULL,
    selected_text TEXT NOT NULL,
    note TEXT DEFAULT '',
    color TEXT DEFAULT '#ffd54f',
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS annotations (
    id INTEGER PRIMARY KEY,
    book_key TEXT NOT NULL,
    page INTEGER NOT NULL,
    kind TEXT NOT NULL,
    data TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_annotations_book_page ON annotations(book_key, page);
CREATE TABLE IF NOT EXISTS vocab (
    id INTEGER PRIMARY KEY,
    word TEXT NOT NULL COLLATE NOCASE UNIQUE,
    lemma TEXT DEFAULT '',
    pos TEXT DEFAULT '',
    ipa TEXT DEFAULT '',
    cefr TEXT DEFAULT '',
    en_def TEXT DEFAULT '',
    fa_def TEXT DEFAULT '',
    en_ex TEXT DEFAULT '',
    fa_ex TEXT DEFAULT '',
    syn TEXT DEFAULT '[]',
    ant TEXT DEFAULT '[]',
    family TEXT DEFAULT '[]',
    note TEXT DEFAULT '',
    source TEXT DEFAULT '',
    freq REAL DEFAULT 0,
    context_sentence TEXT DEFAULT '',
    source_book TEXT DEFAULT '',
    source_page INTEGER DEFAULT 0,
    status TEXT DEFAULT 'new',
    ease REAL DEFAULT 2.5,
    interval_days REAL DEFAULT 0,
    reps INTEGER DEFAULT 0,
    lapses INTEGER DEFAULT 0,
    review_count INTEGER DEFAULT 0,
    due_at TEXT DEFAULT '',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    last_reviewed_at TEXT DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_vocab_due ON vocab(due_at);
CREATE INDEX IF NOT EXISTS idx_vocab_status ON vocab(status);
CREATE TABLE IF NOT EXISTS phrases (
    id INTEGER PRIMARY KEY,
    english TEXT NOT NULL,
    persian TEXT DEFAULT '',
    grammar_note TEXT DEFAULT '',
    source_book TEXT DEFAULT '',
    source_page INTEGER DEFAULT 0,
    status TEXT DEFAULT 'new',
    created_at TEXT NOT NULL,
    UNIQUE(english, source_book, source_page)
);
CREATE TABLE IF NOT EXISTS notes (
    id INTEGER PRIMARY KEY,
    title TEXT DEFAULT '',
    body TEXT DEFAULT '',
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS reviews (
    id INTEGER PRIMARY KEY,
    vocab_id INTEGER NOT NULL REFERENCES vocab(id) ON DELETE CASCADE,
    grade INTEGER NOT NULL,
    mode TEXT DEFAULT '',
    ease_before REAL DEFAULT 2.5,
    interval_before REAL DEFAULT 0,
    interval_after REAL DEFAULT 0,
    xp INTEGER DEFAULT 0,
    reviewed_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS activity (
    day TEXT PRIMARY KEY,
    reviews INTEGER DEFAULT 0,
    new_words INTEGER DEFAULT 0,
    phrases INTEGER DEFAULT 0,
    xp INTEGER DEFAULT 0,
    seconds INTEGER DEFAULT 0
);
CREATE TABLE IF NOT EXISTS test_attempts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ts TEXT NOT NULL,
    total INTEGER NOT NULL,
    correct INTEGER NOT NULL,
    detail TEXT NOT NULL DEFAULT '{}'
);
CREATE TABLE IF NOT EXISTS ocr_pages (
    book_path TEXT NOT NULL,
    page INTEGER NOT NULL,
    file_size INTEGER NOT NULL,
    file_mtime_ns INTEGER NOT NULL,
    words_json TEXT NOT NULL,
    updated_at TEXT NOT NULL,
    PRIMARY KEY (book_path, page, file_size, file_mtime_ns)
);
"""


def _rowdict(row: sqlite3.Row | None) -> dict[str, Any] | None:
    return dict(row) if row is not None else None


def _loads_list(value: Any) -> list[str]:
    if isinstance(value, list):
        return [str(x) for x in value]
    if not value:
        return []
    try:
        data = json.loads(value)
        return [str(x) for x in data] if isinstance(data, list) else []
    except (TypeError, ValueError):
        return [value] if value else []


class Database:
    def __init__(self, path: str | Path = ":memory:"):
        self.path = str(path)
        if self.path != ":memory:":
            Path(self.path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(self.path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.conn.execute("PRAGMA journal_mode = WAL")
        self.conn.executescript(SCHEMA)
        self.conn.execute("PRAGMA user_version = 1")
        self.conn.commit()

    def close(self) -> None:
        self.conn.close()

    def __enter__(self) -> "Database":
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    # -- settings & cache -------------------------------------------------
    def get_setting(self, key: str, default: str = "") -> str:
        row = self.conn.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return row[0] if row else default

    def set_setting(self, key: str, value: str) -> None:
        self.conn.execute(
            "INSERT INTO settings(key,value) VALUES(?,?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (key, str(value)))
        self.conn.commit()

    def get_cache(self, key: str) -> str | None:
        # Dictionary expects get_lookup/set_lookup; get_cache is the public name.
        return self.get_lookup(key)

    def get_lookup(self, key: str) -> str | None:
        row = self.conn.execute("SELECT value FROM cache WHERE key=?", (key,)).fetchone()
        return row[0] if row else None

    def set_cache(self, key: str, value: str) -> None:
        self.set_lookup(key, value)

    def set_lookup(self, key: str, value: str) -> None:
        self.conn.execute(
            "INSERT INTO cache(key,value,updated_at) VALUES(?,?,?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=excluded.updated_at",
            (key, value, srs.iso(srs.utcnow())))
        self.conn.commit()

    # -- OCR page cache (scanned books) --------------------------------------
    # Recognising a scanned page is the slowest operation in the app, so
    # results are persisted per (file identity, page): reopening the same
    # book (or scrolling back later) must never pay for OCR twice.
    # All access happens on the GUI thread (Reader callbacks), matching the
    # rest of this class's single-connection usage.
    def get_ocr_words(self, book_path: str, page: int,
                      file_size: int, file_mtime_ns: int) -> list[tuple] | None:
        row = self.conn.execute(
            "SELECT words_json FROM ocr_pages WHERE book_path=? AND page=? "
            "AND file_size=? AND file_mtime_ns=?",
            (str(book_path), int(page), int(file_size), int(file_mtime_ns))).fetchone()
        if row is None:
            return None
        try:
            data = json.loads(row[0])
            return [(float(a), float(b), float(c), float(d), str(w))
                    for a, b, c, d, w in data]
        except Exception:
            return None

    def set_ocr_words(self, book_path: str, page: int,
                      file_size: int, file_mtime_ns: int, words) -> None:
        payload = json.dumps(
            [[round(float(w[0]), 2), round(float(w[1]), 2),
              round(float(w[2]), 2), round(float(w[3]), 2), str(w[4])]
             for w in words], ensure_ascii=False)
        self.conn.execute(
            "INSERT OR REPLACE INTO ocr_pages"
            "(book_path,page,file_size,file_mtime_ns,words_json,updated_at) "
            "VALUES(?,?,?,?,?,?)",
            (str(book_path), int(page), int(file_size), int(file_mtime_ns),
             payload, srs.iso(srs.utcnow())))
        self.conn.commit()

    # -- books ------------------------------------------------------------
    def upsert_book(self, path: str, title: str = "", author: str = "", pages: int = 0) -> dict:
        now = srs.iso(srs.utcnow())
        self.conn.execute(
            "INSERT INTO books(path,title,author,pages,opened_at,created_at) VALUES(?,?,?,?,?,?) "
            "ON CONFLICT(path) DO UPDATE SET title=excluded.title, author=excluded.author, "
            "pages=excluded.pages, opened_at=excluded.opened_at",
            (path, title, author, pages, now, now))
        self.conn.commit()
        row = self.conn.execute("SELECT * FROM books WHERE path=?", (path,)).fetchone()
        return dict(row)

    def touch_book_page(self, book_id: int, page: int) -> None:
        self.conn.execute("UPDATE books SET last_page=?, opened_at=? WHERE id=?",
                          (page, srs.iso(srs.utcnow()), book_id))
        self.conn.commit()

    def list_books(self, limit: int = 100) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM books ORDER BY opened_at DESC, id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]

    def get_book(self, book_id: int) -> dict | None:
        return _rowdict(self.conn.execute("SELECT * FROM books WHERE id=?", (book_id,)).fetchone())

    def add_bookmark(self, book_id: int, page: int, label: str = "") -> int:
        cur = self.conn.execute(
            "INSERT INTO bookmarks(book_id,page,label,created_at) VALUES(?,?,?,?)",
            (book_id, page, label, srs.iso(srs.utcnow())))
        self.conn.commit()
        return int(cur.lastrowid)

    def list_bookmarks(self, book_id: int) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM bookmarks WHERE book_id=? ORDER BY page, id", (book_id,)).fetchall()
        return [dict(r) for r in rows]

    def delete_bookmark(self, bookmark_id: int) -> bool:
        cur = self.conn.execute("DELETE FROM bookmarks WHERE id=?", (bookmark_id,))
        self.conn.commit()
        return cur.rowcount > 0

    def add_highlight(self, book_id: int | None, page: int, text: str, note: str = "", color: str = "#ffd54f") -> int:
        cur = self.conn.execute(
            "INSERT INTO highlights(book_id,page,selected_text,note,color,created_at) VALUES(?,?,?,?,?,?)",
            (book_id, page, text, note, color, srs.iso(srs.utcnow())))
        self.conn.commit()
        return int(cur.lastrowid)

    def list_highlights(self, book_id: int | None = None) -> list[dict]:
        if book_id is None:
            rows = self.conn.execute("SELECT * FROM highlights ORDER BY id DESC").fetchall()
        else:
            rows = self.conn.execute(
                "SELECT * FROM highlights WHERE book_id=? ORDER BY page, id", (book_id,)).fetchall()
        return [dict(r) for r in rows]

    # -- annotations (pen strokes / text notes drawn on a book) -------------
    def add_annotation(self, book_key: str, page: int, data: dict) -> int:
        cur = self.conn.execute(
            "INSERT INTO annotations(book_key,page,kind,data,created_at)"
            " VALUES(?,?,?,?,?)",
            (str(book_key), int(page), str(data.get("kind", "")),
             json.dumps(data, ensure_ascii=False), srs.iso(srs.utcnow())))
        self.conn.commit()
        return int(cur.lastrowid)

    @staticmethod
    def _annotation_row(row) -> dict:
        try:
            data = json.loads(row["data"]) or {}
        except Exception:
            data = {}
        if not isinstance(data, dict):
            data = {}
        data["id"] = int(row["id"])
        return data

    def list_annotations(self, book_key: str, page: int) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM annotations WHERE book_key=? AND page=? ORDER BY id",
            (str(book_key), int(page))).fetchall()
        return [self._annotation_row(r) for r in rows]

    def list_annotations_for_book(self, book_key: str) -> list[dict]:
        rows = self.conn.execute(
            "SELECT * FROM annotations WHERE book_key=? ORDER BY page, id",
            (str(book_key),)).fetchall()
        out = []
        for r in rows:
            d = self._annotation_row(r)
            d.setdefault("page", int(r["page"]))
            out.append(d)
        return out

    def delete_annotation(self, annotation_id: int) -> bool:
        cur = self.conn.execute(
            "DELETE FROM annotations WHERE id=?", (int(annotation_id),))
        self.conn.commit()
        return cur.rowcount > 0

    def delete_highlight(self, highlight_id: int) -> bool:
        cur = self.conn.execute("DELETE FROM highlights WHERE id=?", (highlight_id,))
        self.conn.commit()
        return cur.rowcount > 0

    # -- vocabulary -------------------------------------------------------
    def save_vocab(self, entry: Entry | dict, context_sentence: str = "",
                   source_book: str = "", source_page: int = 0,
                   status: str = "learning") -> dict:
        data = entry.to_dict() if isinstance(entry, Entry) else dict(entry)
        word = normalize_text(str(data.get("word", ""))).strip().lower()
        if not word:
            raise ValueError("word is required")
        now = srs.iso(srs.utcnow())
        due = "" if status == "known" else now
        existed = self.get_vocab(word) is not None
        self.conn.execute(
            """
            INSERT INTO vocab(word,lemma,pos,ipa,cefr,en_def,fa_def,en_ex,fa_ex,syn,ant,family,
                              note,source,freq,context_sentence,source_book,source_page,status,
                              due_at,created_at,updated_at)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(word) DO UPDATE SET
                lemma=excluded.lemma, pos=excluded.pos, ipa=excluded.ipa, cefr=excluded.cefr,
                en_def=excluded.en_def, fa_def=excluded.fa_def, en_ex=excluded.en_ex,
                fa_ex=excluded.fa_ex, syn=excluded.syn, ant=excluded.ant, family=excluded.family,
                note=excluded.note, source=excluded.source, freq=excluded.freq,
                context_sentence=CASE WHEN excluded.context_sentence<>'' THEN excluded.context_sentence ELSE vocab.context_sentence END,
                source_book=CASE WHEN excluded.source_book<>'' THEN excluded.source_book ELSE vocab.source_book END,
                source_page=CASE WHEN excluded.source_page<>0 THEN excluded.source_page ELSE vocab.source_page END,
                status=excluded.status, updated_at=excluded.updated_at
            """,
            (word, data.get("lemma", word), data.get("pos", ""), data.get("ipa", ""),
             data.get("cefr", ""), data.get("en_def", ""), data.get("fa_def", ""),
             data.get("en_ex", ""), data.get("fa_ex", ""),
             json.dumps(_loads_list(data.get("syn")), ensure_ascii=False),
             json.dumps(_loads_list(data.get("ant")), ensure_ascii=False),
             json.dumps(_loads_list(data.get("family")), ensure_ascii=False),
             data.get("note", ""), data.get("source", ""), float(data.get("freq") or 0),
             context_sentence, source_book, int(source_page or 0), status, due, now, now))
        self.conn.commit()
        saved = self.get_vocab(word)
        assert saved is not None
        if not existed:
            self._log_activity(new_words=1)
        return saved

    def _decorate_vocab(self, row: dict) -> dict:
        row = dict(row)
        row["syn"] = _loads_list(row.get("syn"))
        row["ant"] = _loads_list(row.get("ant"))
        row["family"] = _loads_list(row.get("family"))
        return row

    def get_vocab(self, word: str) -> dict | None:
        row = self.conn.execute(
            "SELECT * FROM vocab WHERE word=? COLLATE NOCASE",
            (normalize_text(word).strip().lower(),)).fetchone()
        return self._decorate_vocab(dict(row)) if row else None

    def get_vocab_by_id(self, vocab_id: int) -> dict | None:
        row = self.conn.execute("SELECT * FROM vocab WHERE id=?", (vocab_id,)).fetchone()
        return self._decorate_vocab(dict(row)) if row else None

    def list_vocab(self, status: str = "", query: str = "", limit: int = 500,
                   due_only: bool = False) -> list[dict]:
        clauses, params = [], []
        if status:
            clauses.append("status=?"); params.append(status)
        if query:
            clauses.append("(word LIKE ? OR fa_def LIKE ? OR en_def LIKE ?)")
            q = f"%{query}%"; params += [q, q, q]
        if due_only:
            now = srs.iso(srs.utcnow())
            clauses.append("status!='known' AND (due_at='' OR due_at<=?)"); params.append(now)
        where = (" WHERE " + " AND ".join(clauses)) if clauses else ""
        rows = self.conn.execute(
            f"SELECT * FROM vocab{where} ORDER BY due_at, word LIMIT ?", (*params, limit)).fetchall()
        return [self._decorate_vocab(dict(r)) for r in rows]

    def due_vocab(self, limit: int = 20) -> list[dict]:
        return self.list_vocab(limit=limit, due_only=True)

    def set_vocab_status(self, vocab_id: int, status: str) -> dict | None:
        if status not in {"new", "learning", "known"}:
            raise ValueError(f"bad status {status!r}")
        due = "" if status == "known" else srs.iso(srs.utcnow())
        self.conn.execute("UPDATE vocab SET status=?, due_at=?, updated_at=? WHERE id=?",
                          (status, due, srs.iso(srs.utcnow()), vocab_id))
        self.conn.commit()
        return self.get_vocab_by_id(vocab_id)

    def delete_vocab(self, vocab_id: int) -> bool:
        cur = self.conn.execute("DELETE FROM vocab WHERE id=?", (vocab_id,))
        self.conn.commit()
        return cur.rowcount > 0

    def record_review(self, vocab_id: int, grade: int, mode: str = "flashcard") -> dict:
        row = self.get_vocab_by_id(vocab_id)
        if row is None:
            raise KeyError(vocab_id)
        before = srs.CardState.from_row(row)
        after, due, xp = srs.review_card(before, int(grade))
        now = srs.utcnow()
        status = srs.status_for(after, row.get("status", ""))
        self.conn.execute(
            "UPDATE vocab SET ease=?, interval_days=?, reps=?, lapses=?, status=?, due_at=?, "
            "review_count=review_count+1, last_reviewed_at=?, updated_at=? WHERE id=?",
            (after.ease, after.interval_days, after.reps, after.lapses, status,
             srs.iso(due), srs.iso(now), srs.iso(now), vocab_id))
        self.conn.execute(
            "INSERT INTO reviews(vocab_id,grade,mode,ease_before,interval_before,interval_after,xp,reviewed_at) "
            "VALUES(?,?,?,?,?,?,?,?)",
            (vocab_id, int(grade), mode, before.ease, before.interval_days, after.interval_days, xp, srs.iso(now)))
        self.conn.commit()
        self._log_activity(reviews=1, xp=xp)
        updated = self.get_vocab_by_id(vocab_id)
        assert updated is not None
        return updated

    # -- phrases ----------------------------------------------------------
    def save_phrase(self, english: str, persian: str = "", grammar_note: str = "",
                    source_book: str = "", source_page: int = 0) -> dict:
        english = normalize_text(english).strip()
        if not english:
            raise ValueError("english phrase is required")
        now = srs.iso(srs.utcnow())
        self.conn.execute(
            "INSERT INTO phrases(english,persian,grammar_note,source_book,source_page,created_at) "
            "VALUES(?,?,?,?,?,?) ON CONFLICT(english,source_book,source_page) DO UPDATE SET "
            "persian=excluded.persian, grammar_note=excluded.grammar_note",
            (english, persian, grammar_note, source_book, int(source_page or 0), now))
        self.conn.commit()
        self._log_activity(phrases=1)
        row = self.conn.execute(
            "SELECT * FROM phrases WHERE english=? AND source_book=? AND source_page=?",
            (english, source_book, int(source_page or 0))).fetchone()
        return dict(row)

    def list_phrases(self, limit: int = 300) -> list[dict]:
        rows = self.conn.execute("SELECT * FROM phrases ORDER BY id DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]

    def delete_phrase(self, phrase_id: int) -> bool:
        cur = self.conn.execute("DELETE FROM phrases WHERE id=?", (phrase_id,))
        self.conn.commit()
        return cur.rowcount > 0

    # -- notes ------------------------------------------------------------
    def save_note(self, title: str, body: str, note_id: int | None = None) -> dict:
        now = srs.iso(srs.utcnow())
        if note_id:
            self.conn.execute("UPDATE notes SET title=?, body=?, updated_at=? WHERE id=?",
                              (title, body, now, note_id))
        else:
            self.conn.execute("INSERT INTO notes(title,body,created_at,updated_at) VALUES(?,?,?,?)",
                              (title, body, now, now))
            note_id = int(self.conn.execute("SELECT last_insert_rowid()").fetchone()[0])
        self.conn.commit()
        row = self.conn.execute("SELECT * FROM notes WHERE id=?", (note_id,)).fetchone()
        return dict(row)

    def list_notes(self) -> list[dict]:
        rows = self.conn.execute("SELECT * FROM notes ORDER BY updated_at DESC").fetchall()
        return [dict(r) for r in rows]

    def delete_note(self, note_id: int) -> bool:
        cur = self.conn.execute("DELETE FROM notes WHERE id=?", (note_id,))
        self.conn.commit()
        return cur.rowcount > 0

    # -- activity & stats ---------------------------------------------------
    def _log_activity(self, reviews: int = 0, new_words: int = 0, phrases: int = 0,
                      xp: int = 0, seconds: int = 0, day: str | None = None) -> None:
        day = day or date.today().isoformat()
        self.conn.execute(
            "INSERT INTO activity(day,reviews,new_words,phrases,xp,seconds) VALUES(?,?,?,?,?,?) "
            "ON CONFLICT(day) DO UPDATE SET reviews=reviews+excluded.reviews, "
            "new_words=new_words+excluded.new_words, phrases=phrases+excluded.phrases, "
            "xp=xp+excluded.xp, seconds=seconds+excluded.seconds",
            (day, reviews, new_words, phrases, xp, seconds))
        self.conn.commit()

    def log_seconds(self, seconds: int) -> None:
        if seconds > 0:
            self._log_activity(seconds=int(seconds))

    # -- test attempts (آزمون) --------------------------------------------------
    def save_test_attempt(self, total: int, correct: int, detail: dict) -> int:
        ts = srs.iso(srs.utcnow())
        cur = self.conn.execute(
            "INSERT INTO test_attempts(ts,total,correct,detail) VALUES(?,?,?,?)",
            (ts, int(total), int(correct),
             json.dumps(detail or {}, ensure_ascii=False)))
        self.conn.commit()
        return int(cur.lastrowid)

    def recent_test_attempts(self, limit: int = 30) -> list[dict]:
        """Oldest→newest recent attempts with percentage scores (chart-ready)."""
        rows = self.conn.execute(
            "SELECT ts,total,correct FROM test_attempts ORDER BY id DESC LIMIT ?",
            (int(limit),)).fetchall()
        out = []
        for ts, total, correct in reversed(rows):
            out.append({
                "ts": ts, "total": int(total), "correct": int(correct),
                "pct": round(100.0 * correct / total, 1) if total else 0.0,
            })
        return out

    def stats(self) -> dict:
        def one(sql, params=()):
            row = self.conn.execute(sql, params).fetchone()
            return row[0] if row else 0
        total = one("SELECT COUNT(*) FROM vocab")
        known = one("SELECT COUNT(*) FROM vocab WHERE status='known'")
        learning = one("SELECT COUNT(*) FROM vocab WHERE status='learning'")
        new_count = one("SELECT COUNT(*) FROM vocab WHERE status='new'")
        now = srs.iso(srs.utcnow())
        due = one("SELECT COUNT(*) FROM vocab WHERE status!='known' AND (due_at='' OR due_at<=?)", (now,))
        books = one("SELECT COUNT(*) FROM books")
        phrases = one("SELECT COUNT(*) FROM phrases")
        today = date.today().isoformat()
        reviews_today = one("SELECT COALESCE(SUM(reviews),0) FROM activity WHERE day=?", (today,))
        xp_total = one("SELECT COALESCE(SUM(xp),0) FROM activity")
        level = 1 + int(xp_total // 200)
        rows = self.conn.execute(
            "SELECT day FROM activity WHERE reviews>0 OR new_words>0 OR phrases>0 OR xp>0 ORDER BY day DESC").fetchall()
        active_days = {r[0] for r in rows}
        streak = 0
        cursor = date.today()
        if cursor.isoformat() not in active_days and (cursor - timedelta(days=1)).isoformat() in active_days:
            cursor -= timedelta(days=1)
        while cursor.isoformat() in active_days:
            streak += 1
            cursor -= timedelta(days=1)
        last7 = []
        for offset in range(6, -1, -1):
            d = (date.today() - timedelta(days=offset)).isoformat()
            row = self.conn.execute(
                "SELECT COALESCE(SUM(reviews),0), COALESCE(SUM(new_words),0), COALESCE(SUM(xp),0), "
                "COALESCE(SUM(seconds),0) FROM activity WHERE day=?", (d,)).fetchone()
            last7.append({"day": d, "reviews": int(row[0]), "new_words": int(row[1]),
                          "xp": int(row[2]), "seconds": int(row[3])})
        # 13 weeks of daily activity for the contribution heatmap
        # (Anki Review-Heatmap pattern): one range query + zero-fill.
        start84 = (date.today() - timedelta(days=90)).isoformat()
        by_day = {}
        for r in self.conn.execute(
                "SELECT day,reviews,seconds,new_words FROM activity WHERE day>=?", (start84,)):
            by_day[r[0]] = {"day": r[0], "reviews": int(r[1] or 0),
                            "seconds": int(r[2] or 0), "new_words": int(r[3] or 0)}
        activity84 = []
        for offset in range(90, -1, -1):
            d = (date.today() - timedelta(days=offset)).isoformat()
            activity84.append(by_day.get(d, {"day": d, "reviews": 0, "seconds": 0, "new_words": 0}))
        return {
            "total_words": int(total), "known": int(known), "learning": int(learning),
            "new": int(new_count), "due": int(due), "books": int(books), "phrases": int(phrases),
            "reviews_today": int(reviews_today), "xp": int(xp_total), "level": level,
            "streak": streak, "last7": last7,
            "test_scores": self.recent_test_attempts(30),
            "activity84": activity84,
        }
