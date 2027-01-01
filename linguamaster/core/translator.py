"""Offline-first translation engine.

The built-in translator is *gloss based*: it resolves every English token
through the local dictionary (including lemma resolution), then assembles a
Persian word-by-word rendering.  It is intentionally transparent — the UI
shows the per-word gloss table so the learner sees exactly how the sentence
was understood.  When online mode is enabled, MyMemory provides a fluent
sentence translation and the result is cached in the local database.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

from .dictionary import Dictionary, Entry
from .text_utils import detect_language, normalize_text, split_sentences, strip_punct, tokenize

# Longest-first phrase table, matched on the lower-cased token stream.
_PHRASES: dict[str, str] = {
    "how are you": "حالت چطور است؟",
    "thank you very much": "خیلی ممنونم",
    "thank you": "ممنونم؛ متشکرم",
    "good morning": "صبح بخیر",
    "good afternoon": "بعدازظهر بخیر",
    "good evening": "عصر بخیر",
    "good night": "شب بخیر",
    "see you soon": "به‌امید دیدار؛ به‌زودی می‌بینمت",
    "see you later": "بعداً می‌بینمت",
    "of course": "البته که",
    "in fact": "در واقع",
    "on the other hand": "از طرف دیگر",
    "as soon as possible": "هر چه زودتر",
    "at the moment": "در حال حاضر",
    "in my opinion": "به نظر من",
    "i don't know": "نمی‌دانم",
    "i do not know": "نمی‌دانم",
    "i don't understand": "نمی‌فهمم",
    "i do not understand": "نمی‌فهمم",
    "a lot of": "مقدار زیادی از",
    "lots of": "خیلی از",
    "kind of": "نوعی؛ کمی",
    "part of": "بخشی از",
    "in front of": "جلوی",
    "in the middle of": "در وسط",
    "due to": "به دلیل",
    "because of": "به خاطر",
    "instead of": "به جای",
    "in spite of": "با وجود",
    "as well as": "و همچنین",
    "as soon as": "به محض اینکه",
    "even though": "اگرچه",
    "how much": "چه مقدار",
    "how many": "چه تعداد",
    "what about": "درباره‌ی ... چه؟",
    "look at": "نگاه کن به",
    "listen to": "گوش بده به",
    "wait for": "منتظر ... بودن",
    "look for": "دنبال ... گشتن",
    "take care": "مراقب خودت باش",
    "never mind": "اشکالی ندارد",
    "by the way": "راستی؛ اتفاقاً",
    "first of all": "اول از همه",
    "in the end": "در پایان",
    "at least": "حداقل",
    "at first": "در ابتدا",
    "for example": "برای مثال",
    "such as": "مانند",
    "in order to": "برای اینکه",
    "so that": "تا اینکه؛ برای اینکه",
}


@dataclass
class WordGloss:
    token: str
    lemma: str
    pos: str
    fa: str
    en_def: str
    ipa: str
    cefr: str
    known: bool
    suggestion: str = ""

    def to_dict(self) -> dict:
        return {
            "token": self.token, "lemma": self.lemma, "pos": self.pos,
            "fa": self.fa, "en_def": self.en_def, "ipa": self.ipa,
            "cefr": self.cefr, "known": self.known, "suggestion": self.suggestion,
        }


@dataclass
class SentenceTranslation:
    english: str
    persian_offline: str
    persian: str
    source: str  # "offline" | "online" | "cache"
    glosses: list[WordGloss] = field(default_factory=list)

    @property
    def is_online(self) -> bool:
        return self.source != "offline"


def first_sense(fa_text: str) -> str:
    parts = [p.strip() for p in re.split(r"[؛;]", fa_text) if p.strip()]
    sense = parts[0] if parts else fa_text.strip()
    # drop parenthetical usage notes ("او (برای مؤنث)" -> "او") for glossing
    sense = re.sub(r"\([^)]*\)", "", sense)
    return re.sub(r"\s+", " ", sense).strip() or sense


class Translator:
    def __init__(self, dictionary: Dictionary, online: bool = False):
        self.dictionary = dictionary
        self.online = online
        self._known_cache: dict[str, Entry | None] = {}
        self._suggest_cache: dict[str, str] = {}
        self._reverse_index: dict[str, list[str]] | None = None

    # -- Persian -> English (reverse index over the core dictionary) -------
    def _build_reverse_index(self) -> dict[str, list[str]]:
        if self._reverse_index is None:
            index: dict[str, list[str]] = {}
            for entry in self.dictionary.core.values():
                for sense in re.split(r"[؛;]", entry.fa_def or ""):
                    for tok in re.findall(r"[؀-ۿ]+", normalize_text(sense)):
                        bucket = index.setdefault(tok, [])
                        if entry.word not in bucket:
                            bucket.append(entry.word)
            self._reverse_index = index
        return self._reverse_index

    def reverse_lookup(self, persian_word: str, limit: int = 3) -> list[str]:
        token = strip_punct(normalize_text(persian_word)).strip()
        if not token:
            return []
        return list(self._build_reverse_index().get(token, [])[:limit])

    # -- single word -------------------------------------------------------
    def gloss_word(self, word: str, use_online: bool | None = None) -> WordGloss:
        token = strip_punct(normalize_text(word)).strip()
        low = token.lower()
        # contraction expansion for lookup (don't -> do not): gloss the base
        lookup_word = low
        if "n't" in low:
            lookup_word = low.replace("n't", " not")
        entry: Entry | None = None
        if low in self._known_cache:
            entry = self._known_cache[low]
        else:
            entry = self.dictionary.lookup(low)
            if entry is None and lookup_word != low:
                entry = self.dictionary.lookup(lookup_word.split()[0])
            self._known_cache[low] = entry
        if entry is None:
            want_online = self.online if use_online is None else use_online
            if want_online:
                entry = self.dictionary.define(low, use_online=True)
                if entry.source == "none":
                    entry = None
        if entry is None:
            suggestion = self._suggest(low)
            return WordGloss(token=token, lemma=low, pos="", fa="", en_def="",
                             ipa=self.dictionary.phonetics(low), cefr="",
                             known=False, suggestion=suggestion)
        fa = first_sense(entry.fa_def)
        # Articles have no word-for-word Persian equivalent; keep them out of
        # the assembled translation but keep the gloss row for teaching.
        if entry.pos == "article" or low in {"the", "a", "an"}:
            fa = ""
        return WordGloss(
            token=token, lemma=entry.word, pos=entry.pos,
            fa=fa, en_def=entry.en_def, ipa=entry.ipa,
            cefr=entry.cefr, known=bool(entry.fa_def or entry.en_def),
        )

    def _suggest(self, word: str) -> str:
        from .text_utils import closest_word

        if len(word) < 4:
            return ""
        cache = getattr(self, "_suggest_cache", None)
        if cache is None:
            cache = self._suggest_cache = {}
        if word in cache:
            return cache[word]
        # Only core entries (the basic list mirrors the same words), and
        # only same-first-letter words of similar length: a full scan with
        # edit distance over 3220 candidates per unknown token made big
        # selections (and OCR text full of unknowns) take seconds.
        core = self.dictionary.core
        candidates = [
            w for w in core
            if w[:1] == word[:1] and abs(len(w) - len(word)) <= 2
        ]
        if not candidates:
            candidates = list(core)
        found = closest_word(word, candidates, max_dist=2) or ""
        cache[word] = found
        return found

    def _translate_persian(self, text: str) -> SentenceTranslation:
        index = self._build_reverse_index()
        glosses: list[WordGloss] = []
        pieces: list[str] = []
        for tok in tokenize(text):
            if re.fullmatch(r"[؀-ۿ]+", tok.text):
                cands = index.get(tok.text, [])[:3]
                glosses.append(WordGloss(
                    token=tok.text, lemma=cands[0] if cands else tok.text, pos="",
                    fa=", ".join(cands), en_def="", ipa="", cefr="", known=bool(cands)))
                pieces.append(cands[0] if cands else f"[{tok.text}]")
            else:
                pieces.append(tok.text)
        assembled = re.sub(r"\s+([.,!?;:…])", r"\1", " ".join(pieces))
        assembled = re.sub(r"\s+", " ", assembled).strip()
        return SentenceTranslation(english=text, persian_offline=assembled,
                                   persian=assembled, source="offline", glosses=glosses)

    # -- sentence ----------------------------------------------------------
    def translate_sentence(self, text: str, use_online: bool | None = None) -> SentenceTranslation:
        english = normalize_text(text).strip()
        if detect_language(english) == "fa":
            return self._translate_persian(english)
        tokens = tokenize(english)
        glosses: list[WordGloss] = []
        pieces: list[str] = []
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            if not tok.is_word:
                pieces.append(tok.text)
                i += 1
                continue
            matched_phrase = ""
            matched_fa = ""
            for n in (4, 3, 2):
                if i + n - 1 >= len(tokens):
                    continue
                seq = tokens[i:i + n]
                if not all(t.is_word for t in seq):
                    continue
                key = " ".join(t.lower for t in seq)
                if key in _PHRASES:
                    matched_phrase = key
                    matched_fa = _PHRASES[key]
                    break
            if matched_phrase:
                pieces.append(matched_fa)
                for t in tokens[i:i + matched_phrase.count(" ") + 1]:
                    glosses.append(WordGloss(token=t.text, lemma=t.lower, pos="phrase",
                                             fa=matched_fa, en_def="", ipa="", cefr="", known=True))
                i += matched_phrase.count(" ") + 1
                continue
            # expand contractions into gloss pieces
            expanded = tok.expanded()
            for piece_word in expanded.split():
                gloss = self.gloss_word(piece_word, use_online=False)
                glosses.append(gloss)
                if gloss.fa:
                    pieces.append(gloss.fa)
                elif gloss.known:
                    # known word with no Persian equivalent (articles): skip in assembly
                    continue
                else:
                    # Keep the English word bare in the flow (brackets
                    # looked broken); lessons list unknowns separately.
                    pieces.append(piece_word)
            i += 1
        offline = " ".join(p if p in ".,!?;:…" else p for p in pieces)
        offline = re.sub(r"\s+([.,!?;:…])", r"\1", offline).strip()
        offline = re.sub(r"\s+", " ", offline)

        persian, source = offline, "offline"
        want_online = self.online if use_online is None else use_online
        if want_online and english:
            online_text = self._translate_online_chunked(english)
            if online_text:
                persian, source = online_text, "online"
        return SentenceTranslation(english=english, persian_offline=offline,
                                   persian=persian, source=source, glosses=glosses)

    def _translate_online_chunked(self, english: str, limit: int = 400) -> str:
        """Translate arbitrarily long text online with no length cap
        (user request): chunk on sentence/word boundaries (the
        MyMemory endpoint rejects very long single queries) and
        join the pieces.  Returns "" if any chunk fails."""
        chunks: list[str] = []
        cur = ""
        for sent in split_sentences(english):
            sent = sent.strip()
            while sent:
                room = limit - len(cur) - (1 if cur else 0)
                if len(sent) <= room:
                    cur = f"{cur} {sent}" if cur else sent
                    sent = ""
                elif cur:
                    chunks.append(cur)
                    cur = ""
                else:
                    cut = sent.rfind(" ", 0, limit)
                    if cut <= 0:
                        cut = limit
                    chunks.append(sent[:cut].strip())
                    sent = sent[cut:].strip()
        if cur:
            chunks.append(cur)
        out: list[str] = []
        for chunk in chunks:
            if not chunk:
                continue
            piece = self.dictionary.translate_online(chunk, "fa")
            if not piece:
                return ""
            out.append(piece.strip())
        return " ".join(out)

    def translate_online_text(self, text: str) -> str:
        """Full online translation with no length cap (chunked).
        Runs network calls synchronously — call from a worker
        thread, never the UI thread."""
        return self._translate_online_chunked(normalize_text(text))

    def translate_text(self, text: str, use_online: bool | None = None) -> str:
        return self.translate_sentence(text, use_online=use_online).persian
