"""Custom PDF page reader built on PyMuPDF rendering.

Pages are rendered to images, so click coordinates map exactly to PDF
points: a click picks the word under the cursor, a double-click picks its
sentence and dragging selects every word inside the rectangle.  Rendering is
lazy — only pages near the viewport are rasterised.
"""
from __future__ import annotations

import math
from pathlib import Path

from PySide6.QtCore import QPointF, QRectF, Qt, QTimer, Signal
from PySide6.QtGui import QColor, QImage, QPainter, QPen, QPixmap
from PySide6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from ..core.pdf_text import PdfBook
from ..core.text_utils import normalize_text, sentence_around


class PdfPageView(QWidget):
    wordClicked = Signal(object)          # WordHit
    sentenceClicked = Signal(object)      # WordHit with .sentence filled
    regionSelected = Signal(str, int, tuple, list)  # text, page, rect_pt, word rects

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
        self.setMinimumSize(10, 10)
        self.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        self.setCursor(Qt.CursorShape.CrossCursor)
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

    def mouseReleaseEvent(self, event):  # noqa: N802
        if event.button() != Qt.MouseButton.LeftButton or self._press is None:
            return
        start, end = self._press, event.position()
        self._press = None
        dist = math.hypot(end.x() - start.x(), end.y() - start.y())
        if dist < 5:
            hit = self.book.word_at(self.page, self.to_pdf(end))
            if hit is not None:
                self.selection_rect_pt = hit.rect
                self.update()
                self.wordClicked.emit(hit)
            return
        p0, p1 = self.to_pdf(start), self.to_pdf(end)
        rect = (min(p0[0], p1[0]), min(p0[1], p1[1]), max(p0[0], p1[0]), max(p0[1], p1[1]))
        text, hits = self.book.words_in_rect(self.page, rect)
        word_rects = [(float(h[0]), float(h[1]), float(h[2]), float(h[3])) for h in hits]
        self.selection_rect_pt = rect
        self.update()
        if text:
            self.regionSelected.emit(text, self.page, rect, word_rects)

    def mouseDoubleClickEvent(self, event):  # noqa: N802
        hit = self.book.word_at(self.page, self.to_pdf(event.position()))
        if hit is None:
            return
        sentence = self.book.sentence_at(self.page, self.to_pdf(event.position())) or hit.sentence
        hit.sentence = sentence
        self.selection_rect_pt = hit.rect
        self.update()
        self.sentenceClicked.emit(hit)


class ReaderWidget(QWidget):
    wordSelected = Signal(object)
    sentenceSelected = Signal(object)
    regionSelected = Signal(str, int, tuple, list)
    currentPageChanged = Signal(int)
    zoomChanged = Signal(float)
    searchHit = Signal(str, int)  # sentence, page

    def __init__(self, parent=None):
        super().__init__(parent)
        self.book: PdfBook | None = None
        self.book_path = ""
        self._pages: list[PdfPageView] = []
        self._rendered_zoom: dict[int, float] = {}
        self._current_page = 0
        self.zoom = 1.15
        self._matches: list[tuple[int, int]] = []
        self._match_index = -1
        self._query = ""
        # Lazy, chunked page construction + deferred rendering.  Building a
        # widget for every page of a big book in one synchronous pass used to
        # freeze the UI thread (Windows "Not Responding"); pages are now
        # created in small idle batches and rasterised off the scroll path.
        self._next_page_to_create = 0
        self._pending_target: int | None = None
        self._loading_book = False
        self._announced_page = -1
        self._create_timer = QTimer(self)
        self._create_timer.setSingleShot(True)
        self._create_timer.setInterval(0)
        self._create_timer.timeout.connect(self._create_batch)
        self._render_timer = QTimer(self)
        self._render_timer.setSingleShot(True)
        self._render_timer.setInterval(0)
        self._render_timer.timeout.connect(self._render_visible_step)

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
            w.setStyleSheet("")  # class-based styling handled by QPushButton.secondary in QSS object name? keep default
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
        self._content_layout = QVBoxLayout(self._content)
        self._content_layout.setAlignment(Qt.AlignmentFlag.AlignHCenter)
        self._content_layout.setSpacing(18)
        self._content_layout.setContentsMargins(18, 18, 18, 18)
        self._scroll.setWidget(self._content)
        self._empty = QLabel("کتابی باز نشده است.\nبا «باز کردن PDF» یک کتاب زبان را انتخاب کنید؛\nروی هر کلمه کلیک کنید تا درس همان‌جا باز شود.")
        self._empty.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._content_layout.addWidget(self._empty)
        root.addWidget(self._scroll, 1)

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

    # -- open / close -------------------------------------------------------------
    def _make_page_view(self, page: int) -> PdfPageView:
        view = PdfPageView(self.book, page, self.zoom, self._content)
        view.wordClicked.connect(self.wordSelected.emit)
        view.sentenceClicked.connect(self.sentenceSelected.emit)
        view.regionSelected.connect(self.regionSelected.emit)
        self._content_layout.addWidget(view)
        return view

    def _create_batch(self, first: bool = False) -> None:
        """Create the next chunk of page views (keeps the UI responsive)."""
        if self.book is None:
            return
        batch = 20 if first else 25
        layout = self._content_layout
        try:
            layout.setEnabled(False)
        except Exception:
            pass
        self._content.setUpdatesEnabled(False)
        try:
            created = 0
            while self._next_page_to_create < self.book.page_count and created < batch:
                self._pages.append(self._make_page_view(self._next_page_to_create))
                self._next_page_to_create += 1
                created += 1
        finally:
            self._content.setUpdatesEnabled(True)
            try:
                layout.setEnabled(True)
            except Exception:
                pass
            layout.activate()
        self._update_content_size()
        if self._pending_target is not None and self._pending_target < len(self._pages):
            target = self._pending_target
            self._pending_target = None
            self.go_to_page(target)
        if self._next_page_to_create < self.book.page_count:
            if not self._create_timer.isActive():
                self._create_timer.start()
        else:
            self._loading_book = False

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
        self._empty.hide()
        self._pages = []
        self._next_page_to_create = 0
        self._pending_target = int(start_page or 0)
        self._announced_page = -1
        self._loading_book = True
        self._page_spin.setMaximum(max(1, self.book.page_count))
        self._page_label.setText(f"از {self.book.page_count}")
        self._set_header_enabled(True)
        self._update_zoom_label()
        # First chunk synchronously so the reader is usable immediately;
        # the rest is built in idle batches by _create_batch.
        self._create_batch(first=True)
        if self._next_page_to_create < self.book.page_count:
            if not self._create_timer.isActive():
                self._create_timer.start()
        else:
            self._loading_book = False
        target = self._pending_target
        if target is not None and target < len(self._pages):
            self._pending_target = None
            self.go_to_page(target)
        return True

    def close_book(self) -> None:
        self._create_timer.stop()
        self._render_timer.stop()
        self._next_page_to_create = 0
        self._pending_target = None
        self._loading_book = False
        self._announced_page = -1
        for view in self._pages:
            self._content_layout.removeWidget(view)
            view.deleteLater()
        self._pages = []
        self._content.setFixedSize(400, 200)
        self._rendered_zoom.clear()
        self._matches = []
        self._match_index = -1
        self._current_page = 0
        self._empty.show()
        self._set_header_enabled(False)
        self._page_label.setText("—")
        # The PdfBook itself is owned by the caller (MainWindow); do not close here.

    # -- rendering ------------------------------------------------------------------
    def _update_content_size(self) -> None:
        """Size the scroll content explicitly (widgetResizable is off)."""
        if not self._pages:
            return
        max_w = max(v.width() for v in self._pages)
        total_h = sum(v.height() for v in self._pages) + self._content_layout.spacing() * (len(self._pages) - 1)
        margins = self._content_layout.contentsMargins()
        width = max(max_w + margins.left() + margins.right(), self._scroll.viewport().width())
        height = total_h + margins.top() + margins.bottom()
        self._content.setFixedSize(int(width), int(height))

    def resizeEvent(self, event):  # noqa: N802
        super().resizeEvent(event)
        self._update_content_size()

    def _visible_range(self) -> tuple[float, float]:
        bar = self._scroll.verticalScrollBar()
        top = float(bar.value())
        return top, top + float(self._scroll.viewport().height())

    def _page_offsets(self) -> list[int]:
        """Deterministic Y offset of each created page inside the content.

        Newly created page views have y == 0 until the layout polish runs, so
        navigation/scroll maths must not rely on QWidget.y() while a book is
        still being built in batches.
        """
        offsets: list[int] = []
        y = self._content_layout.contentsMargins().top()
        spacing = self._content_layout.spacing()
        for view in self._pages:
            offsets.append(y)
            y += view.height() + spacing
        return offsets

    def _page_y(self, page: int) -> int:
        offsets = self._page_offsets()
        return offsets[page] if 0 <= page < len(offsets) else 0

    def _render(self, view: PdfPageView) -> None:
        if self.book is None:
            return
        if self._rendered_zoom.get(view.page) == round(self.zoom, 4) and view.pixmap is not None:
            return
        # Render close to display size; PdfPageView.paintEvent stretches the
        # pixmap to the widget rect, so a costly SmoothTransformation
        # down-scale here is unnecessary (and was a freeze source on big
        # scanned pages).
        zoom_render = max(0.5, min(3.0, self.zoom * 1.25))
        try:
            png = self.book.render_png(view.page, zoom_render)
            image = QImage.fromData(png)
        except Exception:
            return
        if image.isNull():
            return
        pix = QPixmap.fromImage(image)
        view.set_pixmap(pix)
        self._rendered_zoom[view.page] = round(self.zoom, 4)

    def _schedule_render(self) -> None:
        if not self._render_timer.isActive():
            self._render_timer.start()

    def _render_visible_step(self) -> None:
        """Rasterise at most two visible pages per tick (keeps UI alive)."""
        if self.book is None or not self._pages:
            return
        top, bottom = self._visible_range()
        offsets = self._page_offsets()
        pending = [
            v for v, y0 in zip(self._pages, offsets)
            if v.pixmap is None and y0 < bottom and y0 + v.height() > top
        ]
        if not pending:
            return
        pending.sort(key=lambda v: 0 if v.page == self._current_page else 1)
        for view in pending[:2]:
            self._render(view)
        if len(pending) > 2 and not self._render_timer.isActive():
            self._render_timer.start()

    def _on_scroll(self, _value: int = 0) -> None:
        if not self._pages:
            return
        top, bottom = self._visible_range()
        center = (top + bottom) / 2.0
        nearest, nearest_dist = self._current_page, 1e18
        for view, y0 in zip(self._pages, self._page_offsets()):
            y1 = y0 + view.height()
            dist = abs((y0 + y1) / 2.0 - center)
            if dist < nearest_dist:
                nearest, nearest_dist = view.page, dist
        self._set_current(nearest, announce=True)
        self._schedule_render()

    def _set_current(self, page: int, announce: bool = True) -> None:
        page = max(0, min(page, self.page_count - 1)) if self.page_count else 0
        if page != self._current_page:
            self._current_page = page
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
        if page >= len(self._pages):
            # Page view not built yet (book still loading in batches);
            # navigate as soon as its batch is created.
            self._pending_target = page
            if not self._create_timer.isActive():
                self._create_timer.start()
            return
        bar = self._scroll.verticalScrollBar()
        bar.setValue(max(0, self._page_y(page) - 16))
        self._set_current(page)
        self._on_scroll()
        self._schedule_render()

    def set_zoom(self, zoom: float) -> None:
        zoom = max(0.5, min(3.0, float(zoom)))
        if abs(zoom - self.zoom) < 1e-6:
            return
        self.zoom = zoom
        self._update_zoom_label()
        for view in self._pages:
            view.apply_zoom(zoom)
            view.set_pixmap(None)
        self._rendered_zoom.clear()
        self.zoomChanged.emit(zoom)
        self._update_content_size()
        # keep the current page in view
        if self._pages:
            view = self._pages[self._current_page]
            self._scroll.verticalScrollBar().setValue(max(0, self._page_y(self._current_page) - 16))
        self._on_scroll()

    def fit_width(self) -> None:
        if not self._pages or self.book is None:
            return
        width_pt, _ = self.book.page_size_pt(self._current_page)
        available = max(200, self._scroll.viewport().width() - 48)
        self.set_zoom(available / max(1.0, width_pt))

    def _update_zoom_label(self) -> None:
        self._zoom_label.setText(f"{int(round(self.zoom * 100))}٪")

    # -- overlays ------------------------------------------------------------------------
    def set_overlays(self, page: int, rects: list[tuple]) -> None:
        if 0 <= page < len(self._pages):
            self._pages[page].set_overlays(list(rects or []))

    def highlight_text_on_page(self, page: int, text: str) -> None:
        if self.book is None or not (0 <= page < len(self._pages)):
            return
        wanted = [w.lower() for w in normalize_text(text).replace(".", " ").replace(",", " ").split() if w]
        rects = []
        for w in self.book.page_words(page):
            if str(w[4]).lower() in wanted:
                rects.append((float(w[0]), float(w[1]), float(w[2]), float(w[3])))
        self._pages[page].set_overlays(rects)

    # -- search ----------------------------------------------------------------------------
    def find_text(self, query: str, forward: bool = True, advance: bool = False) -> bool:
        if self.book is None:
            return False
        query = normalize_text(query).strip()
        if not query:
            return False
        if query != self._query or not self._matches:
            q = query.lower()
            self._matches = []
            for page in range(self.book.page_count):
                hay = self.book.page_text(page).lower()
                start = 0
                while True:
                    idx = hay.find(q, start)
                    if idx < 0:
                        break
                    self._matches.append((page, idx))
                    start = idx + max(1, len(q))
            self._match_index = -1
            self._query = query
        if not self._matches:
            return False
        if advance:
            step = 1 if forward else -1
            self._match_index = (self._match_index + step) % len(self._matches)
        elif self._match_index < 0:
            self._match_index = 0
        page, idx = self._matches[self._match_index]
        self.go_to_page(page)
        sentence = sentence_around(self.book.page_text(page), idx)
        self.searchHit.emit(sentence, page)
        return True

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
