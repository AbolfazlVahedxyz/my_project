"""OCR for scanned (image-only) PDF pages.

Many book PDFs are photographs/scans with no text layer at all, so word
clicks and search have nothing to work on until the page image itself is
OCR'd.  Two interchangeable backends, in priority order:

1. **Tesseract** binary if present on the system (fast, no pip download).
2. **RapidOCR** (``rapidocr-onnxruntime``, ONNX models bundled in the
   wheel) when installed via pip.

Both return word boxes in *image pixel* coordinates:
``(x0, y0, x1, y1, word, confidence)``.  Callers convert to PDF points.
Everything here is optional: with no backend available the app still
renders scanned pages normally and simply cannot map clicks to words.
"""
from __future__ import annotations

import importlib.util
import shutil
import subprocess
import threading
from pathlib import Path

_LOCK = threading.Lock()
_ENGINE = None
_ENGINE_TRIED = False


def _tesseract_exe() -> str | None:
    found = shutil.which("tesseract")
    if found:
        return found
    # Common Windows install locations (not on PATH by default).
    candidates = [
        Path("C:/Program Files/Tesseract-OCR/tesseract.exe"),
        Path("C:/Program Files (x86)/Tesseract-OCR/tesseract.exe"),
    ]
    for path in candidates:
        if path.exists():
            return str(path)
    return None


def is_available() -> bool:
    """True if an OCR backend can be used (without loading its models)."""
    if _tesseract_exe():
        return True
    return importlib.util.find_spec("rapidocr_onnxruntime") is not None


def backend_name() -> str:
    if _tesseract_exe():
        return "tesseract"
    if importlib.util.find_spec("rapidocr_onnxruntime") is not None:
        return "rapidocr"
    return ""


_GLUED_SUFFIXES = (
    "yourselves", "themselves", "your", "yours", "them",
    "then", "than", "that", "this", "with", "from", "have", "will",
    "were", "when", "what", "they", "and", "are", "was", "you", "the",
)


def _expand_glued(token: str) -> list[str]:
    """OCR sometimes drops the space before a short function word
    (``achieveyour``).  Split such tokens back into two words."""
    low = token.lower()
    for suf in _GLUED_SUFFIXES:
        if low.endswith(suf) and len(token) - len(suf) >= 3:
            head, tail = token[: -len(suf)], token[-len(suf):]
            if head.isalpha() and tail.isalpha():
                return [head, tail]
    return [token]


def _split_line_box(box, text: str, conf: float) -> list[tuple]:
    """Split a recognised line/paragraph box into per-word boxes by
    distributing the width proportionally to character counts."""
    words = [part for w in text.split() for part in _expand_glued(w)]
    if len(words) <= 1:
        x0 = min(p[0] for p in box); x1 = max(p[0] for p in box)
        y0 = min(p[1] for p in box); y1 = max(p[1] for p in box)
        return [(float(x0), float(y0), float(x1), float(y1), text.strip(), float(conf))] if text.strip() else []
    x0 = min(p[0] for p in box); x1 = max(p[0] for p in box)
    y0 = min(p[1] for p in box); y1 = max(p[1] for p in box)
    total = sum(len(w) for w in words) + (len(words) - 1)
    out = []
    cursor = x0
    width = x1 - x0
    for i, word in enumerate(words):
        span = (len(word) + (1 if i else 0)) / max(1, total) * width
        start = cursor if i == 0 else cursor
        out.append((float(start), float(y0), float(start + span), float(y1), word, float(conf)))
        cursor += span
    return out


class TesseractEngine:
    name = "tesseract"

    def __init__(self, exe: str):
        self.exe = exe

    def ocr_png(self, png_bytes: bytes) -> list[tuple]:
        proc = subprocess.run(
            [self.exe, "stdin", "stdout", "-l", "eng", "--psm", "6", "tsv"],
            input=png_bytes, capture_output=True, timeout=120, check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"tesseract failed: {proc.stderr[:200]!r}")
        lines = proc.stdout.decode("utf-8", "replace").splitlines()
        if not lines:
            return []
        header = lines[0].split("\t")
        idx = {name: i for i, name in enumerate(header)}
        out = []
        for line in lines[1:]:
            cols = line.split("\t")
            if len(cols) <= max(idx.values()):
                continue
            try:
                level = int(cols[idx.get("level", 0)])
                conf = float(cols[idx.get("conf", -1)] or -1)
                text = cols[idx["text"]].strip()
                if level != 5 or not text or conf < 30:
                    continue
                left = float(cols[idx["left"]]); top = float(cols[idx["top"]])
                width = float(cols[idx["width"]]); height = float(cols[idx["height"]])
            except Exception:
                continue
            out.append((left, top, left + width, top + height, text, conf / 100.0))
        return out


class RapidOcrEngine:
    name = "rapidocr"

    def __init__(self):
        from rapidocr_onnxruntime import RapidOCR

        self._engine = RapidOCR()  # bundled PP-OCR models; no download
        self._lock = threading.Lock()

    def ocr_png(self, png_bytes: bytes) -> list[tuple]:
        with self._lock:  # RapidOCR sessions are not thread-safe to share
            result, _elapse = self._engine(png_bytes)
        out = []
        for item in result or []:
            try:
                box, text, conf = item[0], str(item[1]), float(item[2])
            except Exception:
                continue
            if conf < 0.3 or not text.strip():
                continue
            out.extend(_split_line_box(box, text, conf))
        return out


_create_lock = threading.Lock()


def get_engine():
    """Return the singleton OCR engine, or raise RuntimeError if none.

    Creation is serialised: several OCR workers may ask for the engine at
    the same moment (e.g. quick page jumps over a scanned book), and an
    unguarded race made later callers see a half-initialised singleton."""
    global _ENGINE, _ENGINE_TRIED
    if _ENGINE is not None:
        return _ENGINE
    with _create_lock:
        if _ENGINE is not None:
            return _ENGINE
        if _ENGINE_TRIED:
            raise RuntimeError("no OCR backend available")
        _ENGINE_TRIED = True
        exe = _tesseract_exe()
        if exe:
            _ENGINE = TesseractEngine(exe)
            return _ENGINE
        if importlib.util.find_spec("rapidocr_onnxruntime") is not None:
            _ENGINE = RapidOcrEngine()
            return _ENGINE
    raise RuntimeError(
        "No OCR backend: install tesseract or `pip install rapidocr-onnxruntime`")


def reset_engine() -> None:  # pragma: no cover - test helper
    global _ENGINE, _ENGINE_TRIED
    _ENGINE = None
    _ENGINE_TRIED = False
