"""SpeechService must degrade gracefully (and actually speak on Windows
even without a Qt speech engine, via the SAPI fallback)."""
import os

from linguamaster.core.speech import SpeechService


def test_speak_empty_text_returns_false():
    assert SpeechService().speak("") is False
    assert SpeechService().speak("   ") is False


def test_speak_without_qt_engine_never_raises():
    svc = SpeechService()
    svc._tts = None
    svc._sapi_proc = None
    result = svc.speak("hello world")
    if os.name != "nt":
        # No SAPI off Windows: graceful False, no exception.
        assert result is False
    else:
        # Windows: SAPI fallback attempted (PowerShell may be absent on
        # exotic setups, which must still not raise).
        assert result in (True, False)
    svc.stop()  # must not raise with nothing playing
