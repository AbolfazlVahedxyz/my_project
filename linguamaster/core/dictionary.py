"""Offline-first English dictionary with Persian translations.

Data sources, in priority order:

1. ``data/dictionary_core.tsv`` - hand written entries for the most useful
   words: English definition, Persian meaning, examples, synonyms, CEFR band.
2. ``data/dictionary_basic.tsv`` - a larger compact word -> Persian lexicon
   used by the translator and as a fallback for words without a rich entry.
3. ``pronouncing`` (CMUdict) for phonetics, ``lemminflect`` for lemmas and
   ``wordfreq`` for corpus frequency / CEFR estimation.
4. Optional on-line enrichment (Wiktionary definitions + MyMemory
   translations), cached in the local database.
"""
from __future__ import annotations

import html
import json
import re
import urllib.parse
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path

# The optional pronunciation/frequency libraries are heavy at import time
# (pronouncing parses the ~130k-entry CMU dictionary, wordfreq loads its
# corpus table).  Importing them lazily on first actual use keeps app
# startup fast; every feature still works without them installed.
pronouncing = None
lemminflect = None
_zipf_frequency = None
_pronouncing_tried = False
_lemminflect_tried = False
_zipf_tried = False


def _get_pronouncing():
    global pronouncing, _pronouncing_tried
    if not _pronouncing_tried:
        _pronouncing_tried = True
        try:
            import pronouncing as _mod

            pronouncing = _mod
        except Exception:  # pragma: no cover
            pronouncing = None
    return pronouncing


def _get_lemminflect():
    global lemminflect, _lemminflect_tried
    if not _lemminflect_tried:
        _lemminflect_tried = True
        try:
            import lemminflect as _mod

            lemminflect = _mod
        except Exception:  # pragma: no cover
            lemminflect = None
    return lemminflect


def _get_zipf():
    global _zipf_frequency, _zipf_tried
    if not _zipf_tried:
        _zipf_tried = True
        try:
            from wordfreq import zipf_frequency as _fn

            _zipf_frequency = _fn
        except Exception:  # pragma: no cover
            _zipf_frequency = None
    return _zipf_frequency


def zipf_frequency(word: str, lang: str = "en") -> float:
    fn = _get_zipf()
    if fn is None:
        return 0.0
    return fn(word, lang)

from .text_utils import normalize_text

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

# ---------------------------------------------------------------------------
# CMU ARPAbet -> IPA (enough coverage for a learner dictionary)
# ---------------------------------------------------------------------------
_ARPA_IPA = {
    "AA": "ɑ", "AE": "æ", "AH": "ʌ", "AO": "ɔ", "AW": "aʊ", "AY": "aɪ",
    "B": "b", "CH": "tʃ", "D": "d", "DH": "ð", "EH": "e", "ER": "ɜː",
    "EY": "eɪ", "F": "f", "G": "ɡ", "HH": "h", "IH": "ɪ", "IY": "iː",
    "JH": "dʒ", "K": "k", "L": "l", "M": "m", "N": "n", "NG": "ŋ",
    "OW": "əʊ", "OY": "ɔɪ", "P": "p", "R": "r", "S": "s", "SH": "ʃ",
    "T": "t", "TH": "θ", "UH": "ʊ", "UW": "uː", "V": "v", "W": "w",
    "Y": "j", "Z": "z", "ZH": "ʒ",
}


def arpa_to_ipa(phones: str) -> str:
    out = []
    for ph in phones.split():
        base = ph.rstrip("0123456789")
        out.append(_ARPA_IPA.get(base, base.lower()))
    return "".join(out)


_IPA_CACHE: dict[str, str] = {}


def cmu_ipa(word: str) -> str:
    key = word.lower()
    if key in _IPA_CACHE:
        return _IPA_CACHE[key]
    mod = _get_pronouncing()
    result = ""
    if mod is not None:
        try:
            phones = mod.phones_for_word(key)
        except Exception:
            phones = None
        if phones:
            result = arpa_to_ipa(phones[0])
    _IPA_CACHE[key] = result
    return result


_FREQ_CACHE: dict[str, float] = {}


def frequency(word: str) -> float:
    key = word.lower()
    if key in _FREQ_CACHE:
        return _FREQ_CACHE[key]
    try:
        result = float(zipf_frequency(key, "en"))
    except Exception:
        result = 0.0
    _FREQ_CACHE[key] = result
    return result


def cefr_from_zipf(z: float) -> str:
    if z <= 0:
        return "—"
    if z >= 6.0:
        return "A1"
    if z >= 5.5:
        return "A2"
    if z >= 5.0:
        return "B1"
    if z >= 4.5:
        return "B2"
    if z >= 4.0:
        return "C1"
    return "C2"


# ---------------------------------------------------------------------------
# Entry
# ---------------------------------------------------------------------------
@dataclass
class Entry:
    word: str
    pos: str = ""
    ipa: str = ""
    cefr: str = ""
    en_def: str = ""
    fa_def: str = ""
    en_ex: str = ""
    fa_ex: str = ""
    syn: list[str] = field(default_factory=list)
    ant: list[str] = field(default_factory=list)
    family: list[str] = field(default_factory=list)
    note: str = ""
    source: str = "core"
    freq: float = 0.0

    @property
    def has_rich(self) -> bool:
        return bool(self.en_def)

    def to_dict(self) -> dict:
        return {
            "word": self.word, "pos": self.pos, "ipa": self.ipa,
            "cefr": self.cefr, "en_def": self.en_def, "fa_def": self.fa_def,
            "en_ex": self.en_ex, "fa_ex": self.fa_ex, "syn": self.syn,
            "ant": self.ant, "family": self.family, "note": self.note,
            "source": self.source, "freq": round(self.freq, 2),
        }


# Wiktionary-style morphological redirects: the whole "definition" is
# just "plural of civilian" — useless to a learner on its own.  Such
# entries are resolved to the base word's real entry instead.
_REDIRECT_RE = re.compile(
    r"^(?:plural|third-person singular|past tense|past participle|"
    r"present participle|comparative|superlative|gerund|simple present) "
    r"of (?:the )?([a-z][a-z\-']+)\.?$",
    re.IGNORECASE,
)


# Irregular inflections whose base differs enough that suffix rules
# (and even lemminflect preference order) miss them.  "went" must map
# to "go": lemminflect also knows the archaic adjective "went" (wet),
# and the spelling-rescue fallback used to gloss "went" as wet — the
# exact "dictionary is broken" complaint when selecting words.
_PREFERRED_IRREGULAR = {
    "went": "go", "gone": "go",
}
_IRREGULAR_LEMMAS = {
    "children": "child", "men": "man", "women": "woman",
    "feet": "foot", "teeth": "tooth", "mice": "mouse",
    "geese": "goose", "oxen": "ox",
    "ate": "eat", "eaten": "eat", "drank": "drink", "drunk": "drink",
    "sang": "sing", "sung": "sing", "swam": "swim", "swum": "swim",
    "wrote": "write", "written": "write", "spoke": "speak",
    "spoken": "speak", "broke": "break", "broken": "break",
    "chose": "choose", "chosen": "choose", "drove": "drive",
    "driven": "drive", "flew": "fly", "flown": "fly",
    "grew": "grow", "grown": "grow", "knew": "know", "known": "know",
    "threw": "throw", "thrown": "throw", "wore": "wear", "worn": "wear",
    "tore": "tear", "torn": "tear", "began": "begin", "begun": "begin",
    "ran": "run", "won": "win", "lost": "lose", "took": "take",
    "taken": "take", "gave": "give", "given": "give", "saw": "see",
    "seen": "see", "did": "do", "done": "do", "made": "make",
    "said": "say", "told": "tell", "found": "find",
    "thought": "think", "bought": "buy", "brought": "bring",
    "caught": "catch", "taught": "teach", "fought": "fight",
    "sold": "sell", "paid": "pay", "met": "meet", "led": "lead",
    "understood": "understand", "meant": "mean", "sent": "send",
    "built": "build", "spent": "spend", "kept": "keep",
    "left": "leave", "felt": "feel", "slept": "sleep",
    "stood": "stand", "sat": "sit", "shot": "shoot",
    "better": "good", "worse": "bad",
}


def _stem_candidates(w: str) -> list[str]:
    """Ordered base-form guesses for regular inflections (used when
    lemminflect is unavailable or has no entry): countries->country,
    running->run, making->make, stopped->stop, bigger->big."""
    out: list[str] = []
    def add(cand: str) -> None:
        if cand and len(cand) >= 2 and cand != w and cand not in out:
            out.append(cand)
    def undoubled(base: str) -> str:
        if len(base) >= 3 and base[-1] == base[-2] and base[-1] not in "aeioulesf":
            return base[:-1]
        return base
    if w.endswith("ies") and len(w) > 4:
        add(w[:-3] + "y")
    if w.endswith("ves") and len(w) > 4:
        add(w[:-3] + "fe")
        add(w[:-3] + "ve")
    if w.endswith("ing") and len(w) > 5:
        add(w[:-3]); add(w[:-3] + "e"); add(undoubled(w[:-3]))
    if w.endswith("ed") and len(w) > 4:
        add(w[:-2]); add(w[:-2] + "e"); add(undoubled(w[:-2]))
    if w.endswith(("ches", "shes", "sses", "xes", "zes")) and len(w) > 4:
        add(w[:-2])
    if w.endswith("es") and len(w) > 3:
        add(w[:-2])
    if w.endswith("s") and not w.endswith(("ss", "us", "is")) and len(w) > 3:
        add(w[:-1])
    if w.endswith("ily") and len(w) > 4:
        add(w[:-3] + "y")
    if w.endswith("ly") and len(w) > 4:
        add(w[:-2])
    if w.endswith("ier") and len(w) > 4:
        add(w[:-3] + "y")
    if w.endswith("iest") and len(w) > 5:
        add(w[:-4] + "y")
    if w.endswith("er") and len(w) > 4:
        add(w[:-2]); add(w[:-2] + "e"); add(undoubled(w[:-2]))
    if w.endswith("est") and len(w) > 5:
        add(w[:-3]); add(w[:-3] + "e"); add(undoubled(w[:-3]))
    if w.endswith("ness") and len(w) > 6:
        add(w[:-4]); add(w[:-4] + "y")
    return out


def _split_list(value: str) -> list[str]:
    value = (value or "").strip()
    if not value:
        return []
    return [p.strip() for p in re.split(r"[,;|]", value) if p.strip()]


def _read_tsv(path: Path) -> list[list[str]]:
    """Read a ``|`` separated entry file (pipe avoids tab/space ambiguity)."""
    if not path.exists():
        return []
    rows: list[list[str]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.rstrip("\n")
        if not line or line.startswith("#"):
            continue
        rows.append(line.split("|"))
    return rows


# ---------------------------------------------------------------------------
# Dictionary
# ---------------------------------------------------------------------------
class Dictionary:
    """Thread-agnostic lookup service; construct one per process."""

    def __init__(self, data_dir: Path | None = None,
                 cache=None, online: bool = False):
        self.data_dir = data_dir or DATA_DIR
        self.cache = cache          # optional object with get_cache/set_cache
        self.online = online
        self.core: dict[str, Entry] = {}
        self.basic: dict[str, Entry] = {}
        self._load()
        self._keys_small: list[str] = sorted(set(self.core) | set(self.basic))
        self.bulk_fa: dict[str, str] = {}
        self.bulk_en: dict[str, str] = {}
        self.bulk_pos: dict[str, str] = {}
        self._load_bulk()
        self._keys: list[str] = sorted(set(self._keys_small) | set(self.bulk_fa))

    # -- loading ----------------------------------------------------------
    def _load(self) -> None:
        for row in _read_tsv(self.data_dir / "dictionary_core.tsv"):
            # word|pos|cefr|en_def|fa_def|en_ex|fa_ex|syn|ant|family|note
            if len(row) < 7:
                continue
            (word, pos, cefr, en_def, fa_def, en_ex) = row[:6]
            fa_ex = row[6] if len(row) > 6 else ""
            syn = _split_list(row[7]) if len(row) > 7 else []
            ant = _split_list(row[8]) if len(row) > 8 else []
            family = _split_list(row[9]) if len(row) > 9 else []
            note = row[10] if len(row) > 10 else ""
            ipa = row[11].strip() if len(row) > 11 else ""
            w = normalize_text(word).lower()
            # freq/IPA/CEFR enrichment is deferred to first lookup (see
            # _enrich): computing them for all ~3200 entries up front used
            # to slow startup noticeably on Windows.
            self.core[w] = Entry(
                word=w, pos=pos.strip(), ipa=ipa.strip(), cefr=cefr.strip(),
                en_def=en_def.strip(), fa_def=fa_def.strip(),
                en_ex=en_ex.strip(), fa_ex=fa_ex.strip(), syn=syn, ant=ant,
                family=family, note=note.strip(), source="core",
                freq=0.0,
            )
        for row in _read_tsv(self.data_dir / "dictionary_basic.tsv"):
            if len(row) < 3:
                continue
            word, pos, fa = row[0], row[1], row[2]
            cefr = row[3].strip() if len(row) > 3 else ""
            w = normalize_text(word).lower()
            self.basic[w] = Entry(
                word=w, pos=pos.strip(), fa_def=fa.strip(),
                cefr=cefr,
                source="basic", freq=0.0,
            )

    def _load_bulk(self) -> None:
        """Large merged lexicon (word|pos|fa|en): Persian glosses
        merged from several published en-fa dictionaries plus
        WordNet English definitions, so essentially every English
        word has a meaning offline (monolingual + bilingual).
        Stored as plain string dicts — no Entry objects — to keep
        startup/memory cost low; Entries are built on demand."""
        import sys as _sys

        for row in _read_tsv(self.data_dir / "dictionary_bulk.tsv"):
            if len(row) < 3:
                continue
            w = normalize_text(row[0]).strip().lower()
            if not w or w in self.bulk_fa:
                continue
            self.bulk_pos[w] = _sys.intern(row[1].strip())
            self.bulk_fa[w] = row[2].strip()
            self.bulk_en[w] = row[3].strip() if len(row) > 3 else ""

    # -- lookup -----------------------------------------------------------
    def _enrich(self, e: Entry | None) -> Entry | None:
        """Fill IPA/frequency/CEFR for one entry on first use (cached on
        the shared Entry object, so each word pays this cost only once)."""
        if e is None:
            return e
        if not e.ipa:
            e.ipa = cmu_ipa(e.word)
        if not e.freq:
            e.freq = frequency(e.word)
        if not e.cefr:
            e.cefr = cefr_from_zipf(e.freq)
        return e

    def lookup_raw(self, word: str) -> Entry | None:
        w = normalize_text(word).strip().lower()
        w = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        if not w:
            return None
        e = self.core.get(w)
        if e is not None:
            return self._enrich(e)
        e = self.basic.get(w)
        if e is not None:
            if not e.en_def:
                en = self.bulk_en.get(w)
                if en:
                    e.en_def = en
            return self._enrich(e)
        fa = self.bulk_fa.get(w)
        if fa is not None or w in self.bulk_en:
            cache = getattr(self, "_bulk_entries", None)
            if cache is None:
                cache = self._bulk_entries = {}
            e = cache.get(w)
            if e is None:
                e = Entry(word=w, pos=self.bulk_pos.get(w, ""),
                          fa_def=fa or "", en_def=self.bulk_en.get(w, ""),
                          source="bulk", freq=0.0)
                cache[w] = e
            return self._enrich(e)
        return None

    def lemma(self, word: str) -> str:
        w = word.lower()
        cache = getattr(self, "_lemma_cache", None)
        if cache is None:
            cache = self._lemma_cache = {}
        if w in cache:
            return cache[w]
        result = self._lemma_uncached(w)
        cache[w] = result
        return result

    def _lemma_uncached(self, w: str) -> str:
        mod = _get_lemminflect()
        if mod is None:
            return w
        try:
            forms = mod.getAllLemmas(w)
        except Exception:
            return w
        if not forms:
            return w
        # prefer verb, then noun, then adjective
        for pos in ("VERB", "NOUN", "AUX", "ADJ", "ADV"):
            if pos in forms:
                vals = forms[pos]
                if isinstance(vals, (list, tuple)):
                    return vals[0]
                return vals
        vals = next(iter(forms.values()))
        return vals[0] if isinstance(vals, (list, tuple)) else vals

    def lookup(self, word: str) -> Entry | None:
        """Lookup a word, trying inflections and simple morphology."""
        w = normalize_text(word).strip().lower()
        w = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        if not w:
            return None
        base = _PREFERRED_IRREGULAR.get(w)
        if base:
            e = self.lookup_raw(base)
            if e is not None:
                return e
        # Core (authored) exact entries win over everything.  Basic
        # exact entries deliberately do NOT: the large basic
        # lexicon contains inflected headwords (running, books)
        # whose base form is the right teaching entry, so lemma /
        # stem resolution runs first and basic-exact is the
        # fallback (a basic entry like "species" still wins over
        # a coincidental stem).
        if w in self.core:
            return self.lookup_raw(w)
        base = _IRREGULAR_LEMMAS.get(w)
        if base:
            e = self.lookup_raw(base)
            if e is not None:
                return e
        lemma = self.lemma(w)
        if lemma and lemma != w:
            e = self.lookup_raw(lemma)
            if e is not None:
                return e
        for cand in _stem_candidates(w):
            if cand in self.core:
                e = self.lookup_raw(cand)
                if e is not None:
                    return e
        raw = self.lookup_raw(w)
        if raw is not None:
            return raw
        for cand in _stem_candidates(w):
            e = self.lookup_raw(cand)
            if e is not None:
                return e
        return None

    def phonetics(self, word: str) -> str:
        e = self.lookup_raw(word)
        if e and e.ipa:
            return e.ipa
        return cmu_ipa(word)

    def suggest(self, word: str, limit: int = 8) -> list[str]:
        """Close words for a mistyped/unknown search.

        FastDic-style live suggestions: prefix matches first (most
        frequent first), then spelling-similar entries.  The exact
        word itself is never suggested."""
        import bisect
        import difflib

        w = normalize_text(word).strip().lower()
        w = re.sub(r"^[^\w]+|[^\w]+$", "", w)
        if not w:
            return []
        keys = getattr(self, "_keys", None)
        if keys is None:
            keys = self._keys = sorted(set(self.core) | set(self.basic))
        out: list[str] = []
        i = bisect.bisect_left(keys, w)
        cand: list[str] = []
        while i < len(keys) and keys[i].startswith(w):
            if keys[i] != w:
                cand.append(keys[i])
            i += 1
        cand.sort(key=len)
        cand = cand[:60]
        cand.sort(key=lambda k: (-frequency(k), k))
        out.extend(cand[:limit])
        if len(out) < limit:
            small = getattr(self, "_keys_small", keys)
            for m in difflib.get_close_matches(w, small, n=limit * 2, cutoff=0.55):
                if m != w and m not in out:
                    out.append(m)
                if len(out) >= limit:
                    break
        return out[:limit]

    def _redirect_base_of(self, entry: Entry | None) -> str | None:
        """Base word when the entry's English senses are ALL pure
        morphological redirects ("plural of civilian"); None otherwise.
        Entries that already carry a Persian gloss are left alone —
        their offline explanation is already useful."""
        if entry is None or entry.fa_def:
            return None
        senses = [x.strip() for x in (entry.en_def or "").split(";") if x.strip()]
        if not senses:
            return None
        bases = set()
        for sense in senses:
            m = _REDIRECT_RE.match(sense)
            if not m:
                return None
            bases.add(m.group(1).lower())
        return bases.pop() if len(bases) == 1 else None

    def _resolve_redirect(self, entry: Entry,
                          use_online: bool | None = None) -> Entry | None:
        base = self._redirect_base_of(entry)
        if not base or base == entry.word:
            return None
        be = self.lookup(base)
        online = self.online if use_online is None else use_online
        if be is None and online:
            be = self._online_entry(base)
        if be is None or self._redirect_base_of(be) is not None:
            return None
        return be

    def define(self, word: str, use_online: bool | None = None) -> Entry:
        """Return an Entry, synthesising a structural fallback when unknown.

        Redirect definitions are resolved to the base entry, and a
        very close spelling suggestion is preferred over the empty
        fallback (with a visible note) — the learner should see what
        the word means, not "plural of the X"."""
        w = normalize_text(word).strip().lower()
        online = self.online if use_online is None else use_online
        e = self.lookup(word)
        if e is None and online and w:
            e = self._online_entry(w)
        if e is not None:
            resolved = self._resolve_redirect(e, use_online=online)
            return resolved if resolved is not None else e
        if w:
            sugg = self.suggest(w, 1)
            if sugg:
                import difflib
                from dataclasses import replace as _dc_replace

                if len(w) >= 5 and difflib.SequenceMatcher(None, w, sugg[0]).ratio() >= 0.85:
                    cand = self.lookup(sugg[0])
                    if cand is not None:
                        note = (cand.note + " " if cand.note else "") + \
                            f"احتمالاً منظورتان «{sugg[0]}» بود."
                        return _dc_replace(cand, note=note)
        return Entry(
            word=w, pos=self._guess_pos(w),
            ipa=cmu_ipa(w), cefr=cefr_from_zipf(frequency(w)),
            en_def="", fa_def="", source="none", freq=frequency(w),
        )

    def _guess_pos(self, word: str) -> str:
        w = word.lower()
        if w.endswith(("tion", "sion", "ness", "ment", "ity", "ance", "ence")):
            return "noun"
        if w.endswith(("ly",)):
            return "adverb"
        if w.endswith(("ful", "ous", "ive", "able", "ible", "al", "ic")):
            return "adjective"
        if w.endswith(("ing", "ed", "ize", "ise", "ify", "ate")):
            return "verb"
        return ""

    # -- online enrichment ------------------------------------------------
    def _http_get(self, url: str, timeout: float = 6.0) -> str:
        req = urllib.request.Request(
            url, headers={"User-Agent": "LinguaMaster/1.0 (language learner app)"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", "replace")

    def _cache_get(self, key: str) -> str | None:
        if self.cache is None:
            return None
        try:
            return self.cache.get_lookup(key)
        except Exception:
            return None

    def _cache_set(self, key: str, value: str) -> None:
        if self.cache is None:
            return
        try:
            self.cache.set_lookup(key, value)
        except Exception:
            pass

    def cache_entry(self, entry: Entry, word: str | None = None) -> None:
        """Persist an enriched entry (e.g. with a fetched Persian
        gloss) under the wikt: cache key so later lookups find it
        offline."""
        try:
            from dataclasses import asdict

            self._cache_set("wikt:" + (word or entry.word),
                            json.dumps(asdict(entry), ensure_ascii=False))
        except Exception:
            pass

    def _online_entry(self, word: str, _depth: int = 0) -> Entry | None:
        """Wiktionary enrichment: definitions of the dominant part of
        speech, first example sentence, synonyms/antonyms.  Pure
        morphological redirects ("plural of civilian") recurse once
        into the base word so learners see a real explanation."""
        cached = self._cache_get("wikt:" + word)
        if cached is not None:
            try:
                return Entry(**json.loads(cached))
            except Exception:
                pass
        try:
            raw = self._http_get(
                "https://en.wiktionary.org/api/rest_v1/page/definition/"
                + urllib.parse.quote(word))
            data = json.loads(raw)
        except Exception:
            return None
        en = data.get("en") or []
        if not en:
            return None

        def clean(txt: str) -> str:
            txt = re.sub(r"<[^>]+>", " ", txt or "")
            return re.sub(r"\s+", " ", html.unescape(txt)).strip()

        blocks: list[tuple[str, list[dict]]] = []
        for block in en:
            senses = [d for d in block.get("definitions", []) if clean(d.get("definition"))]
            if senses:
                blocks.append(((block.get("partOfSpeech") or "").strip(), senses))
        if not blocks:
            return None
        # Redirect check across every collected sense.
        bases = set()
        redirect_all = True
        for _pos, senses in blocks:
            for d in senses:
                m = _REDIRECT_RE.match(clean(d.get("definition")))
                if not m:
                    redirect_all = False
                    break
                bases.add(m.group(1).lower())
            if not redirect_all:
                break
        if redirect_all and len(bases) == 1 and _depth == 0:
            base = bases.pop()
            if base != word:
                return self._online_entry(base, _depth=1)
        pos, senses = max(blocks, key=lambda b: len(b[1]))
        def_texts = [clean(d.get("definition")) for d in senses]
        example = ""
        syn: list[str] = []
        ant: list[str] = []
        for d in senses:
            if not example:
                for ex in d.get("examples", []) or []:
                    ex = clean(ex)
                    if ex:
                        example = ex
                        break
            for bucket, target in ((d.get("synonyms"), syn), (d.get("antonyms"), ant)):
                for item in bucket or []:
                    item = clean(item)
                    if item and item not in target:
                        target.append(item)
        e = Entry(word=word, pos=pos.lower() or self._guess_pos(word),
                  en_def="; ".join(def_texts[:3]), en_ex=example,
                  syn=syn[:6], ant=ant[:6], source="wiktionary",
                  ipa=cmu_ipa(word), cefr=cefr_from_zipf(frequency(word)),
                  freq=frequency(word))
        self._cache_set("wikt:" + word, json.dumps(e.to_dict(), ensure_ascii=False))
        return e

    def translate_online(self, text: str, target: str = "fa") -> str | None:
        key = f"mm:{target}:{text[:200]}"
        cached = self._cache_get(key)
        if cached is not None:
            return cached
        try:
            url = ("https://api.mymemory.translated.net/get?q="
                   + urllib.parse.quote(text[:450])
                   + f"&langpair=en|{target}")
            data = json.loads(self._http_get(url))
            out = data.get("responseData", {}).get("translatedText", "")
            if out and "MYMEMORY WARNING" not in out.upper():
                self._cache_set(key, out)
                return out
        except Exception:
            return None
        return None

    # -- stats ------------------------------------------------------------
    def __len__(self) -> int:
        return len(self.core) + len(self.basic)

    def coverage(self) -> dict:
        return {"core": len(self.core), "basic": len(self.basic)}
