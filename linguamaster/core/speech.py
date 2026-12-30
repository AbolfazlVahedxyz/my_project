"""Text-to-speech: QtTextToSpeech first, Windows SAPI as fallback.

The Qt engine is missing on some Windows installs (no speech voices
configured for Qt), which used to make every "speak" button a silent
no-op.  When QTextToSpeech is unavailable we fall back to the built-in
Windows speech stack (System.Speech via PowerShell) -- no downloads,
works on any stock Windows.  Text is passed through an environment
variable so quoting/escaping can never break the command line.
"""
from __future__ import annotations

import os
import subprocess


class SpeechService:
    def __init__(self, engine: str = "", rate: float = 0.0, pitch: float = 0.0):
        self._tts = None
        self._sapi_proc = None
        self.engine_name = ""
        self.available = False
        try:
            from PySide6.QtTextToSpeech import QTextToSpeech

            engines = QTextToSpeech.availableEngines()
            chosen = engine if engine in engines else (engines[0] if engines else "")
            if chosen:
                self._tts = QTextToSpeech(chosen)
                self.engine_name = chosen
                self.available = True
                try:
                    self._tts.setRate(rate)
                    self._tts.setPitch(pitch)
                except Exception:
                    pass
        except Exception:
            self._tts = None
            self.available = False

    @staticmethod
    def engines() -> list[str]:
        try:
            from PySide6.QtTextToSpeech import QTextToSpeech

            return list(QTextToSpeech.availableEngines())
        except Exception:
            return []

    # -- Windows SAPI fallback ------------------------------------------------
    def _speak_sapi(self, text: str) -> bool:
        if os.name != "nt":
            return False
        self._stop_sapi()
        try:
            ps = (
                "Add-Type -AssemblyName System.Speech; "
                "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                "try { $s.SelectVoiceByHints("
                "[System.Speech.Synthesis.VoiceGender]::Female, "
                "[System.Speech.Synthesis.VoiceAge]::Adult) } catch {}; "
                "$s.Rate = 0; $s.Speak($env:LINGUAMASTER_TTS_TEXT)"
            )
            env = dict(os.environ)
            env["LINGUAMASTER_TTS_TEXT"] = text
            self._sapi_proc = subprocess.Popen(
                ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
            )
            return True
        except Exception:
            self._sapi_proc = None
            return False

    def _stop_sapi(self) -> None:
        proc, self._sapi_proc = self._sapi_proc, None
        if proc is not None:
            try:
                if proc.poll() is None:
                    proc.terminate()
            except Exception:
                pass

    # -- public API ------------------------------------------------------------
    def speak(self, text: str, language: str = "en-US") -> bool:
        if not text or not text.strip():
            return False
        if self._tts is not None:
            try:
                from PySide6.QtCore import QLocale

                self._tts.setLanguage(QLocale(language))
            except Exception:
                try:
                    self._tts.setLanguage(language)
                except Exception:
                    pass
            try:
                self._tts.say(text)
                return True
            except Exception:
                pass  # fall through to SAPI on Windows
        return self._speak_sapi(text)

    def stop(self) -> None:
        if self._tts is not None:
            try:
                self._tts.stop()
            except Exception:
                pass
        self._stop_sapi()

    def set_rate(self, rate: float) -> None:
        if self._tts is not None:
            try:
                self._tts.setRate(max(-1.0, min(1.0, rate)))
            except Exception:
                pass
