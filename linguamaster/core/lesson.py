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
    glosses: list[dict] = field(default_factory=list)
    grammar: list[dict] = field(default_factory=list)
    quiz: list[QuizItem] = field(default_factory=list)
    tips_fa: list[str] = field(default_factory=list)

    def to_text(self) -> str:
        parts = [self.title, "", self.body_en]
        if self.body_fa:
            parts += ["", "ترجمه و توضیح فارسی:", self.body_fa]
        if self.tips_fa:
            parts += [""] + self.tips_fa
        return "\n".join(parts)


def _unknown_words(glosses) -> list[str]:
    """Gloss tokens the offline dictionary could not translate, in
    order, de-duplicated — i.e. exactly the words worth learning
    from this sentence."""
    out: list[str] = []
    seen: set[str] = set()
    for g in glosses or []:
        tok = getattr(g, "token", "") or ""
        if tok and not getattr(g, "known", True) and tok.lower() not in seen:
            seen.add(tok.lower())
            out.append(tok)
    return out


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
    def word_lesson(self, word: str, context_sentence: str = "") -> Lesson:
        entry = self.dictionary.define(strip_punct(word))
        sentence = context_sentence.strip()
        sentence_fa = ""
        gloss = self.translator.gloss_word(entry.word)
        tr = None
        if sentence:
            tr = self.translator.translate_sentence(sentence)
            # Only a real (online) sentence translation is shown/stored;
            # the offline gloss string reads as salad (see below).
            if tr.source == "online":
                sentence_fa = tr.persian
        pos_fa_map = {
            "n": "اسم", "noun": "اسم", "v": "فعل", "verb": "فعل",
            "adj": "صفت", "adjective": "صفت", "adv": "قید", "adverb": "قید",
            "prep": "حرف اضافه", "preposition": "حرف اضافه",
            "conj": "حرف ربط", "conjunction": "حرف ربط",
            "pron": "ضمیر", "pronoun": "ضمیر",
            "modal": "فعل وجهی", "article": "حرف تعریف",
            "det": "تعیین‌کننده", "determiner": "تعیین‌کننده",
            "interj": "عبارت تعجبی", "interjection": "عبارت تعجبی",
            "phrase": "عبارت",
        }
        pos_fa = pos_fa_map.get(entry.pos, entry.pos)
        lines_en: list[str] = []
        lines_fa: list[str] = []
        ipa_disp = entry.ipa.strip("/") if entry.ipa else ""
        title = f"{entry.word}  /{ipa_disp}/" if ipa_disp else entry.word
        if entry.pos:
            lines_en.append(f"Part of speech: {entry.pos}. Frequency/CEFR: {entry.cefr or '—'}.")
        # Persian meta line: only the parts that exist (an empty IPA used
        # to render a bare "تلفظ: //" — and guessed full-form POS values
        # like "adverb" duplicated when the short map missed them).
        fa_bits: list[str] = []
        if entry.pos:
            fa_bits.append(f"نقش دستوری: {pos_fa}"
                           + (f" ({entry.pos})" if pos_fa != entry.pos else ""))
        if entry.cefr:
            fa_bits.append(f"سطح تقریبی: {entry.cefr}")
        if ipa_disp:
            fa_bits.append(f"تلفظ: /{ipa_disp}/")
        if fa_bits:
            lines_fa.append("؛ ".join(fa_bits))
        if entry.en_def:
            lines_en.append(f"Monolingual definition (English only): {entry.en_def}")
        else:
            lines_en.append("No monolingual definition is stored for this word yet; read it in its sentence below.")
        if entry.fa_def:
            lines_fa.append(f"Bilingual meaning (معنی فارسی): {entry.fa_def}")
        else:
            equivalents = self.translator.reverse_lookup(entry.word)
            if equivalents:
                gloss.fa = ", ".join(equivalents)
                gloss.known = True
                gloss.lemma = equivalents[0]
                lines_en.append(f"English equivalents: {', '.join(equivalents)}")
                lines_fa.append(f"معادل انگلیسی این واژه‌ی فارسی: {', '.join(equivalents)}")
            else:
                lines_fa.append("معنی فارسی برای این کلمه در دیکشنری آفلاین ثبت نشده است؛ می‌توانید آن را ذخیره و خودتان معنی را اضافه کنید.")
        if entry.en_ex:
            lines_en.append(f"Example: “{entry.en_ex}”")
            if entry.fa_ex:
                lines_fa.append(f"ترجمه مثال: {entry.fa_ex}")
        if sentence:
            lines_en.append("")
            lines_en.append(f"In your book: “{sentence}”")
            if sentence_fa:
                lines_fa.append(f"ترجمه‌ی جمله‌ی کتاب: {sentence_fa}")
            unknowns = _unknown_words(tr.glosses) if tr is not None else []
            if unknowns:
                lines_fa.append("کلمات ناشناخته در این جمله: " + "، ".join(unknowns[:12]))
        if entry.syn:
            lines_en.append(f"Synonyms: {', '.join(entry.syn)}")
            lines_fa.append(f"مترادف‌ها: {', '.join(entry.syn)}")
        if entry.ant:
            lines_en.append(f"Antonyms: {', '.join(entry.ant)}")
            lines_fa.append(f"متضادها: {', '.join(entry.ant)}")
        if entry.family:
            lines_en.append(f"Word family: {', '.join(entry.family)}")
            lines_fa.append(f"خانواده‌ی کلمه: {', '.join(entry.family)}")
        if entry.note and entry.note.strip() not in {"", "|"}:
            lines_fa.append(f"نکته: {entry.note}")
        tips = [
            "روش یادگیری: اول بلند بخوانید، بعد مثال خودتان را با همین کلمه بسازید، در پایان آن را در مرور (SRS) ذخیره کنید.",
            "اگر این کلمه برایتان «معروف» است، دکمه‌ی «می‌دانم» را بزنید؛ اگر نه، «یادگیری» را انتخاب کنید تا در مرورها برگردد.",
        ]
        quiz = self._word_quiz(entry, sentence)
        return Lesson(
            kind="word", title=title,
            body_en="\n".join(lines_en), body_fa="\n".join(lines_fa),
            entry=entry, sentence=sentence, sentence_fa=sentence_fa,
            glosses=[gloss.to_dict()], grammar=[], quiz=quiz, tips_fa=tips,
        )

    def _word_quiz(self, entry: Entry, context_sentence: str = "") -> list[QuizItem]:
        items: list[QuizItem] = []
        pool = [e for e in self.dictionary.core.values()
                if e.word != entry.word and e.fa_def and e.pos == entry.pos][:400]
        if pool and entry.fa_def:
            rng = random.Random(hash(entry.word) & 0xFFFF)
            distractors = rng.sample(pool, min(3, len(pool)))
            options = [first_sense(entry.fa_def)] + [first_sense(d.fa_def) for d in distractors]
            rng.shuffle(options)
            items.append(QuizItem(
                qtype="fa_meaning", prompt=f"What does “{entry.word}” mean?",
                prompt_fa=f"معنی «{entry.word}» چیست؟",
                options=options, answer=first_sense(entry.fa_def),
                explain_en=entry.en_def, explain_fa=entry.fa_def))
        example = context_sentence or entry.en_ex
        if example and re.search(r"\b" + re.escape(entry.word) + r"\b", example, re.I):
            items.append(QuizItem(
                qtype="fill_blank", prompt="Complete the sentence:",
                prompt_fa="جای خالی را با کلمه‌ی درست پر کنید:",
                options=[], answer=entry.word,
                explain_en=f"“{example}”", explain_fa=entry.fa_ex,
            ))
            # store the blanked prompt in explain/options display via prompt swap:
            items[-1].prompt = _blank_out(example, entry.word)
        if entry.en_ex and len(entry.en_ex) > 12:
            items.append(QuizItem(
                qtype="dictation", prompt="Listen/read and type the example sentence:",
                prompt_fa="به جمله‌ی مثال با دقت گوش کنید/بخوانید و همان را بنویسید:",
                options=[], answer=entry.en_ex,
                explain_en=entry.en_def, explain_fa=entry.fa_ex))
        return items

    # -- sentence lesson -----------------------------------------------------
    def sentence_lesson(self, sentence: str, focus_word: str = "") -> Lesson:
        sentence = normalize_text(sentence).strip()
        # A "sentence" arriving from OCR flow text is often a whole
        # paragraph; a lesson (and especially its fill-in-the-blank
        # quiz) must teach ONE sentence — the one holding the focus
        # word when known, else the first.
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
        tr = self.translator.translate_sentence(sentence)
        # Real sentence translation only when online produced one;
        # the offline gloss string must never masquerade as Persian.
        fa_explain = tr.persian if tr.source == "online" else ""
        analysis = self.grammar.analyze(sentence)
        lines_en: list[str] = [f"Sentence: “{sentence}”"]
        lines_fa: list[str] = []
        if tr.source == "online":
            lines_fa.append(f"ترجمه: {tr.persian}")
            lines_fa.append("این ترجمه آنلاین است و در حافظه‌ی برنامه ذخیره می‌شود.")
        else:
            # No fake sentence translation offline (the gloss string
            # in English order reads as nonsense Persian — the core
            # of the user's "ridiculous" complaint).  Follow the
            # Yomitan model: gloss per word (table below), and a real
            # sentence rendering only from the online translator.
            lines_fa.append("ترجمه‌ی روانِ جمله آفلاین در دسترس نیست؛ معنی کلمه‌به‌کلمه در جدول «کلمه‌به‌کلمه»ی درس آمده است.")
            lines_fa.append("برای ترجمه‌ی جمله، «ترجمه‌ی آنلاین» را در تنظیمات فعال کنید.")
        unknowns = _unknown_words(tr.glosses)
        if unknowns:
            lines_fa.append("کلمات ناشناخته در این جمله (برای یادگیری): "
                            + "، ".join(unknowns[:12]))
        if analysis.subject or analysis.verb_phrase:
            lines_en.append(f"Building blocks — subject: {analysis.subject or '—'} | verb phrase: {analysis.verb_phrase or '—'} | rest: {analysis.object_phrase or '—'}")
            lines_fa.append(f"اجزای جمله — فاعل: {analysis.subject or '—'} | عبارت فعلی: {analysis.verb_phrase or '—'} | بقیه جمله: {analysis.object_phrase or '—'}")
        for h in analysis.hints[:4]:
            lines_en.append(f"{h.title_en}: {h.explanation_en} Example: {h.example}")
            lines_fa.append(f"{h.title_fa}: {h.explanation_fa}")
        glosses = [g.to_dict() for g in tr.glosses]
        quiz: list[QuizItem] = []
        # Fill-in-the-blank target: a content word, not "The"/"of".
        known_words = [g.token for g in tr.glosses
                       if g.known and len(g.token) > 2
                       and g.pos not in ("article", "prep", "conj", "pron", "det")]
        if not known_words:
            known_words = [g.token for g in tr.glosses if g.known and len(g.token) > 2]
        if focus_word and known_words:
            target = focus_word if focus_word in known_words else known_words[0]
            quiz.append(QuizItem(
                qtype="fill_blank", prompt=_blank_out(sentence, target),
                prompt_fa="جای خالی را پر کنید:", options=[], answer=target,
                explain_en=sentence, explain_fa=fa_explain))
        quiz.append(QuizItem(
            qtype="dictation", prompt="Type the sentence exactly as you read it:",
            prompt_fa="جمله را دقیقاً همان‌طور که خواندید بنویسید:", options=[],
            answer=sentence, explain_en=sentence, explain_fa=fa_explain))
        tips = [
            "تکنیک سایه (Shadowing): جمله را بلند و هم‌زمان با صدای برنامه تکرار کنید.",
            "اگر روی یک کلمه کلیک کنید، درس همان کلمه نمایش داده می‌شود؛ با دابل‌کلیک، درس کل جمله می‌آید.",
        ]
        return Lesson(
            kind="sentence", title=truncate(sentence, 90),
            body_en="\n".join(lines_en), body_fa="\n".join(lines_fa),
            entry=None, sentence=sentence, sentence_fa=fa_explain,
            glosses=glosses, grammar=[h.to_dict() for h in analysis.hints],
            quiz=quiz, tips_fa=tips,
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
