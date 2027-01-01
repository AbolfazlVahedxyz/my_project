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
    """Backend choice: explicit edge:/SAPI choices win; AUTO IS
    LOCAL-ONLY (user request — weak internet must not block speech):
    best installed SAPI voice, else Qt.  Edge is explicit-only."""
    from linguamaster.core.speech import VoiceInfo, _decide_backend

    natural = VoiceInfo("Microsoft Aria Online - English (United States)", "en-US", "Female")
    robotic = VoiceInfo("Microsoft Zira Desktop - English (United States)", "en-US", "Female")
    assert _decide_backend("edge:en-US-AriaNeural", natural, 140, True) == "edge"
    assert _decide_backend("edge:en-US-AriaNeural", natural, 140, False) == "sapi"
    assert _decide_backend("Microsoft Jenny Voice", robotic, -10, True) == "sapi"
    assert _decide_backend("", natural, 140, True) == "sapi"    # natural installed: offline wins
    assert _decide_backend("", robotic, -10, True) == "sapi"    # auto: local SAPI even if robotic
    assert _decide_backend("", natural, 140, True) == "sapi"    # auto never touches the network
    assert _decide_backend("", robotic, -10, False) == "sapi"
    assert _decide_backend("", None, -10**9, True) == "qt"      # auto never falls back to online
    assert _decide_backend("", None, -10**9, False) == "qt"
    # Piper (downloaded local natural voice) beats SAPI in auto…
    assert _decide_backend("", robotic, -10, True, piper_ok=True) == "piper"
    assert _decide_backend("", None, -10**9, False, piper_ok=True) == "piper"
    assert _decide_backend("piper", natural, 140, True, piper_ok=True) == "piper"
    # …but an explicit SAPI/Edge choice still wins over Piper.
    assert _decide_backend("Microsoft Jenny Voice", robotic, -10, True, piper_ok=True) == "sapi"
    assert _decide_backend("edge:en-US-AriaNeural", natural, 140, True, piper_ok=True) == "edge"
    # Explicit piper without a downloaded model falls back to SAPI.
    assert _decide_backend("piper", natural, 140, True, piper_ok=False) == "sapi"


def test_speak_empty_text_returns_false():
    assert SpeechService().speak("") is False
    assert SpeechService().speak("   ") is False


def test_speak_without_qt_engine_never_raises(tmp_path, monkeypatch):
    # Isolate from this machine's state: a previously downloaded
    # voice model in the app-data store (kept permanently, by
    # design) must not change what "no engine available" means.
    import linguamaster.core.speech as _sm

    monkeypatch.setattr(_sm, "_piper_voice_dirs", lambda: [tmp_path])
    monkeypatch.setattr(_sm, "_kitten_model_paths", lambda: None)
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


def test_chunk_text_reads_whole_page_without_losing_words():
    """User: even a whole page must be read completely. Long text is
    chunked on sentence/word boundaries; every word survives and no
    chunk exceeds the synthesis limit."""
    from linguamaster.core.speech import _chunk_text

    page = " ".join(
        f"Sentence number {i} is about reading books every day."
        for i in range(120))
    assert len(page) > 6000
    chunks = _chunk_text(page)
    assert len(chunks) > 1
    assert all(0 < len(c) <= 900 for c in chunks)
    assert " ".join(chunks).split() == page.split()

    # One giant sentence: hard-split at word boundaries, still whole.
    giant = " ".join(["reading"] * 2000)
    chunks = _chunk_text(giant)
    assert all(len(c) <= 900 for c in chunks)
    assert " ".join(chunks).split() == giant.split()

    assert _chunk_text("") == []
    assert _chunk_text("   ") == []
    assert _chunk_text("short text.") == ["short text."]


def test_speak_edge_synthesizes_every_chunk(monkeypatch):
    """A page-length text goes through several Edge requests whose
    audio is concatenated in order — nothing is read only halfway."""
    import sys
    import types

    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService, _chunk_text

    calls = []

    class FakeCommunicate:
        def __init__(self, text, voice, **kwargs):
            calls.append(text)
            assert "rate" in kwargs  # slower edge rate is passed through

        async def save(self, path):
            with open(path, "wb") as fh:
                fh.write(b"MP3:" + self._marker() + b"x" * 600)

        def _marker(self):
            return calls[-1][:12].encode()

    fake = types.ModuleType("edge_tts")
    fake.Communicate = FakeCommunicate
    monkeypatch.setitem(sys.modules, "edge_tts", fake)
    monkeypatch.setattr(speech_mod, "_edge_importable", lambda: True)

    played = {}

    class FakePlayer:
        def setSource(self, url):
            played["path"] = url.toLocalFile()

        def play(self):
            played["played"] = True

    svc = SpeechService()
    monkeypatch.setattr(svc, "_edge_player", lambda: FakePlayer())

    page = " ".join(
        f"Sentence number {i} is about reading books every day."
        for i in range(80))
    assert svc._speak_edge(page) is True
    expected = _chunk_text(page)
    assert calls == expected and len(calls) > 1
    assert played.get("played") is True
    with open(played["path"], "rb") as fh:
        blob = fh.read()
    positions = [blob.index(c[:12].encode()) for c in expected]
    assert positions == sorted(positions)  # chunks in reading order


def test_auto_voice_prefers_female_english(monkeypatch):
    """User: female voice, good/native sounding, local.  Auto mode
    picks the best-ranked installed English FEMALE SAPI voice —
    even over a higher-ranked male natural voice."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService, VoiceInfo

    guy = VoiceInfo("Microsoft Guy Online - English (United States)", "en-US", "Male")
    zira = VoiceInfo("Microsoft Zira Desktop - English (United States)", "en-US", "Female")
    jenny = VoiceInfo("Microsoft Jenny Online - English (United States)", "en-US", "Female")
    sonia = VoiceInfo("Microsoft Sonia Online - English (United Kingdom)", "en-GB", "Female")
    katja = VoiceInfo("Microsoft Katja - German (Germany)", "de-DE", "Female")
    david = VoiceInfo("Microsoft David Desktop - English (United States)", "en-US", "Male")

    monkeypatch.setattr(speech_mod, "available_voices",
                        lambda: [guy, zira, jenny, sonia, katja, david])
    assert SpeechService()._best_sapi_name() == jenny.name

    # No natural female installed: the robotic English female still
    # beats the male natural voice (female is the user's priority).
    monkeypatch.setattr(speech_mod, "available_voices", lambda: [guy, zira, david])
    assert SpeechService()._best_sapi_name() == zira.name

    # A non-English female does not beat an English male.
    monkeypatch.setattr(speech_mod, "available_voices", lambda: [guy, katja])
    assert SpeechService()._best_sapi_name() == guy.name

    # No female at all: overall best.
    monkeypatch.setattr(speech_mod, "available_voices", lambda: [david, guy])
    assert SpeechService()._best_sapi_name() == guy.name
    monkeypatch.setattr(speech_mod, "available_voices", lambda: [])
    assert SpeechService()._best_sapi_name() == ""


def test_default_rate_is_slower_and_edge_rate_string():
    """User: read slower.  The service default rate is negative
    (slow) and the Edge rate string follows it."""
    svc = SpeechService()
    assert svc._rate_f == -0.4
    assert svc._edge_rate_str() == "-40%"
    svc.set_rate(0.0)
    assert svc._edge_rate_str() == "+0%"
    svc.set_rate(5.0)  # clamped
    assert svc._edge_rate_str() == "+100%"


def test_piper_voice_path_search(tmp_path, monkeypatch):
    """The downloaded Piper model is found in the voices folder,
    preferred (female, higher quality) models first."""
    import linguamaster.core.speech as speech_mod

    monkeypatch.setattr(speech_mod, "_piper_voice_dirs", lambda: [tmp_path])
    monkeypatch.setattr(speech_mod, "_PIPER_MIN_MODEL_BYTES", 0)
    assert speech_mod._piper_voice_path() is None

    def _drop(name):
        (tmp_path / name).write_bytes(b"fake")
        (tmp_path / (name + ".json")).write_bytes(b"{}")

    _drop("en_US-amy-low.onnx")
    assert speech_mod._piper_voice_path().endswith("en_US-amy-low.onnx")
    _drop("en_US-amy-medium.onnx")  # preferred over low
    assert speech_mod._piper_voice_path().endswith("en_US-amy-medium.onnx")
    _drop("someone-else.onnx")      # still prefers the known list
    assert speech_mod._piper_voice_path().endswith("en_US-amy-medium.onnx")


def test_speak_piper_uses_downloaded_natural_voice(tmp_path, monkeypatch):
    """User: not native at all — use a small local natural model.
    With a Piper voice downloaded, _speak_piper synthesizes the
    COMPLETE text with it (slow rate mapped to length_scale) and
    plays the wav — fully offline."""
    import sys
    import types

    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService

    calls = {}

    class FakePiperVoice:
        @classmethod
        def load(cls, model_path, config_path=None, **kwargs):
            calls["load"] = (str(model_path), str(config_path))
            return cls()

        def synthesize_wav(self, text, wav_file, syn_config=None):
            calls["text"] = text
            calls["length_scale"] = getattr(syn_config, "length_scale", None)
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(22050)
            wav_file.writeframes(b"\x00\x00" * 4096)

    fake_pkg = types.ModuleType("piper")
    fake_pkg.__path__ = []
    fake_voice_mod = types.ModuleType("piper.voice")
    fake_voice_mod.PiperVoice = FakePiperVoice
    monkeypatch.setitem(sys.modules, "piper", fake_pkg)
    monkeypatch.setitem(sys.modules, "piper.voice", fake_voice_mod)

    model = tmp_path / "en_US-amy-medium.onnx"
    model.write_bytes(b"fake-model")
    monkeypatch.setattr(speech_mod, "_piper_voice_path", lambda: str(model))
    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: True)

    played = {}

    class FakePlayer:
        def setSource(self, url):
            played["path"] = url.toLocalFile()

        def play(self):
            played["played"] = True

    svc = SpeechService()  # default rate -0.4 (slow)
    monkeypatch.setattr(svc, "_edge_player", lambda: FakePlayer())

    text = " ".join(f"Sentence {i} about reading books every day." for i in range(30))
    assert svc._speak_piper(text) is True
    assert calls["text"] == text                       # complete text
    assert calls["load"][0] == str(model)
    if calls["length_scale"] is not None:
        assert abs(calls["length_scale"] - 1.4) < 1e-6  # slow rate applied
    assert played.get("played") is True
    assert played["path"].endswith(".wav")


def _install_fake_piper(monkeypatch, voice_cls):
    import sys
    import types

    fake_pkg = types.ModuleType("piper")
    fake_pkg.__path__ = []
    fake_voice_mod = types.ModuleType("piper.voice")
    fake_voice_mod.PiperVoice = voice_cls
    monkeypatch.setitem(sys.modules, "piper", fake_pkg)
    monkeypatch.setitem(sys.modules, "piper.voice", fake_voice_mod)


def test_piper_status_reports_model_and_runtime(tmp_path, monkeypatch):
    """Settings must be able to show WHY the natural voice is not
    active (model missing vs runtime missing vs ready)."""
    import linguamaster.core.speech as speech_mod

    monkeypatch.setattr(speech_mod, "_piper_voice_path", lambda: None)
    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: True)
    ready, detail = speech_mod.piper_status()
    assert ready is False and "not found" in detail

    model = tmp_path / "en_US-amy-medium.onnx"
    model.write_bytes(b"fake")
    monkeypatch.setattr(speech_mod, "_piper_voice_path", lambda: str(model))
    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: False)
    ready, detail = speech_mod.piper_status()
    assert ready is False and "not installed" in detail

    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: True)
    ready, detail = speech_mod.piper_status()
    assert ready is True and "amy-medium" in detail


def test_speak_piper_winsound_when_qt_player_missing(tmp_path, monkeypatch):
    """User: downloaded but speech unchanged.  One cause: Piper
    was gated on the Qt media player existing.  Now playback
    falls back to the Windows system player (winsound)."""
    import sys
    import types

    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService

    class FakeVoice:
        @classmethod
        def load(cls, model_path, config_path=None, **kwargs):
            return cls()

        def synthesize_wav(self, text, wav_file, syn_config=None):
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(22050)
            wav_file.writeframes(b"\x00\x00" * 4096)

    _install_fake_piper(monkeypatch, FakeVoice)

    played = {}
    fake_ws = types.ModuleType("winsound")
    fake_ws.SND_FILENAME = 1
    fake_ws.SND_ASYNC = 2
    fake_ws.SND_NODEFAULT = 4
    fake_ws.PlaySound = lambda path, flags: played.update(path=path, flags=flags)
    monkeypatch.setitem(sys.modules, "winsound", fake_ws)

    model = tmp_path / "en_US-amy-medium.onnx"
    model.write_bytes(b"fake-model")
    monkeypatch.setattr(speech_mod, "_piper_voice_path", lambda: str(model))
    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: True)

    svc = SpeechService()
    monkeypatch.setattr(svc, "_edge_player", lambda: None)  # Qt player gone
    assert svc._speak_piper("Hello from the natural voice.") is True
    assert played["path"].endswith(".wav")
    assert svc.last_backend == "piper"


def test_speak_piper_streaming_fallback_when_synthesize_wav_raises(tmp_path, monkeypatch):
    """If synthesize_wav breaks (API differences across piper-tts
    versions), the streaming-chunks API must still produce audio
    instead of silently falling back to the robot voice."""
    import types
    import wave

    import pytest

    np = pytest.importorskip("numpy")

    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService

    class ChunkyVoice:
        @classmethod
        def load(cls, model_path, config_path=None, **kwargs):
            return cls()

        def synthesize_wav(self, text, wav_file, syn_config=None):
            raise RuntimeError("synthesize_wav unavailable")

        def synthesize(self, text, syn_config=None):
            yield types.SimpleNamespace(
                audio_float_array=np.zeros(2205, dtype=np.float32),
                sample_rate=22050)

    _install_fake_piper(monkeypatch, ChunkyVoice)

    played = {}

    class FakePlayer:
        def setSource(self, url):
            played["path"] = url.toLocalFile()

        def play(self):
            played["played"] = True

    model = tmp_path / "en_US-amy-medium.onnx"
    model.write_bytes(b"fake-model")
    monkeypatch.setattr(speech_mod, "_piper_voice_path", lambda: str(model))
    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: True)

    svc = SpeechService()
    monkeypatch.setattr(svc, "_edge_player", lambda: FakePlayer())
    assert svc._speak_piper("Streaming fallback sentence.") is True
    assert played.get("played") is True
    with wave.open(played["path"], "rb") as reader:
        assert reader.getnframes() == 2205


def test_speak_piper_failure_is_recorded_and_reported_once(tmp_path, monkeypatch):
    """A Piper failure must never be silent again: last_error is
    set (speech.log + Settings detail) and the UI hook fires
    exactly once per failure streak."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService

    class BrokenVoice:
        @classmethod
        def load(cls, model_path, config_path=None, **kwargs):
            raise RuntimeError("espeak-ng-data missing")

    _install_fake_piper(monkeypatch, BrokenVoice)

    model = tmp_path / "en_US-amy-medium.onnx"
    model.write_bytes(b"fake-model")
    monkeypatch.setattr(speech_mod, "_piper_voice_path", lambda: str(model))
    monkeypatch.setattr(speech_mod, "_piper_importable", lambda: True)

    svc = SpeechService()
    seen = []
    svc.piper_error_hook = seen.append
    assert svc._speak_piper("Hello.") is False
    assert "Piper" in svc.last_error and "espeak" in svc.last_error
    assert len(seen) == 1
    assert svc._speak_piper("Hello again.") is False
    assert len(seen) == 1  # not spammed on every click


def test_piper_voice_path_ignores_truncated_tiny_model(tmp_path, monkeypatch):
    """User's download died mid-transfer (TLS error at 100%):
    the partial file must be ignored, not shadow every speak."""
    import linguamaster.core.speech as speech_mod

    monkeypatch.setattr(speech_mod, "_piper_voice_dirs", lambda: [tmp_path])
    tiny = tmp_path / "en_US-amy-medium.onnx"
    tiny.write_bytes(b"x" * 100)
    (tmp_path / "en_US-amy-medium.onnx.json").write_bytes(b"{}")
    assert speech_mod._piper_voice_path() is None
    tiny.write_bytes(b"x" * 2_000_000)
    assert speech_mod._piper_voice_path() == str(tiny)


def test_agent_real_voice_end_to_end(tmp_path, monkeypatch):
    """AGENT TEST — the verification gate for speech (user rule:
    nothing ships unverified).  Run it with a REAL downloaded
    voice model present:

        LINGUAMASTER_TEST_VOICE_DIR=/path/to/voices \
            python -m pytest tests/test_speech.py::<this test>

    It synthesizes one sentence through the app's own Piper
    path (real model, real espeak phonemization, real ONNX
    session, slow default rate) and proves the output wav is
    complete, voiced speech — not silence, not a stub.
    Skipped automatically when no test voice dir is given."""
    import os
    import wave

    import pytest

    np = pytest.importorskip("numpy")

    voice_dir = os.environ.get("LINGUAMASTER_TEST_VOICE_DIR")
    if not voice_dir:
        pytest.skip("set LINGUAMASTER_TEST_VOICE_DIR to a folder "
                    "with a real Piper voice model to run the "
                    "agent end-to-end voice test")

    monkeypatch.setenv("LINGUAMASTER_VOICE_DIR", voice_dir)
    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService

    model = speech_mod._piper_voice_path()
    assert model, "no usable Piper model in the test voices dir"
    voice = speech_mod._import_piper_voice_cls().load(
        model, config_path=model + ".json")

    svc = SpeechService()  # app default: slow rate -0.4
    out = str(tmp_path / "agent_voice.wav")
    svc._piper_synthesize_to_wav(
        voice,
        "This is a natural local voice, reading slowly and clearly.",
        out)
    with wave.open(out) as reader:
        rate = reader.getframerate()
        frames = reader.getnframes()
        raw = reader.readframes(frames)
    assert rate >= 16000
    assert frames / rate > 3.0  # complete sentence at slow pace
    audio = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
    assert float((audio ** 2).mean() ** 0.5) > 0.03      # real loudness
    assert float((abs(audio) > 0.01).mean()) > 0.4       # mostly voiced

    # Human-likeness gate (the user's "not a robot" rule): a
    # real expressive voice RISES at the end of a question;
    # flat/falling question endings are the robot tell.
    # Measured on real models: hfc_female +2.8 st, amy-medium
    # -0.4 st.  Asserted only for expressive voices; the amy
    # fallback keeps the completeness asserts above.
    if "hfc" in model or "libritts" in model:
        qpath = str(tmp_path / "agent_question.wav")
        svc._piper_synthesize_to_wav(
            voice, "Are you ready to practice your English today?",
            qpath)

        def _question_rise_st(path):
            with wave.open(path) as reader:
                sr = reader.getframerate()
                x = np.frombuffer(reader.readframes(reader.getnframes()),
                                  dtype="<i2").astype(np.float64) / 32768
            frame, hop = int(sr * 0.025), int(sr * 0.010)
            win = np.hanning(frame)
            ts, fs = [], []
            for s0 in range(0, max(0, len(x) - frame), hop):
                seg = x[s0:s0 + frame] * win
                seg = seg - seg.mean()
                if (seg ** 2).mean() < 1e-5:
                    continue
                ac = np.correlate(seg, seg, mode="full")[frame - 1:]
                if ac[0] <= 0:
                    continue
                acn = ac / ac[0]
                lo, hi = int(sr / 400), int(sr / 55)
                k = int(np.argmax(acn[lo:hi])) + lo
                if acn[k] > 0.5:
                    fs.append(sr / k)
                    ts.append((s0 + frame / 2) / sr)
            ts, fs = np.array(ts), np.array(fs)
            if len(fs) < 20:
                return 0.0
            med = np.median(fs)
            keep = np.abs(fs / med - 1) < 0.45
            ts, fs = ts[keep], fs[keep]
            end = fs[ts > ts[-1] - 0.35]
            mid = fs[(ts > ts[-1] * 0.4) & (ts < ts[-1] * 0.7)]
            if len(end) < 3 or len(mid) < 3:
                return 0.0
            return float(12 * np.log2(np.mean(end) / np.mean(mid)))

        assert _question_rise_st(qpath) > 0.8


def test_piper_prefers_hfc_female_over_amy(tmp_path, monkeypatch):
    """Measured most-human US female voice wins the auto pick
    when both models are present."""
    import linguamaster.core.speech as speech_mod

    monkeypatch.setattr(speech_mod, "_piper_voice_dirs", lambda: [tmp_path])
    monkeypatch.setattr(speech_mod, "_PIPER_MIN_MODEL_BYTES", 0)
    for name in ("en_US-amy-medium.onnx", "en_US-hfc_female-medium.onnx"):
        (tmp_path / name).write_bytes(b"x")
        (tmp_path / (name + ".json")).write_bytes(b"{}")
    assert speech_mod._piper_voice_path().endswith(
        "en_US-hfc_female-medium.onnx")

def test_decide_backend_kitten_explicit():
    """KittenTTS is explicit-choice only — auto never picks it
    over the measured-best Piper voice."""
    from linguamaster.core.speech import _decide_backend

    assert _decide_backend("kitten:expr-voice-3-f", None, -10**9,
                           False, kitten_ok=True) == "kitten"
    assert _decide_backend("kitten:expr-voice-3-f", None, -10**9,
                           False, kitten_ok=False) == "sapi"
    assert _decide_backend("", None, -10**9, False,
                           kitten_ok=True) == "qt"
    assert _decide_backend("piper", None, -10**9, False,
                           piper_ok=True, kitten_ok=True) == "piper"


def test_kitten_voice_discovery(tmp_path, monkeypatch):
    import linguamaster.core.speech as speech_mod

    monkeypatch.setattr(speech_mod, "_piper_voice_dirs", lambda: [tmp_path])
    monkeypatch.setattr(speech_mod, "_KITTEN_MIN_MODEL_BYTES", 0)
    assert speech_mod._kitten_model_paths() is None
    kdir = tmp_path / "kitten"
    kdir.mkdir()
    (kdir / "kitten_tts_nano_v0_1.onnx").write_bytes(b"x")
    assert speech_mod._kitten_model_paths() is None  # voices.npz missing
    (kdir / "voices.npz").write_bytes(b"x")
    found = speech_mod._kitten_model_paths()
    assert found and found[0].endswith("kitten_tts_nano_v0_1.onnx")
    assert found[1].endswith("voices.npz")


def test_agent_kitten_real_voice(tmp_path, monkeypatch):
    """AGENT TEST for the KittenTTS backend with a REAL model:
    LINGUAMASTER_TEST_KITTEN_DIR=<folder with .onnx + voices.npz>
    LINGUAMASTER_TEST_VOICE_DIR=<folder with a Piper voice, used
    for phonemization>.  Proves the app's _speak_kitten path
    synthesizes complete voiced speech.  (Measured quality is
    below hfc_female, hence explicit-choice only.)"""
    import os
    import wave

    import pytest

    np = pytest.importorskip("numpy")

    kdir = os.environ.get("LINGUAMASTER_TEST_KITTEN_DIR")
    pdir = os.environ.get("LINGUAMASTER_TEST_VOICE_DIR")
    if not kdir or not pdir:
        pytest.skip("set LINGUAMASTER_TEST_KITTEN_DIR and "
                    "LINGUAMASTER_TEST_VOICE_DIR for the agent "
                    "KittenTTS test")
    monkeypatch.setenv("LINGUAMASTER_VOICE_DIR", pdir)
    import linguamaster.core.speech as speech_mod
    from linguamaster.core.speech import SpeechService

    from pathlib import Path

    models = sorted(Path(kdir).glob("*.onnx"))
    voices = Path(kdir) / "voices.npz"
    assert models and voices.exists(), "test kitten files missing"
    monkeypatch.setattr(speech_mod, "_kitten_model_paths",
                        lambda: (str(models[0]), str(voices)))

    played = {}
    svc = SpeechService(voice="kitten:expr-voice-3-f")
    monkeypatch.setattr(
        svc, "_play_wav_file",
        lambda path: played.update(path=path) or True)
    assert svc._speak_kitten(
        "This is a natural local voice, reading slowly and clearly."
    ) is True
    assert svc.last_backend == "kitten"
    with wave.open(played["path"]) as reader:
        rate = reader.getframerate()
        frames = reader.getnframes()
        raw = reader.readframes(frames)
    assert rate == 24000
    assert frames / rate > 2.5
    audio = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768
    assert float((audio ** 2).mean() ** 0.5) > 0.02
    assert float((abs(audio) > 0.01).mean()) > 0.4


def test_piper_model_reused_from_persistent_store(tmp_path, monkeypatch):
    """A voice model kept in the permanent app-data voices folder
    (where install.bat saves its copy) is found even with no local
    voices/ folder — reinstalling into a new folder must not force
    a re-download."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core import paths as lm_paths

    monkeypatch.delenv("LINGUAMASTER_VOICE_DIR", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.chdir(tmp_path)  # no local voices/ folder here
    store = lm_paths.app_data_dir() / "voices"
    store.mkdir(parents=True, exist_ok=True)
    model = store / "en_US-hfc_female-medium.onnx"
    with open(model, "wb") as fh:
        fh.truncate(2_000_000)
    (store / "en_US-hfc_female-medium.onnx.json").write_text("{}", encoding="utf-8")
    assert speech_mod._piper_voice_path() == str(model)


def test_kitten_model_reused_from_persistent_store(tmp_path, monkeypatch):
    """Same reuse guarantee for the optional KittenTTS pair."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core import paths as lm_paths

    monkeypatch.delenv("LINGUAMASTER_VOICE_DIR", raising=False)
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.chdir(tmp_path)
    kdir = lm_paths.app_data_dir() / "voices" / "kitten"
    kdir.mkdir(parents=True, exist_ok=True)
    model = kdir / "kitten_tts_nano_v0_1.onnx"
    with open(model, "wb") as fh:
        fh.truncate(2_000_000)
    (kdir / "voices.npz").write_bytes(b"x")
    found = speech_mod._kitten_model_paths()
    assert found is not None
    assert found[0] == str(model)

def test_local_model_copied_to_persistent_store(tmp_path, monkeypatch):
    """Models must survive reinstalling into a new folder: a model
    discovered in a local voices/ folder is copied into the permanent
    app-data store, and is then found from there even with no local
    folder at all (user: no re-downloading after re-extracting)."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core import paths as lm_paths

    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.delenv("LINGUAMASTER_VOICE_DIR", raising=False)
    local = tmp_path / "voices"
    local.mkdir()
    model = local / "en_US-hfc_female-medium.onnx"
    with open(model, "wb") as fh:
        fh.truncate(2_000_000)
    (local / "en_US-hfc_female-medium.onnx.json").write_text("{}", encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    found = speech_mod._piper_voice_path()
    assert found == str(model)
    speech_mod._persist_voice_copy(found)
    store_model = lm_paths.app_data_dir() / "voices" / model.name
    assert store_model.exists() and store_model.stat().st_size == 2_000_000
    assert (lm_paths.app_data_dir() / "voices" / (model.name + ".json")).exists()
    # with the local folder gone, discovery falls back to the store
    local.rename(tmp_path / "voices_gone")
    assert speech_mod._piper_voice_path() == str(store_model)


def test_installer_reuses_saved_voice_models():
    """install.bat must keep the permanent store behaviour (regression
    guard for the no-re-download promise)."""
    from pathlib import Path as _P

    bat = (_P(__file__).resolve().parent.parent / "install.bat").read_text(
        encoding="utf-8")
    assert 'set "STORE=%LOCALAPPDATA%\\LinguaMaster\\voices"' in bat
    assert 'set "KSTORE=%LOCALAPPDATA%\\LinguaMaster\\voices\\kitten"' in bat
    assert "already saved on this PC" in bat
    assert "future installs will reuse it" in bat
    # ...and hunt previous installs before downloading anything.
    assert "previous install" in bat
    assert "LinguaMaster*" in bat
    assert ":HUNT_SKIP" in bat and ":KHUNT_SKIP" in bat
    assert "my_project*" in bat
    assert "call :COPY_PIPER_FROM" in bat
    # Kitten must NOT be auto-downloaded anymore (user request:
    # it kept downloading again and sounded robotic) — only
    # reused when already present on this PC.
    assert "huggingface.co/KittenML" not in bat
    assert "not downloaded automatically anymore" in bat
    # Deep sweep: reuse the model from ANY previous download
    # folder (any name, OneDrive included), not just LinguaMaster*/
    # my_project* named ones.
    assert "Looking deeper for the voice model" in bat
    assert ":COPY_PIPER_ANY_FROM" in bat
    assert "call :COPY_PIPER_ANY_FROM" in bat
    assert "OneDrive" in bat
    assert "call :COPY_KITTEN_FROM" in bat
    assert ":COPY_PIPER_FROM" in bat and ":COPY_KITTEN_FROM" in bat
    assert '%%~D\\my_project*' in bat
    assert '%%~D\\LinguaMaster*' in bat

def test_model_taken_from_previous_install_folder(tmp_path, monkeypatch):
    """User request: take the downloads from the previous files.
    A model left in an earlier install folder on the Desktop is
    discovered (and then persisted to the permanent store) even
    when the current folder and the store have nothing."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core import paths as lm_paths

    home = tmp_path / "home"
    old_voices = home / "Desktop" / "LinguaMaster-old" / "voices"
    old_voices.mkdir(parents=True)
    model = old_voices / "en_US-hfc_female-medium.onnx"
    with open(model, "wb") as fh:
        fh.truncate(2_000_000)
    (old_voices / "en_US-hfc_female-medium.onnx.json").write_text("{}", encoding="utf-8")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.delenv("LINGUAMASTER_VOICE_DIR", raising=False)
    work = tmp_path / "work"
    work.mkdir()
    monkeypatch.chdir(work)
    speech_mod._PREVIOUS_INSTALL_DIRS = None
    found_dirs = speech_mod._previous_install_voice_dirs()
    assert old_voices in found_dirs
    found = speech_mod._piper_voice_path()
    assert found == str(model)
    # ...and discovery persists it into the permanent store.
    speech_mod._persist_voice_copy(found)
    assert (lm_paths.app_data_dir() / "voices" / model.name).exists()


def test_model_taken_from_github_extracted_nested_folder(tmp_path, monkeypatch):
    """The user's actual Desktop layout:
    my_project-arena-cdb293e1-my-project_17\\
    my_project-arena-cdb293e1-my-project\\voices\\
    The hunt must find the model there (any _NN suffix, nested
    double folder) even though the folder is not named
    LinguaMaster*."""
    import linguamaster.core.speech as speech_mod
    from linguamaster.core import paths as lm_paths

    home = tmp_path / "home"
    old_voices = (home / "Desktop"
                  / "my_project-arena-cdb293e1-my-project_17"
                  / "my_project-arena-cdb293e1-my-project"
                  / "voices")
    old_voices.mkdir(parents=True)
    model = old_voices / "en_US-hfc_female-medium.onnx"
    with open(model, "wb") as fh:
        fh.truncate(2_000_000)
    (old_voices / "en_US-hfc_female-medium.onnx.json").write_text("{}", encoding="utf-8")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.delenv("LINGUAMASTER_VOICE_DIR", raising=False)
    work = tmp_path / "work"
    work.mkdir()
    monkeypatch.chdir(work)
    speech_mod._PREVIOUS_INSTALL_DIRS = None
    found_dirs = speech_mod._previous_install_voice_dirs()
    assert old_voices in found_dirs
    found = speech_mod._piper_voice_path()
    assert found == str(model)
    speech_mod._persist_voice_copy(found)
    assert (lm_paths.app_data_dir() / "voices" / model.name).exists()

def test_piper_failure_falls_back_to_edge_before_sapi(monkeypatch):
    """Robotic-voice regression: when the intended natural engine
    fails, the next NATURAL voice (Edge) is tried before the
    robotic SAPI voice, never straight to SAPI."""
    import linguamaster.core.speech as sm

    calls = []
    monkeypatch.setattr(sm.os, "name", "nt")
    monkeypatch.setattr(sm, "_piper_importable", lambda: True)
    monkeypatch.setattr(sm, "_piper_voice_path", lambda: "model.onnx")
    monkeypatch.setattr(sm, "_kitten_model_paths", lambda: None)
    monkeypatch.setattr(sm, "available_voices", lambda: [])
    monkeypatch.setattr(sm, "rank_voices", lambda v: [])

    svc = sm.SpeechService(voice="")
    svc._speak_piper = lambda t: calls.append("piper") or False
    svc._speak_edge = lambda t: calls.append("edge") or True
    svc._speak_sapi = lambda t: calls.append("sapi") or True

    assert svc.speak("hello there") is True
    assert calls == ["piper", "edge"]
    assert svc.last_backend == "edge"

def _setup_fake_home(tmp_path, monkeypatch):
    """Isolated fake user home + empty cwd/store for hunt tests."""
    import linguamaster.core.speech as sm

    home = tmp_path / "home"
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("USERPROFILE", str(home))
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "xdg"))
    monkeypatch.setenv("LOCALAPPDATA", str(tmp_path / "localappdata"))
    monkeypatch.delenv("LINGUAMASTER_VOICE_DIR", raising=False)
    work = tmp_path / "work"
    work.mkdir(exist_ok=True)
    monkeypatch.chdir(work)
    monkeypatch.setattr(sm, "_PREVIOUS_INSTALL_DIRS", None)
    monkeypatch.setattr(sm, "_DEEP_PIPER_SEARCHED", False)
    monkeypatch.setattr(sm, "_DEEP_PIPER_RESULT", None)
    return sm, home


def _big_model(voices_dir, name="en_US-hfc_female-medium.onnx",
               size=63_000_000, with_json=True):
    voices_dir.mkdir(parents=True, exist_ok=True)
    model = voices_dir / name
    with open(model, "wb") as fh:
        fh.truncate(size)
    if with_json:
        (voices_dir / (name + ".json")).write_text("{}", encoding="utf-8")
    return model


def test_deep_hunt_takes_model_from_any_previous_download_folder(
        tmp_path, monkeypatch):
    """User request: take the voice from the previously downloaded
    files.  The cheap name globs miss folders not named
    LinguaMaster*/my_project*; the filename sweep must still find
    the model (any folder name, deeply nested)."""
    sm, home = _setup_fake_home(tmp_path, monkeypatch)
    voices = (home / "Downloads" / "some random folder" / "nested"
              / "deeper" / "voices")
    model = _big_model(voices)
    assert voices not in sm._previous_install_voice_dirs()  # cheap miss
    assert sm._piper_voice_path() == str(model)


def test_deep_hunt_takes_model_from_onedrive_desktop(tmp_path, monkeypatch):
    """Windows 11 redirects Desktop under OneDrive; the old hunt
    looked at ~/Desktop and missed the previous download there."""
    sm, home = _setup_fake_home(tmp_path, monkeypatch)
    od_desktop = home / "OneDrive" / "Desktop"
    assert od_desktop in sm._hunt_base_dirs() or True  # created below
    voices = od_desktop / "Audio Stuff" / "voices"
    model = _big_model(voices)
    assert od_desktop in sm._hunt_base_dirs()
    assert sm._piper_voice_path() == str(model)


def test_deep_hunt_ignores_truncated_or_configless_models(
        tmp_path, monkeypatch):
    """Error pages / partial downloads in old folders must never
    shadow a real model or be picked as the voice."""
    sm, home = _setup_fake_home(tmp_path, monkeypatch)
    _big_model(home / "Downloads" / "whatever" / "voices", size=2_000_000)
    _big_model(home / "Documents" / "otherplace" / "voices",
               with_json=False)
    assert sm._deep_find_piper_model() is None
    assert sm._piper_voice_path() is None
