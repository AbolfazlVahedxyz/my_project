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


_WORD_SET: set[str] | None = None


def _word_set() -> set[str]:
    """English word set for re-splitting glued OCR tokens (wordfreq's
    frequency list when available, else the app dictionaries)."""
    global _WORD_SET
    if _WORD_SET is not None:
        return _WORD_SET
    words: set[str] = set()
    try:
        from wordfreq import top_n_list

        words.update(w.lower() for w in top_n_list("en", 30000))
    except Exception:
        pass
    if not words:  # pragma: no cover - wordfreq is a hard dependency
        from pathlib import Path as _P

        data = _P(__file__).resolve().parent.parent / "data"
        for name in ("dictionary_core.tsv", "dictionary_basic.tsv"):
            try:
                for line in (data / name).read_text(encoding="utf-8").splitlines():
                    if line and not line.startswith("#"):
                        words.add(line.split("|")[0].strip().lower())
            except Exception:
                pass
    _WORD_SET = words
    return words


def _segment_alpha(token: str) -> list[str] | None:
    """Segment a glued alphabetic token into known words (DP), e.g.
    ``beforeenrollingforthetest`` -> before/enrolling/for/the/test.
    Legitimate long words are left alone (the whole token is in the
    word set, so no segmentation is attempted)."""
    low = token.lower()
    n = len(low)
    if n < 12:  # shorter tokens are likelier legit compounds (targetword…)
        return None
    vocab = _word_set()
    if low in vocab:
        return None
    inf = 10 ** 9
    dp = [inf] * (n + 1)
    dp[0] = 0
    prev = [-1] * (n + 1)
    for i in range(n):
        if dp[i] == inf:
            continue
        for j in range(i + 2, min(n, i + 14) + 1):
            if low[i:j] in vocab and dp[i] + 1 < dp[j]:
                dp[j] = dp[i] + 1
                prev[j] = i
    if dp[n] == inf or dp[n] < 2:
        return None
    parts = []
    k = n
    while k > 0:
        i = prev[k]
        parts.append(token[i:k])
        k = i
    return list(reversed(parts))


def _expand_glued_text(token: str) -> str:
    """Insert spaces into glued runs inside a token (keeping punctuation
    attached to its neighbours), e.g. ``candidates.Beforeenrolling``
    -> ``candidates. Before enrolling`` when segmentable."""
    out = ""
    import re as _re

    for piece in _re.findall(r"[A-Za-z]+|[^A-Za-z]+", token):
        if piece.isalpha() and len(piece) >= 12:
            seg = _segment_alpha(piece)
            if seg and len(seg) >= 2:
                out += " ".join(seg)
                continue
        out += piece
    return out


def _split_line_box(box, text: str, conf: float) -> list[tuple]:
    """Split a recognised line/paragraph box into per-word boxes by
    distributing the width proportionally to character counts."""
    words = []
    for w in text.split():
        for piece in _expand_glued_text(w).split():
            words.extend(_expand_glued(piece))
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


_ORT_CAPPED = False


def _cap_onnx_threads() -> None:
    """Limit every ONNX session to 2 intra-op threads.

    Uncapped, each OCR burst grabs all cores (100% CPU, hot laptop,
    janky UI for everything else).  RapidOCR builds its sessions via
    onnxruntime.InferenceSession without exposing SessionOptions, so
    wrap that factory before importing rapidocr_onnxruntime.  (The
    global thread-pool API is unusable here: with a global pool ORT
    requires use_per_session_threads=False, which RapidOCR does not
    set, and session creation raises RuntimeError.)"""
    global _ORT_CAPPED
    if _ORT_CAPPED:
        return
    _ORT_CAPPED = True
    try:
        import onnxruntime as _ort

        _orig = _ort.InferenceSession

        def _capped(*args, **kwargs):
            opts = kwargs.get("sess_options")
            if opts is None and len(args) > 1:
                opts = args[1]
            if opts is None:
                opts = _ort.SessionOptions()
                kwargs["sess_options"] = opts
            try:
                opts.intra_op_num_threads = 2
                opts.inter_op_num_threads = 1
            except Exception:
                pass
            return _orig(*args, **kwargs)

        _ort.InferenceSession = _capped
    except Exception:
        pass


class RapidOcrEngine:
    name = "rapidocr"

    # Detection parameters tuned on dense textbook pages: the defaults
    # (box_thresh=0.5, unclip_ratio=1.6) merge neighbouring lines and miss
    # whole lines on small-print pages; these recover them (measured
    # 16/16 target words vs 9/16 with defaults on an IELTS-style scan).
    # use_cls=False: the angle classifier runs per line and buys nothing on
    # upright book pages (measured same accuracy, less time without it).
    _call_kwargs = {"return_word_box": True, "box_thresh": 0.3,
                    "unclip_ratio": 2.0, "use_cls": False}

    def __init__(self):
        _cap_onnx_threads()  # before rapidocr binds InferenceSession
        from rapidocr_onnxruntime import RapidOCR

        # Bundled PP-OCR models; no download.  Full-page OCR runs at
        # 160 dpi / max_side_len=1500 (see PdfBook.ocr_page): detector
        # cost grows with image area, and this ~40% cheaper profile
        # keeps laptops cool while the high-quality crop path rescues
        # any word the bulk pass misses when the user clicks it.
        self._engine = RapidOCR(max_side_len=1500)
        self._lock = threading.Lock()

    def ocr_png(self, png_bytes: bytes) -> list[tuple]:
        with self._lock:  # RapidOCR sessions are not thread-safe to share
            try:
                result, _elapse = self._engine(png_bytes, **self._call_kwargs)
            except TypeError:  # very old RapidOCR without these kwargs
                result, _elapse = self._engine(png_bytes)
        out = []
        for item in result or []:
            try:
                box, text, conf = item[0], str(item[1]), float(item[2])
            except Exception:
                continue
            if conf < 0.3 or not text.strip():
                continue
            char_boxes = item[3] if len(item) > 3 else None
            if char_boxes and abs(len(char_boxes) - len(text)) <= max(2, len(text) // 10):
                out.extend(self._words_from_char_boxes(text, char_boxes, conf))
            else:
                out.extend(_split_line_box(box, text, conf))
        return out

    @staticmethod
    def _words_from_char_boxes(text: str, char_boxes, conf: float) -> list[tuple]:
        """Group per-character boxes into words (proportional-font safe:
        each word gets the union of its own characters' boxes)."""
        tokens: list[tuple[str, list]] = []
        cur = ""
        boxes: list = []

        def flush() -> None:
            nonlocal cur, boxes
            if cur:
                tokens.append((cur, boxes))
            cur = ""
            boxes = []

        for i, ch in enumerate(text):
            if ch == " ":
                flush()
                continue
            cur += ch
            if i < len(char_boxes):
                boxes.append(char_boxes[i])
        flush()

        out = []
        for token, tboxes in tokens:
            if not tboxes:
                continue
            xs = [p[0] for bx in tboxes for p in bx]
            ys = [p[1] for bx in tboxes for p in bx]
            x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
            subwords = []
            for piece in _expand_glued_text(token).split():
                subwords.extend(_expand_glued(piece))
            if len(subwords) <= 1:
                out.append((float(x0), float(y0), float(x1), float(y1), token, float(conf)))
                continue
            # Glued token: split its union box proportionally to word lengths.
            total = sum(len(w) for w in subwords) + (len(subwords) - 1)
            cursor = x0
            for si, word in enumerate(subwords):
                span = (len(word) + (1 if si else 0)) / max(1, total) * (x1 - x0)
                out.append((float(cursor), float(y0), float(cursor + span), float(y1), word, float(conf)))
                cursor += span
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
        "No OCR backend: run install.bat, or `py -3.12 -m pip install -r "
        "requirements.txt` (Python 3.12 recommended; 3.15 has no wheels)")


_CROP_ENGINE = None
_CROP_ENGINE_TRIED = False


def get_crop_engine():
    """Second engine instance reserved for fast region (crop) OCR.

    RapidOCR sessions are serialised per instance (``_lock`` in
    ``ocr_png``).  With a single shared engine, a click-crop queues
    behind every running full-page OCR (measured: 5.6s to answer one
    click while settle-OCR held the lock).  A dedicated instance lets
    the crop run concurrently; the cost is a second set of ONNX
    sessions (~370MB peak RSS measured).  Created lazily on the first
    crop, so merely reading a scanned book never pays for it.
    Tesseract is stateless per call, so it simply reuses the main
    engine."""
    global _CROP_ENGINE, _CROP_ENGINE_TRIED
    main = get_engine()
    if not isinstance(main, RapidOcrEngine):
        return main
    if _CROP_ENGINE is not None:
        return _CROP_ENGINE
    with _create_lock:
        if _CROP_ENGINE is not None:
            return _CROP_ENGINE
        if _CROP_ENGINE_TRIED:
            return main
        _CROP_ENGINE_TRIED = True
        _CROP_ENGINE = RapidOcrEngine()
        return _CROP_ENGINE


def reset_engine() -> None:  # pragma: no cover - test helper
    global _ENGINE, _ENGINE_TRIED, _CROP_ENGINE, _CROP_ENGINE_TRIED
    _ENGINE = None
    _ENGINE_TRIED = False
    _CROP_ENGINE = None
    _CROP_ENGINE_TRIED = False
