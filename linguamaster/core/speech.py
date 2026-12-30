"""Text-to-speech wrapper around QtTextToSpeech (graceful no-op fallback)."""
from __future__ import annotations


class SpeechService:
    def __init__(self, engine: str = "", rate: float = 0.0, pitch: float = 0.0):
        self._tts = None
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

    def speak(self, text: str, language: str = "en-US") -> bool:
        if not text or not text.strip():
            return False
        if self._tts is None:
            return False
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
            return False

    def stop(self) -> None:
        if self._tts is not None:
            try:
                self._tts.stop()
            except Exception:
                pass

    def set_rate(self, rate: float) -> None:
        if self._tts is not None:
            try:
                self._tts.setRate(max(-1.0, min(1.0, rate)))
            except Exception:
                pass
