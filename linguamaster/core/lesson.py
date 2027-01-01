"""Lesson and quiz generation from dictionary entries and sentences."""
from __future__ import annotations

import random
import re
from dataclasses import dataclass, field

from .dictionary import Dictionary, Entry
from .grammar import GrammarAnalyzer
from .text_utils import normalize_text, sentence_around, split_sentences, strip_punct, truncate
from .translator import Translator, first_sense


@dataclass
class QuizItem:
    qtype: str  # "fa_meaning" | "en_def" | "fill_blank" | "dictation"
    prompt: str
    prompt_fa: str
    options: list[str]
    answer: str
    explain_en: str = ""
    explain_fa: str = ""

    @property
    def is_free_text(self) -> bool:
        return self.qtype in {"fill_blank", "dictation"}

    def check(self, answer: str) -> bool:
        if self.is_free_text:
            return normalize_text(answer).strip().lower() == self.answer.strip().lower()
        return answer.strip() == self.answer.strip()


@dataclass
class Lesson:
    kind: str  # "word" | "sentence"
    title: str
    body_en: str
    body_fa: str
    entry: Entry | None = None
    sentence: str = ""
    sentence_fa: str = ""
    # Complete, uncapped text the «گفتن» (speak) button must read.
    # The lesson itself teaches one (possibly display-capped)
    # sentence, but speech reads everything the user selected —
    # even a whole page.  (User: long text was cut off mid-way.)
    full_text: str = ""
    glosses: list[dict] = field(default_factory=list)
    grammar: list[dict] = field(default_factory=list)
    tips_fa: list[str] = field(default_factory=list)

    def to_text(self) -> str:
        parts = [self.title, "", self.body_en]
        if self.body_fa:
            parts += ["", "ترجمه و توضیح فارسی:", self.body_fa]
        if self.tips_fa:
            parts += [""] + self.tips_fa
        return "\n".join(parts)


def _blank_out(sentence: str, word: str) -> str:
    pattern = re.compile(r"\b" + re.escape(word) + r"\b", re.IGNORECASE)
    return pattern.sub("_____", sentence, count=1)


class LessonEngine:
    def __init__(self, dictionary: Dictionary, translator: Translator | None = None,
                 grammar: GrammarAnalyzer | None = None):
        self.dictionary = dictionary
        self.translator = translator or Translator(dictionary)
        self.grammar = grammar or GrammarAnalyzer(dictionary)

    # -- word lesson -------------------------------------------------------
    def word_lesson(self, word: str, context_sentence: str = "",
                    allow_online: bool = True) -> Lesson:
        # allow_online=False builds the lesson purely offline, so the
        # UI shows it instantly; the caller may refresh it with the
        # online entry afterwards (see MainWindow._show_word).
        if allow_online:
            entry = self.dictionary.define(strip_punct(word), use_online=True)
        else:
            was_online = self.dictionary.online
            self.dictionary.online = False
            try:
                entry = self.dictionary.define(strip_punct(word))
            finally:
                self.dictionary.online = was_online
        sentence = context_sentence.strip()
        gloss = self.translator.gloss_word(entry.word, use_online=False)
        # Translation only (user request): synonyms/antonyms/family,
        # examples, tips and other lesson material are gone from the
        # word lesson — the panel header already shows IPA/POS/level.
        # The context sentence is deliberately NOT translated here
        # anymore: that full gloss pass on every click made word
        # selection feel slow, and nothing displayed its result.
        lines_fa: list[str] = []
        if entry.fa_def:
            lines_fa.append(f"معنی فارسی: {entry.fa_def}")
        else:
            equivalents = self.translator.reverse_lookup(entry.word)
            if equivalents:
                gloss.fa = ", ".join(equivalents)
                gloss.known = True
                gloss.lemma = equivalents[0]
                lines_fa.append(f"معادل انگلیسی: {', '.join(equivalents)}")
            elif entry.en_def:
                # No Persian gloss anywhere yet, but an English
                # definition exists (online entry): showing it beats
                # a bare "not recorded" — the user explicitly asked
                # for real English explanations, not dead ends.
                first_sense_en = entry.en_def.split(";")[0].strip()
                lines_fa.append(f"تعریف انگلیسی: {first_sense_en}")
            else:
                lines_fa.append("معنی فارسی برای این کلمه در دیکشنری آفلاین ثبت نشده است.")
        ipa_disp = entry.ipa.strip("/") if entry.ipa else ""
        title = f"{entry.word}  /{ipa_disp}/" if ipa_disp else entry.word
        return Lesson(
            kind="word", title=title,
            body_en="", body_fa="\n".join(lines_fa),
            entry=entry, sentence=sentence, sentence_fa="",
            full_text=sentence,
            glosses=[gloss.to_dict()], grammar=[], tips_fa=[],
        )

    # -- sentence lesson -----------------------------------------------------
    def sentence_lesson(self, sentence: str, focus_word: str = "",
                        allow_online: bool = True) -> Lesson:
        sentence = normalize_text(sentence).strip()
        full_text = sentence  # uncapped original, for speech + translation
        # A "sentence" arriving from OCR flow text is often a whole
        # paragraph; the LESSON still teaches ONE sentence (the one
        # holding the focus word when known, else the first) ...
        candidates = [s.strip() for s in split_sentences(sentence) if s.strip()]
        if len(candidates) > 1:
            fw = (focus_word or "").strip().lower()
            picked = next(
                (s for s in candidates
                 if fw and re.search(r"\b" + re.escape(fw) + r"\b", s, re.I)),
                candidates[0],
            )
            sentence = picked
        if len(sentence) > 320:
            sentence = sentence[:317].rstrip() + "…"
        # ... but TRANSLATION has no vocabulary/length limit (user
        # request): every word of the full selected text is glossed
        # and, when online mode is on, the whole text is translated.
        # The body is the translation only — grammar hints, building
        # blocks and unknown-word lists were removed (user request).
        tr = self.translator.translate_sentence(full_text, use_online=allow_online)
        fa_explain = tr.persian if tr.source == "online" else ""
        if tr.source == "online":
            lines_fa = [f"ترجمه: {tr.persian}"]
        else:
            # No fake sentence translation offline (the gloss string
            # in English order reads as nonsense Persian — the core
            # of the user's "ridiculous" complaint).  The gloss
            # table carries the offline meaning word by word.
            lines_fa = ["ترجمه‌ی روانِ جمله آفلاین در دسترس نیست؛ معنی کلمه‌به‌کلمه در جدول «کلمه‌به‌کلمه»ی درس آمده است."]
        glosses = [g.to_dict() for g in tr.glosses]
        return Lesson(
            kind="sentence", title=truncate(sentence, 90),
            body_en="", body_fa="\n".join(lines_fa),
            entry=None, sentence=sentence, sentence_fa=fa_explain,
            full_text=full_text,
            glosses=glosses, grammar=[], tips_fa=[],
        )

    # -- review quiz ---------------------------------------------------------
    def build_review(self, vocab_rows: list[dict], count: int = 10, seed: int | None = None) -> list[QuizItem]:
        rng = random.Random(seed)
        rows = [r for r in vocab_rows if r.get("word")]
        rng.shuffle(rows)
        rows = rows[:count]
        items: list[QuizItem] = []
        all_fa = [first_sense(r.get("fa_def", "")) for r in vocab_rows if r.get("fa_def")]
        for r in rows:
            word = r["word"]
            mode = rng.choice(["fa_meaning", "fill_blank", "dictation"])
            if mode == "fa_meaning" and r.get("fa_def"):
                distractors = [x for x in rng.sample(all_fa, min(3, len(all_fa))) if x != first_sense(r["fa_def"])]
                options = [first_sense(r["fa_def"])] + distractors
                rng.shuffle(options)
                items.append(QuizItem(qtype="fa_meaning", prompt=f"What does “{word}” mean?",
                                      prompt_fa=f"معنی «{word}» چیست؟", options=options,
                                      answer=first_sense(r["fa_def"]),
                                      explain_en=r.get("en_def", ""), explain_fa=r.get("fa_def", "")))
            elif mode == "fill_blank":
                ex = r.get("context_sentence") or r.get("en_ex", "")
                if ex and re.search(r"\b" + re.escape(word) + r"\b", ex, re.I):
                    items.append(QuizItem(qtype="fill_blank", prompt=_blank_out(ex, word),
                                          prompt_fa="جای خالی را پر کنید:", options=[], answer=word,
                                          explain_en=ex, explain_fa=r.get("fa_ex", "")))
                else:
                    items.append(QuizItem(qtype="dictation", prompt=f"Type the word: {first_sense(r.get('fa_def',''))}",
                                          prompt_fa="کلمه‌ی انگلیسی را بنویسید:", options=[], answer=word,
                                          explain_en=r.get("en_def", ""), explain_fa=r.get("fa_def", "")))
            else:
                ex = r.get("en_ex") or r.get("context_sentence") or word
                items.append(QuizItem(qtype="dictation", prompt="Type the example sentence:",
                                      prompt_fa="جمله‌ی مثال را بنویسید:", options=[], answer=ex,
                                      explain_en=r.get("en_def", ""), explain_fa=r.get("fa_ex") or r.get("fa_def", "")))
        return items


def context_sentence_for(page_text: str, word: str, char_index: int = -1) -> str:
    if char_index >= 0 and page_text:
        return sentence_around(page_text, char_index)
    for sent in re.split(r"(?<=[.!?؟])\s+", page_text):
        if re.search(r"\b" + re.escape(word) + r"\b", sent, re.I):
            return sent.strip()
    return ""
