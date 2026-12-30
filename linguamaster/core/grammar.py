"""Rule-based grammar analysis for learner sentences.

This is deliberately transparent: every hint states the pattern that was
detected, gives a bilingual explanation and one or two model examples.  It is
meant for teaching, not for silent correction.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .dictionary import Dictionary
from .text_utils import normalize_text, tokenize

_AUX = {"am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had",
        "do", "does", "did", "will", "would", "shall", "should", "can", "could",
        "may", "might", "must", "ought"}
_MODALS = {"can", "could", "may", "might", "must", "shall", "should", "will", "would", "ought"}
_WH = {"what", "when", "where", "who", "whom", "whose", "which", "why", "how"}
_IRREGULAR_PAST = {
    "went", "saw", "took", "gave", "came", "spoke", "wrote", "read", "ate", "drank",
    "bought", "brought", "thought", "taught", "found", "left", "kept", "slept",
    "met", "paid", "said", "sold", "told", "won", "lost", "made", "got", "ran",
    "sat", "stood", "began", "broke", "chose", "drove", "flew", "grew", "knew",
    "sang", "swam", "threw", "wore", "understood", "became", "forgot", "hid",
}
_IRREGULAR_PP = {
    "been", "gone", "seen", "taken", "given", "written", "read", "eaten", "drunk",
    "bought", "brought", "thought", "taught", "found", "left", "kept", "slept",
    "met", "paid", "said", "sold", "told", "won", "lost", "made", "got", "run",
    "sat", "stood", "begun", "broken", "chosen", "driven", "flown", "grown",
    "known", "sung", "swum", "thrown", "worn", "understood", "become", "forgotten",
    "hidden", "done", "did", "spoken", "woken", "built", "caught", "sent",
    "spent", "had", "set", "put", "cut", "hit", "shut", "split", "cost",
}
_SUBJECTS = {"i", "you", "he", "she", "it", "we", "they", "this", "that", "these", "those"}


@dataclass
class GrammarHint:
    key: str
    title_en: str
    title_fa: str
    explanation_en: str
    explanation_fa: str
    example: str = ""

    def to_dict(self) -> dict:
        return {
            "key": self.key, "title_en": self.title_en, "title_fa": self.title_fa,
            "explanation_en": self.explanation_en, "explanation_fa": self.explanation_fa,
            "example": self.example,
        }


@dataclass
class SentenceAnalysis:
    text: str
    hints: list[GrammarHint] = field(default_factory=list)
    subject: str = ""
    verb_phrase: str = ""
    object_phrase: str = ""
    word_pos: list[tuple[str, str]] = field(default_factory=list)

    @property
    def pattern_title(self) -> str:
        return self.hints[0].title_en if self.hints else "General sentence"

    def to_dict(self) -> dict:
        return {
            "text": self.text,
            "hints": [h.to_dict() for h in self.hints],
            "subject": self.subject, "verb_phrase": self.verb_phrase,
            "object_phrase": self.object_phrase, "word_pos": self.word_pos,
        }


def _is_ing(word: str) -> bool:
    return word.endswith("ing") and len(word) > 4


def _is_pp(word: str) -> bool:
    return word in _IRREGULAR_PP or (word.endswith("ed") and len(word) > 3)


def _is_past(word: str) -> bool:
    return word in _IRREGULAR_PAST or (word.endswith("ed") and len(word) > 3 and not _is_pp(word) or word.endswith("ed"))


class GrammarAnalyzer:
    def __init__(self, dictionary: Dictionary | None = None):
        self.dictionary = dictionary

    # -- POS guessing ------------------------------------------------------
    def guess_pos(self, word: str) -> str:
        w = word.lower()
        if w in _AUX:
            return "auxiliary verb"
        if w in _SUBJECTS or w in {"the", "a", "an", "this", "that", "my", "your", "his", "her", "our", "their"}:
            return "determinative / pronoun"
        if self.dictionary is not None:
            entry = self.dictionary.lookup(w) or self.dictionary.lookup_raw(self.dictionary.lemma(w))
            if entry is not None and entry.pos:
                return {"n": "noun", "v": "verb", "adj": "adjective", "adv": "adverb",
                        "prep": "preposition", "conj": "conjunction", "pron": "pronoun",
                        "modal": "modal verb", "article": "article",
                        "det": "determiner", "interj": "interjection"}.get(entry.pos, entry.pos)
        if w.endswith("ly") and len(w) > 3:
            return "adverb"
        if w.endswith(("tion", "sion", "ness", "ment", "ity", "ance", "ence", "ship", "hood")):
            return "noun"
        if w.endswith(("ful", "ous", "ive", "able", "ible", "al", "ic", "less")):
            return "adjective"
        if _is_ing(w):
            return "verb (-ing)"
        if w.endswith("ed") and len(w) > 3:
            return "verb (past / participle)"
        return "word"

    def analyze(self, text: str) -> SentenceAnalysis:
        clean = normalize_text(text).strip()
        toks = tokenize(clean)
        ws = [t.text for t in toks if t.is_word]
        lower = [w.lower() for w in ws]
        lowset = set(lower)
        hints: list[GrammarHint] = []
        joined = " " + " ".join(lower) + " "

        def add(key, en_t, fa_t, en_x, fa_x, ex=""):
            if all(h.key != key for h in hints):
                hints.append(GrammarHint(key, en_t, fa_t, en_x, fa_x, ex))

        first = lower[0] if lower else ""
        has_q = clean.endswith("?") or clean.endswith("؟")

        # tense / voice patterns (verb phrase windows)
        pairs = list(zip(lower, lower[1:]))
        triples = list(zip(lower, lower[1:], lower[2:]))
        if any(a in {"am", "is", "are"} and _is_ing(b) for a, b in pairs):
            add("present_continuous", "Present continuous", "حال استمراری",
                "Use am/is/are + verb-ing for actions happening now or around now.",
                "برای کاری که همین حالا یا در بازه‌ی فعلی در حال انجام است، از am/is/are + ing استفاده می‌شود.",
                "She is reading a book.")
        if any(a in {"was", "were"} and _is_ing(b) for a, b in pairs):
            add("past_continuous", "Past continuous", "گذشته استمراری",
                "Use was/were + verb-ing for an action in progress at a past moment.",
                "برای کاری که در گذشته در حال انجام بوده، از was/were + ing استفاده می‌شود.",
                "We were walking home when it rained.")
        if any(a in {"have", "has"} and b == "been" and _is_ing(c) for a, b, c in triples):
            add("present_perfect_continuous", "Present perfect continuous", "حال کامل استمراری",
                "have/has been + verb-ing shows an action that started in the past and is still going on.",
                "ساختار have/has been + ing کاری را نشان می‌دهد که در گذشته شروع شده و هنوز ادامه دارد.",
                "She has been reading this book since morning.")
        if any(a in {"have", "has"} and _is_pp(b) for a, b in pairs):
            add("present_perfect", "Present perfect", "حال کامل (ماضی نقلی)",
                "have/has + past participle connects a past action to the present.",
                "ساختار have/has + قسمت سوم فعل، کاری در گذشته را به زمان حال ربط می‌دهد.",
                "I have finished my homework.")
        if any(a == "had" and _is_pp(b) for a, b in pairs):
            add("past_perfect", "Past perfect", "گذشته کامل",
                "had + past participle shows the earlier of two past actions.",
                "ساختار had + قسمت سوم فعل برای کاری است که قبل از یک کار گذشته‌ی دیگر اتفاق افتاده است.",
                "She had left before I arrived.")
        if "will" in lowset or "shall" in lowset or "going to" in joined:
            add("future", "Future (will / going to)", "آینده",
                "will + base verb makes predictions and quick decisions; be going to shows a plan.",
                "will + شکل ساده‌ی فعل برای پیش‌بینی و تصمیم آنی است؛ be going to برای برنامه‌ی از پیش تنظیم‌شده.",
                "We will travel next month.")
        modal_hits = [w for w in lower if w in _MODALS]
        if modal_hits:
            add("modal", "Modal verb", "فعل وجهی (modal)",
                f"“{modal_hits[0]}” is a modal. Modals are followed by the base verb (no -s, no -ing).",
                f"واژه‌ی «{modal_hits[0]}» فعل وجهی است و بعد از آن فعل به شکل ساده می‌آید.",
                "You should practice every day.")
        if any(a in {"am", "is", "are", "was", "were", "be", "been", "being"} and _is_pp(b) for a, b in pairs):
            add("passive", "Passive voice", "وجه مجهول",
                "A form of be + past participle makes the sentence passive: the object becomes the focus.",
                "ترکیب فعل be + قسمت سوم فعل ساختار مجهول می‌سازد و تمرکز روی مفعول است.",
                "The bridge was built in 1900.")
        if any(a in {"do", "does", "did"} and b == "not" for a, b in pairs) or "n't" in " ".join(lower) or "not" in lowset or "never" in lowset:
            add("negation", "Negation", "منفی‌سازی",
                "English negatives use an auxiliary + not (or never/no) before the main verb.",
                "جمله‌ی منفی انگلیسی با auxiliary + not (یا never/no) ساخته می‌شود.",
                "I do not like coffee.")
        if any(_is_past(w) for w in lower[1:]) and not any(h.key in {"present_perfect", "past_perfect", "passive"} for h in hints):
            add("past_simple", "Past simple", "گذشته ساده",
                "The past form of the verb tells about a finished action at a definite past time.",
                "شکل گذشته‌ی فعل درباره‌ی کاری تمام‌شده در زمانی مشخص در گذشته صحبت می‌کند.",
                "We visited Shiraz last year.")
        if has_q or first in _WH or (first in _AUX and len(lower) > 1):
            add("question", "Question form", "ساختار پرسشی",
                "Questions usually invert the subject and auxiliary, or begin with a question word.",
                "سؤال‌ها معمولاً با جابه‌جایی فاعل و فعل کمکی، یا با کلمه‌ی پرسشی ساخته می‌شوند.",
                "Where did you buy this book?")
        if any(w in {"better", "worse", "more", "less"} or (w.endswith("er") and len(w) > 3 and self.guess_pos(w) == "adjective") for w in lower) or "than" in lowset:
            add("comparative", "Comparative", "ترجیحی / مقایسه‌ای",
                "Comparatives (-er / more … than) compare two things.",
                "ساختار comparative برای مقایسه‌ی دو چیز به کار می‌رود (پسوند er یا more).",
                "This book is more interesting than that one.")
        if any(w in {"best", "worst", "most"} or (w.endswith("est") and len(w) > 4 and self.guess_pos(w) == "adjective") for w in lower):
            add("superlative", "Superlative", "برترین",
                "Superlatives (-est / the most) pick the number one in a group.",
                "ساختار superlative بالاترین یا بهترینِ یک گروه را نشان می‌دهد.",
                "She is the tallest student in the class.")
        if "if" in lowset:
            add("conditional", "Conditional (if …)", "جمله‌ی شرطی",
                "If-clauses express conditions; the tense pairing shows real vs imagined situations.",
                "جمله‌های شرطی با if شرایط را بیان می‌کنند؛ هماهنگی زمان‌ها واقعی یا خیالی بودن شرط را نشان می‌دهد.",
                "If it rains, we will stay home.")
        if any(w in {"who", "which", "that", "where", "when"} for w in lower[1:]):
            add("relative", "Relative clause", "عبارت موصولی",
                "A relative pronoun (who/which/that) joins extra information about a noun.",
                "ضمیر موصول (who/which/that) اطلاعات اضافی درباره‌ی یک اسم می‌دهد.",
                "The book that I bought is useful.")
        if lower and first.endswith(("'s", "s'")) or any(w.endswith("'s") for w in lower):
            add("possessive", "Possessive ’s", "اضافه‌ی ملکی (’s)",
                "’s shows possession (Ali’s book = the book of Ali).",
                "پسوند ’s مالکیت را نشان می‌دهد؛ مانند Ali’s book یعنی کتاب علی.",
                "This is Mary's notebook.")
        if lower and first not in _SUBJECTS and first not in _WH and first not in _AUX and self.guess_pos(first) == "verb":
            add("imperative", "Imperative", "جمله‌ی دستوری",
                "An imperative starts with the base verb and the subject (you) is understood.",
                "جمله‌ی دستوری با شکل ساده‌ی فعل شروع می‌شود و فاعل (you) حذف شده است.",
                "Open the book and read page two.")
        if not hints:
            add("present_simple", "Present simple / general sentence", "حال ساده / جمله‌ی عمومی",
                "This looks like a general statement. Check the verb form and word order (subject + verb + object).",
                "این جمله یک گزاره‌ی عمومی است؛ شکل فعل و ترتیب کلمات (فاعل + فعل + مفعول) را بررسی کنید.",
                "Water freezes at zero degrees.")

        # S/V/O split. Questions invert subject and auxiliary
        # ("Where did you buy...?" -> subject "you", verb "did buy"), so the
        # main verb is located first and the subject is read from its position.
        subject, verb_phrase, object_phrase = "", "", ""

        def _verb_end(start_idx: int) -> int:
            end = start_idx + 1
            while end < len(lower) and (
                lower[end] in _AUX or lower[end] in _MODALS
                or _is_ing(lower[end]) or _is_pp(lower[end]) or _is_past(lower[end])
            ):
                end += 1
            return end

        def _find_main_verb(from_idx: int) -> int | None:
            for i in range(from_idx, len(lower)):
                w = lower[i]
                if w in _AUX or w in _MODALS or w in {"been", "being"}:
                    continue
                if self.guess_pos(w) == "verb" or _is_ing(w) or _is_past(w) or _is_pp(w):
                    return i
            return None

        aux_idx = [i for i, w in enumerate(lower) if w in _AUX or w in _MODALS]
        is_question = has_q or (lower and lower[0] in _WH)
        if aux_idx:
            start = aux_idx[0]
            main = _find_main_verb(start)
            if main is not None:
                end = _verb_end(main)
                if is_question:
                    subject = " ".join(ws[start + 1:main]) or " ".join(ws[:start])
                    aux_part = [ws[i] for i in range(start, main)
                                if lower[i] in _AUX or lower[i] in _MODALS or lower[i] in {"been", "being"}]
                    verb_phrase = " ".join(aux_part + ws[main:end])
                else:
                    subject = " ".join(ws[:start])
                    verb_phrase = " ".join(ws[start:end])
                object_phrase = " ".join(ws[end:])
            else:
                end = _verb_end(start)
                subject = " ".join(ws[:start])
                verb_phrase = " ".join(ws[start:end])
                object_phrase = " ".join(ws[end:])
        else:
            verb_idx = _find_main_verb(0)
            if verb_idx is not None:
                subject = " ".join(ws[:verb_idx])
                verb_phrase = ws[verb_idx]
                object_phrase = " ".join(ws[verb_idx + 1:])
            elif ws:
                subject = ws[0]
        pos_list = [(w, self.guess_pos(w)) for w in ws]
        return SentenceAnalysis(text=clean, hints=hints, subject=subject,
                                verb_phrase=verb_phrase, object_phrase=object_phrase,
                                word_pos=pos_list)

    def explain_short(self, text: str) -> str:
        analysis = self.analyze(text)
        if not analysis.hints:
            return ""
        h = analysis.hints[0]
        return f"{h.title_en} ({h.title_fa}): {h.explanation_en} | {h.explanation_fa}"
