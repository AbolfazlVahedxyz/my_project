"""Qt stylesheets (light / dark / sepia).

Design notes:
* One accent colour per theme drives primary buttons, selected tabs,
  focus rings and links; everything else stays neutral so the page and
  the Persian lesson text remain the focus.
* Buttons come in two classes: the default (filled accent = primary
  action) and ``secondary`` (paper-coloured with a hairline border).
  Disabled states are explicitly muted -- before, disabled primary
  buttons rendered identical to enabled ones, which read as "broken".
* Icons are deliberately *not* emoji: several platforms lack glyphs for
  them in Qt labels and they degrade to tofu boxes.  Plain text labels
  (plus a few geometric glyphs every font ships: ▶ ◀ ▲ ▼ + − ✓) stay
  crisp everywhere.
"""
from __future__ import annotations

_BASE = """
QMainWindow { background: %(bg)s; }
QWidget { font-family: "Segoe UI", Tahoma, "Vazirmatn", sans-serif; font-size: 11pt; color: %(fg)s;
          selection-background-color: %(accent)s; selection-color: white; }
QTabWidget::pane { border: 1px solid %(border)s; background: %(panel)s; border-radius: 10px; }
QTabBar::tab { background: %(tab)s; color: %(fg)s; padding: 8px 18px; margin-right: 2px;
               border: 1px solid %(border)s; border-bottom: none;
               border-top-left-radius: 9px; border-top-right-radius: 9px; }
QTabBar::tab:hover { background: %(panel)s; }
QTabBar::tab:selected { background: %(panel)s; font-weight: bold; color: %(accent)s; }
QPushButton { background: %(accent)s; color: white; border: none; border-radius: 8px;
              padding: 8px 16px; font-weight: bold; }
QPushButton:hover { background: %(accent2)s; }
QPushButton:pressed { background: %(accent2)s; }
QPushButton:disabled { background: %(tab)s; color: %(muted)s; }
QPushButton.secondary { background: %(btn2)s; color: %(fg)s; border: 1px solid %(border)s; font-weight: normal; }
QPushButton.secondary:hover { background: %(tab)s; }
QPushButton.secondary:pressed { background: %(tab)s; }
QPushButton.secondary:disabled { background: %(btn2)s; color: %(muted)s; border-color: %(border)s; }
QPushButton.danger { background: #b3261e; }
QPushButton.danger:hover { background: #8f1d17; }
QLineEdit, QTextEdit, QPlainTextEdit, QTextBrowser, QComboBox, QSpinBox {
    background: %(panel)s; border: 1px solid %(border)s; border-radius: 8px; padding: 7px 10px; color: %(fg)s;
}
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus, QComboBox:focus, QSpinBox:focus { border: 2px solid %(accent)s; }
QComboBox::drop-down { border: none; width: 22px; }
QTableWidget { background: %(panel)s; gridline-color: %(border)s; border: 1px solid %(border)s; border-radius: 8px; }
QTableWidget::item:selected { background: %(accent)s; color: white; }
QHeaderView::section { background: %(tab)s; color: %(fg)s; padding: 7px; border: none;
                       border-bottom: 1px solid %(border)s; font-weight: bold; }
QToolBar { background: %(panel)s; border-bottom: 1px solid %(border)s; spacing: 6px; padding: 5px 6px; }
QToolBar QToolButton { border-radius: 8px; padding: 7px 12px; color: %(fg)s; }
QToolBar QToolButton:hover { background: %(tab)s; }
QToolBar QToolButton:pressed { background: %(accent)s; color: white; }
QScrollArea { border: none; background: %(bg)s; }
QScrollBar:vertical { background: transparent; width: 10px; margin: 0; }
QScrollBar::handle:vertical { background: %(border)s; border-radius: 5px; min-height: 36px; }
QScrollBar::handle:vertical:hover { background: %(muted)s; }
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical { height: 0; }
QScrollBar:horizontal { background: transparent; height: 10px; margin: 0; }
QScrollBar::handle:horizontal { background: %(border)s; border-radius: 5px; min-width: 36px; }
QScrollBar::handle:horizontal:hover { background: %(muted)s; }
QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal { width: 0; }
QSplitter::handle { background: %(border)s; }
QSplitter::handle:vertical { height: 6px; }
QSplitter::handle:horizontal { width: 6px; }
QStatusBar { background: %(panel)s; color: %(fg)s; border-top: 1px solid %(border)s; }
QStatusBar::item { border: none; }
QLabel.card { background: %(panel)s; border: 1px solid %(border)s; border-radius: 10px; padding: 10px; }
QLabel.bigstat { font-size: 20pt; font-weight: bold; color: %(accent)s; }
QMenu { background: %(panel)s; border: 1px solid %(border)s; border-radius: 10px; padding: 6px; }
QMenu::item { padding: 6px 16px; border-radius: 6px; }
QMenu::item:selected { background: %(accent)s; color: white; }
QDialog { background: %(panel)s; }
QToolTip { background: %(panel)s; color: %(fg)s; border: 1px solid %(accent)s; border-radius: 8px; padding: 6px 10px; }
QCheckBox::indicator, QRadioButton::indicator { width: 16px; height: 16px; }
"""

_THEMES = {
    "light": dict(bg="#eceff3", panel="#ffffff", fg="#1b2634", border="#d3dbe4",
                  tab="#e2e8f0", accent="#0e7c6b", accent2="#0a6357", btn2="#ffffff",
                  muted="#7c8a99", reader="#c7d0db"),
    "dark": dict(bg="#141a21", panel="#1d242e", fg="#e6edf4", border="#333e4b",
                 tab="#262f3a", accent="#2dd4bf", accent2="#14b8a6", btn2="#262f3a",
                 muted="#8b98a5", reader="#20262f"),
    "sepia": dict(bg="#f3e9d2", panel="#fbf3dd", fg="#3d2f16", border="#dccda6",
                  tab="#eee0bc", accent="#97681d", accent2="#7a5416", btn2="#fbf3dd",
                  muted="#9a855e", reader="#e2d2ac"),
}


def stylesheet(theme: str = "light") -> str:
    return _BASE % _THEMES.get(theme, _THEMES["light"])


def reader_background(theme: str = "light") -> str:
    """Viewer chrome colour (around the pages) for a theme."""
    return _THEMES.get(theme, _THEMES["light"])["reader"]


THEMES = ["light", "dark", "sepia"]
THEME_LABELS_FA = {"light": "روشن", "dark": "تیره", "sepia": "کِرِمی (سپیا)"}
