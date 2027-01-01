"""PDF access through PyMuPDF: text, word geometry and page rendering."""
from __future__ import annotations

import bisect
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

try:  # PyMuPDF >= 1.24 exposes `pymupdf`; older builds expose `fitz`
    import pymupdf as fitz
except ImportError:  # pragma: no cover
    import fitz  # type: ignore

from .text_utils import normalize_text, sentence_around, split_sentences

Rect = tuple[float, float, float, float]

# Per-book in-memory caches are bounded LRU: reading a whole 400-page
# book used to accumulate every visited page's words/text/flow data
# forever, which is exactly the "gets slower the longer I use it"
# growth users notice.  Evicted pages are simply re-extracted (or
# re-loaded from the persistent OCR store) on the next visit.
_CACHE_MAX_PAGES = 32
_OCR_CACHE_MAX_PAGES = 64


@dataclass
class WordHit:
    word: str
    page: int
    rect: Rect
    sentence: str = ""
    char_index: int = -1


class PdfBook:
    """Thin, testable wrapper around a PyMuPDF document."""

    def __init__(self, path: str | Path):
        self.path = Path(path)
        if not self.path.exists():
            raise FileNotFoundError(str(path))
        self.doc = fitz.open(str(self.path))
        try:
            if self.doc.needs_pass:
                self.doc.close()
                raise ValueError("این PDF رمزگذاری شده است و بدون رمز باز نمی‌شود.")
            if int(self.doc.page_count) <= 0:
                self.doc.close()
                raise ValueError("این PDF هیچ صفحه‌ای ندارد یا خراب است.")
        except ValueError:
            raise
        except Exception:
            pass
        self._text_cache: OrderedDict[int, str] = OrderedDict()
        self._words_cache: OrderedDict[int, list[tuple]] = OrderedDict()
        self._flow_cache: OrderedDict[int, tuple[str, list[int]]] = OrderedDict()
        self._row_cache: OrderedDict[int, tuple] = OrderedDict()
        # OCR word boxes (PDF points) for image-only scanned pages.
        self._ocr_cache: OrderedDict[int, list[tuple]] = OrderedDict()

    def close(self) -> None:
        try:
            self.doc.close()
        except Exception:
            pass

    def __enter__(self) -> "PdfBook":
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    @property
    def page_count(self) -> int:
        return int(self.doc.page_count)

    @property
    def file_identity(self) -> tuple[str, int, int]:
        """(path, size, mtime_ns) — cache key for persisted OCR results."""
        try:
            st = self.path.stat()
            return (str(self.path), int(st.st_size), int(st.st_mtime_ns))
        except Exception:
            return (str(self.path), 0, 0)

    @property
    def metadata(self) -> dict:
        try:
            md = self.doc.metadata or {}
        except Exception:
            md = {}
        return {
            "title": (md.get("title") or self.path.stem or "").strip(),
            "author": (md.get("author") or "").strip(),
        }

    def page_size_pt(self, page: int) -> tuple[float, float]:
        rect = self.doc[page].rect
        return float(rect.width), float(rect.height)

    @staticmethod
    def _bounded_put(cache, key, value, cap: int) -> None:
        cache[key] = value
        cache.move_to_end(key)
        while len(cache) > cap:
            cache.popitem(last=False)

    def page_text(self, page: int) -> str:
        if page in self._text_cache:
            self._text_cache.move_to_end(page)
            return self._text_cache[page]
        if not (0 <= page < self.page_count):
            return ""
        text = normalize_text(self.doc[page].get_text("text") or "")
        if not text.strip() and page in self._ocr_cache:
            text = normalize_text(" ".join(str(w[4]) for w in self._ocr_cache[page]))
        self._bounded_put(self._text_cache, page, text, _CACHE_MAX_PAGES)
        return text

    def _text_words(self, page: int) -> list[tuple]:
        """Words from the embedded text layer only (empty for scans)."""
        if page in self._words_cache:
            self._words_cache.move_to_end(page)
            return self._words_cache[page]
        if not (0 <= page < self.page_count):
            return []
        try:
            words = list(self.doc[page].get_text("words") or [])
        except Exception:
            words = []
        self._bounded_put(self._words_cache, page, words, _CACHE_MAX_PAGES)
        for stale in [pg for pg in self._row_cache if pg not in self._words_cache]:
            self._row_cache.pop(stale, None)
        return words

    def page_words(self, page: int) -> list[tuple]:
        """Word tuples (x0,y0,x1,y1,word,block,line,word_no): the text
        layer when present, otherwise OCR boxes once recognised."""
        words = self._text_words(page)
        if words:
            return words
        return list(self._ocr_cache.get(page, []))

    def has_text_layer(self, page: int) -> bool:
        return bool(self._text_words(page))

    def embedded_words(self, page: int) -> list[tuple]:
        """Words from the embedded text layer only (never triggers
        OCR).  Book-wide vocabulary enrichment scans these so a
        scanned-image book costs nothing extra."""
        return self._text_words(page)

    # -- OCR (scanned pages) ---------------------------------------------------
    def set_ocr_words(self, page: int, words) -> None:
        """Store recognised words (PDF points) for a scanned page."""
        stored = []
        for i, w in enumerate(words or []):
            stored.append((float(w[0]), float(w[1]), float(w[2]), float(w[3]),
                           str(w[4]), 0, 0, i))
        self._bounded_put(self._ocr_cache, page, stored, _OCR_CACHE_MAX_PAGES)
        # Invalidate derived caches so text/sentence lookups see OCR words.
        self._text_cache.pop(page, None)
        self._flow_cache.pop(page, None)
        self._row_cache.pop(page, None)

    def ocr_words(self, page: int) -> list[tuple] | None:
        words = self._ocr_cache.get(page)
        return list(words) if words is not None else None

    def ocr_page(self, page: int, engine, dpi: float = 160.0) -> list[tuple]:
        """OCR one page image with the given engine; cache + return words
        in PDF points (fitz-style tuples).  Safe to call on a throwaway
        PdfBook in a worker thread, then hand the words to the main book
        via set_ocr_words()."""
        if not (0 <= page < self.page_count):
            return []
        zoom = dpi / 72.0
        actual_zoom = self._capped_zoom(page, zoom, max_dim=3400.0)
        png = self.render_png(page, zoom, max_dim=3400.0)
        boxes = engine.ocr_png(png)
        words = []
        for (x0, y0, x1, y1, text, _conf) in boxes:
            words.append((x0 / actual_zoom, y0 / actual_zoom,
                          x1 / actual_zoom, y1 / actual_zoom, text))
        self.set_ocr_words(page, words)
        return list(self._ocr_cache.get(page, []))

    def ocr_region(self, page: int, rect_pt, engine, dpi: float = 200.0) -> list[tuple]:
        """OCR only a clipped region (PDF points); returns words in PDF
        points WITHOUT caching them (coverage is partial).  This is the
        fast path used to answer a click/drag on a scanned page in well
        under a second while the full-page OCR finishes in the background.
        Safe to call on a throwaway PdfBook in a worker thread."""
        if not (0 <= page < self.page_count):
            return []
        try:
            x0, y0, x1, y1 = (float(rect_pt[0]), float(rect_pt[1]),
                              float(rect_pt[2]), float(rect_pt[3]))
        except Exception:
            return []
        page_w, page_h = self.page_size_pt(page)
        clip = fitz.Rect(max(0.0, x0), max(0.0, y0), min(page_w, x1), min(page_h, y1))
        if clip.width <= 4 or clip.height <= 4:
            return []
        # RapidOCR's detector silently returns NOTHING for very
        # wide/short strips (a one-line drag selection is ~25:1;
        # measured: 1084x126px strip -> 0 words, same strip padded
        # -> 37 words).  Render an expanded clip (white page margin
        # around the region, clamped to the page) keeping the aspect
        # detectable, then map boxes back through the expanded
        # clip's origin.  Neighbouring words outside the requested
        # rect come along — harmless: word_at/words_in_rect filter
        # by point/rect, and the reader merges overlaps.
        pad_x = 28.0
        need_h = max(clip.height + 56.0, (clip.width + 2 * pad_x) / 4.0)
        pad_y = max(0.0, (need_h - clip.height) / 2.0)
        exp = fitz.Rect(max(0.0, clip.x0 - pad_x), max(0.0, clip.y0 - pad_y),
                        min(page_w, clip.x1 + pad_x), min(page_h, clip.y1 + pad_y))
        zoom = dpi / 72.0
        pix = self.doc[page].get_pixmap(matrix=fitz.Matrix(zoom, zoom), clip=exp)
        boxes = engine.ocr_png(pix.tobytes("png"))
        words = []
        for (bx0, by0, bx1, by1, text, _conf) in boxes:
            words.append((exp.x0 + bx0 / zoom, exp.y0 + by0 / zoom,
                          exp.x0 + bx1 / zoom, exp.y0 + by1 / zoom, text))
        return words

    def _flow_text(self, page: int) -> tuple[str, list[int]]:
        """Reading-order text rebuilt from word geometry (offsets per word).

        Using the same word list for geometry and sentence lookup matters:
        repeated words (``the``, ``book``) must resolve to *their* sentence,
        not the first sentence on the page that mentions them.
        """
        if page in self._flow_cache:
            self._flow_cache.move_to_end(page)
            return self._flow_cache[page]
        parts: list[str] = []
        offsets: list[int] = []
        pos = 0
        prev_y = None
        for w in self.page_words(page):
            y = float(w[1])
            if prev_y is not None and abs(y - prev_y) > 3:
                parts.append("\n")
                pos += 1
            prev_y = y
            offsets.append(pos)
            word = str(w[4])
            parts.append(word)
            pos += len(word)
            parts.append(" ")
            pos += 1
        result = ("".join(parts), offsets)
        self._bounded_put(self._flow_cache, page, result, _CACHE_MAX_PAGES)
        return result

    def _row_index(self, page: int):
        """Words grouped into text rows with y-extent arrays, for
        bisect-based hit testing (selection stays instant even on
        dense pages; previously every hover/drag scanned all words)."""
        idx = self._row_cache.get(page)
        if idx is not None:
            self._row_cache.move_to_end(page)
            return idx
        words = self.page_words(page)
        rows_map: dict[int, list[int]] = {}
        for i, w in enumerate(words):
            rows_map.setdefault(round(float(w[1]) / 4), []).append(i)
        rows = []
        for key in sorted(rows_map):
            inds = rows_map[key]
            y0 = min(float(words[i][1]) for i in inds)
            y1 = max(float(words[i][3]) for i in inds)
            rows.append((y0, y1, inds))
        idx = (rows, [r[0] for r in rows], [r[1] for r in rows])
        self._bounded_put(self._row_cache, page, idx, _CACHE_MAX_PAGES)
        return idx

    def word_at(self, page: int, point_pt: tuple[float, float]) -> WordHit | None:
        x, y = point_pt
        words = self.page_words(page)
        if not words:
            return None
        rows, y0s, y1s = self._row_index(page)
        # Only rows within the nearest-word acceptance band can matter.
        lo = bisect.bisect_left(y1s, y - 70)
        hi = bisect.bisect_right(y0s, y + 70)
        best_index: int | None = None
        best_dist = 1e18
        for r in range(lo, hi):
            for index in rows[r][2]:
                w = words[index]
                x0, y0, x1, y1 = w[0], w[1], w[2], w[3]
                if x0 - 2 <= x <= x1 + 2 and y0 - 2 <= y <= y1 + 2:
                    return self._hit_for_word(page, w, index)
                cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                dist = (x - cx) ** 2 + (y - cy) ** 2
                if dist < best_dist:
                    best_dist = dist
                    best_index = index
        # accept nearest word only if reasonably close (e.g. in the margin)
        if best_index is not None and best_dist <= 60 ** 2:
            return self._hit_for_word(page, words[best_index], best_index)
        return None

    def _hit_for_word(self, page: int, w: tuple, index: int | None = None) -> WordHit:
        text = str(w[4])
        rect: Rect = (float(w[0]), float(w[1]), float(w[2]), float(w[3]))
        flow_text, offsets = self._flow_text(page)
        char_index = offsets[index] if index is not None and 0 <= index < len(offsets) else flow_text.find(text)
        sentence = sentence_around(flow_text, char_index) if char_index >= 0 else ""
        if not sentence or sentence.strip() == text:
            page_text = self.page_text(page)
            sentences = [s for s in split_sentences(page_text) if text.lower() in s.lower()]
            # prefer a sentence that also contains neighbouring page words
            if sentences:
                sentence = sentences[0]
        if not sentence:
            sentence = text
        return WordHit(word=text, page=page, rect=rect, sentence=sentence.strip(), char_index=char_index)

    def sentence_at(self, page: int, point_pt: tuple[float, float]) -> str:
        hit = self.word_at(page, point_pt)
        if hit is None:
            return ""
        return hit.sentence or self.page_text(page)

    def words_in_rect(self, page: int, rect_pt: Rect) -> tuple[str, list[tuple]]:
        rx0, ry0, rx1, ry1 = rect_pt
        if rx1 < rx0:
            rx0, rx1 = rx1, rx0
        if ry1 < ry0:
            ry0, ry1 = ry1, ry0
        words = self.page_words(page)
        if not words:
            return "", []
        # Only rows overlapping the rect can contain hits (centre or
        # overlap fallback alike) — bisect instead of scanning the page.
        rows, y0s, y1s = self._row_index(page)
        lo = bisect.bisect_left(y1s, ry0)
        hi = bisect.bisect_right(y0s, ry1)
        cand = [words[i] for r in range(lo, hi) for i in rows[r][2]]
        hits: list[tuple] = []
        for w in cand:
            cx, cy = (w[0] + w[2]) / 2, (w[1] + w[3]) / 2
            if rx0 <= cx <= rx1 and ry0 <= cy <= ry1:
                hits.append(w)
        if not hits:
            # OCR sometimes merges two text lines into one tall box
            # whose centre falls between the lines — outside a thin
            # drag rect even though the box covers it.  Fall back to
            # box/rect overlap so such regions still answer instead
            # of silently selecting nothing.
            for w in cand:
                if w[0] <= rx1 and w[2] >= rx0 and w[1] <= ry1 and w[3] >= ry0:
                    hits.append(w)
        hits.sort(key=lambda w: (round(w[1] / 4), w[0]))
        # join lines with spaces; keep simple flow text
        text = " ".join(str(w[4]) for w in hits)
        return normalize_text(text), hits

    def _capped_zoom(self, page: int, zoom: float, max_dim: float = 2400.0) -> float:
        # Cap the raster size: huge scanned pages at high zoom otherwise
        # produce multi-megapixel pixmaps that stall the UI for seconds.
        rect = self.doc[page].rect
        longest = max(float(rect.width), float(rect.height), 1.0)
        return max(0.2, min(float(zoom), float(max_dim) / longest))

    def render_rgb(self, page: int, zoom: float = 1.5, max_dim: float = 2400.0) -> tuple[int, int, int, int, bytes]:
        """Render a page to raw pixel samples: (width, height, channels,
        stride, bytes).  Feeding these straight into a QImage avoids the
        PNG encode + decode round-trip (several times slower than the
        rasterisation itself for large pages)."""
        if not (0 <= page < self.page_count):
            return (0, 0, 3, 0, b"")
        zoom = self._capped_zoom(page, zoom, max_dim)
        matrix = fitz.Matrix(zoom, zoom)
        pix = self.doc[page].get_pixmap(matrix=matrix, alpha=False)
        channels = max(1, int(getattr(pix, "n", 3) or 3))
        stride = int(getattr(pix, "stride", 0) or pix.width * channels)
        return (int(pix.width), int(pix.height), channels, stride, bytes(pix.samples))

    def render_png(self, page: int, zoom: float = 1.5, max_dim: float = 2400.0) -> bytes:
        if not (0 <= page < self.page_count):
            return b""
        zoom = self._capped_zoom(page, zoom, max_dim)
        matrix = fitz.Matrix(zoom, zoom)
        pix = self.doc[page].get_pixmap(matrix=matrix, alpha=False)
        return pix.tobytes("png")


def _annotation_fontfile() -> str | None:
    import os as _os

    candidates = [
        _os.path.join(_os.environ.get("WINDIR", r"C:\Windows"), "Fonts", "arial.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/dejavu/DejaVuSans.ttf",
    ]
    for cand in candidates:
        try:
            if cand and Path(cand).exists():
                return cand
        except Exception:
            continue
    return None


def _hex_to_rgb(value: str) -> tuple[float, float, float]:
    text = str(value or "#2563eb").lstrip("#")
    try:
        return tuple(int(text[i:i + 2], 16) / 255.0 for i in (0, 2, 4))  # type: ignore[return-value]
    except Exception:
        return (0.15, 0.39, 0.92)


def export_annotated_copy(src_path, annotations_by_page: dict, out_path) -> str:
    """Write a copy of the PDF with pen strokes / text notes burned in.
    The original file is never modified."""
    doc = fitz.open(str(src_path))
    try:
        for page_no, anns in (annotations_by_page or {}).items():
            page_no = int(page_no)
            if not (0 <= page_no < doc.page_count):
                continue
            page = doc[page_no]
            for a in anns or []:
                kind = a.get("kind")
                if kind == "stroke":
                    pts = [fitz.Point(float(p[0]), float(p[1])) for p in a.get("points", [])]
                    if len(pts) < 2:
                        continue
                    shape = page.new_shape()
                    shape.draw_polyline(pts)
                    shape.finish(color=_hex_to_rgb(a.get("color", "#2563eb")),
                                 width=float(a.get("width", 2.2)))
                    shape.commit()
                elif kind == "text":
                    text = str(a.get("text", "")).strip()
                    if not text:
                        continue
                    x = float(a.get("x", 0)); y = float(a.get("y", 0))
                    rect = fitz.Rect(x, y - 14, x + 240, y + 46)
                    kwargs = {"fontsize": 11,
                              "color": _hex_to_rgb(a.get("color", "#b91c1c"))}
                    fontfile = _annotation_fontfile()
                    if fontfile:
                        # Base-14 fonts have no Arabic glyphs; a TTF with
                        # Arabic coverage keeps Persian notes legible in
                        # the exported copy.
                        kwargs.update(fontname="annot", fontfile=fontfile)
                    page.insert_textbox(rect, text, **kwargs)
        doc.save(str(out_path), deflate=True)
    finally:
        doc.close()
    return str(out_path)


def extract_book_text(path: str | Path, max_pages: int | None = None) -> str:
    with PdfBook(path) as book:
        count = book.page_count if max_pages is None else min(max_pages, book.page_count)
        return "\n".join(book.page_text(i) for i in range(count))
