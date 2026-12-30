"""Text helpers: tokenisation, sentence splitting, script detection.

The app is built around an English target language and a Persian (Farsi)
interface, so the helpers know about both scripts and about the small amount
of linguistic normalisation the rule based engine needs.
"""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass

# ---------------------------------------------------------------------------
# Persian / Arabic normalisation
# ---------------------------------------------------------------------------
_PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
_ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"
_EXTENDED_ARABIC = "کیپسپتچژگکی"
_FA_YE = "ی"
_FA_KAFE = "ک"
_AR_YE = "ي"
_AR_KAFE = "ك"

_FA_TO_EN_DIGITS = str.maketrans(_PERSIAN_DIGITS + _ARABIC_DIGITS,
                                "0123456789" + "0123456789")


def normalize_text(text: str) -> str:
    """Unicode-normalise and unify Arabic/Persian letter forms."""
    if not text:
        return ""
    text = unicodedata.normalize("NFKC", text)
    text = text.replace(_AR_YE, _FA_YE).replace(_AR_KAFE, _FA_KAFE)
    # ZWNJ -> space when it separates words, kept inside words otherwise
    text = text.replace("‌", " ")
    return text


def fa_digits(text: str) -> str:
    return text.translate(_FA_TO_EN_DIGITS)


# ---------------------------------------------------------------------------
# Script detection
# ---------------------------------------------------------------------------
_PERSIAN_RE = re.compile(r"[؀-ۿݐ-ݿ]")
_LATIN_RE = re.compile(r"[A-Za-z]")

LANG_PERSIAN = "fa"
LANG_ENGLISH = "en"
LANG_UNKNOWN = "unknown"


def detect_language(text: str) -> str:
    """Very small script/lexicon based language detector."""
    text = normalize_text(text)
    if not text.strip():
        return LANG_UNKNOWN
    fa = len(_PERSIAN_RE.findall(text))
    en = len(_LATIN_RE.findall(text))
    if fa == 0 and en == 0:
        return LANG_UNKNOWN
    if fa > en:
        return LANG_PERSIAN
    if en > fa:
        return LANG_ENGLISH
    return LANG_UNKNOWN


def is_persian(text: str) -> bool:
    return detect_language(text) == LANG_PERSIAN


# ---------------------------------------------------------------------------
# Tokenisation
# ---------------------------------------------------------------------------
_TOKEN_RE = re.compile(r"""
    (?:[A-Za-z]+(?:['’-][A-Za-z]+)*)   # words, incl. contractions/hyphens
  | (?:[0-9]+(?:[.,][0-9]+)*)          # numbers
  | (?:[؀-ۿ]+)                          # Persian/Arabic words
  | (?:[^\sA-Za-z0-9؀-ۿ])              # punctuation / symbols
""", re.VERBOSE)

_WORD_RE = re.compile(r"[A-Za-z]+(?:['’-][A-Za-z]+)*")

_CONTRACTIONS = {
    "n't": "not", "'ll": "will", "'re": "are", "'ve": "have",
    "'m": "am", "'s": "is", "'d": "would",
}


@dataclass
class Token:
    text: str
    start: int
    end: int
    is_word: bool

    @property
    def lower(self) -> str:
        return self.text.lower()

    def expanded(self) -> str:
        """Expand a trailing English contraction (``don't`` -> ``do not``)."""
        low = self.lower
        for suf, rep in _CONTRACTIONS.items():
            if low.endswith(suf) and len(low) > len(suf):
                return self.text[: len(self.text) - len(suf)] + " " + rep
        return self.text


def tokenize(text: str) -> list[Token]:
    text = normalize_text(text)
    out: list[Token] = []
    for m in _TOKEN_RE.finditer(text):
        t = m.group(0)
        out.append(Token(t, m.start(), m.end(), bool(_WORD_RE.fullmatch(t))))
    return out


def words(text: str) -> list[str]:
    return [t.text for t in tokenize(text) if t.is_word]


def word_positions(text: str) -> list[tuple[str, int, int]]:
    return [(t.text, t.start, t.end) for t in tokenize(text) if t.is_word]


# ---------------------------------------------------------------------------
# Sentence splitting
# ---------------------------------------------------------------------------
_SENT_END = re.compile(r"[.!?…]+[\"'”’)]?\s+")
_ABBREV = {"mr", "mrs", "ms", "dr", "prof", "sr", "jr", "st", "vs", "etc",
           "e.g", "i.e", "fig", "no", "vol", "inc", "ltd", "u.s", "u.k"}


def split_sentences(text: str) -> list[str]:
    """Split text into sentences, tolerating common abbreviations."""
    text = normalize_text(text).strip()
    if not text:
        return []
    out: list[str] = []
    start = 0
    for m in _SENT_END.finditer(text):
        end = m.end()
        seg = text[start:end].strip()
        last_word = re.findall(r"[A-Za-z]+", seg.lower())
        if last_word and last_word[-1] in _ABBREV:
            continue
        if seg:
            out.append(seg)
        start = end
    tail = text[start:].strip()
    if tail:
        out.append(tail)
    return out or ([text] if text else [])


def sentence_around(text: str, index: int) -> str:
    """Return the sentence that contains character offset *index*."""
    best = ""
    for sent in split_sentences(text):
        pos = text.find(sent)
        if pos <= index <= pos + len(sent):
            best = sent
            break
    return best or text


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------
def strip_punct(text: str) -> str:
    return re.sub(r"^[^\w؀-ۿ]+|[^\w؀-ۿ]+$", "", text)


def title_case_word(word: str) -> str:
    return word[:1].upper() + word[1:] if word else word


def truncate(text: str, limit: int = 120) -> str:
    text = text.replace("\n", " ").strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "…"


def levenshtein(a: str, b: str) -> int:
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1,
                          prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


def closest_word(word: str, candidates: list[str], max_dist: int = 2) -> str | None:
    best, best_d = None, max_dist + 1
    for c in candidates:
        d = levenshtein(word, c)
        if d < best_d:
            best, best_d = c, d
    return best if best_d <= max_dist else None
