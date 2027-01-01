import re
from pathlib import Path

import pytest

from linguamaster.core.dictionary import Dictionary

DATA = Path(__file__).resolve().parent.parent / "linguamaster" / "data"


@pytest.fixture(scope="module")
def dictionary():
    return Dictionary()


def test_core_file_well_formed():
    fa_re = re.compile(r"[؀-ۿ]")
    lat_re = re.compile(r"[A-Za-z]")
    seen = set()
    for line in (DATA / "dictionary_core.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):
            continue
        fields = line.split("|")
        assert len(fields) == 11, line
        assert fields[0] not in seen
        seen.add(fields[0])
        assert not fa_re.search(fields[3]), line
        assert not lat_re.search(fields[4]), line
        assert not fa_re.search(fields[5]), line
    assert len(seen) >= 1500


def test_lookup_inflections(dictionary):
    assert dictionary.lookup("books").word == "book"
    assert dictionary.lookup("children").word == "child"
    assert dictionary.lookup("running").word == "run"
    assert dictionary.lookup("accepted").word == "accept"


def test_function_words_present(dictionary):
    for w in ["she", "it", "is", "was", "in", "on", "your", "my", "and", "achieve"]:
        assert dictionary.lookup_raw(w) is not None, w


def test_phonetics_and_cefr(dictionary):
    assert dictionary.phonetics("book")
    assert dictionary.lookup("book").cefr in {"A1", "A2", "B1", "B2", "C1", "C2"}


def test_unknown_word_fallback(dictionary):
    entry = dictionary.define("zzqqunknown")
    assert entry.word == "zzqqunknown"
    assert entry.source == "none"


def test_suggest_prefix_matches(dictionary):
    # FastDic-style live suggestions: a typed prefix offers the
    # completion, most frequent first; the exact word is excluded.
    assert "achieve" in dictionary.suggest("achiev")
    assert "achieve" not in dictionary.suggest("achieve")
    assert dictionary.suggest("") == []


def test_suggest_spelling_close_match(dictionary):
    # A misspelling still finds the intended entry.
    assert "environment" in dictionary.suggest("enviroment")

def _fake_wiktionary(url):
    import json as _json

    if "/civilians" in url:
        payload = {"en": [{"partOfSpeech": "noun", "definitions": [
            {"definition": "plural of civilian"}]}]}
    else:
        payload = {"en": [{"partOfSpeech": "noun", "definitions": [
            {"definition": "A person who is not a member of the military.",
             "examples": ["The civilians were evacuated."],
             "synonyms": ["noncombatant"], "antonyms": ["soldier"]}]}]}
    return _json.dumps(payload)


def test_online_redirect_resolves_to_base():
    """The user's complaint: "civilians" explained only as "plural of
    civilian" teaches nothing.  Redirect definitions must resolve to
    the base entry's real explanation."""
    d = Dictionary()
    d.online = True
    d._http_get = _fake_wiktionary
    e = d.define("civilians")
    assert e.word == "civilian"
    assert "not a member of the military" in e.en_def


def test_online_entry_enriched():
    # civilian now has a rich authored offline entry (syn/ant/example);
    # define() is offline-first, so those fields come from there.
    d = Dictionary()
    d.online = True
    d._http_get = _fake_wiktionary
    e = d.define("civilian")
    assert e.pos in ("noun", "n")
    assert "noncombatant" in e.syn
    assert "soldier" in e.ant
    assert "evacuated" in e.en_ex


def test_define_close_spelling_fallback():
    d = Dictionary()
    d.online = False
    e = d.define("enviroment")
    assert e.word == "environment"
    assert "احتمالاً" in e.note

def test_went_means_go_not_wet(dictionary):
    """Selecting "went" in a text must gloss the verb go to move
    away, never the archaic adjective went = wet (the old
    spelling-rescue fallback produced exactly that)."""
    e = dictionary.lookup("went")
    assert e is not None and e.word == "go"
    assert dictionary.define("went").word == "go"


def test_inflected_forms_resolve_without_lemminflect(dictionary):
    """Regular + irregular inflections resolve to their base entry
    even when the lemminflect package is unavailable."""
    for form, base in [("countries", "country"), ("running", "run"),
                       ("stopped", "stop"), ("bigger", "big"),
                       ("studies", "study"), ("making", "make"),
                       ("children", "child")]:
        e = dictionary.lookup(form)
        assert e is not None and e.word == base, form


def test_academic_words_present_offline(dictionary):
    """High-value academic/general words that used to be missing
    from the built-in dictionary (selection showed "not recorded")
    are present offline now."""
    for w in ["government", "development", "significant", "society",
              "however", "tourism", "unemployment", "welfare",
              "analysis", "pollution", "evidence"]:
        e = dictionary.lookup(w)
        assert e is not None and e.fa_def, w


def _fake_wiktionary_word(url):
    import json as _json

    return _json.dumps({"en": [{"partOfSpeech": "noun", "definitions": [
        {"definition": "A small imaginary creature used in tests."}]}]})


def test_define_use_online_forces_online_lookup():
    """Online-on-miss: define(use_online=True) consults the online
    source even when the global online setting is off (background
    thread use), without flipping the shared flag."""
    d = Dictionary()
    d.online = False
    d._http_get = _fake_wiktionary_word
    e = d.define("flurbo", use_online=True)
    assert e.source == "wiktionary"
    assert "imaginary creature" in e.en_def
    assert d.online is False
    e2 = d.define("flurbo")
    assert e2.source == "none"


def test_word_lesson_shows_english_definition_when_no_persian():
    """A word with an English definition but no Persian gloss yet
    shows that definition instead of a bare dead end."""
    from linguamaster.core.lesson import LessonEngine

    d = Dictionary()
    d.online = False
    d._http_get = _fake_wiktionary_word
    lesson = LessonEngine(d).word_lesson("flurbo", "", allow_online=True)
    assert lesson.entry is not None and lesson.entry.source == "wiktionary"
    assert "تعریف انگلیسی" in lesson.body_fa
    assert "imaginary creature" in lesson.body_fa

def test_common_english_words_covered_offline(dictionary):
    """User requirement: no word in the book should be without a
    meaning.  The built-in lexicon (curated core + the large
    basic lexicon) must resolve essentially all of the most
    frequent English words offline."""
    wordfreq = pytest.importorskip("wordfreq")
    top = wordfreq.top_n_list("en", 3000)
    hits = sum(1 for w in top if dictionary.lookup(w) is not None)
    assert hits >= int(len(top) * 0.90), hits
    # FastDic-style completeness: bilingual AND monolingual coverage
    # must stay high deep into the frequency list too.
    top10k = wordfreq.top_n_list("en", 10000)
    fa_hits = 0
    en_hits = 0
    for w in top10k:
        e = dictionary.lookup(w)
        if e is not None and e.fa_def:
            fa_hits += 1
        if e is not None and e.en_def:
            en_hits += 1
    assert fa_hits >= int(len(top10k) * 0.90), fa_hits
    assert en_hits >= int(len(top10k) * 0.88), en_hits


def test_rare_words_have_bilingual_and_monolingual_entries(dictionary):
    """Words far outside the common lists still resolve with a
    Persian gloss and an English definition offline."""
    for w in ["tsunami", "serendipity", "ephemeral", "quintessential"]:
        e = dictionary.lookup(w)
        assert e is not None and e.fa_def and e.en_def, w
