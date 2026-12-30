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

from PySide6.QtCore import QObject, QPointF, QRectF, QRunnable, QThreadPool, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QHBoxLayout,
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
_PIXMAP_CACHE_SIZE = 10    # bounded LRU of rendered pages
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


class PdfPageView(QWidget):
    wordClicked = Signal(object)          # WordHit
    sentenceClicked = Signal(object)      # WordHit with .sentence filled
    regionSelected = Signal(str, int, tuple, list)  # text, page, rect_pt, word rects
    pdfDropped = Signal(str)
    clickMissed = Signal(int, float, float)  # page + PDF point with no word (scanned page?)
    regionMissed = Signal(int, tuple)        # page + PDF rect dragged over a scanned page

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
        self.hover_provider = None  # callable(word) -> tooltip text | ""
        self._hover_word = ""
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

    # -- painting -------------------------------------------------------------
    def paintEvent(self, event) -> None:  # noqa: N802 (Qt naming)
        painter = QPainter(self)
        painter.fillRect(self.rect(), QColor("#ffffff"))
        if self.pixmap is not None and not self.pixmap.isNull():
            painter.drawPixmap(self.rect(), self.pixmap)
        else:
            painter.setPen(QColor("#8a97a3"))
            painter.drawText(self.rect(), Qt.AlignmentFlag.AlignCenter, f"صفحه {self.page + 1}")
        # saved highlights / current selection
        painter.setPen(QPen(QColor("#e67e22"), 1.2))
        painter.setBrush(QColor(255, 213, 79, 80))
        for rect in self.overlays:
            painter.drawRect(self._to_display(rect))
        if self.selection_rect_pt is not None:
            painter.setBrush(QColor(45, 212, 191, 70))
            painter.setPen(QPen(QColor("#0f766e"), 1.5))
            painter.drawRect(self._to_display(self.selection_rect_pt))
        painter.end()

    # -- mouse ------------------------------------------------------------------
    def mousePressEvent(self, event):  # noqa: N802
        if event.button() == Qt.MouseButton.LeftButton:
            self._press = event.position()
            self.setFocus()

    def mouseMoveEvent(self, event):  # noqa: N802
        """Hover preview: show the word's meaning next to the cursor
        (throttled; instant feedback without a click)."""
        if self.hover_provider is None or event.buttons() != Qt.MouseButton.NoButton:
            return
        now = time.monotonic()
        if now - self._last_hover < 0.08:
            return
        self._last_hover = now
        try:
            hit = self.book.word_at(self.page, self.to_pdf(event.position()))
        except Exception:
            hit = None
        word = hit.word.strip(".,;:!?()") if hit is not None else ""
        self._hover_word = word
        if word:
            try:
                text = self.hover_provider(word)
            except Exception:
                text = ""
            if text:
                QToolTip.showText(event.globalPosition().toPoint(), text, self)
                return
        QToolTip.hideText()

    def mouseReleaseEvent(self, event):  # noqa: N802
        if event.button() != Qt.MouseButton.LeftButton or self._press is None:
            return
        start, end = self._press, event.position()
        self._press = None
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
        self._ocr_retries: dict[int, int] = {}
        self.ocr_store = None  # optional DB-backed OCR cache (set by MainWindow)
        self.hover_provider = None  # callable(word) -> tooltip text (set by MainWindow)
        self._idle_timer = QTimer(self)
        self._idle_timer.setSingleShot(True)
        self._idle_timer.setInterval(2500)
        self._idle_timer.timeout.connect(self._prefetch_next_pages)
        self._ocr_wanted: set[int] = set()
        self._pending_click: tuple[int, float, float] | None = None
        self._pending_region: tuple[int, tuple] | None = None
        self._ocr_signals = _OcrSignals(self)
        self._ocr_signals.done.connect(self._on_ocr_done)

        self._render_timer = QTimer(self)
        self._render_timer.setSingleShot(True)
        self._render_timer.setInterval(0)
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
        self._page_label = QLabel("—")
        self._zoom_out = QPushButton("−")
        self._zoom_in = QPushButton("+")
        self._zoom_label = QLabel("۱۱۵٪")
        self._fit_btn = QPushButton("عرض صفحه")
        self._find_edit = QLineEdit()
        self._find_edit.setPlaceholderText("جست‌وجو در کتاب…")
        self._find_prev = QPushButton("▲")
        self._find_next = QPushButton("▼")
        for w in (self._prev_btn, self._next_btn, self._zoom_out, self._zoom_in, self._fit_btn):
            w.setObjectName("secondary")
            w.setProperty("class", "secondary")
            w.setStyleSheet("")
        header.addWidget(self._prev_btn)
        header.addWidget(self._page_spin)
        header.addWidget(self._page_label)
        header.addWidget(self._next_btn)
        header.addSpacing(10)
        header.addWidget(self._zoom_out)
        header.addWidget(self._zoom_label)
        header.addWidget(self._zoom_in)
        header.addWidget(self._fit_btn)
        header.addStretch(1)
        header.addWidget(QLabel("جست‌وجو:"))
        header.addWidget(self._find_edit)
        header.addWidget(self._find_prev)
        header.addWidget(self._find_next)
        root.addLayout(header)

        self._scroll = QScrollArea()
        self._scroll.setWidgetResizable(False)
        self._scroll.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self._content = QWidget()
        self._content.setAcceptDrops(True)
        # Neutral grey around pages (like other PDF viewers) instead of the
        # platform default, which renders near-black on some Windows setups.
        self._content.setStyleSheet("background-color: #5a5e63;")
        self._scroll.viewport().setStyleSheet("background-color: #5a5e63;")
        # Pages are positioned manually (virtualised); no layout manager.
        self._scroll.setWidget(self._content)
        self._empty = QLabel(
            "کتابی باز نشده است.\n"
            "فایل PDF را همین‌جا رها کنید (Drag & Drop) یا با «باز کردن PDF» یک کتاب زبان را انتخاب کنید؛\n"
            "روی هر کلمه کلیک کنید تا درس همان‌جا باز شود.")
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

    def _make_view(self, page: int) -> PdfPageView:
        view = PdfPageView(self.book, page, self.zoom, self._content)
        view.wordClicked.connect(self.wordSelected.emit)
        view.sentenceClicked.connect(self.sentenceSelected.emit)
        view.regionSelected.connect(self.regionSelected.emit)
        view.pdfDropped.connect(self.pdfDropped.emit)
        view.clickMissed.connect(self._on_click_missed)
        view.regionMissed.connect(self._on_region_missed)
        view.hover_provider = self.hover_provider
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
        # Pre-recognise scanned pages that are (about to be) on screen so
        # the first click on them is instant.  The wanted-set tells queued
        # OCR workers to skip pages the user has already scrolled past.
        # Mutate in place: queued workers hold a reference to this set.
        self._ocr_wanted.clear()
        self._ocr_wanted.update(range(vis_lo, vis_hi + 1))
        self._ocr_wanted.add(self._current_page)
        if self._pending_click is not None:
            self._ocr_wanted.add(self._pending_click[0])
        if self._pending_region is not None:
            self._ocr_wanted.add(self._pending_region[0])
        for page in range(vis_lo, vis_hi + 1):
            self._schedule_ocr(page)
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
        """When the reader is idle (no OCR in flight), pre-recognise the
        next pages in the background so turning the page feels instant.
        Any scroll re-arms/cancels this via the wanted-set much like
        visible-page OCR, so fast flipping never builds a backlog."""
        if self.book is None or self._ocr_pending:
            self._idle_timer.stop()
            return
        if not self._idle_timer.isActive():
            self._idle_timer.start()

    def _prefetch_next_pages(self) -> None:
        if self.book is None or self._ocr_pending:
            return
        for page in (self._current_page + 1, self._current_page + 2):
            if 0 <= page < self.page_count:
                self._ocr_wanted.add(page)
                self._schedule_ocr(page)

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
            if self.book.has_text_layer(page) or self.book.ocr_words(page) is not None:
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
        pool = QThreadPool.globalInstance()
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
            if self._pending_click and self._pending_click[0] == page:
                self._pending_click = None
            if self._pending_region and self._pending_region[0] == page:
                self._pending_region = None
            # Transient failures (e.g. engine still warming up) get a
            # limited retry for pages the user is actually looking at.
            retries = self._ocr_retries.get(page, 0)
            lo, hi = self._visible_pages()
            if retries < 2 and lo <= page <= hi and not self.book.has_text_layer(page):
                self._ocr_retries[page] = retries + 1
                self._schedule_ocr(page)
            self._arm_idle_prefetch()
            return
        self._ocr_retries.pop(page, None)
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
        self._arm_idle_prefetch()

    def _on_region_missed(self, page: int, rect: tuple) -> None:
        """A drag-selection over a page with no recognised words yet:
        remember the rectangle and replay it once OCR finishes."""
        if self.book is None or self.book.ocr_words(page) is not None:
            return
        if ocr_module.is_available():
            self._pending_region = (page, tuple(rect))
            already = page in self._ocr_pending
            self._schedule_ocr(page)
            if not already:
                self.notice.emit(
                    "این صفحه اسکن تصویری است؛ در حال تشخیص متن (OCR)… "
                    "بعد از آماده‌شدن، انتخاب ناحیه‌ی شما اعمال می‌شود.")
        else:
            self.notice.emit(
                "این صفحه اسکن تصویری است و لایه‌ی متن ندارد. برای فعال‌شدن انتخاب متن "
                "یک‌بار این دستور را اجرا کنید و برنامه را دوباره باز کنید: "
                "py -m pip install rapidocr-onnxruntime")

    def _on_click_missed(self, page: int, x_pt: float = 0.0, y_pt: float = 0.0) -> None:
        if self.book is None:
            return
        try:
            has_words = bool(self.book.page_words(page))
        except Exception:
            has_words = True
        if has_words or self.book.ocr_words(page) is not None:
            return
        if ocr_module.is_available():
            self._pending_click = (page, float(x_pt), float(y_pt))
            already = page in self._ocr_pending
            self._schedule_ocr(page)
            if not already:
                self.notice.emit(
                    "این صفحه اسکن تصویری است؛ در حال تشخیص متن (OCR)… "
                    "بعد از آماده‌شدن، کلیک شما خودکار اعمال می‌شود.")
        else:
            self.notice.emit(
                "این صفحه اسکن تصویری است و لایه‌ی متن ندارد. برای فعال‌شدن کلیک روی کلمه‌ها "
                "یک‌بار این دستور را اجرا کنید و برنامه را دوباره باز کنید: "
                "py -m pip install rapidocr-onnxruntime")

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
        self._announced_page = -1
        self._current_page = max(0, min(int(start_page or 0), max(0, self.book.page_count - 1)))
        self._empty.hide()
        self._page_spin.setMaximum(max(1, self.book.page_count))
        self._refresh_page_label()
        self._set_header_enabled(True)
        self._update_zoom_label()
        self._update_content_size()
        self.go_to_page(self._current_page)
        return True

    def close_book(self) -> None:
        self._render_timer.stop()
        self._search_timer.stop()
        self._idle_timer.stop()
        self._scanning = False
        self._ocr_pending.clear()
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
            width, height, channels, stride, data = self.book.render_rgb(view.page, zoom_render)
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
        applied = False
        while self._pending_steps > 0:
            if not self._matches:
                break
            nxt = self._match_index + 1
            if nxt < len(self._matches):
                self._match_index = nxt
            elif self._scanning:
                break  # more matches may still appear further in the book
            else:
                self._match_index = 0
            self._pending_steps -= 1
            applied = True
        while self._pending_steps < 0:
            if not self._matches:
                break
            prv = self._match_index - 1
            if prv >= 0:
                self._match_index = prv
            elif self._scanning:
                break
            else:
                self._match_index = len(self._matches) - 1
            self._pending_steps -= 1
            applied = True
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
            self._scroll.setStyleSheet("QScrollArea { border: 2px dashed #0f766e; }")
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
