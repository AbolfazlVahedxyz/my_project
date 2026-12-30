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
    assert "goal" in wl.body_en or "achieve" in wl.body_en.lower()
    sl = engine.sentence_lesson("She is reading a good book.", "reading")
    assert sl.sentence_fa
    assert sl.grammar
    assert sl.quiz
