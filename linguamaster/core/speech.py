"""Text-to-speech with natural-voice preference.

Stock Windows voices (David/Zira/Mark) sound robotic — the user's
"ridiculous" complaint.  This service therefore:

* enumerates the installed SAPI voices (name/culture/gender),
* ranks them (known natural/neural voices first: Aria, Jenny, Guy,
  Sonia, ...; English cultures next; the old robotic defaults last),
* auto-picks the best one, or uses the voice the user chose in
  Settings, via SAPI ``SelectVoice``,
* falls back to gender/culture hints, then to QtTextToSpeech.

On Windows SAPI runs FIRST (it is where voice choice lives); Qt is the
fallback.  Off Windows only Qt is attempted.  No downloads anywhere.
Text/rate travel via environment variables so quoting can never break
the PowerShell command line.  Nothing here ever raises.
"""
from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass


@dataclass(frozen=True)
class VoiceInfo:
    name: str
    culture: str = ""   # e.g. "en-US"
    gender: str = ""    # e.g. "Female"


# Substrings (lowercase) identifying Microsoft's natural/neural voices.
_NATURAL_HINTS = (
    "aria", "jenny", "guy", "sonia", "ryan", "christopher", "eric",
    "michelle", "ava", "sara", "stella", "natasha", "william", "libby",
    "maisie", "alfie", "amber", "andrew", "brian", "emma", "ana",
    "neerja", "steffan", "prabhat", "aastha", "madhu", "rachel", "luna",
    "nova", "neural", "natural",
)
# The classic robotic defaults — audible, but last resort for English.
_ROBOTIC_HINTS = ("zira", "david", "mark", "hazel", "susan", "george")


def _voice_score(v: VoiceInfo) -> int:
    name = v.name.lower()
    score = 0
    if any(h in name for h in _NATURAL_HINTS):
        score += 100
    cult = (v.culture or "").lower()
    if cult == "en-us":
        score += 40
    elif cult.startswith("en-gb"):
        score += 30
    elif cult.startswith("en"):
        score += 15
    elif cult:
        score -= 10  # wrong-language voice for English text
    if any(h in name for h in _ROBOTIC_HINTS):
        score -= 50
    return score


def rank_voices(voices: list[VoiceInfo]) -> list[VoiceInfo]:
    """Best-sounding first: natural voices, then English cultures,
    robotic defaults last."""
    return sorted(voices or [], key=_voice_score, reverse=True)


_VOICES_CACHE: list[VoiceInfo] | None = None


def available_voices() -> list[VoiceInfo]:
    """Installed SAPI voices (Windows only; [] elsewhere). Cached —
    enumeration spawns PowerShell, so it runs at most once."""
    global _VOICES_CACHE
    if _VOICES_CACHE is not None:
        return list(_VOICES_CACHE)
    voices: list[VoiceInfo] = []
    if os.name == "nt":
        try:
            ps = (
                "Add-Type -AssemblyName System.Speech; "
                "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                "foreach ($v in $s.GetInstalledVoices()) { "
                "$i = $v.VoiceInfo; "
                "Write-Output ($i.Name + '|' + $i.Culture.Name + '|' + $i.Gender) }"
            )
            out = subprocess.run(
                ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                capture_output=True, text=True, timeout=15,
            )
            for line in (out.stdout or "").splitlines():
                parts = line.strip().split("|")
                if len(parts) >= 2 and parts[0]:
                    voices.append(VoiceInfo(
                        name=parts[0].strip(),
                        culture=parts[1].strip(),
                        gender=parts[2].strip() if len(parts) > 2 else "",
                    ))
        except Exception:
            voices = []
    _VOICES_CACHE = voices
    return list(voices)


class SpeechService:
    def __init__(self, engine: str = "", rate: float = 0.0, pitch: float = 0.0,
                 voice: str = ""):
        self._tts = None
        self._sapi_proc = None
        self.engine_name = ""
        self.available = False
        self._voice = voice or ""
        self._auto_voice: str | None = None
        self._rate_f = float(rate)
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

    # -- voice choice ---------------------------------------------------------
    def set_voice(self, name: str) -> None:
        self._voice = name or ""
        self._auto_voice = None  # re-resolve if cleared back to auto

    def _resolve_voice(self) -> str:
        """Explicit choice wins; otherwise the best-ranked installed
        voice (natural voices first).  '' means: no preference found."""
        if self._voice:
            return self._voice
        if self._auto_voice is None:
            ranked = rank_voices(available_voices())
            self._auto_voice = ranked[0].name if ranked else ""
        return self._auto_voice

    # -- Windows SAPI -----------------------------------------------------------
    def _speak_sapi(self, text: str) -> bool:
        if os.name != "nt":
            return False
        self._stop_sapi()
        try:
            voice = self._resolve_voice()
            if voice:
                esc = voice.replace("'", "''")
                select = f"try {{ $s.SelectVoice('{esc}') }} catch {{}}; "
            else:
                select = (
                    "try { $s.SelectVoiceByHints("
                    "[System.Speech.Synthesis.VoiceGender]::Female, "
                    "[System.Speech.Synthesis.VoiceAge]::Adult) } catch {}; "
                )
            ps = (
                "Add-Type -AssemblyName System.Speech; "
                "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                + select
                + "$s.Rate = [int]$env:LINGUAMASTER_TTS_RATE; "
                "$s.Speak($env:LINGUAMASTER_TTS_TEXT)"
            )
            env = dict(os.environ)
            env["LINGUAMASTER_TTS_TEXT"] = text
            env["LINGUAMASTER_TTS_RATE"] = str(int(round(max(-1.0, min(1.0, self._rate_f)) * 5)))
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

    # -- public API -------------------------------------------------------------
    def speak(self, text: str, language: str = "en-US") -> bool:
        if not text or not text.strip():
            return False
        # Windows: SAPI first — that is where the natural-voice choice
        # lives.  Qt (also SAPI-backed there, but voice-blind) is only a
        # fallback if PowerShell/SAPI cannot start at all.
        if os.name == "nt" and self._speak_sapi(text):
            return True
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
                pass  # fall through: report failure honestly
        return False

    def stop(self) -> None:
        if self._tts is not None:
            try:
                self._tts.stop()
            except Exception:
                pass
        self._stop_sapi()

    def set_rate(self, rate: float) -> None:
        self._rate_f = max(-1.0, min(1.0, float(rate)))
        if self._tts is not None:
            try:
                self._tts.setRate(self._rate_f)
            except Exception:
                pass
