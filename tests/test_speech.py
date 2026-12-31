"""SpeechService must degrade gracefully (and actually speak on Windows
even without a Qt speech engine, via the SAPI fallback)."""
import os

from linguamaster.core.speech import SpeechService


def test_rank_voices_prefers_natural_english():
    """Regression: stock robotic voices (David/Zira) must rank below
    natural ones (Jenny/Aria/Sonia) and wrong-language voices last —
    the user heard the robot and asked for native-sounding speech."""
    from linguamaster.core.speech import VoiceInfo, rank_voices

    voices = [
        VoiceInfo("Microsoft David Desktop - English (United States)", "en-US", "Male"),
        VoiceInfo("Microsoft Zira Desktop - English (United States)", "en-US", "Female"),
        VoiceInfo("Microsoft Jenny Online - English (United States)", "en-US", "Female"),
        VoiceInfo("Microsoft Sonia Online - English (United Kingdom)", "en-GB", "Female"),
        VoiceInfo("Microsoft Katja - German (Germany)", "de-DE", "Female"),
    ]
    ranked = rank_voices(voices)
    names = [v.name for v in ranked]
    assert "Jenny" in names[0]
    assert ranked[-1].culture == "de-DE"
    sonia = next(i for i, n in enumerate(names) if "Sonia" in n)
    zira = next(i for i, n in enumerate(names) if "Zira" in n)
    assert sonia < zira
    assert rank_voices([]) == []


def test_available_voices_never_raises():
    from linguamaster.core.speech import available_voices

    voices = available_voices()
    assert isinstance(voices, list)
    if os.name != "nt":
        assert voices == []


def test_speech_service_voice_selection_never_raises():
    svc = SpeechService(voice="No Such Voice")
    svc.set_voice("")
    svc.set_rate(2.0)  # out-of-range input is clamped, never raises
    assert svc.speak("") is False
    svc.stop()


def test_decide_backend_matrix():
    """Backend choice: explicit edge:/SAPI choices win; auto prefers an
    installed natural SAPI voice (offline), else Edge neural voices,
    else any SAPI voice, else Qt."""
    from linguamaster.core.speech import VoiceInfo, _decide_backend

    natural = VoiceInfo("Microsoft Aria Online - English (United States)", "en-US", "Female")
    robotic = VoiceInfo("Microsoft Zira Desktop - English (United States)", "en-US", "Female")
    assert _decide_backend("edge:en-US-AriaNeural", natural, 140, True) == "edge"
    assert _decide_backend("edge:en-US-AriaNeural", natural, 140, False) == "sapi"
    assert _decide_backend("Microsoft Jenny Voice", robotic, -10, True) == "sapi"
    assert _decide_backend("", natural, 140, True) == "sapi"    # natural installed: offline wins
    assert _decide_backend("", robotic, -10, True) == "edge"    # only robot installed: go neural
    assert _decide_backend("", robotic, -10, False) == "sapi"
    assert _decide_backend("", None, -10**9, True) == "edge"
    assert _decide_backend("", None, -10**9, False) == "qt"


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
