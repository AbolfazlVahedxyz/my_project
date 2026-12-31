"""Offline AI-style tutor grounded in the open book and the dictionary.

The tutor is intentionally local: it answers from the bundled dictionary,
the grammar rules and the text of the page you are reading, so it works with
no network and never sends your book anywhere.
"""
from __future__ import annotations

import re

from .dictionary import Dictionary
from .grammar import GrammarAnalyzer
from .lesson import LessonEngine
from .text_utils import normalize_text, split_sentences, strip_punct, words as word_list
from .translator import Translator


class OfflineTutor:
    def __init__(self, dictionary: Dictionary, book_text_provider=None,
                 translator: Translator | None = None):
        self.dictionary = dictionary
        # Shared instance when the app provides one, so the online flag
        # the user toggles in the UI also applies to tutor answers
        # (previously the tutor always answered offline).
        self.translator = translator or Translator(dictionary)
        self.grammar = GrammarAnalyzer(dictionary)
        self.lessons = LessonEngine(dictionary, self.translator, self.grammar)
        self.book_text_provider = book_text_provider  # callable(page:int)->str
        self.history: list[tuple[str, str]] = []

    # -- retrieval from the book -------------------------------------------
    def _book_sentences(self) -> list[str]:
        if self.book_text_provider is None:
            return []
        try:
            text = self.book_text_provider(0) or ""
        except Exception:
            return []
        return split_sentences(text)

    def relevant_book_lines(self, question: str, limit: int = 3) -> list[str]:
        qwords = [w.lower() for w in word_list(question) if len(w) > 2]
        if not qwords:
            return []
        scored: list[tuple[int, str]] = []
        for sent in self._book_sentences():
            low = sent.lower()
            score = sum(1 for w in qwords if w in low)
            if score:
                scored.append((score, sent.strip()))
        scored.sort(reverse=True)
        return [s for _, s in scored[:limit]]

    # -- helpers -------------------------------------------------------------
    def _extract_target(self, message: str) -> str:
        m = re.search(r"[\"“]([^\"”]{2,60})[\"”]", message)
        if m:
            return m.group(1).strip()
        m = re.search(r":\s*(.+)$", message)
        if m:
            return strip_punct(m.group(1).strip())
        # last English word(s)
        en_words = [w for w in word_list(message) if re.fullmatch(r"[A-Za-z][A-Za-z'-]*", w)]
        if en_words:
            return en_words[-1]
        return ""

    def _word_answer(self, word: str, example: bool = False,
                     context_sentence: str = "") -> str:
        if not word:
            return ("Which word do you mean? Click a word in the PDF, or type: معنی <word>\n"
                    "کدام کلمه منظورتان است؟ روی کلمه‌ای در PDF کلیک کنید یا بنویسید: معنی <word>")
        # Pass the book sentence through: an unknown word's lesson is
        # useless without "In your book: …" + its glossed translation.
        lesson = self.lessons.word_lesson(word, context_sentence)
        e = lesson.entry
        out = [lesson.body_en, ""]
        if lesson.body_fa.strip():
            out.append(lesson.body_fa)
        if example and e is not None:
            out.append("")
            out.append(f"Make your own sentence with “{e.word}” and send it to me — I will check it.")
            out.append("با این کلمه یک جمله بسازید و برایم بفرستید تا بررسی کنم.")
        return "\n".join(out)

    def _sentence_answer(self, sentence: str) -> str:
        if not sentence:
            return "Type an English sentence (or click one in the book) and I will teach it line by line.\nیک جمله‌ی انگلیسی بنویسید (یا در کتاب روی آن کلیک کنید) تا خط‌به‌خط آموزشش دهم."
        lesson = self.lessons.sentence_lesson(sentence)
        out = [lesson.body_en, ""]
        if lesson.body_fa.strip():
            out.append(lesson.body_fa)
        return "\n".join(out)

    # -- main entry ----------------------------------------------------------
    def respond(self, message: str, context_sentence: str = "", focus_word: str = "") -> str:
        msg_raw = message or ""
        msg = normalize_text(msg_raw)
        low = msg.lower()
        answer = ""

        wants_word = any(k in msg for k in ("معنی", "تعریف", "تلفظ")) or "meaning of" in low or "define" in low or "pronounce" in low
        wants_example = "مثال" in msg or "example" in low
        wants_grammar = "گرامر" in msg or "grammar" in low or "چرا" in msg and "جمله" in msg
        wants_translate = "ترجمه" in msg or "translate" in low
        wants_quiz = "آزمون" in msg or "کوئیز" in msg or "quiz" in low or "تست" in msg
        greeting = re.search(r"\b(hello|hi|hey|salam)\b", low) or "سلام" in msg

        if wants_quiz:
            target = focus_word or self._extract_target(msg)
            if target:
                answer = self._word_answer(target, context_sentence=context_sentence)
                answer += "\n\nحالا پاسخ دهید: معنی انگلیسی بالا را از بر بگویید، سپس یک جمله‌ی جدید با آن بسازید."
            else:
                answer = ("Let's do a quick check. Tell me one word from the page you remember, "
                          "and I will quiz you on it.\nبیایید سریع تمرین کنیم: یک کلمه از صفحه که به یاد دارید بگویید تا از شما بپرسم.")
        elif wants_grammar:
            target_sentence = context_sentence or self._extract_target(msg)
            answer = self._sentence_answer(target_sentence)
        elif wants_translate:
            target = self._extract_target(msg)
            if target and len(word_list(target)) == 1:
                answer = self._word_answer(target, context_sentence=context_sentence)
            elif target:
                answer = self._sentence_answer(target)
            elif context_sentence:
                answer = self._sentence_answer(context_sentence)
            else:
                answer = self._sentence_answer("")
        elif wants_word or wants_example:
            target = focus_word or self._extract_target(msg)
            if not target and context_sentence:
                # pick the most useful ( rarest ) word of the context sentence
                entry_best = None
                for w in word_list(context_sentence):
                    e = self.dictionary.lookup(w)
                    if e is not None and (entry_best is None or e.freq < entry_best.freq):
                        entry_best = e
                target = entry_best.word if entry_best else ""
            answer = self._word_answer(target, example=wants_example,
                                       context_sentence=context_sentence)
        elif greeting and len(word_list(msg)) <= 3:
            answer = ("Hello! I'm your reading tutor. Click any word or sentence in the PDF and I will teach it right here.\n"
                      "سلام! من معلم خواندن شما هستم. روی هر کلمه یا جمله‌ای در PDF کلیک کنید تا همان‌جا آموزشش دهم.")
        else:
            # free conversation / homework help
            lines = self.relevant_book_lines(msg)
            parts: list[str] = []
            if msg.strip().endswith("?") or msg.strip().endswith("؟"):
                if lines:
                    parts.append("From your book:")
                    parts += [f"• {ln}" for ln in lines]
                    parts.append("")
                if context_sentence:
                    parts.append(self._sentence_answer(context_sentence))
                elif focus_word:
                    parts.append(self._word_answer(focus_word))
                else:
                    parts.append("Good question. Tell me the word or sentence from the page and I will break it down.\n"
                                 "سؤال خوبی است. کلمه یا جمله‌ی صفحه را بگویید تا آن را باز کنم.")
            else:
                # treat the message itself as English practice to correct
                en = " ".join(w for w in word_list(msg_raw) if re.fullmatch(r"[A-Za-z][A-Za-z'-]*", w))
                if en and len(en.split()) >= 2:
                    parts.append(self._sentence_answer(en))
                    parts.append("")
                    parts.append("Now rewrite the sentence with one word changed, and continue the conversation in English.\n"
                                 "حالا جمله را با تغییر یک کلمه بازنویسی کنید و گفت‌وگو را به انگلیسی ادامه دهید.")
                elif lines:
                    parts.append("In your book I found:")
                    parts += [f"• {ln}" for ln in lines]
                else:
                    parts.append("I'm here. Ask me for a translation, a definition, a grammar point, or an example — or click text in the book.\n"
                                 "من اینجا هستم؛ ترجمه، معنی، نکته‌ی گرامری یا مثال بخواهید، یا روی متنی در کتاب کلیک کنید.")
            answer = "\n".join(parts)

        if not answer:
            answer = "Tell me a word or sentence from the book.\nیک کلمه یا جمله از کتاب بگویید."
        self.history.append((msg_raw, answer))
        if len(self.history) > 40:
            self.history = self.history[-40:]
        return answer

    def greet(self, book_title: str = "") -> str:
        if book_title:
            return (f"Welcome to “{book_title}”. Click a word for its lesson, double-click a sentence to translate and analyse it.\n"
                    f"به «{book_title}» خوش آمدید. روی یک کلمه کلیک کنید تا درسش باز شود؛ روی جمله دابل‌کلیک کنید تا ترجمه و تحلیل شود.")
        return ("Welcome! Open a PDF book, then click words and sentences to learn them in place.\n"
                "خوش آمدید! یک کتاب PDF باز کنید و روی کلمات و جمله‌ها کلیک کنید تا همان‌جا یاد بگیرید.")
