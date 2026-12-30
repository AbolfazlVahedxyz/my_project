"""Qt stylesheets (light / dark / sepia)."""
from __future__ import annotations

_BASE = """
QMainWindow { background: %(bg)s; }
QWidget { font-family: "Segoe UI", Tahoma, "Vazirmatn", sans-serif; font-size: 10.5pt; color: %(fg)s; }
QTabWidget::pane { border: 1px solid %(border)s; background: %(panel)s; border-radius: 8px; }
QTabBar::tab { background: %(tab)s; color: %(fg)s; padding: 7px 16px; border: 1px solid %(border)s; border-bottom: none; border-top-left-radius: 8px; border-top-right-radius: 8px; }
QTabBar::tab:selected { background: %(panel)s; font-weight: bold; color: %(accent)s; }
QPushButton { background: %(accent)s; color: white; border: none; border-radius: 7px; padding: 7px 14px; font-weight: bold; }
QPushButton:hover { background: %(accent2)s; }
QPushButton:pressed { background: %(accent2)s; }
QPushButton.secondary { background: %(btn2)s; color: %(fg)s; border: 1px solid %(border)s; }
QPushButton.secondary:hover { background: %(tab)s; }
QPushButton.danger { background: #b3261e; }
QLineEdit, QTextEdit, QPlainTextEdit, QTextBrowser, QComboBox, QSpinBox {
    background: %(panel)s; border: 1px solid %(border)s; border-radius: 7px; padding: 6px 8px; color: %(fg)s;
}
QLineEdit:focus, QTextEdit:focus, QPlainTextEdit:focus { border: 2px solid %(accent)s; }
QTableWidget { background: %(panel)s; gridline-color: %(border)s; border: 1px solid %(border)s; border-radius: 8px; }
QHeaderView::section { background: %(tab)s; color: %(fg)s; padding: 6px; border: none; font-weight: bold; }
QToolBar { background: %(panel)s; border-bottom: 1px solid %(border)s; spacing: 6px; padding: 4px; }
QToolBar QToolButton { border-radius: 7px; padding: 6px 10px; color: %(fg)s; }
QToolBar QToolButton:hover { background: %(tab)s; }
QScrollArea { border: none; background: %(bg)s; }
QScrollBar:vertical { background: %(bg)s; width: 12px; }
QScrollBar::handle:vertical { background: %(border)s; border-radius: 6px; min-height: 30px; }
QScrollBar:horizontal { background: %(bg)s; height: 12px; }
QScrollBar::handle:horizontal { background: %(border)s; border-radius: 6px; min-width: 30px; }
QSplitter::handle { background: %(border)s; }
QStatusBar { background: %(panel)s; color: %(fg)s; }
QLabel.card { background: %(panel)s; border: 1px solid %(border)s; border-radius: 10px; padding: 10px; }
QLabel.bigstat { font-size: 20pt; font-weight: bold; color: %(accent)s; }
QMenu { background: %(panel)s; border: 1px solid %(border)s; }
QMenu::item:selected { background: %(accent)s; color: white; }
QDialog { background: %(panel)s; }
"""


def stylesheet(theme: str = "light") -> str:
    themes = {
        "light": dict(bg="#f3f5f7", panel="#ffffff", fg="#17202a", border="#d5dde5",
                      tab="#e8eef3", accent="#0f766e", accent2="#115e59", btn2="#ffffff"),
        "dark": dict(bg="#161b21", panel="#20272f", fg="#e8eef4", border="#39434d",
                     tab="#2a333d", accent="#2dd4bf", accent2="#14b8a6", btn2="#2a333d"),
        "sepia": dict(bg="#f5ecd7", panel="#fbf4df", fg="#3d2f16", border="#ddd0ae",
                      tab="#efe3c2", accent="#9a6b1f", accent2="#7c5518", btn2="#fbf4df"),
    }
    return _BASE % themes.get(theme, themes["light"])


THEMES = ["light", "dark", "sepia"]
THEME_LABELS_FA = {"light": "روشن", "dark": "تیره", "sepia": "کِرِمی (سپیا)"}
