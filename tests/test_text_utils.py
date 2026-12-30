from linguamaster.core.text_utils import (
    detect_language,
    fa_digits,
    sentence_around,
    split_sentences,
    tokenize,
    words,
)


def test_tokenize_words_and_contractions():
    toks = tokenize("I don't know it.")
    assert [t.text for t in toks if t.is_word] == ["I", "don't", "know", "it"]
    assert words("Hello, world!") == ["Hello", "world"]


def test_contraction_expansion():
    toks = tokenize("I don't go")
    dont = [t for t in toks if t.text == "don't"][0]
    assert dont.expanded() == "do not"


def test_detect_language():
    assert detect_language("این یک کتاب است") == "fa"
    assert detect_language("This is a book") == "en"
    assert detect_language("123 !") == "unknown"


def test_fa_digits():
    assert fa_digits("ساعت ۵ و ۱۲") == "ساعت 5 و 12"


def test_sentence_splitting_and_around():
    text = "Mr. Smith went home. He was very tired! Did he sleep?"
    sents = split_sentences(text)
    assert len(sents) == 3, sents
    assert sentence_around(text, text.index("tired")) == "He was very tired!"
