"""Text-to-speech with natural-voice preference.

Stock Windows voices (David/Zira/Mark) sound robotic — the user's
"ridiculous" complaint.  This service therefore:

* enumerates the installed SAPI voices (name/culture/gender),
* ranks them (known natural/neural voices first: Aria, Jenny, Guy,
  Sonia, ...; English cultures next; the old robotic defaults last),
* auto-picks the best one, or uses the voice the user chose in
  Settings, via SAPI ``SelectVoice``,
* falls back to gender/culture hints, then to QtTextToSpeech,
* and — when a tiny downloaded Piper neural voice model is present
  in the voices folder — reads with that genuinely natural local
  voice first (fully offline, no internet needed).

On Windows SAPI runs FIRST (it is where voice choice lives); Qt is the
fallback.  Off Windows only Qt is attempted.  No downloads anywhere.
Text/rate travel via environment variables so quoting can never break
the PowerShell command line.  Nothing here ever raises.
"""
from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import threading
from pathlib import Path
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


# Microsoft Edge neural voices via the open-source edge-tts package
# (github.com/rany2/edge-tts): genuinely native-sounding, free, no API
# key — but online.  Used ONLY when the user explicitly picks an
# Edge voice in Settings; auto mode is fully local (user request:
# weak internet must never block speaking).
EDGE_VOICE_ITEMS = [
    ("en-US-AriaNeural", "Aria"),
    ("en-US-JennyNeural", "Jenny"),
    ("en-US-GuyNeural", "Guy"),
    ("en-GB-SoniaNeural", "Sonia"),
    ("en-GB-RyanNeural", "Ryan"),
]
_EDGE_OK: bool | None = None


def _edge_importable() -> bool:
    global _EDGE_OK
    if _EDGE_OK is None:
        try:
            import edge_tts  # noqa: F401

            _EDGE_OK = True
        except Exception:
            _EDGE_OK = False
    return _EDGE_OK


def _decide_backend(preferred_voice: str, sapi_best: VoiceInfo | None,
                    sapi_best_score: int, edge_ok: bool,
                    piper_ok: bool = False, kitten_ok: bool = False) -> str:
    """Pick the speech backend:
    'piper' | 'kitten' | 'edge' | 'sapi' | 'qt'.

    Explicit user choice wins ('edge:…' selects Edge neural
    voices, 'piper' the local Piper voice, 'kitten:…' the
    KittenTTS voice, any other explicit voice selects SAPI).
    Auto stays LOCAL and measured-best-first: Piper natural
    voice, then the best installed SAPI voice (female-first),
    else Qt.  KittenTTS is never auto-picked over Piper (agent
    measurement: its vignette prosody scored worse), but is
    honoured when the user explicitly selects it."""
    if preferred_voice.startswith("kitten:"):
        return "kitten" if kitten_ok else "sapi"
    if preferred_voice == "piper":
        return "piper" if piper_ok else "sapi"
    if preferred_voice.startswith("edge:"):
        return "edge" if edge_ok else "sapi"
    if preferred_voice:
        return "sapi"
    if piper_ok:
        return "piper"
    return "sapi" if sapi_best is not None else "qt"


# ---------------------------------------------------------------------------
# Piper (tiny local neural TTS — genuinely natural, fully offline)
# ---------------------------------------------------------------------------
# The user downloads ONE small voice model pair (``.onnx`` +
# ``.onnx.json``, ~20-65 MB) into a ``voices`` folder; nothing else
# is needed at runtime.  Search order: $LINGUAMASTER_VOICE_DIR,
# the permanent app-data store, previous installs, and
# finally a bounded filename sweep of the usual download
# locations (any folder name, OneDrive included).
# ./voices (next to run.bat), the app-data dir, then next to the
# source tree.  Preferred voices are English females, best first.
_PIPER_PREFERRED = (
    # Measured most human-like US female voice (agent-verified:
    # best intelligibility + natural question intonation rise,
    # where amy reads questions flat/downhill — the robot tell).
    "en_US-hfc_female-medium.onnx",
    "en_US-amy-medium.onnx",
    "en_US-amy-low.onnx",
    "en_US-kathleen-low.onnx",
    "en_GB-jenny_dioco-medium.onnx",
)
# Real voice models are tens of MB; anything far smaller is a
# truncated/error-page download and must be ignored (the user
# hit a TLS failure mid-download, leaving a partial file that
# shadowed every speak attempt with a load error).
_PIPER_MIN_MODEL_BYTES = 1_000_000
_PIPER_OK: bool | None = None


_PREVIOUS_INSTALL_DIRS: list[Path] | None = None


def _previous_install_voice_dirs() -> list[Path]:
    """voices/ folders of earlier installs extracted elsewhere on
    this machine (user request: take the downloads from the previous
    files instead of downloading again).

    Cheap top-level globs only — LinguaMaster* folders on the
    Desktop/Downloads/Documents and siblings of the current install
    — no recursive scans at runtime.  A model found here is copied
    into the permanent app-data store by _schedule_persist, so it
    is hunted exactly once.

    Also matches the GitHub zip-extraction names the user actually
    has on their Desktop, e.g.
    my_project-arena-cdb293e1-my-project_17\
    my_project-arena-cdb293e1-my-project\voices — both the single
    folder and the nested double folder, any _NN suffix."""
    global _PREVIOUS_INSTALL_DIRS
    if _PREVIOUS_INSTALL_DIRS is not None:
        return list(_PREVIOUS_INSTALL_DIRS)
    dirs: list[Path] = []
    try:
        bases = _hunt_base_dirs()
        try:
            bases.append(Path.cwd().parent)
        except Exception:
            pass
        seen: set[str] = set()
        patterns = (
            "LinguaMaster*/voices",
            "my_project*/voices",
            "LinguaMaster*/LinguaMaster*/voices",
            "LinguaMaster*/my_project*/voices",
            "my_project*/LinguaMaster*/voices",
            "my_project*/my_project*/voices",
        )
        for base in bases:
            try:
                if not base.is_dir():
                    continue
                for pattern in patterns:
                    for cand in sorted(base.glob(pattern)):
                        key = os.path.normcase(str(cand))
                        if key not in seen:
                            seen.add(key)
                            dirs.append(cand)
            except Exception:
                continue
    except Exception:
        dirs = []
    _PREVIOUS_INSTALL_DIRS = dirs
    return list(dirs)


def _hunt_base_dirs() -> list[Path]:
    """Desktop/Downloads/Documents folders of this user, including
    OneDrive-redirected variants (Windows 11 moves these under
    OneDrive\Desktop etc. — the previous hunt missed them, which
    is why the model in the previous download was not found and
    the voice fell back to robotic, or the model downloaded
    again)."""
    bases: list[Path] = []
    try:
        home = Path.home()
    except Exception:
        return bases
    cands = [home / "Desktop", home / "Downloads", home / "Documents"]
    try:
        for od in sorted(home.glob("OneDrive*")):
            cands += [od / "Desktop", od / "Downloads", od / "Documents"]
    except Exception:
        pass
    seen: set[str] = set()
    for cand in cands:
        try:
            key = os.path.normcase(str(cand))
            if key in seen or not cand.is_dir():
                continue
            seen.add(key)
            bases.append(cand)
        except Exception:
            continue
    return bases


# --- Deep hunt: take the voice model from the files the user
# already downloaded.  The cheap globs above only match folders
# NAMED LinguaMaster*/my_project*; an extraction with any other
# name (renamed folder, Gmail attachment name, OneDrive Desktop)
# was missed, so the model downloaded again or the app fell back
# to the robotic system voice.  This sweep walks the usual
# download locations by exact model FILENAME, whatever the
# folders are called or how deeply they are nested.
_DEEP_MIN_MODEL_BYTES = 40_000_000  # real voices are ~63 MB
_DEEP_HUNT_SKIP_DIRS = {
    ".git", "__pycache__", "node_modules", ".venv", "venv",
    ".cache", ".local", ".config", ".npm", ".tox", ".mypy_cache",
    ".pytest_cache", "site-packages", "appdata", "local settings",
    "application data", "$recycle.bin", "system volume information",
}
_DEEP_PIPER_RESULT: str | None = None
_DEEP_PIPER_SEARCHED = False


def _deep_hunt_roots() -> list[tuple[Path, int]]:
    """(root, max folder depth whose files are checked) pairs."""
    roots: dict[str, tuple[Path, int]] = {}

    def _add(path: Path, depth: int) -> None:
        try:
            key = os.path.normcase(str(path))
        except Exception:
            return
        if key not in roots or depth > roots[key][1]:
            roots[key] = (path, depth)

    for base in _hunt_base_dirs():
        _add(base, 5)
    try:
        _add(Path.cwd(), 3)
        _add(Path.cwd().parent, 3)
    except Exception:
        pass
    try:
        pkg = Path(__file__).resolve().parent.parent.parent
        _add(pkg, 3)
        _add(pkg.parent, 3)
        _add(Path.home(), 2)
    except Exception:
        pass
    return list(roots.values())


def _deep_find_piper_model() -> str | None:
    """Bounded filename sweep for an already-downloaded Piper
    voice (preferred names, real size, config present), cached
    per process; a model found here is copied into the permanent
    store by _schedule_persist, so the sweep runs once."""
    global _DEEP_PIPER_RESULT, _DEEP_PIPER_SEARCHED
    if _DEEP_PIPER_SEARCHED:
        return _DEEP_PIPER_RESULT
    _DEEP_PIPER_SEARCHED = True
    want = {name.lower(): name for name in _PIPER_PREFERRED}
    found: dict[str, Path] = {}
    visited = 0
    top = _PIPER_PREFERRED[0].lower()
    for root, max_depth in _deep_hunt_roots():
        if top in found or visited > 4000:
            break
        try:
            if not root.is_dir():
                continue
        except Exception:
            continue
        root_str = str(root)
        for dirpath, dirnames, filenames in os.walk(root):
            rel = os.path.relpath(dirpath, root_str)
            depth = 0 if rel == "." else rel.count(os.sep) + 1
            if depth >= max_depth:
                dirnames[:] = []
            else:
                dirnames[:] = [
                    d for d in dirnames
                    if d.lower() not in _DEEP_HUNT_SKIP_DIRS
                ]
            visited += 1
            if visited > 4000:
                break
            for name in filenames:
                key = name.lower()
                if key not in want or key in found:
                    continue
                cand = Path(dirpath) / name
                try:
                    if cand.stat().st_size < _DEEP_MIN_MODEL_BYTES:
                        continue
                except Exception:
                    continue
                if not Path(str(cand) + ".json").exists():
                    continue
                found[key] = cand
                if key == top:
                    break
            if top in found:
                break
    for name in _PIPER_PREFERRED:
        hit = found.get(name.lower())
        if hit is not None:
            _DEEP_PIPER_RESULT = str(hit)
            return _DEEP_PIPER_RESULT
    _DEEP_PIPER_RESULT = None
    return None


def _piper_voice_dirs() -> list[Path]:
    dirs: list[Path] = []
    env = os.environ.get("LINGUAMASTER_VOICE_DIR")
    if env:
        dirs.append(Path(env))
    dirs.append(Path.cwd() / "voices")
    try:
        from . import paths as _paths

        dirs.append(_paths.app_data_dir() / "voices")
    except Exception:
        pass
    dirs.extend(_previous_install_voice_dirs())
    dirs.append(Path(__file__).resolve().parent.parent.parent / "voices")
    return dirs


def _piper_voice_path() -> str | None:
    """Path of a downloaded Piper voice model (+ its .onnx.json
    config), or None when no usable model has been downloaded.
    Undersized files are ignored: a truncated download must not
    shadow a good model (install.bat deletes and re-downloads
    such files)."""

    def _usable(model: Path) -> bool:
        try:
            return (model.stat().st_size >= _PIPER_MIN_MODEL_BYTES
                    and Path(str(model) + ".json").exists())
        except Exception:
            return False

    for directory in _piper_voice_dirs():
        try:
            if not directory.is_dir():
                continue
        except Exception:
            continue
        for name in _PIPER_PREFERRED:
            model = directory / name
            if _usable(model):
                _schedule_persist(str(model))
                return str(model)
        try:
            for model in sorted(directory.glob("*.onnx")):
                if _usable(model):
                    _schedule_persist(str(model))
                    return str(model)
        except Exception:
            continue
    # Last resort: take the model from the previously downloaded
    # files anywhere in the usual download locations (any folder
    # name, OneDrive included) — never download again, and never
    # fall back to the robotic system voice, when the model is
    # already on this PC.
    deep = _deep_find_piper_model()
    if deep:
        _schedule_persist(deep)
        return deep
    return None


def _piper_importable() -> bool:
    global _PIPER_OK
    if _PIPER_OK is None:
        try:
            _PIPER_OK = (importlib.util.find_spec("piper") is not None
                         or importlib.util.find_spec("piper_tts") is not None)
        except Exception:
            _PIPER_OK = False
    return _PIPER_OK


def _import_piper_voice_cls():
    """PiperVoice from whichever piper-tts layout is installed
    (current: piper.voice shim; canonical: piper_tts.voice)."""
    try:
        from piper.voice import PiperVoice

        return PiperVoice
    except Exception:
        from piper_tts.voice import PiperVoice

        return PiperVoice


def _piper_espeak_dirs() -> list[str]:
    """Candidate espeak-ng-data dirs bundled with piper-tts
    (phonemization fails without them on some installs)."""
    dirs: list[str] = []
    for pkg in ("piper_tts", "piper"):
        try:
            module = importlib.import_module(pkg)
            candidate = Path(module.__file__).resolve().parent / "espeak-ng-data"
            if candidate.is_dir():
                dirs.append(str(candidate))
        except Exception:
            continue
    return dirs


def piper_status() -> tuple[bool, str]:
    """(ready, detail) for the downloaded natural Piper voice:
    model present + runtime importable.  Used by Settings so the
    user can SEE why speech is (or is not) the natural voice."""
    model = _piper_voice_path()
    if not model:
        return False, "voice model not found in voices/ - run install.bat"
    if not _piper_importable():
        return False, "piper-tts runtime not installed - run install.bat"
    return True, f"ready: {Path(model).name}"


# ---------------------------------------------------------------------------
# KittenTTS (17k-star tiny TTS; explicit-choice backend)
# ---------------------------------------------------------------------------
# Measured against the Piper voices with real models: the
# nano/mini-class Kitten voices scored worse (WER 0.46-0.67
# vs hfc_female 0.10; question endings fall instead of rise),
# so Kitten is NEVER auto-picked over Piper — but it is the
# most-starred small local engine on GitHub, runs on plain
# onnxruntime, and is honoured when explicitly selected.
# Phonemization reuses the Piper voice's bundled espeak, so
# no extra system/phonemizer dependency is needed.
_KITTEN_VOICES_FEMALE = (
    "expr-voice-3-f", "expr-voice-2-f", "expr-voice-5-f", "expr-voice-4-f")
_KITTEN_MIN_MODEL_BYTES = 1_000_000
_KITTEN_PHONEME_INDEX = {c: i for i, c in enumerate(list('$;:,.!?¡¿—…"«»"" ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzɑɐɒæɓʙβɔɕçɗɖðʤəɘɚɛɜɝɞɟʄɡɠɢʛɦɧħɥʜɨɪʝɭɬɫɮʟɱɯɰŋɳɲɴøɵɸθœɶʘɹɺɾɻʀʁɽʂʃʈʧʉʊʋⱱʌɣɤʍχʎʏʑʐʒʔʡʕʢǀǁǂǃˈˌːˑʼʴʰʱʲʷˠˤ˞↓↑→↗↘\'̩\'ᵻ'))}


def _kitten_model_paths() -> tuple[str, str] | None:
    """(onnx_model, voices.npz) under a voices/kitten folder,
    or None when KittenTTS has not been downloaded."""
    for directory in _piper_voice_dirs():
        kdir = directory / "kitten"
        try:
            if not kdir.is_dir():
                continue
            voices = kdir / "voices.npz"
            if not voices.exists():
                continue
            candidates = [kdir / "kitten_tts_nano_v0_1.onnx"]
            candidates += sorted(kdir.glob("*.onnx"))
            for model in candidates:
                try:
                    if model.stat().st_size >= _KITTEN_MIN_MODEL_BYTES:
                        _schedule_persist(str(model))
                        return str(model), str(voices)
                except Exception:
                    continue
        except Exception:
            continue
    return None


_PERSIST_SEEN: set[str] = set()


def _persist_voice_copy(model_path: str) -> None:
    """Copy a discovered local voice model into the permanent
    app-data voices store (%LOCALAPPDATA%\\LinguaMaster\\voices on
    Windows), so extracting a fresh copy of the app anywhere reuses
    the already-downloaded model instead of downloading it again.
    install.bat does the same at install time; this covers models
    that were already sitting in a local voices/ folder.  Best
    effort and silent — persistence must never break speech."""
    try:
        from . import paths as _paths

        src = Path(model_path)
        store = _paths.app_data_dir() / "voices"
        if src.parent.name == "kitten" or src.name.startswith("kitten"):
            dest_dir = store / "kitten"
            files = [src, src.parent / "voices.npz"]
        else:
            dest_dir = store
            files = [src, Path(str(src) + ".json")]
        try:
            if src.resolve().parent == dest_dir.resolve():
                return  # already in the permanent store
        except Exception:
            pass
        dest_dir.mkdir(parents=True, exist_ok=True)
        for f in files:
            try:
                if not f.exists():
                    continue
                dest = dest_dir / f.name
                if dest.exists() and dest.stat().st_size == f.stat().st_size:
                    continue
                shutil.copy2(f, dest)
            except Exception:
                pass
    except Exception:
        pass


def _schedule_persist(model_path: str) -> None:
    """Remember a discovered model in the permanent store, once per
    process per model, on a daemon thread (a 63MB copy must never
    block the first spoken word)."""
    if model_path in _PERSIST_SEEN:
        return
    _PERSIST_SEEN.add(model_path)
    try:
        # Already in the permanent store (the steady state after the
        # first copy)?  A cheap stat beats spawning a thread per call.
        from . import paths as _paths

        _src = Path(model_path)
        _store = _paths.app_data_dir() / "voices"
        _dest_dir = _store / "kitten" if (_src.parent.name == "kitten"
                                         or _src.name.startswith("kitten")) else _store
        _dest = _dest_dir / _src.name
        if _dest.exists() and _dest.stat().st_size == _src.stat().st_size:
            return
    except Exception:
        pass
    try:
        threading.Thread(
            target=_persist_voice_copy, args=(model_path,),
            daemon=True, name="linguamaster-voice-store").start()
    except Exception:
        pass


def _chunk_text(text: str, limit: int = 900) -> list[str]:
    """Split long text into <=limit-char chunks for synthesis.

    Sentence boundaries are preferred, very long sentences are
    split at word boundaries — content is never dropped, so even
    a whole page is read completely (user request).  Joining the
    chunks with single spaces reproduces the original words.
    """
    text = (text or "").strip()
    if not text:
        return []
    if len(text) <= limit:
        return [text]
    units: list[str] = []
    for part in re.split(r"(?<=[.!?])\s+", text.replace("\n", " ")):
        part = part.strip()
        while part:
            if len(part) <= limit:
                units.append(part)
                part = ""
            else:
                cut = part.rfind(" ", 0, limit)
                if cut <= 0:
                    cut = limit
                units.append(part[:cut].strip())
                part = part[cut:].strip()
    chunks: list[str] = []
    cur = ""
    for u in units:
        if not u:
            continue
        if cur and len(cur) + 1 + len(u) > limit:
            chunks.append(cur)
            cur = u
        else:
            cur = f"{cur} {u}" if cur else u
    if cur:
        chunks.append(cur)
    return chunks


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
    def __init__(self, engine: str = "", rate: float = -0.4, pitch: float = 0.0,
                 voice: str = ""):
        self._tts = None
        self._sapi_proc = None
        self.engine_name = ""
        self.available = False
        self._voice = voice or ""
        self._auto_voice: str | None = None
        self._rate_f = float(rate)
        self._player = None
        self._audio_out = None
        self._player_failed = False
        self._edge_file = ""
        self._piper_voice = None
        self._piper_file = ""
        # Diagnostics: which backend last spoke, and why Piper
        # failed when it did (used by the UI toast + Settings
        # status instead of failing silently to the robot voice).
        self.last_backend = ""
        self.last_error = ""
        self.piper_error_hook = None
        self._piper_error_reported = False
        self._sound_effect = None
        self._kitten_session = None
        self._kitten_styles = None
        self._kitten_phonemizer = None
        self._kitten_file = ""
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

    def _best_sapi_name(self) -> str:
        if self._auto_voice is None:
            ranked = rank_voices(available_voices())
            # User request: a FEMALE voice that still sounds good
            # and native, and local — the best-ranked installed
            # English female voice wins; any female next; only then
            # the overall best (e.g. no female voice installed).
            def _female(v: VoiceInfo) -> bool:
                return (v.gender or "").lower().startswith("f")

            # English female voices first; otherwise the overall
            # best-ranked voice (a non-English female must not beat
            # an English male natural voice for English text).
            pick = (
                [v for v in ranked
                 if _female(v) and (v.culture or "").lower().startswith("en")]
                or ranked
            )
            self._auto_voice = pick[0].name if pick else ""
        return self._auto_voice

    def _resolve_voice(self) -> str:
        """SAPI voice name: explicit SAPI choice wins; an 'edge:…'
        choice (or auto) falls back to the best installed SAPI voice
        for the SAPI path.  '' means: no preference found."""
        if self._voice and not self._voice.startswith("edge:"):
            return self._voice
        return self._best_sapi_name()

    # -- Edge neural TTS (online, native-sounding) -----------------------------
    def _edge_player(self):
        if self._player_failed:
            return None
        if self._player is None:
            try:
                from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer

                self._audio_out = QAudioOutput()
                self._player = QMediaPlayer()
                self._player.setAudioOutput(self._audio_out)
            except Exception:
                self._player_failed = True
                return None
        return self._player

    def _edge_rate_str(self) -> str:
        pct = int(round(max(-1.0, min(1.0, self._rate_f)) * 100))
        return f"{pct:+d}%"

    def _edge_voice_name(self) -> str:
        if self._voice.startswith("edge:"):
            return self._voice[5:] or EDGE_VOICE_ITEMS[0][0]
        return EDGE_VOICE_ITEMS[0][0]

    # -- Piper (local neural, natural) ------------------------------------
    def _piper_synthesize_to_wav(self, voice, text: str, path: str) -> None:
        """Synthesize the COMPLETE text to a wav file (the library
        splits sentences internally; our slow rate maps to
        length_scale > 1).  Tries every piper-tts API shape in
        turn — synthesize_wav (with/without config), streaming
        chunks, the very old direct-to-wav call — and only fails
        when all of them fail, instead of giving up on the first
        exception and silently falling back to the robot voice."""
        import wave

        syn_config = None
        for module_name in ("piper_tts.config", "piper.config"):
            try:
                config_cls = getattr(
                    importlib.import_module(module_name), "SynthesisConfig")
                syn_config = config_cls(
                    length_scale=max(0.5, 1.0 - self._rate_f))
                break
            except Exception:
                continue

        errors: list[Exception] = []

        def _attempt(writes) -> bool:
            with wave.open(path, "wb") as wav_file:
                writes(wav_file)
            if not (os.path.exists(path) and os.path.getsize(path) > 1024):
                return False
            try:
                with wave.open(path, "rb") as reader:
                    return reader.getnframes() > 0
            except Exception:
                return False

        synthesize_wav = getattr(voice, "synthesize_wav", None)
        if callable(synthesize_wav):
            if syn_config is not None:
                try:
                    if _attempt(lambda wf: synthesize_wav(
                            text, wf, syn_config=syn_config)):
                        return
                except Exception as exc:
                    errors.append(exc)
            try:
                if _attempt(lambda wf: synthesize_wav(text, wf)):
                    return
            except Exception as exc:
                errors.append(exc)

        def _write_chunks(wav_file) -> None:
            try:
                chunks = (voice.synthesize(text, syn_config)
                          if syn_config is not None
                          else voice.synthesize(text))
            except TypeError:
                chunks = voice.synthesize(text)
            for chunk in chunks or []:
                arr = getattr(chunk, "audio_float_array", None)
                if arr is None:
                    continue
                if wav_file.getnframes() == 0:
                    wav_file.setnchannels(1)
                    wav_file.setsampwidth(2)
                    wav_file.setframerate(
                        int(getattr(chunk, "sample_rate", 22050) or 22050))
                import numpy as np

                pcm = (np.clip(np.asarray(arr, dtype=np.float32), -1.0, 1.0)
                       * 32767).astype("<i2")
                wav_file.writeframes(pcm.tobytes())

        try:
            if _attempt(_write_chunks):
                return
        except Exception as exc:
            errors.append(exc)
        try:
            if _attempt(lambda wf: voice.synthesize(text, wf)):
                return
        except Exception as exc:
            errors.append(exc)
        raise RuntimeError(
            f"all Piper synthesis strategies failed: {errors!r}")

    def _load_piper_voice(self, model: str):
        """Load (and cache) the Piper voice, tolerating API/layout
        differences between piper-tts versions: config path
        optional, explicit espeak-ng-data dir as a retry."""
        voice_cls = _import_piper_voice_cls()
        config = model + ".json"
        attempts = [lambda: voice_cls.load(model, config_path=config)]
        for directory in _piper_espeak_dirs():
            attempts.append(
                lambda d=directory: voice_cls.load(
                    model, config_path=config, espeak_data_dir=d))
        attempts.append(lambda: voice_cls.load(model))
        last: Exception | None = None
        for attempt in attempts:
            try:
                return attempt()
            except Exception as exc:  # try the next call shape
                last = exc
        raise last if last is not None else RuntimeError(
            "PiperVoice.load failed")

    def _note_piper_error(self, detail: str, tag: str = "piper") -> None:
        """Record why Piper failed: last_error + speech.log +
        a one-time UI hook (until the next Piper success), so a
        fallback to the Windows robot voice is never silent."""
        self.last_error = detail
        try:
            from datetime import datetime

            from . import paths as _paths

            log_path = _paths.app_data_dir() / "speech.log"
            with open(log_path, "a", encoding="utf-8") as handle:
                handle.write(
                    f"{datetime.now().isoformat(timespec='seconds')} "
                    f"[{tag}] {detail}\n")
        except Exception:
            pass
        if self.piper_error_hook is not None and not self._piper_error_reported:
            self._piper_error_reported = True
            try:
                self.piper_error_hook(detail)
            except Exception:
                pass

    def _play_wav_file(self, path: str) -> bool:
        """Play a wav with whatever works: the Qt media player,
        then the Windows system player (winsound — no QtMultimedia
        needed), then a Qt sound effect.  (Previously Piper was
        gated on the Qt player existing at all, which silently
        disabled it on machines where that creation fails.)"""
        player = self._edge_player()
        if player is not None:
            try:
                from PySide6.QtCore import QUrl

                player.setSource(QUrl.fromLocalFile(path))
                player.play()
                return True
            except Exception:
                pass
        try:
            import winsound

            winsound.PlaySound(
                path,
                winsound.SND_FILENAME | winsound.SND_ASYNC
                | winsound.SND_NODEFAULT)
            return True
        except Exception:
            pass
        try:
            from PySide6.QtCore import QUrl
            from PySide6.QtMultimedia import QSoundEffect

            if self._sound_effect is None:
                self._sound_effect = QSoundEffect()
            self._sound_effect.setSource(QUrl.fromLocalFile(path))
            self._sound_effect.play()
            return True
        except Exception:
            return False

    def _speak_piper(self, text: str) -> bool:
        """Speak with the downloaded natural Piper voice.  Any
        failure is recorded (last_error / speech.log / UI hook)
        before returning False so the caller falls back to SAPI
        loudly, not silently (user: 'it downloaded but the speech
        did not change at all')."""
        path = ""
        try:
            model = _piper_voice_path()
            if not model:
                self._note_piper_error(
                    "voice model not found in any voices/ folder "
                    "(run install.bat)")
                return False
            if not _piper_importable():
                self._note_piper_error(
                    "piper-tts runtime not installed (run install.bat)")
                return False
            if self._piper_voice is None:
                self._piper_voice = self._load_piper_voice(model)
            import tempfile

            fd, path = tempfile.mkstemp(
                prefix="linguamaster_piper_", suffix=".wav")
            os.close(fd)
            self._piper_synthesize_to_wav(self._piper_voice, text, path)
            if not (os.path.exists(path) and os.path.getsize(path) > 1024):
                raise RuntimeError("synthesis produced no audio")
            if not self._play_wav_file(path):
                self._note_piper_error(
                    "audio playback failed (Qt player and system "
                    "player unavailable)")
                return False
            old, self._piper_file = self._piper_file, path
            if old and old != path:
                try:
                    os.remove(old)
                except Exception:
                    pass
            self.last_backend = "piper"
            self.last_error = ""
            self._piper_error_reported = False
            return True
        except Exception as exc:
            if path:
                try:
                    os.remove(path)
                except Exception:
                    pass
            self._note_piper_error(f"Piper speech failed: {exc!r}")
            return False

    # -- KittenTTS (explicit-choice small engine) ------------------------
    def _kitten_phonemizer_voice(self):
        """A loaded PiperVoice used purely for espeak phonemization
        (bundled with piper-tts; no system espeak required)."""
        if self._kitten_phonemizer is None:
            if self._piper_voice is None:
                model = _piper_voice_path()
                if not model:
                    raise RuntimeError(
                        "no Piper voice available for phonemization")
                self._piper_voice = self._load_piper_voice(model)
            self._kitten_phonemizer = self._piper_voice
        return self._kitten_phonemizer

    def _kitten_input_ids(self, phonemizer_voice, text: str) -> list[int]:
        groups = phonemizer_voice.phonemize(text)
        chars: list[str] = []
        if groups and isinstance(groups[0], str):
            chars = list(groups)
        else:
            for group in groups or []:
                chars.extend(group)
        index = _KITTEN_PHONEME_INDEX
        return [0] + [index[c] for c in chars if c in index] + [0]

    def _speak_kitten(self, text: str) -> bool:
        """Speak with KittenTTS when the user explicitly chose a
        kitten: voice.  Failures are recorded like Piper's
        (speech.log + one-time UI hook) before falling back."""
        path = ""
        try:
            found = _kitten_model_paths()
            if not found:
                self._note_piper_error(
                    "KittenTTS model not found in voices/kitten/ "
                    "(run install.bat)", tag="kitten")
                return False
            import numpy as np
            import onnxruntime as ort

            if self._kitten_session is None:
                model_path, voices_path = found
                raw = np.load(voices_path)
                self._kitten_styles = {
                    k: raw[k].astype(np.float32) for k in raw.files}
                self._kitten_session = ort.InferenceSession(
                    model_path, providers=["CPUExecutionProvider"])
            voice_name = (self._voice[7:]
                          if self._voice.startswith("kitten:") else "")
            if voice_name not in self._kitten_styles:
                voice_name = next(
                    (v for v in _KITTEN_VOICES_FEMALE
                     if v in self._kitten_styles),
                    sorted(self._kitten_styles)[0])
            phonemizer_voice = self._kitten_phonemizer_voice()
            # app rate -0.4 (slow) -> kitten speed 0.85
            speed = float(min(1.3, max(0.6, 1.0 + self._rate_f * 0.375)))
            style = self._kitten_styles[voice_name]
            chunks_out = []
            for chunk in _chunk_text(text, limit=250):
                ids = self._kitten_input_ids(phonemizer_voice, chunk)
                out = self._kitten_session.run(None, {
                    "input_ids": np.array([ids], dtype=np.int64),
                    "style": style,
                    "speed": np.array([speed], dtype=np.float32),
                })[0]
                chunks_out.append(
                    np.asarray(out, dtype=np.float32).reshape(-1))
            audio = (np.concatenate(chunks_out) if chunks_out
                     else np.zeros(0, dtype=np.float32))
            if len(audio) == 0:
                raise RuntimeError("synthesis produced no audio")
            import tempfile
            import wave

            fd, path = tempfile.mkstemp(
                prefix="linguamaster_kitten_", suffix=".wav")
            os.close(fd)
            pcm = (np.clip(audio, -1.0, 1.0) * 32767).astype("<i2")
            with wave.open(path, "wb") as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(24000)
                wav_file.writeframes(pcm.tobytes())
            if not self._play_wav_file(path):
                self._note_piper_error(
                    "audio playback failed (Qt player and system "
                    "player unavailable)", tag="kitten")
                return False
            old, self._kitten_file = self._kitten_file, path
            if old and old != path:
                try:
                    os.remove(old)
                except Exception:
                    pass
            self.last_backend = "kitten"
            self.last_error = ""
            self._piper_error_reported = False
            return True
        except Exception as exc:
            if path:
                try:
                    os.remove(path)
                except Exception:
                    pass
            self._note_piper_error(
                f"KittenTTS speech failed: {exc!r}", tag="kitten")
            return False

    def _speak_edge(self, text: str) -> bool:
        player = self._edge_player()
        if player is None or not _edge_importable():
            return False
        try:
            import asyncio
            import tempfile

            import edge_tts

            # Long text (up to a whole page) is synthesized chunk by
            # chunk and concatenated, so nothing is cut off and no
            # single request times out mid-page.
            chunks = _chunk_text(text)
            if not chunks:
                return False
            timeout_each = 12 if len(chunks) == 1 else 30
            fd, path = tempfile.mkstemp(prefix="linguamaster_tts_", suffix=".mp3")
            os.close(fd)
            voice_name = self._edge_voice_name()

            async def _run() -> None:
                with open(path, "wb") as out:
                    for chunk in chunks:
                        pfd, part = tempfile.mkstemp(
                            prefix="linguamaster_tts_part_", suffix=".mp3")
                        os.close(pfd)
                        try:
                            await asyncio.wait_for(
                                edge_tts.Communicate(
                                    chunk, voice_name,
                                    rate=self._edge_rate_str()).save(part),
                                timeout=timeout_each)
                            with open(part, "rb") as fh:
                                out.write(fh.read())
                        finally:
                            try:
                                os.remove(part)
                            except Exception:
                                pass

            asyncio.run(_run())
            if not (os.path.exists(path) and os.path.getsize(path) > 1024):
                return False
            old, self._edge_file = self._edge_file, path
            if old and old != path:
                try:
                    os.remove(old)
                except Exception:
                    pass
            from PySide6.QtCore import QUrl

            player.setSource(QUrl.fromLocalFile(path))
            player.play()
            return True
        except Exception:
            return False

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
            # The text travels via a temp FILE, not an env var: a
            # whole page of text must never hit an env-block ceiling.
            import tempfile

            tfd, tpath = tempfile.mkstemp(
                prefix="linguamaster_tts_", suffix=".txt")
            os.close(tfd)
            with open(tpath, "w", encoding="utf-8") as fh:
                fh.write(text)
            ps = (
                "Add-Type -AssemblyName System.Speech; "
                "$s = New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                + select
                + "$s.Rate = [int]$env:LINGUAMASTER_TTS_RATE; "
                "$s.Speak([System.IO.File]::ReadAllText($env:LINGUAMASTER_TTS_FILE))"
            )
            env = dict(os.environ)
            env["LINGUAMASTER_TTS_FILE"] = tpath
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
        # Local-first (user request): a downloaded Piper natural
        # voice, else the best installed SAPI voice (female-first),
        # else Qt.  The online Edge service is used only when the
        # user explicitly picked an Edge voice in Settings.
        piper_ok = _piper_importable() and _piper_voice_path() is not None
        kitten_ok = (_kitten_model_paths() is not None
                     and _piper_voice_path() is not None)
        if os.name == "nt":
            ranked = rank_voices(available_voices())
            best = ranked[0] if ranked else None
            score = _voice_score(best) if best is not None else -10**9
            backend = _decide_backend(
                self._voice, best, score, _edge_importable(),
                piper_ok=piper_ok, kitten_ok=kitten_ok)
            # Neural engines before the robotic SAPI voice: if the
            # intended engine fails (model/network hiccup), fall
            # back to the next NATURAL voice, never straight to
            # SAPI.  An explicitly chosen named SAPI voice is the
            # only case respected on its own.
            if backend == "edge":
                order = ("edge", "piper", "sapi")
            elif backend == "kitten":
                order = ("kitten", "piper", "edge", "sapi")
            elif backend == "piper":
                order = ("piper", "edge", "sapi")
            elif backend == "sapi" and piper_ok and (
                    self._voice.startswith("kitten:")
                    or self._voice == "piper"):
                order = ("piper", "edge", "sapi")
            else:
                order = ("sapi",)
            for name in order:
                if name == "edge":
                    ok = self._speak_edge(text)
                elif name == "kitten":
                    ok = self._speak_kitten(text)
                elif name == "piper":
                    ok = self._speak_piper(text)
                else:
                    ok = self._speak_sapi(text)
                if ok:
                    self.last_backend = name
                    return True
        elif self._voice.startswith("kitten:") and kitten_ok:
            if self._speak_kitten(text):
                self.last_backend = "kitten"
                return True
        elif piper_ok:
            if self._speak_piper(text):
                self.last_backend = "piper"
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
                self.last_backend = "qt"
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
        if self._player is not None:
            try:
                self._player.stop()
            except Exception:
                pass
        try:
            import winsound

            winsound.PlaySound(None, winsound.SND_PURGE)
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
