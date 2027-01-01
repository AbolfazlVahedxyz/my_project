"""Qt stylesheets (light / dark / sepia) — the app's design system.

Design language ("level-up" round):
* Deep, calm surfaces (a diagonal gradient window background behind
  soft cards) with one brand gradient — teal → indigo — driving every
  primary action, the selected tab, progress bars and focus rings.
  Sepia keeps the same structure in warm amber tones.
* Everything is rounded generously (12–16px) and padded airily; the
  reader page stays the focus, chrome stays quiet.
* Buttons: gradient = primary action; ``secondary`` = quiet card
  button; ``option`` = full-width answer choices; ``g0/g3/g4/g5`` =
  SRS grade scale (rose → amber → teal → violet); ``danger`` = rose.
* Icons are deliberately *not* emoji: several platforms lack glyphs
  for them in Qt labels and they degrade to tofu boxes.  Plain text
  labels (plus geometric glyphs every font ships: ▶ ◀ ▲ ▼ + − ✓)
  stay crisp everywhere.
* All styling is pure QSS — zero extra dependencies, zero per-frame
  cost (the previous rounds' lesson: graphics must never make the
  reader heavy again).
"""
from __future__ import annotations

_BASE = """
QMainWindow { background: %(bg)s; }
QWidget { font-family: "Segoe UI", Tahoma, "Vazirmatn", sans-serif; font-size: 11pt; color: %(fg)s;
          selection-background-color: %(accent2)s; selection-color: white; }
QTabWidget::pane { border: 1px solid %(border)s; background: %(panel)s; border-radius: 16px; top: 2px; }
QTabBar { background: transparent; }
QTabBar::tab { background: %(tab)s; color: %(fg)s; padding: 9px 22px; margin: 2px 3px;
               border: 1px solid %(border)s; border-radius: 12px; font-weight: bold; }
QTabBar::tab:hover { background: %(btn2)s; color: %(accent2)s; }
QTabBar::tab:selected { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s);
                        color: white; border: 1px solid %(grad2)s; }
QPushButton { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s);
              color: white; border: none; border-radius: 12px; padding: 10px 20px; font-weight: bold; }
QPushButton:hover { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1h)s, stop:1 %(grad2h)s); }
QPushButton:pressed { background: %(grad2)s; }
QPushButton:focus { outline: none; border: 2px solid %(accent2)s; }
QPushButton:disabled { background: %(tab)s; color: %(muted)s; }
QPushButton.secondary { background: %(btn2)s; color: %(fg)s; border: 1px solid %(border)s; font-weight: bold; }
QPushButton.secondary:hover { background: %(tab)s; border-color: %(accent)s; color: %(accent2)s; }
QPushButton.secondary:pressed { background: %(tab)s; }
QPushButton.secondary:disabled { background: %(btn2)s; color: %(muted)s; border-color: %(border)s; }
QPushButton.option { background: %(btn2)s; color: %(fg)s; border: 2px solid %(border)s; font-weight: normal;
                     font-size: 12pt; text-align: right; padding: 13px 18px; border-radius: 14px; }
QPushButton.option:hover { border-color: %(accent)s; background: %(tab)s; color: %(fg)s; }
QPushButton.option:pressed { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s); color: white; }
QPushButton.option:disabled { background: %(btn2)s; color: %(muted)s; border-color: %(border)s; }
QPushButton.danger { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(danger1)s, stop:1 %(danger2)s); color: white; }
QPushButton.danger:hover { background: %(danger2)s; }
QPushButton.g0 { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(danger1)s, stop:1 %(danger2)s); color: white; }
QPushButton.g3 { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(amber1)s, stop:1 %(amber2)s); color: white; }
QPushButton.g4 { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(accent)s); color: white; }
QPushButton.g5 { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(violet)s, stop:1 %(grad2)s); color: white; }
QPushButton.g0:hover, QPushButton.g3:hover, QPushButton.g4:hover, QPushButton.g5:hover { background: %(accent2)s; }
QPushButton.g0:disabled, QPushButton.g3:disabled, QPushButton.g4:disabled, QPushButton.g5:disabled { background: %(tab)s; color: %(muted)s; }
QLineEdit, QTextEdit, QPlainTextEdit, QTextBrowser, QComboBox, QSpinBox {
    background: %(inset)s; border: 1px solid %(border)s; border-radius: 12px; padding: 8px 12px; color: %(fg)s;
}
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QSpinBox:focus { border: 2px solid %(accent)s; }
QLineEdit:disabled, QComboBox:disabled, QSpinBox:disabled { color: %(muted)s; }
QComboBox::drop-down { border: none; width: 26px; }
QComboBox::down-arrow { width: 10px; height: 10px; }
QComboBox QAbstractItemView { background: %(panel)s; color: %(fg)s; border: 1px solid %(border)s;
                              border-radius: 12px; padding: 6px; selection-background-color: %(accent2)s; selection-color: white; }
QSpinBox::up-button, QSpinBox::down-button { width: 18px; border: none; background: transparent; }
QTableWidget { background: %(panel)s; alternate-background-color: %(inset)s; gridline-color: %(border)s;
               border: 1px solid %(border)s; border-radius: 12px; }
QTableWidget::item { padding: 7px 10px; border: none; }
QTableWidget::item:selected { background: %(accent2)s; color: white; }
QHeaderView { background: %(tab)s; }
QHeaderView::section { background: %(tab)s; color: %(fg)s; padding: 9px; border: none;
                       border-bottom: 2px solid %(accent)s; font-weight: bold; }
QHeaderView::section:vertical { background: %(tab)s; color: %(muted)s; padding: 4px 8px;
                                border: none; border-right: 1px solid %(border)s; font-weight: normal; }
QTableWidget::corner { background: %(tab)s; border: none; border-bottom: 2px solid %(accent)s; }
QListWidget { background: %(panel)s; border: 1px solid %(border)s; border-radius: 12px; padding: 6px; }
QListWidget::item { padding: 9px 12px; border-radius: 9px; border: none; }
QListWidget::item:selected { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s); color: white; }
QListWidget::item:hover { background: %(tab)s; }
QToolBar { background: transparent; border-bottom: 1px solid %(border)s; spacing: 8px; padding: 7px 10px; }
QToolBar QToolButton { border-radius: 11px; padding: 8px 15px; color: %(fg)s; font-weight: bold; background: transparent; border: 1px solid transparent; }
QToolBar QToolButton:hover { background: %(tab)s; border-color: %(border)s; }
QToolBar QToolButton:pressed { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s); color: white; }
QScrollArea { border: none; background: transparent; }
QScrollBar:vertical { background: transparent; width: 12px; margin: 0; }
QScrollBar::handle:vertical { background: %(border)s; border-radius: 6px; min-height: 40px; }
QScrollBar::handle:vertical:hover { background: %(accent)s; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar:horizontal { background: transparent; height: 12px; margin: 0; }
QScrollBar::handle:horizontal { background: %(border)s; border-radius: 6px; min-width: 40px; }
QScrollBar::handle:horizontal:hover { background: %(accent)s; }
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; }
QSplitter::handle { background: transparent; }
QSplitter::handle:vertical { height: 5px; }
QSplitter::handle:horizontal { width: 5px; }
QStatusBar { background: %(panel)s; color: %(fg)s; border-top: 1px solid %(border)s; }
QStatusBar::item { border: none; }
QStatusBar QLabel.statusPill { background: %(tab)s; border: 1px solid %(border)s; border-radius: 9px; padding: 4px 12px; font-weight: bold; }
QLabel.card { background: %(panel)s; border: 1px solid %(border)s; border-radius: 14px; padding: 12px; }
QLabel.bigstat { font-size: 20pt; font-weight: bold; color: %(accent2)s; }
QLabel.statVal { font-size: 21pt; font-weight: bold; color: %(accent2)s; }
QLabel.sectionTitle { font-size: 12.5pt; font-weight: bold; color: %(accent2)s; padding: 4px 2px; }
QLabel.titleWord { font-size: 20pt; font-weight: bold; color: %(accent2)s; }
QLabel.hintMuted { color: %(muted)s; font-size: 10pt; }
QLabel.promptBig { font-size: 17pt; font-weight: bold; background: %(inset)s; border: 1px solid %(border)s;
                   border-radius: 16px; padding: 24px 18px; }
QLabel.scoreBanner { font-size: 19pt; font-weight: bold; color: white; padding: 20px; border-radius: 16px;
                     background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s); }
QLabel.infoPill { background: %(tab)s; border: 1px solid %(border)s; border-radius: 11px; padding: 9px 14px; font-weight: bold; }
QLabel.zoomLabel { font-size: 12pt; font-weight: bold; color: %(accent2)s; }
QLabel.emptyState { background: %(panel)s; color: %(muted)s; border: 2px dashed %(border)s; border-radius: 20px;
                    padding: 34px; font-size: 13pt; }
QLabel.fbOk { color: %(ok)s; font-weight: bold; font-size: 12pt; }
QLabel.fbBad { color: %(bad)s; font-weight: bold; font-size: 12pt; }
QLabel.fieldLabel { font-weight: bold; color: %(muted)s; }
QFrame.card { background: %(panel)s; border: 1px solid %(border)s; border-radius: 16px; }
QWidget.statContent { background: %(inset)s; }
QFrame.barCard { background: %(panel)s; border: 1px solid %(border)s; border-radius: 14px; }
QFrame.barCard QPushButton { padding: 7px 12px; }
QFrame.barCard QLineEdit, QFrame.barCard QSpinBox { padding: 6px 10px; }
QFrame.dictCard { background: %(panel)s; border: 1px solid %(border)s; border-radius: 12px; }
QLabel.dictHeading { color: %(accent)s; font-weight: bold; }
QFrame.infoBar { background: %(panel)s; border: 1px solid %(border)s; border-left: 5px solid %(accent)s; border-radius: 14px; }
QFrame.infoBar QPushButton { padding: 4px 11px; }
QProgressBar { background: %(inset)s; border: 1px solid %(border)s; border-radius: 10px; height: 18px; text-align: center; font-weight: bold; }
QProgressBar::chunk { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s); border-radius: 9px; }
QSlider::groove:horizontal { height: 7px; background: %(tab)s; border-radius: 3px; border: 1px solid %(border)s; }
QSlider::sub-page:horizontal { background: %(accent)s; border-radius: 3px; }
QSlider::add-page:horizontal { background: %(tab)s; border-radius: 3px; }
QSlider::handle:horizontal { width: 20px; height: 20px; margin: -8px 0; border-radius: 10px;
                             background: %(accent2)s; border: 2px solid white; }
QCheckBox, QRadioButton { spacing: 8px; font-weight: bold; }
QCheckBox::indicator, QRadioButton::indicator { width: 19px; height: 19px; border-radius: 6px; background: %(inset)s; border: 2px solid %(border)s; }
QRadioButton::indicator { border-radius: 10px; }
QCheckBox::indicator:hover, QRadioButton::indicator:hover { border-color: %(accent)s; }
QCheckBox::indicator:checked, QRadioButton::indicator:checked { background: %(accent2)s; border-color: %(accent2)s; }
QMenu { background: %(panel)s; border: 1px solid %(border)s; border-radius: 14px; padding: 7px; }
QMenu::item { padding: 8px 18px; border-radius: 9px; }
QMenu::item:selected { background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 %(grad1)s, stop:1 %(grad2)s); color: white; }
QDialog { background: %(panel)s; }
QMessageBox { background: %(panel)s; }
QToolTip { background: %(panel)s; color: %(fg)s; border: 1px solid %(accent)s; border-radius: 10px; padding: 7px 12px; }
"""

_THEMES = {
    "dark": dict(
        bg="qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #070d1a, stop:1 #0d1830)",
        panel="#121d33", inset="#0a1222", fg="#e9eff8", muted="#8ea2bc",
        border="#263859", tab="#172740", btn2="#18294a",
        accent="#2dd4bf", accent2="#8b9cf9",
        grad1="#0d9488", grad2="#5b5ee6", grad1h="#14b8a6", grad2h="#818cf8",
        danger1="#f43f5e", danger2="#dc2626",
        ok="#2dd4bf", bad="#fb7185",
        amber1="#f59e0b", amber2="#ea580c", violet="#8b5cf6",
        reader="#0c1626"),
    "light": dict(
        bg="qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #e7ecfe, stop:1 #e2f6f0)",
        panel="#ffffff", inset="#f5f8fd", fg="#1c2942", muted="#64748b",
        border="#d5def0", tab="#e3eafa", btn2="#ffffff",
        accent="#0d9488", accent2="#4f46e5",
        grad1="#0d9488", grad2="#4f46e5", grad1h="#14b8a6", grad2h="#6366f1",
        danger1="#e11d48", danger2="#b91c1c",
        ok="#0f766e", bad="#e11d48",
        amber1="#f59e0b", amber2="#ea580c", violet="#7c3aed",
        reader="#c2cfe2"),
    "sepia": dict(
        bg="qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #f7efda, stop:1 #efdfba)",
        panel="#fdf6e1", inset="#f8eed6", fg="#43301a", muted="#9b8156",
        border="#e0cda2", tab="#f1e2ba", btn2="#fdf6e1",
        accent="#b45309", accent2="#92400e",
        grad1="#d97706", grad2="#b45309", grad1h="#f59e0b", grad2h="#d97706",
        danger1="#e11d48", danger2="#b91c1c",
        ok="#15803d", bad="#b91c1c",
        amber1="#f59e0b", amber2="#ea580c", violet="#7c3aed",
        reader="#e6d6ae"),
}


def stylesheet(theme: str = "dark") -> str:
    return _BASE % _THEMES.get(theme, _THEMES["dark"])


def reader_background(theme: str = "dark") -> str:
    """Viewer chrome colour (around the pages) for a theme."""
    return _THEMES.get(theme, _THEMES["dark"])["reader"]


THEMES = ["dark", "light", "sepia"]
THEME_LABELS_FA = {"dark": "تیره", "light": "روشن", "sepia": "کِرِمی (سپیا)"}


def make_app_icon():
    """Programmatic app icon: a rounded gradient tile with 'LM'.

    Painted once at startup (128px) — no image assets to ship, and it
    looks identical on every platform.  Returns a QIcon (or None if Qt
    is somehow unavailable, so callers can simply skip it).
    """
    try:
        from PySide6.QtCore import QRectF, Qt
        from PySide6.QtGui import QColor, QFont, QIcon, QLinearGradient, QPainter, QPixmap

        size = 128
        pix = QPixmap(size, size)
        pix.fill(Qt.GlobalColor.transparent)
        painter = QPainter(pix)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        grad = QLinearGradient(0, 0, size, size)
        grad.setColorAt(0.0, QColor("#14b8a6"))
        grad.setColorAt(1.0, QColor("#6366f1"))
        painter.setBrush(grad)
        painter.setPen(Qt.PenStyle.NoPen)
        painter.drawRoundedRect(QRectF(4, 4, size - 8, size - 8), 30, 30)
        font = QFont("Segoe UI", 44)
        font.setBold(True)
        painter.setFont(font)
        painter.setPen(QColor("#ffffff"))
        painter.drawText(QRectF(0, 0, size, size), Qt.AlignmentFlag.AlignCenter, "LM")
        painter.end()
        return QIcon(pix)
    except Exception:
        return None
