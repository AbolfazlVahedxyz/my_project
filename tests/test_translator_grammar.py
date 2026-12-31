import pytest

from linguamaster.core.dictionary import Dictionary
from linguamaster.core.grammar import GrammarAnalyzer
from linguamaster.core.lesson import LessonEngine
from linguamaster.core.translator import Translator


@pytest.fixture(scope="module")
def dictionary():
    return Dictionary()


@pytest.fixture(scope="module")
def translator(dictionary):
    return Translator(dictionary)


@pytest.fixture(scope="module")
def grammar(dictionary):
    return GrammarAnalyzer(dictionary)


def test_sentence_translation_has_persian_glosses(translator):
    tr = translator.translate_sentence("She has been reading this book since morning.")
    assert tr.persian
    assert any(g.fa for g in tr.glosses)
    assert not tr.persian.startswith("[She]"), tr.persian


def test_articles_not_in_persian_output(translator):
    tr = translator.translate_sentence("The book is on the table.")
    assert "حرف تعریف" not in tr.persian
    assert "کتاب" in tr.persian


def test_phrase_translation(translator):
    tr = translator.translate_sentence("Thank you very much.")
    assert "ممنون" in tr.persian


def test_contraction_translation(translator):
    tr = translator.translate_sentence("I don't know.")
    assert "نمی" in tr.persian or "دانم" in tr.persian


@pytest.mark.parametrize(
    "sentence,key",
    [
        ("She is reading a book.", "present_continuous"),
        ("They were walking home.", "past_continuous"),
        ("I have finished my homework.", "present_perfect"),
        ("She has been reading since morning.", "present_perfect_continuous"),
        ("We will travel next month.", "future"),
        ("The bridge was built in 1900.", "passive"),
        ("Where did you buy this book?", "question"),
        ("If it rains, we will stay home.", "conditional"),
        ("This book is better than that one.", "comparative"),
    ],
)
def test_grammar_patterns(grammar, sentence, key):
    keys = [h.key for h in grammar.analyze(sentence).hints]
    assert key in keys, (sentence, keys)


def test_persian_sentence_reverse_translation(translator):
    tr = translator.translate_sentence("این یک کتاب است")
    assert "book" in tr.persian
    assert any(g.known for g in tr.glosses)


def test_question_subject_verb_split(grammar):
    analysis = grammar.analyze("Where did you buy this book?")
    assert analysis.subject == "you"
    assert analysis.verb_phrase == "did buy"
    assert analysis.object_phrase == "this book"
    keys = [h.key for h in grammar.analyze("The teacher opened the window.").hints]
    assert "comparative" not in keys


def test_word_and_sentence_lessons(dictionary, translator, grammar):
    engine = LessonEngine(dictionary, translator, grammar)
    wl = engine.word_lesson("achieve", "You can achieve your goal.")
    assert wl.entry is not None and wl.entry.word == "achieve"
    # Translation only (user request): Persian meaning in the body,
    # no synonyms/antonyms/examples/tips lesson material.
    assert wl.body_fa.startswith("معنی فارسی:")
    assert "مترادف" not in wl.body_fa and "متضاد" not in wl.body_fa
    assert "Synonyms" not in wl.body_en and "Antonyms" not in wl.body_en
    assert wl.full_text == "You can achieve your goal."
    sl = engine.sentence_lesson("She is reading a good book.", "reading")
    # Offline (test translator): no fake sentence translation is
    # presented or stored — the gloss table carries offline meaning.
    assert sl.sentence_fa == ""
    assert "ترجمه‌ی روان" in sl.body_fa
    assert sl.grammar == []  # grammar-hint lesson extras removed (user request)


def test_sentence_lesson_picks_one_sentence_and_hides_offline_salad(dictionary, translator, grammar):
    """Regression (user screenshot): a whole paragraph was taught as
    one 'sentence' (giant fill-in-the-blank) and the offline gloss
    string was displayed as if it were Persian prose."""
    engine = LessonEngine(dictionary, translator, grammar)
    para = ("The youngest who reads voraciously does not gain wisdom. "
            "A young man who has steeped himself in every novel can get her hands on wisdom.")
    sl = engine.sentence_lesson(para, "voraciously")
    assert sl.sentence.startswith("The youngest")
    assert "steeped" not in sl.sentence
    assert "جوان چه کسی" not in sl.body_fa          # no word-salad Persian
    # No length/vocabulary limit for translation: the gloss table
    # covers the WHOLE paragraph (both sentences), while the body
    # stays translation-only (no unknown-word lesson list).
    gloss_tokens = [g["token"] for g in sl.glosses]
    assert "voraciously" in gloss_tokens and "steeped" in gloss_tokens
    assert "voraciously" not in sl.body_fa
    assert not hasattr(sl, "quiz")  # quick-exercise section removed (user request)


def test_sentence_lesson_full_text_is_uncapped_for_speech(dictionary, translator, grammar):
    """User: text past a limit was not read completely. The lesson
    still teaches ONE capped sentence, but full_text (what «گفتن»
    speaks) keeps the whole input — beyond 320 chars and across
    multiple sentences."""
    engine = LessonEngine(dictionary, translator, grammar)
    parts = ["She has been reading this book since morning"]
    parts += ["practising every single day without stopping"] * 3
    parts += ["walking to the quiet library near her home in the early light"] * 2
    long_sent = " and ".join(parts) + "."
    assert len(long_sent) > 320
    sl = engine.sentence_lesson(long_sent, "reading")
    assert sl.full_text == long_sent
    assert sl.sentence.endswith("…") and len(sl.sentence) <= 321

    para = ("The youngest who reads voraciously does not gain wisdom. "
            "A young man who has steeped himself in every novel can get her hands on wisdom.")
    sl2 = engine.sentence_lesson(para, "voraciously")
    assert sl2.full_text == para
    assert sl2.sentence.startswith("The youngest")  # still ONE teaching sentence


def test_online_translation_chunks_long_text_without_limit(dictionary, translator):
    """User: remove the length limit for translation. Long online
    translation is sent in <=400-char chunks (the endpoint rejects
    very long single queries) and fully reassembled."""
    calls = []

    def fake_translate(text, target="fa"):
        calls.append(text)
        return f"[{text}]"

    dictionary.translate_online = fake_translate
    translator.online = True
    para = " ".join(
        f"Sentence {i} about reading books and learning new words every day."
        for i in range(12))
    out = translator.translate_sentence(para)
    assert out.source == "online"
    assert len(calls) > 1
    assert all(len(c) <= 400 for c in calls)
    assert out.persian.count("Sentence") == 12
