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
    d = Dictionary()
    d.online = True
    d._http_get = _fake_wiktionary
    e = d.define("civilian")
    assert e.pos == "noun"
    assert "noncombatant" in e.syn
    assert "soldier" in e.ant
    assert "evacuated" in e.en_ex


def test_define_close_spelling_fallback():
    d = Dictionary()
    d.online = False
    e = d.define("enviroment")
    assert e.word == "environment"
    assert "احتمالاً" in e.note
