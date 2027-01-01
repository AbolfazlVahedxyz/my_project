"""Custom PDF page reader built on PyMuPDF rendering.

Pages are rendered to images, so click coordinates map exactly to PDF
points: a click picks the word under the cursor, a double-click picks its
sentence and dragging selects every word inside the rectangle.

Performance design (learned from similar open-source viewers):
* **Viewport virtualisation** — only the pages near the visible area are
  real widgets; far pages exist only as geometry (offset + height), so a
  2000-page book costs the same few widgets as a 10-page one.
* **Raw-sample rendering** — pages are rasterised straight into a QImage
  from PyMuPDF pixmap samples (no PNG encode/decode round-trip), with a
  small bounded LRU pixmap cache.
* **Incremental search** — full-text search scans a few pages per event
  loop tick and navigates to hits progressively, never blocking the UI.
* **Drag & drop** — dropping a PDF file anywhere on the reader opens it.
"""
from __future__ import annotations

import bisect
import math
import time
from collections import OrderedDict
from pathlib import Path

from PySide6.QtCore import QEvent, QObject, QPointF, QRectF, QRunnable, QThreadPool, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QFont, QImage, QPainter, QPainterPath, QPen, QPixmap
from PySide6.QtWidgets import (
    QButtonGroup,
    QFrame,
    QHBoxLayout,
    QInputDialog,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QToolTip,
    QVBoxLayout,
    QWidget,
)

from ..core import ocr as ocr_module
from ..core.pdf_text import PdfBook
from ..core.text_utils import normalize_text, sentence_around

# Layout constants (pixels, at zoom 1 independent values where noted).
_MARGIN = 18
_SPACING = 18
_BUFFER_PAGES = 2          # extra page views kept materialised on each side
_PIXMAP_CACHE_SIZE = 6     # bounded LRU of rendered pages (memory)
_SEARCH_TICK_SECONDS = 0.008


def pdf_paths_from_mime(mime) -> list[str]:
    """Extract local .pdf file paths from a drag-and-drop mime object."""
    paths: list[str] = []
    try:
        urls = mime.urls()
    except Exception:
        urls = []
    for url in urls or []:
        try:
            local = url.toLocalFile()
        except Exception:
            local = ""
        if local and local.lower().endswith(".pdf"):
            paths.append(local)
    if not paths:
        try:
            text = mime.text() or ""
        except Exception:
            text = ""
        for line in text.replace("\r\n", "\n").splitlines():
            candidate = line.strip()
            if candidate.lower().startswith("file://"):
                candidate = candidate[len("file://"):]
            if candidate.lower().endswith(".pdf") and Path(candidate).exists():
                paths.append(candidate)
    return paths


class _OcrSignals(QObject):
    done = Signal(int, object)  # page, word tuples (or None on failure)
    # page, word tuples in PDF points, kind ("click"/"region"), payload, generation
    cropDone = Signal(int, object, str, object, int)


class _OcrSkipped(Exception):
    pass


class _OcrRunnable(QRunnable):
    """OCR one scanned page in a worker thread (own PdfBook handle)."""

    def __init__(self, path: str, page: int, signals: _OcrSignals, wanted=None):
        super().__init__()
        self._path = path
        self._page = page
        self._signals = signals
        self._wanted = wanted  # shared set of pages still on screen

    def run(self) -> None:  # noqa: N802 (Qt naming)
        words = None
        try:
            # Fast scrolling must not build an OCR backlog for pages the
            # user has already scrolled past.
            if self._wanted is not None and self._page not in self._wanted:
                raise _OcrSkipped
            engine = ocr_module.get_engine()
            with PdfBook(self._path) as tmp:
                words = tmp.ocr_page(self._page, engine)
        except _OcrSkipped:
            words = None
        except Exception:
            words = None
        try:
            self._signals.done.emit(self._page, words)
        except RuntimeError:
            pass  # reader/window already closed while OCR was running


class _CropRunnable(QRunnable):
    """OCR only the small region the user clicked/dragged (fast path).

    Runs at HighPriority on the reader's OCR pool, on the dedicated
    crop engine, so it never queues behind a running full-page OCR
    (inferences serialise per engine instance).  Results are partial
    (one band of the page) and answer the pending click/region
    immediately; the full-page OCR follows in the background."""

    def __init__(self, path: str, page: int, rect_pt, kind: str, payload,
                 signals: _OcrSignals, generation: int):
        super().__init__()
        self._path = path
        self._page = page
        self._rect = tuple(rect_pt)
        self._kind = kind
        self._payload = payload
        self._signals = signals
        self._generation = generation

    def run(self) -> None:  # noqa: N802 (Qt naming)
        words = None
        try:
            engine = ocr_module.get_crop_engine()
            with PdfBook(self._path) as tmp:
                # dpi150 measured same word recovery as 170 on dense
                # pages and ~20% cheaper; 140 began dropping words.
                words = tmp.ocr_region(self._page, self._rect, engine, dpi=150.0)
        except Exception:
            words = None
        try:
            self._signals.cropDone.emit(
                self._page, words, self._kind, self._payload, self._generation)
        except RuntimeError:
            pass  # reader/window already closed while OCR was running


def _tiny_png() -> bytes:
    """Smallest useful valid PNG (64x64 white) for warming an OCR session
    with a real inference -- the first inference on a fresh ONNX session
    carries ~1s of graph-optimisation latency that must not land on the
    user's first click."""
    import struct
    import zlib

    def chunk(tag: bytes, data: bytes) -> bytes:
        body = tag + data
        return struct.pack(">I", len(data)) + body + struct.pack(">I", zlib.crc32(body))

    raw = b"".join(b"\x00" + b"\xff" * 64 * 3 for _ in range(64))
    ihdr = struct.pack(">IIBBBBB", 64, 64, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))


def _point_segment_dist(px, py, ax, ay, bx, by) -> float:
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


class _WarmRunnable(QRunnable):
    """Create the OCR engine in the background (model-load latency hidden
    behind page rendering instead of blocking the first click) and run
    one real warm-up inference: creating the session lazily inside the
    first click would add its first-inference latency to that click."""

    def run(self) -> None:  # noqa: N802 (Qt naming)
        try:
            ocr_module.get_engine().ocr_png(_tiny_png())
        except Exception:
            pass


class PdfPageView(QWidget):
    wordClicked = Signal(object)          # WordHit
    sentenceClicked = Signal(object)      # WordHit with .sentence filled
    regionSelected = Signal(str, int, tuple, list)  # text, page, rect_pt, word rects
    pdfDropped = Signal(str)
    clickMissed = Signal(int, float, float)  # page + PDF point with no word (scanned page?)
    regionMissed = Signal(int, tuple)        # page + PDF rect dragged over a scanned page
    zoomRequested = Signal(float)            # Ctrl+wheel over the page: zoom factor
    annotationAdded = Signal(dict)           # pen stroke / text note drawn on the page
    annotationRemoved = Signal(int)          # annotation id erased

    def __init__(self, book: PdfBook, page: int, zoom: float = 1.2, parent=None):
        super().__init__(parent)
        self.book = book
        self.page = int(page)
        self.page_w, self.page_h = book.page_size_pt(self.page)
        self.zoom = zoom
        self.pixmap: QPixmap | None = None
        self.overlays: list[tuple] = []
        self.selection_rect_pt: tuple | None = None
        self._press: QPointF | None = None
        # Drawing tools + reading pointer (user request): pen/text
        # annotations render over the page in PDF-point coordinates,
        # so they stay glued to the page at any zoom.
        self.tool_mode = "select"  # select | pen | text | eraser
        self.pointer_enabled = False
        self._pointer_y: float | None = None
        self._drag_rect_pt: tuple | None = None
        self._live_stroke: list | None = None
        self.annotations: list[dict] = []
        self.hover_provider = None  # callable(word) -> tooltip text | ""
        self._hover_word = ""
        self._hover_rect_pt = None  # rect of _hover_word (skip re-lookup inside it)
        self._hover_cache_word = ""
        self._hover_cache_text = ""
        self._hover_shown_word = ""
        self._last_hover = 0.0
        self.setMinimumSize(10, 10)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.CrossCursor)
        self.setAcceptDrops(True)
        # Without mouse tracking Qt only delivers mouseMoveEvent while a
        # button is held — the hover preview would never fire. Tracking is
        # cheap here: the handler is throttled to 12 events/sec.
        self.setMouseTracking(True)
        self.apply_zoom(zoom)

    # -- geometry -----------------------------------------------------------
    def apply_zoom(self, zoom: float) -> None:
        self.zoom = float(zoom)
        self.setFixedSize(max(10, int(round(self.page_w * self.zoom))),
                          max(10, int(round(self.page_h * self.zoom))))
        self.update()

    def to_pdf(self, point: QPointF) -> tuple[float, float]:
        if self.width() <= 0 or self.height() <= 0:
            return (0.0, 0.0)
        return (point.x() / self.width() * self.page_w,
                point.y() / self.height() * self.page_h)

    def _to_display(self, rect_pt: tuple) -> QRectF:
        x0, y0, x1, y1 = rect_pt
        sx, sy = self.width() / max(1.0, self.page_w), self.height() / max(1.0, self.page_h)
        return QRectF(x0 * sx, y0 * sy, max(1.0, (x1 - x0) * sx), max(1.0, (y1 - y0) * sy))

    def set_pixmap(self, pixmap: QPixmap | None) -> None:
        self.pixmap = pixmap
        self.update()

    def set_overlays(self, rects: list[tuple]) -> None:
        self.overlays = list(rects or [])
        self.update()

    def set_selection(self, rect_pt: tuple | None) -> None:
        self.selection_rect_pt = rect_pt
        self.update()

    def set_annotations(self, annotations) -> None:
        self.annotations = list(annotations or [])
        self.update()

    def set_tool_mode(self, mode: str) -> None:
        self.tool_mode = mode or "select"
        self.setCursor(Qt.CursorShape.ArrowCursor if self.tool_mode == "select"
                       else Qt.CursorShape.CrossCursor)
        if self.tool_mode != "select":
            self._drag_rect_pt = None
            self._pointer_y = None
        self.update()

    # -- painting -------------------------------------------------------------
    def paintEvent(self, event) -> None:  # noqa: N802 (Qt naming)
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#ffffff"))
        if self.pixmap is not None and not self.pixmap.isNull():
            painter.drawPixmap(self.rect(), self.pixmap)
        else:
            painter.setPen(QColor("#8a97a3"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, f"صفحه {self.page + 1}")
        # Page edge: a soft drop shadow on the far edges + a hairline
        # border so the sheet reads as a physical page floating over
        # the viewer chrome (two-step falloff, still just 2 fills —
        # painting runs on every scroll frame, so keep it cheap).
        r = self.rect()
        painter.fillRect(r.right() - 7, r.top() + 4, 7, r.height() - 4, QColor(0, 0, 0, 14))
        painter.fillRect(r.right() - 3, r.top(), 3, r.height(), QColor(0, 0, 0, 34))
        painter.fillRect(r.left() + 4, r.bottom() - 7, r.width() - 4, 7, QColor(0, 0, 0, 14))
        painter.fillRect(r.left(), r.bottom() - 3, r.width(), 3, QColor(0, 0, 0, 34))
        painter.setPen(QPen(QColor(0, 0, 0, 70), 1))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRect(r.adjusted(0, 0, -1, -1))
        # saved highlights / current selection (line-merged soft bands,
        # no border — outlines made paragraphs look caged)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.setBrush(QColor(255, 213, 79, 55))
        for rect in self._merged_overlay_rects():
            painter.drawRect(self._to_display(rect))
        if self.selection_rect_pt is not None:
            painter.setBrush(QColor(45, 212, 191, 95))
            painter.setPen(QPen(QColor("#0f766e"), 1.5))
            painter.drawRect(self._to_display(self.selection_rect_pt))
        # Reading pointer: a soft band centred on the cursor line so
        # the eye never loses its place while reading.
        if self.pointer_enabled and self._pointer_y is not None:
            sy = self.height() / max(1.0, self.page_h)
            y0 = (self._pointer_y - 9) * sy
            y1 = (self._pointer_y + 9) * sy
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(245, 158, 11, 42))
            painter.drawRect(0, y0, self.width(), max(1.0, y1 - y0))
            painter.setPen(QPen(QColor(217, 119, 6, 170), 1))
            painter.drawLine(0, y0, self.width(), y0)
            painter.drawLine(0, y1, self.width(), y1)
        # Pen strokes / text notes on the page (+ the live stroke).
        self._draw_annotations(painter)
        # Live drag-selection rectangle: visible feedback WHILE
        # dragging (previously nothing was drawn until release, so
        # users could not see what they were selecting).
        if self._drag_rect_pt is not None:
            painter.setBrush(QColor(45, 212, 191, 110))
            painter.setPen(QPen(QColor("#0f766e"), 1.5))
            painter.drawRect(self._to_display(self._drag_rect_pt))
        painter.end()

    def _merged_overlay_rects(self) -> list[tuple]:
        """Merge word rects sharing a text line into one soft band.
        Drawing a border around every word made a selected paragraph
        look like a cage of little boxes (user screenshot)."""
        rects = []
        for r in self.overlays:
            try:
                rects.append((float(r[0]), float(r[1]), float(r[2]), float(r[3])))
            except Exception:
                continue
        buckets: dict[int, list[tuple]] = {}
        for r in rects:
            buckets.setdefault(round(((r[1] + r[3]) / 2) / 8), []).append(r)
        out: list[tuple] = []
        for bucket in sorted(buckets):
            cur = None
            for r in sorted(buckets[bucket], key=lambda r: r[0]):
                if cur is not None and r[0] <= cur[2] + 26:
                    cur = (min(cur[0], r[0]), min(cur[1], r[1]),
                           max(cur[2], r[2]), max(cur[3], r[3]))
                else:
                    if cur is not None:
                        out.append(cur)
                    cur = r
            if cur is not None:
                out.append(cur)
        # slight padding so the band hugs the glyphs
        return [(x0 - 2, y0 - 1.5, x1 + 2, y1 + 1.5) for (x0, y0, x1, y1) in out]

    # -- annotations (pen / text drawn on the page) ---------------------------
    def _draw_annotations(self, painter) -> None:
        sx = self.width() / max(1.0, self.page_w)
        sy = self.height() / max(1.0, self.page_h)
        painter.setBrush(Qt.BrushStyle.NoBrush)
        items = list(self.annotations)
        if self._live_stroke:
            items = [*items, {"kind": "stroke", "points": self._live_stroke,
                              "color": "#2563eb", "width": 2.2}]
        for a in items:
            try:
                if a.get("kind") == "stroke":
                    pts = a.get("points") or []
                    if len(pts) < 2:
                        continue
                    path = QPainterPath()
                    path.moveTo(float(pts[0][0]) * sx, float(pts[0][1]) * sy)
                    for px, py in pts[1:]:
                        path.lineTo(float(px) * sx, float(py) * sy)
                    painter.setPen(QPen(QColor(str(a.get("color", "#2563eb"))),
                                        max(1.0, float(a.get("width", 2.2)) * sx)))
                    painter.drawPath(path)
                elif a.get("kind") == "text":
                    text = str(a.get("text", ""))
                    if not text:
                        continue
                    font = QFont()
                    font.setPixelSize(max(8, int(round(12 * sy))))
                    painter.setFont(font)
                    painter.setPen(QColor(str(a.get("color", "#b91c1c"))))
                    rect = QRectF(float(a.get("x", 0)) * sx,
                                  float(a.get("y", 0)) * sy - 14 * sy,
                                  240 * sx, 60 * sy)
                    painter.drawText(rect, Qt.TextFlag.TextWordWrap, text)
            except Exception:
                continue

    def _erase_at(self, pt) -> None:
        x, y = float(pt[0]), float(pt[1])
        for a in reversed(self.annotations):
            aid = a.get("id")
            if aid is None:
                continue
            hit = False
            try:
                if a.get("kind") == "stroke":
                    pts = a.get("points") or []
                    for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                        if _point_segment_dist(x, y, float(ax), float(ay),
                                               float(bx), float(by)) < 7.0:
                            hit = True
                            break
                elif a.get("kind") == "text":
                    ax = float(a.get("x", 0)); ay = float(a.get("y", 0))
                    w = max(30.0, len(str(a.get("text", ""))) * 6.0)
                    hit = (ax - 3 <= x <= ax + w) and (ay - 14 <= y <= ay + 5)
            except Exception:
                hit = False
            if hit:
                self.annotationRemoved.emit(int(aid))
                return

    # -- mouse ------------------------------------------------------------------
    def wheelEvent(self, event):  # noqa: N802 (Qt naming)
        # Ctrl+wheel zooms (the toolbar +/- alone was undiscoverable:
        # "زوم نداره").  Plain wheel is NOT consumed here, so the
        # scroll area keeps scrolling.
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            delta = event.angleDelta().y()
            if delta:
                self.zoomRequested.emit(1.15 if delta > 0 else 1 / 1.15)
                event.accept()
                return
        super().wheelEvent(event)

    def mousePressEvent(self, event):  # noqa: N802
        if event.button() != Qt.MouseButton.LeftButton:
            return
        self.setFocus()
        if self.tool_mode == "text":
            pt = self.to_pdf(event.position())
            text, ok = QInputDialog.getText(
                self, "متن روی PDF", "متن خود را بنویسید:")
            if ok and text.strip():
                self.annotationAdded.emit({
                    "kind": "text", "page": self.page,
                    "x": round(pt[0], 2), "y": round(pt[1], 2),
                    "text": text.strip(), "color": "#b91c1c",
                })
            return
        self._press = event.position()
        if self.tool_mode == "pen":
            self._live_stroke = [self.to_pdf(event.position())]
        elif self.tool_mode == "eraser":
            self._erase_at(self.to_pdf(event.position()))

    def mouseMoveEvent(self, event):  # noqa: N802
        """Reading-pointer tracking, live drag feedback and the hover
        preview.

        * Pointer band follows the cursor line (select mode only).
        * While the left button is held, the selection rectangle is
          drawn LIVE (pen strokes / eraser act immediately too) —
          previously nothing was visible until release, so users
          could not see what they were selecting.
        * With no button held, the throttled hover tooltip shows the
          word's meaning (cheap path first: inside the already
          identified word, skip all lookup work)."""
        pos = event.position()
        if self.pointer_enabled and self.tool_mode == "select" \
                and event.buttons() == Qt.MouseButton.NoButton:
            y = self.to_pdf(pos)[1]
            if self._pointer_y is None or abs(y - self._pointer_y) > 0.6:
                self._pointer_y = y
                self.update()
        if self._press is not None and event.buttons() & Qt.MouseButton.LeftButton:
            pt = self.to_pdf(pos)
            if self.tool_mode == "pen":
                if self._live_stroke is None:
                    self._live_stroke = [self.to_pdf(self._press)]
                if self._live_stroke:
                    lx, ly = self._live_stroke[-1]
                    if math.hypot(pt[0] - lx, pt[1] - ly) >= 1.2:
                        self._live_stroke.append(pt)
                self.update()
            elif self.tool_mode == "eraser":
                self._erase_at(pt)
            elif self.tool_mode == "select":
                p0 = self.to_pdf(self._press)
                self._drag_rect_pt = (min(p0[0], pt[0]), min(p0[1], pt[1]),
                                      max(p0[0], pt[0]), max(p0[1], pt[1]))
                self.update()
            return
        if self.tool_mode != "select" or self.hover_provider is None \
                or event.buttons() != Qt.MouseButton.NoButton:
            return
        now = time.monotonic()
        if now - self._last_hover < 0.08:
            return
        self._last_hover = now
        pt = self.to_pdf(pos)
        rect = self._hover_rect_pt
        if rect is not None and rect[0] <= pt[0] <= rect[2] and rect[1] <= pt[1] <= rect[3]:
            word = self._hover_word
        else:
            try:
                hit = self.book.word_at(self.page, pt)
            except Exception:
                hit = None
            word = hit.word.strip(".,;:!?()") if hit is not None else ""
            self._hover_word = word
            self._hover_rect_pt = hit.rect if hit is not None else None
            if word != self._hover_cache_word:
                try:
                    self._hover_cache_text = self.hover_provider(word) or ""
                except Exception:
                    self._hover_cache_text = ""
                self._hover_cache_word = word
        if word and self._hover_cache_text:
            if word != self._hover_shown_word:
                QToolTip.showText(event.globalPosition().toPoint(), self._hover_cache_text, self)
                self._hover_shown_word = word
            return
        self._hover_shown_word = ""
        QToolTip.hideText()

    def mouseReleaseEvent(self, event):  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton and self.tool_mode == "pen":
            self._press = None
            stroke, self._live_stroke = self._live_stroke, None
            if stroke and len(stroke) >= 2:
                self.annotationAdded.emit({
                    "kind": "stroke", "page": self.page,
                    "points": [[round(float(x), 2), round(float(y), 2)] for x, y in stroke],
                    "color": "#2563eb", "width": 2.2,
                })
            else:
                self.update()
            return
        if event.button() == Qt.MouseButton.LeftButton \
                and self.tool_mode in ("eraser", "text"):
            self._press = None
            self._drag_rect_pt = None
            self.update()
            return
        if event.button() != Qt.MouseButton.LeftButton or self._press is None:
            return
        start, end = self._press, event.position()
        self._press = None
        self._drag_rect_pt = None
        dist = math.hypot(end.x() - start.x(), end.y() - start.y())
        end_pt = self.to_pdf(end)
        try:
            if dist < 5:
                hit = self.book.word_at(self.page, end_pt)
                if hit is not None:
                    self.selection_rect_pt = hit.rect
                    self.update()
                    self.wordClicked.emit(hit)
                else:
                    self.clickMissed.emit(self.page, end_pt[0], end_pt[1])
                return
            p0, p1 = self.to_pdf(start), end_pt
            rect = (min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1]))
            text, hits = self.book.words_in_rect(self.page, rect)
            word_rects = [(float(h[0]), float(h[1]), float(h[2]), float(h[3])) for h in hits]
            self.selection_rect_pt = rect
            self.update()
            if text:
                self.regionSelected.emit(text, self.page, rect, word_rects)
            else:
                self.regionMissed.emit(self.page, rect)
        except Exception:
            self.clickMissed.emit(self.page, end_pt[0], end_pt[1])

    def mouseDoubleClickEvent(self, event):  # noqa: N802
        if self.tool_mode != "select":
            return
        try:
            hit = self.book.word_at(self.page, self.to_pdf(event.position()))
        except Exception:
            hit = None
        if hit is None:
            pt = self.to_pdf(event.position())
            self.clickMissed.emit(self.page, pt[0], pt[1])
            return
        sentence = hit.sentence
        try:
            sentence = self.book.sentence_at(self.page, self.to_pdf(event.position())) or hit.sentence
        except Exception:
            pass
        hit.sentence = sentence
        self.selection_rect_pt = hit.rect
        self.update()
        self.sentenceClicked.emit(hit)

    def leaveEvent(self, event):  # noqa: N802
        if self._pointer_y is not None:
            self._pointer_y = None
            self.update()
        super().leaveEvent(event)

    # -- drag & drop ---------------------------------------------------------------
    def dragEnterEvent(self, event):  # noqa: N802
        if pdf_paths_from_mime(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event):  # noqa: N802
        if pdf_paths_from_mime(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):  # noqa: N802
        paths = pdf_paths_from_mime(event.mimeData())
        if paths:
            event.acceptProposedAction()
            self.pdfDropped.emit(paths[0])
        else:
            event.ignore()


class ReaderWidget(QWidget):
    wordSelected = Signal(object)
    sentenceSelected = Signal(object)
    regionSelected = Signal(str, int, tuple, list)
    currentPageChanged = Signal(int)
    zoomChanged = Signal(float)
    searchHit = Signal(str, int)  # sentence, page
    searchProgress = Signal(int, int, int)  # scanned, total, found
    pdfDropped = Signal(str)
    notice = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.book: PdfBook | None = None
        self.book_path = ""
        # Virtualised page views: page -> widget, only near the viewport.
        self._pages: dict[int, PdfPageView] = {}
        self._page_sizes: list[tuple[float, float]] = []
        self._offsets: list[int] = []
        self._heights: list[int] = []
        self._total_height = 0
        self._pending_overlays: dict[int, list[tuple]] = {}
        self._pixmap_cache: "OrderedDict[tuple[int, int, int], QPixmap]" = OrderedDict()
        self.annotation_store = None  # DB with annotations (set by MainWindow)
        self.tool_mode = "select"
        self.pointer_enabled = False
        self._current_page = 0
        self.zoom = 1.15
        # Incremental search state.
        self._matches: list[tuple[int, int]] = []
        self._match_index = -1
        self._query = ""
        self._scan_page = 0
        self._scanning = False
        self._pending_steps = 0
        self._announced_page = -1
        # Scanned-page OCR (background): pages in flight + a click that
        # arrived before recognition finished (replayed once OCR is ready).
        self._ocr_pending: set[int] = set()
        self._ocr_complete: set[int] = set()  # pages with full-page OCR installed
        self._prefetch_anchor = -1  # page a prefetch round last fired for (anti-conveyor)
        self._ocr_generation = 0  # bumped on open/close; stale crop results dropped
        self._ocr_retries: dict[int, int] = {}
        self.ocr_store = None  # optional DB-backed OCR cache (set by MainWindow)
        self.hover_provider = None  # callable(word) -> tooltip text (set by MainWindow)
        self._idle_timer = QTimer(self)
        self._idle_timer.setSingleShot(True)
        self._idle_timer.setInterval(1500)
        self._idle_timer.timeout.connect(self._prefetch_next_pages)
        self._ocr_wanted: set[int] = set()
        self._pending_click: tuple[int, float, float] | None = None
        self._pending_region: tuple[int, tuple] | None = None
        self._ocr_signals = _OcrSignals(self)
        self._ocr_signals.done.connect(self._on_ocr_done)
        self._ocr_signals.cropDone.connect(self._on_crop_done)
        # Dedicated OCR pool, capped at three threads: two full-page
        # OCRs can occupy threads (one actually computing, one waiting
        # on the engine lock) while a click-crop still gets a slot.
        # Crops run at HighPriority so they jump ahead of queued
        # full-page OCR.  (The global pool previously let settle-OCR,
        # look-ahead OCR, warm-up and crops pile up unboundedly — on a
        # 2-core laptop every one of them slowed every other.)
        self._ocr_pool = QThreadPool(self)
        try:
            self._ocr_pool.setMaxThreadCount(3)
        except Exception:
            pass

        self._render_timer = QTimer(self)
        self._render_timer.setSingleShot(True)
        # ~60fps cap with a breather between rasterisations: a 0ms timer
        # let back-to-back page renders saturate the UI thread while
        # scrolling through photo pages.
        self._render_timer.setInterval(16)
        self._render_timer.timeout.connect(self._render_visible_step)
        self._search_timer = QTimer(self)
        self._search_timer.setSingleShot(True)
        self._search_timer.setInterval(0)
        self._search_timer.timeout.connect(self._search_step)

        root = QVBoxLayout(self)
        root.setContentsMargins(6, 6, 6, 6)
        root.setSpacing(6)

        header = QHBoxLayout()
        self._prev_btn = QPushButton("◀ قبلی")
        self._next_btn = QPushButton("بعدی ▶")
        self._page_spin = QSpinBox()
        self._page_spin.setMinimum(1)
        self._page_spin.setPrefix("صفحه ")
        self._page_spin.setMinimumWidth(126)
        self._page_label = QLabel("—")
        self._page_label.setMinimumWidth(86)
        self._zoom_out = QPushButton("−")
        self._zoom_in = QPushButton("+")
        self._zoom_label = QLabel("۱۱۵٪")
        self._zoom_label.setProperty("class", "zoomLabel")
        self._zoom_label.setObjectName("zoomLabel")
        self._zoom_label.setMinimumWidth(52)
        self._zoom_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._fit_btn = QPushButton("عرض صفحه")
        self._find_edit = QLineEdit()
        self._find_edit.setMinimumWidth(178)
        self._find_edit.setPlaceholderText("جست‌وجو در کتاب…")
        self._find_prev = QPushButton("▲")
        self._find_next = QPushButton("▼")
        for w in (self._prev_btn, self._next_btn, self._zoom_out, self._zoom_in,
                  self._fit_btn, self._find_prev, self._find_next):
            w.setObjectName("secondary")
            w.setProperty("class", "secondary")
            w.setStyleSheet("")
        # Two rows inside the floating bar card: paging/zoom on top,
        # full-width search below.  One row never fit the reader
        # column (the controls' minimum widths exceed it), which made
        # buttons overlap and clip at narrower window sizes.
        row1 = QHBoxLayout()
        row1.setSpacing(8)
        row1.addWidget(self._prev_btn)
        row1.addWidget(self._page_spin)
        row1.addWidget(self._page_label)
        row1.addWidget(self._next_btn)
        row1.addSpacing(10)
        row1.addWidget(self._zoom_out)
        row1.addWidget(self._zoom_label)
        row1.addWidget(self._zoom_in)
        row1.addWidget(self._fit_btn)
        row1.addStretch(1)
        row2 = QHBoxLayout()
        row2.setSpacing(8)
        _search_lbl = QLabel("جست‌وجو:")
        _search_lbl.setProperty("class", "fieldLabel")
        row2.addWidget(_search_lbl)
        row2.addWidget(self._find_edit, 1)
        row2.addWidget(self._find_prev)
        row2.addWidget(self._find_next)
        row3 = QHBoxLayout()
        row3.setSpacing(8)
        _tools_lbl = QLabel("نقاشی:")
        _tools_lbl.setProperty("class", "fieldLabel")
        row3.addWidget(_tools_lbl)
        self._tool_group = QButtonGroup(self)
        self._tool_group.setExclusive(True)
        self._tool_sel_btn = QPushButton("سلکت")
        self._tool_pen_btn = QPushButton("قلم")
        self._tool_text_btn = QPushButton("متن")
        self._tool_erase_btn = QPushButton("پاک‌کن")
        for _b, _mode in ((self._tool_sel_btn, "select"), (self._tool_pen_btn, "pen"),
                          (self._tool_text_btn, "text"), (self._tool_erase_btn, "eraser")):
            _b.setCheckable(True)
            _b.setObjectName("secondary")
            _b.setProperty("class", "secondary")
            _b.clicked.connect(lambda _c=False, m=_mode: self._set_tool(m))
            self._tool_group.addButton(_b)
            row3.addWidget(_b)
        self._tool_sel_btn.setChecked(True)
        self._pointer_btn = QPushButton("پوینتر خواندن")
        self._pointer_btn.setCheckable(True)
        self._pointer_btn.setObjectName("secondary")
        self._pointer_btn.setProperty("class", "secondary")
        self._pointer_btn.toggled.connect(self._set_pointer)
        row3.addWidget(self._pointer_btn)
        row3.addSpacing(8)
        self._export_btn = QPushButton("ذخیره در PDF")
        self._export_btn.setObjectName("secondary")
        self._export_btn.setProperty("class", "secondary")
        self._export_btn.clicked.connect(self._export_annotated_pdf)
        row3.addWidget(self._export_btn)
        row3.addStretch(1)
        header = QVBoxLayout()
        header.addLayout(row1)
        header.addLayout(row2)
        header.addLayout(row3)
        header.setContentsMargins(12, 8, 12, 8)
        header.setSpacing(8)
        # The whole control row lives on one floating card (``barCard``
        # in styles.py) so the reader chrome reads as one designed
        # surface instead of loose widgets on the window gradient.
        _bar = QFrame()
        _bar.setProperty("class", "barCard")
        _bar.setObjectName("barCard")
        _bar.setLayout(header)
        root.addWidget(_bar)

        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(False)
        self._scroll.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self._content = QWidget()
        self._content.setAcceptDrops(True)
        # Neutral grey around pages (like other PDF viewers) instead of the
        # platform default, which renders near-black on some Windows setups.
        self._content.setStyleSheet("background-color: #0c1626;")
        self._scroll.viewport().setStyleSheet("background-color: #0c1626;")
        self._scroll.viewport().installEventFilter(self)  # Ctrl+wheel zoom on margins
        # Pages are positioned manually (virtualised); no layout manager.
        self._scroll.setWidget(self._content)
        self._empty = QLabel(
            "کتابی باز نشده است.\n"
            "فایل PDF را همین‌جا رها کنید (Drag & Drop) یا با «باز کردن PDF» یک کتاب زبان را انتخاب کنید؛\n"
            "روی هر کلمه کلیک کنید تا درس همان‌جا باز شود.")
        self._empty.setProperty("class", "emptyState")
        self._empty.setObjectName("emptyState")
        self._empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._empty.setWordWrap(True)
        self._empty.setAcceptDrops(True)
        self._empty.setParent(self._content)
        self._empty.show()
        root.addWidget(self._scroll, 1)
        self.setAcceptDrops(True)

        self._prev_btn.clicked.connect(lambda: self.go_to_page(self._current_page - 1))
        self._next_btn.clicked.connect(lambda: self.go_to_page(self._current_page + 1))
        self._page_spin.valueChanged.connect(lambda v: self.go_to_page(v - 1))
        self._zoom_in.clicked.connect(lambda: self.set_zoom(self.zoom * 1.15))
        self._zoom_out.clicked.connect(lambda: self.set_zoom(self.zoom / 1.15))
        self._fit_btn.clicked.connect(self.fit_width)
        self._find_edit.returnPressed.connect(lambda: self.find_text(self._find_edit.text(), True))
        self._find_next.clicked.connect(lambda: self.find_text(self._find_edit.text(), True, advance=True))
        self._find_prev.clicked.connect(lambda: self.find_text(self._find_edit.text(), False, advance=True))
        self._scroll.verticalScrollBar().valueChanged.connect(self._on_scroll)
        self._set_header_enabled(False)
        self._place_empty()

    # -- helpers ---------------------------------------------------------------
    def _set_header_enabled(self, enabled: bool) -> None:
        for w in (self._prev_btn, self._next_btn, self._page_spin, self._zoom_out,
                  self._zoom_in, self._fit_btn, self._find_edit, self._find_prev, self._find_next):
            w.setEnabled(enabled)

    @property
    def current_page(self) -> int:
        return self._current_page

    @property
    def page_count(self) -> int:
        return self.book.page_count if self.book else 0

    def is_open(self) -> bool:
        return self.book is not None

    def current_page_text(self) -> str:
        return self.book.page_text(self._current_page) if self.book else ""

    def book_text(self, _page: int = 0) -> str:
        """Text provider for the tutor: current page plus neighbours."""
        if not self.book:
            return ""
        parts = []
        for p in range(max(0, self._current_page - 1), min(self.book.page_count, self._current_page + 2)):
            parts.append(self.book.page_text(p))
        return "\n".join(parts)

    @property
    def is_searching(self) -> bool:
        return self._scanning

    # -- geometry (virtualised page list) ---------------------------------------
    def _compute_offsets(self) -> None:
        self._offsets = []
        self._heights = []
        y = _MARGIN
        for _w, h in self._page_sizes:
            px_h = max(10, int(round(h * self.zoom)))
            self._offsets.append(y)
            self._heights.append(px_h)
            y += px_h + _SPACING
        self._total_height = (y - _SPACING + _MARGIN) if self._page_sizes else 0

    def _update_content_size(self) -> None:
        """Size the scroll content explicitly (widgetResizable is off)."""
        viewport_w = max(200, self._scroll.viewport().width())
        if self._page_sizes:
            widest = max(int(round(w * self.zoom)) for w, _h in self._page_sizes)
            width = max(widest + 2 * _MARGIN, viewport_w)
            height = max(self._total_height, 200)
        else:
            width, height = viewport_w, max(300, self._scroll.viewport().height())
        self._content.setFixedSize(int(width), int(height))

    def _place_empty(self) -> None:
        if self._page_sizes:
            return
        w = max(280, min(640, self._content.width() - 32))
        self._empty.setFixedSize(w, 150)
        self._empty.move(max(0, (self._content.width() - w) // 2),
                         max(0, (self._content.height() - 150) // 2))

    def _page_x(self, view: PdfPageView) -> int:
        return max(_MARGIN, (self._content.width() - view.width()) // 2)

    def _position_view(self, view: PdfPageView) -> None:
        if 0 <= view.page < len(self._offsets):
            view.move(self._page_x(view), self._offsets[view.page])

    def _reposition_views(self) -> None:
        for view in self._pages.values():
            self._position_view(view)

    def _page_y(self, page: int) -> int:
        return self._offsets[page] if 0 <= page < len(self._offsets) else 0

    def resizeEvent(self, event):  # noqa: N802
        super().resizeEvent(event)
        self._update_content_size()
        if self.book is not None:
            self._reposition_views()
            self._materialize()
            self._schedule_render()
        else:
            self._place_empty()

    # -- materialisation ---------------------------------------------------------
    def _visible_range(self) -> tuple[float, float]:
        bar = self._scroll.verticalScrollBar()
        top = float(bar.value())
        return top, top + float(max(1, self._scroll.viewport().height()))

    def _visible_pages(self) -> tuple[int, int]:
        n = len(self._offsets)
        if n == 0:
            return (0, -1)
        top, bottom = self._visible_range()
        if bottom <= top + 1 or self._scroll.viewport().height() <= 1:
            anchor = max(0, min(self._current_page, n - 1))
            return (anchor, anchor)
        lo = bisect.bisect_right(self._offsets, top) - 1
        hi = bisect.bisect_left(self._offsets, bottom) - 1
        lo = max(0, min(lo, n - 1))
        hi = max(lo, min(hi, n - 1))
        return (lo, hi)

    # -- drawing tools, reading pointer, annotations --------------------------
    def _set_tool(self, mode: str) -> None:
        self.tool_mode = mode or "select"
        for view in self._pages.values():
            view.set_tool_mode(self.tool_mode)

    def _set_pointer(self, on: bool) -> None:
        self.pointer_enabled = bool(on)
        for view in self._pages.values():
            view.pointer_enabled = self.pointer_enabled
            if not self.pointer_enabled:
                view._pointer_y = None
            view.update()

    def _book_key(self) -> str:
        return str(self.book.path) if self.book is not None else ""

    def _on_annotation_added(self, data: dict) -> None:
        page = int(data.get("page", 0))
        stored = dict(data)
        if self.annotation_store is not None and self.book is not None:
            try:
                stored["id"] = self.annotation_store.add_annotation(
                    self._book_key(), page, data)
            except Exception:
                pass
        view = self._pages.get(page)
        if view is not None:
            view.annotations = [*view.annotations, stored]
            view.update()

    def _on_annotation_removed(self, annotation_id: int) -> None:
        if self.annotation_store is not None:
            try:
                self.annotation_store.delete_annotation(annotation_id)
            except Exception:
                pass
        for view in self._pages.values():
            if any(a.get("id") == annotation_id for a in view.annotations):
                view.annotations = [a for a in view.annotations
                                    if a.get("id") != annotation_id]
                view.update()

    def _export_annotated_pdf(self) -> None:
        if self.book is None:
            self.notice.emit("کتابی باز نیست.")
            return
        if self.annotation_store is None:
            self.notice.emit("مخزن نقاشی‌ها در دسترس نیست.")
            return
        try:
            anns = self.annotation_store.list_annotations_for_book(self._book_key())
            grouped: dict[int, list[dict]] = {}
            for a in anns:
                grouped.setdefault(int(a.get("page", 0)), []).append(a)
            if not grouped:
                self.notice.emit("هنوز چیزی روی PDF نقاشی نکرده‌اید.")
                return
            from ..core.pdf_text import export_annotated_copy

            src = self.book.path
            out = src.with_name(src.stem + "_annotated.pdf")
            export_annotated_copy(str(src), grouped, str(out))
            self.notice.emit(f"نسخه‌ی نقاشی‌شده ذخیره شد: {out.name}")
        except Exception as exc:
            self.notice.emit(f"ذخیره در PDF ناموفق بود: {exc}")

    def _make_view(self, page: int) -> PdfPageView:
        view = PdfPageView(self.book, page, self.zoom, self._content)
        view.wordClicked.connect(self.wordSelected.emit)
        view.sentenceClicked.connect(self.sentenceSelected.emit)
        view.regionSelected.connect(self.regionSelected.emit)
        view.pdfDropped.connect(self.pdfDropped.emit)
        view.clickMissed.connect(self._on_click_missed)
        view.regionMissed.connect(self._on_region_missed)
        view.zoomRequested.connect(lambda f: self.set_zoom(self.zoom * f))
        view.hover_provider = self.hover_provider
        view.set_tool_mode(self.tool_mode)
        view.pointer_enabled = self.pointer_enabled
        view.annotationAdded.connect(self._on_annotation_added)
        view.annotationRemoved.connect(self._on_annotation_removed)
        if self.annotation_store is not None and self.book is not None:
            try:
                view.set_annotations(
                    self.annotation_store.list_annotations(self._book_key(), page))
            except Exception:
                view.set_annotations([])
        pending = self._pending_overlays.get(page)
        if pending:
            view.overlays = list(pending)
        cached = self._pixmap_cache.get(self._cache_key(page))
        if cached is not None:
            view.pixmap = cached
            self._pixmap_cache.move_to_end(self._cache_key(page))
        self._position_view(view)
        view.show()
        return view

    def _destroy_view(self, page: int) -> None:
        view = self._pages.pop(page, None)
        if view is None:
            return
        pix = view.pixmap
        view.setParent(None)
        view.deleteLater()
        if pix is not None and not pix.isNull():
            key = self._cache_key(page)
            self._pixmap_cache[key] = pix
            self._pixmap_cache.move_to_end(key)
            while len(self._pixmap_cache) > _PIXMAP_CACHE_SIZE:
                self._pixmap_cache.popitem(last=False)

    def _materialize(self) -> None:
        """Create views for pages near the viewport, drop the rest."""
        if self.book is None or not self._offsets:
            return
        vis_lo, vis_hi = self._visible_pages()
        lo = max(0, min(vis_lo - _BUFFER_PAGES, self._current_page))
        hi = min(len(self._offsets) - 1, max(vis_hi + _BUFFER_PAGES, self._current_page))
        for page in list(self._pages):
            if page < lo or page > hi:
                self._destroy_view(page)
        for page in range(lo, hi + 1):
            if page not in self._pages:
                self._pages[page] = self._make_view(page)
        # Track which unscanned pages matter right now (visible/current/
        # pending-click pages), but do NOT start OCR during the scroll
        # itself: fast flipping used to queue a burst of full-page OCRs
        # that saturated the CPU for minutes.  Scheduling is deferred to
        # the idle-settle handler (_prefetch_next_pages), which fires
        # 1.5s after scrolling stops.  Clicks still get the instant crop
        # path.  Mutate the wanted-set in place: queued workers hold a
        # reference to it and skip pages no longer wanted.
        self._ocr_wanted.clear()
        self._ocr_wanted.update(range(vis_lo, vis_hi + 1))
        self._ocr_wanted.add(self._current_page)
        if self._pending_click is not None:
            self._ocr_wanted.add(self._pending_click[0])
        if self._pending_region is not None:
            self._ocr_wanted.add(self._pending_region[0])
        self._arm_idle_prefetch()

    def page_view(self, page: int) -> PdfPageView | None:
        """Return the widget for a page, navigating to it if needed."""
        if self.book is None:
            return None
        page = max(0, min(int(page), self.page_count - 1))
        if page not in self._pages:
            self.go_to_page(page)
        return self._pages.get(page)

    def _cached_ocr(self, page: int):
        if self.ocr_store is None or self.book is None:
            return None
        try:
            path, size, mtime_ns = self.book.file_identity
            return self.ocr_store.get_ocr_words(path, page, size, mtime_ns)
        except Exception:
            return None

    def _arm_idle_prefetch(self) -> None:
        """(Re)start the idle timer: prefetch fires 2.5s after the last
        arming event (scroll settle / page change / OCR completion), and
        at most once per visited page (see _prefetch_next_pages)."""
        if self.book is None or self._ocr_pending:
            self._idle_timer.stop()
            return
        self._idle_timer.start()  # restart = debounce while scrolling

    def _prefetch_next_pages(self) -> None:
        """Idle-settle handler (fires 1.5s after the last scroll/click):
        OCR the currently wanted pages (visible/current), then prefetch
        ONE page ahead.  Scheduling the visible pages here instead of in
        _materialize means fast scrolling costs zero OCR; the anchor
        means at most one look-ahead round per visited page, so the
        reader can never again conveyor-OCR the whole book at 100% CPU
        while merely sitting open.  The anchor is set only when the
        look-ahead actually runs, so a round postponed by in-flight OCR
        still happens on the next settle."""
        if self.book is None or self._ocr_pending:
            return
        for page in sorted(self._ocr_wanted):
            self._schedule_ocr(page)
        if self._pending_click is not None or self._pending_region is not None:
            return  # user is mid-selection; don't launch look-ahead OCR now
        if self._prefetch_anchor == self._current_page:
            return
        self._prefetch_anchor = self._current_page
        nxt = self._current_page + 1
        if nxt < self.page_count:
            self._ocr_wanted.add(nxt)
            self._schedule_ocr(nxt)

    def set_reader_background(self, color: str) -> None:
        """Viewer chrome colour around pages (follows the app theme)."""
        self._content.setStyleSheet(f"background-color: {color};")
        self._scroll.viewport().setStyleSheet(f"background-color: {color};")

    def _refresh_page_label(self) -> None:
        if self.book is None or not self._page_sizes:
            self._page_label.setText("—")
            return
        text = f"از {self.book.page_count}"
        if self._current_page in self._ocr_pending:
            text += " • OCR…"
        self._page_label.setText(text)

    def _schedule_ocr(self, page: int) -> None:
        if self.book is None or page in self._ocr_pending:
            return
        try:
            # NOTE: partial (crop) words must NOT block full-page OCR.
            # ocr_words(page) is not None merely means *some* words are
            # installed (e.g. an earlier click-crop); only a completed
            # full-page pass (or DB cache, handled below) makes the page
            # done.  The old guard let one warm-up crop suppress the
            # full-page OCR of that page forever.
            if self.book.has_text_layer(page) or page in self._ocr_complete:
                return
        except Exception:
            return
        cached = self._cached_ocr(page)
        if cached is not None:
            if cached:
                self._on_ocr_done(page, cached)  # applies + replays pending click
            else:
                self.book.set_ocr_words(page, [])
            return
        if not ocr_module.is_available():
            return
        self._ocr_wanted.add(page)
        self._ocr_pending.add(page)
        self._idle_timer.stop()
        self._refresh_page_label()
        task = _OcrRunnable(self.book_path, page, self._ocr_signals, self._ocr_wanted)
        pool = self._ocr_pool
        urgent = (
            page == self._current_page
            or (self._pending_click is not None and self._pending_click[0] == page)
            or (self._pending_region is not None and self._pending_region[0] == page)
        )
        try:
            pool.start(task, QThreadPool.Priority.HighPriority if urgent
                       else QThreadPool.Priority.LowPriority)
        except Exception:
            try:
                pool.start(task)
            except Exception:
                self._ocr_pending.discard(page)

    def _on_ocr_done(self, page: int, words) -> None:
        self._ocr_pending.discard(page)
        self._refresh_page_label()
        if self.book is None:
            return
        if not words:
            # Transient failures (e.g. engine still warming up) get a
            # limited retry for pages the user is actually looking at.
            # The pending click/region SURVIVES a retry: clearing it
            # here (old behaviour) silently ate the user's click
            # whenever a transient failure preceded the successful
            # retry — the click vanished and nothing ever replayed it.
            retries = self._ocr_retries.get(page, 0)
            lo, hi = self._visible_pages()
            try:
                scanned = not self.book.has_text_layer(page)
            except Exception:
                scanned = False
            if retries < 2 and lo <= page <= hi and scanned:
                self._ocr_retries[page] = retries + 1
                self._schedule_ocr(page)
            else:
                if self._pending_click and self._pending_click[0] == page:
                    self._pending_click = None
                if self._pending_region and self._pending_region[0] == page:
                    self._pending_region = None
            if page == self._current_page:
                self._arm_idle_prefetch()
            return
        self._ocr_retries.pop(page, None)
        self._ocr_complete.add(page)
        self.book.set_ocr_words(page, words)
        if self.ocr_store is not None:
            try:
                path, size, mtime_ns = self.book.file_identity
                self.ocr_store.set_ocr_words(path, page, size, mtime_ns, words)
            except Exception:
                pass
        view = self._pages.get(page)
        if view is not None:
            view.update()
        if page == self._current_page:
            self.notice.emit(f"متن صفحه {page + 1} با OCR آماده شد؛ حالا روی کلمه‌ها کلیک کنید.")
        pending = self._pending_click
        if pending is not None and pending[0] == page:
            self._pending_click = None
            try:
                hit = self.book.word_at(page, (pending[1], pending[2]))
            except Exception:
                hit = None
            if hit is not None:
                if view is not None:
                    view.selection_rect_pt = hit.rect
                    view.update()
                self.wordSelected.emit(hit)
            else:
                # Full OCR finished but still no word at the click
                # point (misread there): tell the user instead of
                # silently dropping the click.
                self.notice.emit(
                    "کلمه‌ی کلیک‌شده با OCR پیدا نشد؛ دوباره کلیک کنید یا صفحه را بزرگ کنید.")
        pending_region = self._pending_region
        if pending_region is not None and pending_region[0] == page:
            self._pending_region = None
            rect = pending_region[1]
            try:
                text, hits = self.book.words_in_rect(page, rect)
            except Exception:
                text, hits = "", []
            if text:
                word_rects = [(float(h[0]), float(h[1]), float(h[2]), float(h[3])) for h in hits]
                self.regionSelected.emit(text, page, rect, word_rects)
            else:
                self.notice.emit(
                    "متنی در ناحیه‌ی انتخاب‌شده پیدا نشد؛ دوباره انتخاب کنید.")
        if page == self._current_page:
            self._arm_idle_prefetch()

    def _on_region_missed(self, page: int, rect: tuple) -> None:
        """A drag-selection over a page with no recognised words yet:
        fast-OCR just the dragged region and answer immediately; the
        full page is recognised in the background afterwards."""
        if self.book is None or page in self._ocr_complete:
            return
        try:
            if self.book.has_text_layer(page):
                return
        except Exception:
            return
        if not ocr_module.is_available():
            self.notice.emit(
                "این صفحه اسکن تصویری است و موتور OCR (rapidocr-onnxruntime) نصب نیست؛ "
                "توی پوشه‌ی برنامه install.bat را اجرا کنید یا این دستور را بزنید و برنامه "
                "را دوباره باز کنید: py -3.12 -m pip install -r requirements.txt")
            return
        self._pending_region = (page, tuple(rect))
        x0, y0, x1, y1 = (float(rect[0]), float(rect[1]), float(rect[2]), float(rect[3]))
        pw, ph = self.book.page_size_pt(page)
        crop = (max(0.0, x0 - 20.0), max(0.0, y0 - 20.0),
                min(pw, x1 + 20.0), min(ph, y1 + 20.0))
        self._schedule_crop_ocr(page, crop, "region", tuple(rect))
        # Full-page OCR is scheduled from _on_crop_done, after this crop.
        self.notice.emit("در حال تشخیص سریع ناحیه‌ی انتخاب‌شده…")

    def _on_click_missed(self, page: int, x_pt: float = 0.0, y_pt: float = 0.0) -> None:
        if self.book is None:
            return
        x, y = float(x_pt), float(y_pt)
        try:
            if self.book.word_at(page, (x, y)) is not None:
                return  # words arrived between the click and this handler
            if self.book.has_text_layer(page) or page in self._ocr_complete:
                return  # genuine margin click; nothing left to recognise
        except Exception:
            return
        if not ocr_module.is_available():
            self.notice.emit(
                "این صفحه اسکن تصویری است و موتور OCR (rapidocr-onnxruntime) نصب نیست؛ "
                "توی پوشه‌ی برنامه install.bat را اجرا کنید یا این دستور را بزنید و برنامه "
                "را دوباره باز کنید: py -3.12 -m pip install -r requirements.txt")
            return
        self._pending_click = (page, x, y)
        # Fast path first: OCR only the band around the click and answer
        # in well under a second; full-page OCR follows in the background.
        self._schedule_crop_ocr(page, self._click_crop_rect(page, x, y), "click", (x, y))
        # Full-page OCR is scheduled from _on_crop_done, after this crop.
        self.notice.emit("در حال تشخیص سریع کلمه‌ی کلیک‌شده…")

    def _click_crop_rect(self, page: int, x: float, y: float) -> tuple:
        # Detector cost grows with image area and the clicked word is by
        # definition centred near (x, y), so a tight band around the click
        # (±170pt ≈ 800px at 170dpi) is much cheaper than a full-width
        # strip -- while still covering the whole clicked word plus
        # neighbours for context.  A miss falls back to full-page replay.
        pw, ph = self.book.page_size_pt(page)
        return (max(0.0, x - 170.0), max(0.0, y - 34.0),
                min(pw, x + 170.0), min(ph, y + 34.0))

    def _schedule_crop_ocr(self, page: int, rect_pt, kind: str, payload) -> None:
        if self.book is None or not self.book_path:
            return
        task = _CropRunnable(self.book_path, page, rect_pt, kind, payload,
                             self._ocr_signals, self._ocr_generation)
        pool = self._ocr_pool
        try:
            pool.start(task, QThreadPool.Priority.HighPriority)
        except Exception:
            try:
                pool.start(task)
            except Exception:
                pass

    def _schedule_full_ocr_soon(self, page: int) -> None:
        """Schedule the full-page OCR shortly after a crop-fast-path job,
        so both don't contend for the CPU in the same instant."""
        path = self.book_path
        generation = self._ocr_generation

        def _fire() -> None:
            if (self.book is None or self.book_path != path
                    or generation != self._ocr_generation):
                return
            self._schedule_ocr(page)

        # Give the crop job a head start on the CPU; on few-core machines
        # two detector passes at once mostly contend.  If the crop misses,
        # the full page simply starts a little later.
        QTimer.singleShot(800, _fire)

    def _merge_page_words(self, page: int, new_words) -> list:
        """Union freshly OCR'd crop words into the page's (possibly
        partial) word list.  New crop words win where they overlap
        previously installed partial words; coverage elsewhere is kept.
        In-memory only — partial coverage is never persisted as a
        whole page (full-page OCR overwrites via _on_ocr_done)."""
        try:
            existing = self.book.ocr_words(page) or []
        except Exception:
            existing = []
        fresh = list(new_words or [])
        if not existing:
            return fresh
        kept = []
        for w in existing:
            try:
                wx0, wy0, wx1, wy1 = float(w[0]), float(w[1]), float(w[2]), float(w[3])
            except Exception:
                continue
            overlaps = False
            for n in fresh:
                try:
                    if not (wx1 < float(n[0]) - 2.0 or float(n[2]) + 2.0 < wx0
                            or wy1 < float(n[1]) - 2.0 or float(n[3]) + 2.0 < wy0):
                        overlaps = True
                        break
                except Exception:
                    continue
            if not overlaps:
                kept.append(w)
        return kept + fresh

    def _on_crop_done(self, page: int, words, kind: str, payload, generation: int) -> None:
        if generation != self._ocr_generation or self.book is None:
            return
        if not (0 <= page < self.page_count):
            return
        installed = False
        if words and page not in self._ocr_complete:
            try:
                # Merge into any partial coverage already installed by
                # earlier crops.  (Discarding the new crop whenever the
                # page already had *some* words made every click below
                # the first crop's band hang until full-page OCR — the
                # reported "selection does nothing / is very slow" bug.)
                # In-memory only: partial coverage must never be
                # persisted as if it were the whole page.
                self.book.set_ocr_words(
                    page, self._merge_page_words(page, words))
                installed = True
            except Exception:
                installed = False
        view = self._pages.get(page)
        if installed and view is not None:
            view.update()
        if kind == "click" and self._pending_click is not None and self._pending_click[0] == page:
            _, x, y = self._pending_click
            hit = None
            try:
                hit = self.book.word_at(page, (x, y))
            except Exception:
                hit = None
            if hit is not None:
                self._pending_click = None
                if view is not None:
                    view.selection_rect_pt = hit.rect
                    view.update()
                self.wordSelected.emit(hit)
            # No hit: keep the pending click; full-page OCR replays it.
        elif kind == "region" and self._pending_region is not None and self._pending_region[0] == page:
            rect = self._pending_region[1]
            text, hits = "", []
            try:
                text, hits = self.book.words_in_rect(page, rect)
            except Exception:
                text, hits = "", []
            if text:
                self._pending_region = None
                word_rects = [(float(h[0]), float(h[1]), float(h[2]), float(h[3])) for h in hits]
                self.regionSelected.emit(text, page, rect, word_rects)
            # Empty: keep the pending region; full-page OCR replays it.
        if kind in ("click", "region"):
            # The fast crop answered (or missed/failed); complete the
            # page in the background shortly after, without contending
            # with this crop for the CPU in the same instant.  _on_ocr_done
            # replays any still-pending click/region when it lands.
            self._schedule_full_ocr_soon(page)
        if page == self._current_page:
            self._arm_idle_prefetch()

    def _warm_ocr_engine(self) -> None:
        """Pre-create the OCR engine in the background for scanned books,
        so the first click doesn't pay the model-load latency."""
        if self.book is None or not ocr_module.is_available():
            return
        try:
            scanned = any(not self.book.has_text_layer(p)
                          for p in range(min(3, self.book.page_count)))
        except Exception:
            return
        if not scanned:
            return
        # Tiny warm-up inference only.  (A full-width top-band crop used
        # to run here too: measured ~2 CPU-seconds at every book open,
        # and the partial words it installed then suppressed the real
        # full-page OCR and discarded later click-crops — see the
        # guards in _schedule_ocr/_on_crop_done.)
        try:
            self._ocr_pool.start(
                _WarmRunnable(), QThreadPool.Priority.LowPriority)
        except Exception:
            pass

    # -- open / close -------------------------------------------------------------
    def open_book(self, book_or_path, start_page: int = 0, zoom: float | None = None) -> bool:
        self.close_book()
        if isinstance(book_or_path, PdfBook):
            self.book = book_or_path
            self.book_path = str(book_or_path.path)
        else:
            self.book_path = str(Path(book_or_path))
            self.book = PdfBook(self.book_path)
        if zoom is not None:
            self.zoom = float(zoom)
        # Page sizes are cheap (no rendering); everything else is virtual.
        self._page_sizes = [self.book.page_size_pt(i) for i in range(self.book.page_count)]
        self._compute_offsets()
        self._reset_search("")
        self._pending_overlays.clear()
        self._pixmap_cache.clear()
        self._ocr_complete.clear()
        self._prefetch_anchor = -1
        self._announced_page = -1
        self._current_page = max(0, min(int(start_page or 0), max(0, self.book.page_count - 1)))
        self._empty.hide()
        self._page_spin.setMaximum(max(1, self.book.page_count))
        self._refresh_page_label()
        self._set_header_enabled(True)
        self._update_zoom_label()
        self._update_content_size()
        self.go_to_page(self._current_page)
        self._warm_ocr_engine()
        return True

    def close_book(self) -> None:
        self._render_timer.stop()
        self._search_timer.stop()
        self._idle_timer.stop()
        self._scanning = False
        self._ocr_generation += 1
        self._ocr_pending.clear()
        self._ocr_complete.clear()
        self._prefetch_anchor = -1
        self._ocr_retries.clear()
        self._pending_click = None
        self._pending_region = None
        for page in list(self._pages):
            self._destroy_view(page)
        self._pages.clear()
        self._pixmap_cache.clear()
        self._pending_overlays.clear()
        self._page_sizes = []
        self._offsets = []
        self._heights = []
        self._total_height = 0
        self._reset_search("")
        self._current_page = 0
        self._announced_page = -1
        self.book = None
        self.book_path = ""
        self._update_content_size()
        self._empty.show()
        self._place_empty()
        self._set_header_enabled(False)
        self._page_label.setText("—")

    # -- rendering ------------------------------------------------------------------
    def _zoom_bucket(self) -> int:
        return int(round(self.zoom * 100))

    def _cache_key(self, page: int) -> tuple[int, int, int]:
        return (page, self._zoom_bucket(), 100)

    def _render(self, view: PdfPageView) -> None:
        if self.book is None:
            return
        key = self._cache_key(view.page)
        cached = self._pixmap_cache.get(key)
        if cached is not None:
            view.set_pixmap(cached)
            self._pixmap_cache.move_to_end(key)
            return
        if view.pixmap is not None:
            return
        dpr = view.devicePixelRatioF() or 1.0
        zoom_render = self.zoom * max(1.0, min(2.0, dpr))
        try:
            width, height, channels, stride, data = self.book.render_rgb(
                view.page, zoom_render, max_dim=2000)
        except Exception:
            return
        if width <= 0 or height <= 0 or not data:
            return
        fmt = {1: QImage.Format.Format_Grayscale8,
               3: QImage.Format.Format_RGB888,
               4: QImage.Format.Format_RGBA8888}.get(channels)
        if fmt is None:
            return
        image = QImage(data, width, height, stride, fmt)
        if image.isNull():
            return
        # QPixmap.fromImage copies the pixels itself; an extra image.copy()
        # here would memcpy the whole page buffer a second time for nothing.
        pix = QPixmap.fromImage(image)
        self._pixmap_cache[key] = pix
        self._pixmap_cache.move_to_end(key)
        while len(self._pixmap_cache) > _PIXMAP_CACHE_SIZE:
            self._pixmap_cache.popitem(last=False)
        view.set_pixmap(pix)

    def _schedule_render(self) -> None:
        if not self._render_timer.isActive():
            self._render_timer.start()

    def _render_visible_step(self) -> None:
        """Rasterise at most one unrendered *visible* page per tick.

        Buffer pages outside the viewport are intentionally skipped while
        scrolling: rasterising big scanned/photo pages off-screen was a
        major source of scroll/selection lag.  One page per tick halves
        the worst-case UI block on slow machines (ticks are back-to-back
        when idle, so filling the viewport is still effectively instant)."""
        if self.book is None or not self._pages:
            return
        lo, hi = self._visible_pages()
        pending = [
            v for v in self._pages.values()
            if v.pixmap is None and (lo <= v.page <= hi or v.page == self._current_page)
        ]
        if not pending:
            return
        pending.sort(key=lambda v: (0 if v.page == self._current_page else 1, abs(v.page - self._current_page)))
        self._render(pending[0])
        if len(pending) > 1:
            self._schedule_render()

    def _on_scroll(self, _value: int = 0) -> None:
        if not self._offsets:
            return
        top, bottom = self._visible_range()
        center = (top + bottom) / 2.0
        idx = bisect.bisect_right(self._offsets, center) - 1
        page = max(0, min(idx, len(self._offsets) - 1))
        self._set_current(page, announce=True)
        self._materialize()
        self._schedule_render()

    def _set_current(self, page: int, announce: bool = True) -> None:
        page = max(0, min(page, self.page_count - 1)) if self.page_count else 0
        if page != self._current_page:
            self._current_page = page
            self._refresh_page_label()
            self._arm_idle_prefetch()
            if self._page_spin.value() != page + 1:
                self._page_spin.blockSignals(True)
                self._page_spin.setValue(page + 1)
                self._page_spin.blockSignals(False)
        if announce and page != self._announced_page:
            # Emit only on real page changes: _on_scroll fires on every
            # scrollbar tick, and emitting each time made the main window
            # write to SQLite continuously while scrolling.
            self._announced_page = page
            self.currentPageChanged.emit(page)

    # -- navigation -------------------------------------------------------------------
    def go_to_page(self, page: int) -> None:
        if self.book is None or self.page_count == 0:
            return
        page = max(0, min(int(page), self.page_count - 1))
        bar = self._scroll.verticalScrollBar()
        bar.setValue(max(0, self._page_y(page) - 16))
        self._set_current(page)
        self._materialize()
        self._schedule_render()

    def eventFilter(self, obj, event):  # noqa: N802 (Qt naming)
        # Ctrl+wheel over the scroll viewport margins zooms too (page
        # views handle Ctrl+wheel over the page via zoomRequested).
        if (obj is self._scroll.viewport() and event.type() == QEvent.Type.Wheel
                and event.modifiers() & Qt.KeyboardModifier.ControlModifier):
            delta = event.angleDelta().y()
            if delta:
                self.set_zoom(self.zoom * (1.15 if delta > 0 else 1 / 1.15))
            return True
        return super().eventFilter(obj, event)

    def set_zoom(self, zoom: float) -> None:
        zoom = max(0.5, min(3.0, float(zoom)))
        if abs(zoom - self.zoom) < 1e-6 and self._offsets:
            return
        old_page_y_ratio = 0.0
        if self._offsets and 0 <= self._current_page < len(self._offsets):
            bar = self._scroll.verticalScrollBar()
            denom = max(1.0, float(self._heights[self._current_page]))
            old_page_y_ratio = (bar.value() - self._offsets[self._current_page]) / denom
        self.zoom = zoom
        self._update_zoom_label()
        self._compute_offsets()
        self._pixmap_cache.clear()
        for view in self._pages.values():
            view.apply_zoom(zoom)
            view.set_pixmap(None)
        self._update_content_size()
        self._reposition_views()
        if self._offsets and 0 <= self._current_page < len(self._heights):
            y = self._offsets[self._current_page] + int(old_page_y_ratio * self._heights[self._current_page])
            self._scroll.verticalScrollBar().setValue(max(0, y - 16))
        self._on_scroll()
        self.zoomChanged.emit(zoom)

    def fit_width(self) -> None:
        if not self._page_sizes or self.book is None:
            return
        width_pt, _ = self._page_sizes[self._current_page]
        available = max(200, self._scroll.viewport().width() - 48)
        self.set_zoom(available / max(1.0, width_pt))

    def _update_zoom_label(self) -> None:
        self._zoom_label.setText(f"{int(round(self.zoom * 100))}٪")

    # -- overlays ------------------------------------------------------------------------
    def set_overlays(self, page: int, rects: list[tuple]) -> None:
        rects = list(rects or [])
        if rects:
            self._pending_overlays[page] = rects
        else:
            self._pending_overlays.pop(page, None)
        view = self._pages.get(page)
        if view is not None:
            view.set_overlays(rects)

    def highlight_text_on_page(self, page: int, text: str) -> None:
        if self.book is None or not (0 <= page < self.page_count):
            return
        wanted = [w.lower() for w in normalize_text(text).replace(".", " ").replace(",", " ").split() if w]
        rects = []
        for w in self.book.page_words(page):
            if str(w[4]).lower() in wanted:
                rects.append((float(w[0]), float(w[1]), float(w[2]), float(w[3])))
        self.set_overlays(page, rects)

    # -- incremental search -----------------------------------------------------------------
    def _reset_search(self, query: str) -> None:
        self._query = query
        self._matches = []
        self._match_index = -1
        self._scan_page = 0
        self._scanning = False
        self._pending_steps = 0
        self._search_timer.stop()

    def find_text(self, query: str, forward: bool = True, advance: bool = False) -> bool:
        """Find text; scans the book incrementally in the background.

        Returns True when a match is already available and current.
        Repeated calls while scanning queue navigation steps, applied as
        soon as matching pages have been scanned.
        """
        if self.book is None or self.page_count == 0:
            return False
        query = normalize_text(query).strip()
        if not query:
            self._reset_search("")
            return False
        if query != self._query:
            self._reset_search(query)
            self._scanning = True
            self._pending_steps = 1 if forward else -1
            self._search_step()  # bounded first slice: instant nearby hits
            return self._match_index >= 0
        if advance:
            self._pending_steps += 1 if forward else -1
        elif self._match_index < 0 and self._pending_steps == 0:
            self._pending_steps = 1 if forward else -1
        if self._scanning:
            if not self._search_timer.isActive():
                self._search_timer.start()
            self._apply_pending_steps()
        else:
            self._apply_pending_steps()
        return self._match_index >= 0

    def _apply_pending_steps(self) -> None:
        # Drain the queued steps toward zero. (An earlier version did
        # ``-= 1`` in the backward loop too, sending the counter to
        # -2, -3, ... forever: pressing "previous match" froze the UI.)
        # Steps that cannot be applied yet because the scan is still
        # running are restored for the next _search_step tick.
        applied = False
        steps = self._pending_steps
        self._pending_steps = 0
        while steps > 0:
            if not self._matches:
                break
            nxt = self._match_index + 1
            if nxt < len(self._matches):
                self._match_index = nxt
            elif self._scanning:
                break  # more matches may still appear further in the book
            else:
                self._match_index = 0
            steps -= 1
            applied = True
        while steps < 0:
            if not self._matches:
                break
            prv = self._match_index - 1
            if prv >= 0:
                self._match_index = prv
            elif self._scanning:
                break
            else:
                self._match_index = len(self._matches) - 1
            steps += 1
            applied = True
        if steps:
            self._pending_steps = steps
        if applied and 0 <= self._match_index < len(self._matches):
            self._navigate_to_match()

    def _navigate_to_match(self) -> None:
        if self.book is None or not (0 <= self._match_index < len(self._matches)):
            return
        page, idx = self._matches[self._match_index]
        self.go_to_page(page)
        sentence = sentence_around(self.book.page_text(page), idx)
        self.searchHit.emit(sentence, page)

    def _search_step(self) -> None:
        if not self._scanning or self.book is None or not self._query:
            return
        q = self._query.lower()
        total = self.book.page_count
        deadline = time.perf_counter() + _SEARCH_TICK_SECONDS
        while self._scan_page < total and time.perf_counter() < deadline:
            page = self._scan_page
            hay = self.book.page_text(page).lower()
            start = 0
            while True:
                idx = hay.find(q, start)
                if idx < 0:
                    break
                self._matches.append((page, idx))
                start = idx + max(1, len(q))
            self._scan_page += 1
        self.searchProgress.emit(self._scan_page, total, len(self._matches))
        self._apply_pending_steps()
        if self._scan_page >= total:
            self._scanning = False
            self.searchProgress.emit(total, total, len(self._matches))
            self._apply_pending_steps()
        elif not self._search_timer.isActive():
            self._search_timer.start()

    # -- drag & drop --------------------------------------------------------------------------
    def dragEnterEvent(self, event):  # noqa: N802
        if pdf_paths_from_mime(event.mimeData()):
            event.acceptProposedAction()
            self._scroll.setStyleSheet("QScrollArea { border: 3px dashed #14b8a6; }")
        else:
            event.ignore()

    def dragMoveEvent(self, event):  # noqa: N802
        if pdf_paths_from_mime(event.mimeData()):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragLeaveEvent(self, event):  # noqa: N802
        self._scroll.setStyleSheet("")
        super().dragLeaveEvent(event)

    def dropEvent(self, event):  # noqa: N802
        self._scroll.setStyleSheet("")
        paths = pdf_paths_from_mime(event.mimeData())
        if paths:
            event.acceptProposedAction()
            self.pdfDropped.emit(paths[0])
        else:
            event.ignore()

    def keyPressEvent(self, event):  # noqa: N802
        key = event.key()
        if key in (Qt.Key.Key_PageDown, Qt.Key.Key_Down):
            self.go_to_page(self._current_page + 1)
        elif key in (Qt.Key.Key_PageUp, Qt.Key.Key_Up):
            self.go_to_page(self._current_page - 1)
        elif key in (Qt.Key.Key_Plus, Qt.Key.Key_Equal):
            self.set_zoom(self.zoom * 1.15)
        elif key == Qt.Key.Key_Minus:
            self.set_zoom(self.zoom / 1.15)
        else:
            super().keyPressEvent(event)
