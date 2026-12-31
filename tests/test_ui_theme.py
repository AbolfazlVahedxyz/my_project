import os

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

import pytest

pytest.importorskip("PySide6.QtWidgets")

from PySide6.QtWidgets import QApplication, QFrame, QScrollArea  # noqa: E402


@pytest.fixture(scope="session")
def qapp():
    app = QApplication.instance() or QApplication([])
    yield app


def test_all_themes_render_complete_stylesheets():
    """Design-system guard: every theme must expand every placeholder
    (a missing key would crash startup with a %-formatting KeyError)
    and carry the brand gradient + the component classes the panels
    rely on (secondary/option/grade buttons, cards, score banner)."""
    from linguamaster.ui.styles import THEMES, reader_background, stylesheet

    for theme in THEMES:
        css = stylesheet(theme)
        assert "%(" not in css, theme
        assert "qlineargradient" in css, theme
        for marker in ("QPushButton.secondary", "QPushButton.option",
                       "QPushButton.g0", "QPushButton.danger",
                       "QLabel.scoreBanner", "QFrame.barCard",
                       "QFrame.quizCard", "QProgressBar", "QLabel.emptyState"):
            assert marker in css, (theme, marker)
        assert reader_background(theme)
    # unknown theme falls back to dark instead of raising
    assert stylesheet("nope") == stylesheet("dark")


def test_app_icon_and_charts_paint(qapp):
    """The programmatic icon and both chart painters must render
    without error; charts sit on theme cards (transparent), so they
    must not require the old fixed-white fill path."""
    from linguamaster.ui.panels import _BarChart, _LineChart
    from linguamaster.ui.styles import make_app_icon

    icon = make_app_icon()
    assert icon is not None
    assert not icon.pixmap(128, 128).isNull()

    bars = _BarChart(key="reviews")
    bars.set_data([{"day": "2026-12-30", "reviews": 0},
                   {"day": "2026-12-31", "reviews": 7}])
    pix = bars.grab()
    assert not pix.isNull() and pix.width() > 0

    line = _LineChart()
    line.set_data([40.0, 100.0])
    assert not line.grab().isNull()
    line.set_data([])  # empty state paints too


def test_fresh_install_defaults_to_dark_and_migration_runs_once(qapp, tmp_path):
    """Dark is the new default; the one-time migration must not
    override an explicit user choice afterwards."""
    from linguamaster.ui.main_window import MainWindow

    db = str(tmp_path / "theme.db")
    w = MainWindow(db_path=db)
    try:
        assert w.settings["theme"] == "dark"
        assert w.db.get_setting("theme") == "dark"
        assert w.db.get_setting("ui_v2") == "1"
        w.db.set_setting("theme", "sepia")  # user changed their mind
    finally:
        w.close()
    w2 = MainWindow(db_path=db)
    try:
        assert w2.settings["theme"] == "sepia"  # respected, not re-forced
    finally:
        w2.close()


def test_activity84_and_new_stats_widgets_paint(qapp, tmp_path):
    """Anki Review-Heatmap + Fluent ProgressRing patterns: stats()
    must carry ~13 weeks of daily activity (zero-filled), and both
    new painters must render + accept data via StatsPanel.refresh."""
    from linguamaster.core.database import Database
    from linguamaster.core.dictionary import Dictionary
    from linguamaster.ui.panels import _GoalRing, _Heatmap

    db = Database(str(tmp_path / "act.db"))
    entry = Dictionary().lookup("achieve")
    db.save_vocab(entry, status="learning")
    row = db.get_vocab("achieve")
    db.record_review(row["id"], 4, mode="flashcard")
    db.log_seconds(1800)
    stats = db.stats()
    act = stats["activity84"]
    assert len(act) == 91
    assert act[-1]["reviews"] >= 1 and act[-1]["seconds"] >= 1800
    assert act[0]["reviews"] == 0  # zero-filled old days, no crash

    heat = _Heatmap()
    heat.set_data(act)
    assert not heat.grab().isNull()
    ring = _GoalRing()
    ring.set_data(15, 20)
    assert not ring.grab().isNull()
    ring.set_data(0, 20)
    assert not ring.grab().isNull()


def test_infobar_toast_and_rich_hover_preview(qapp, tmp_path):
    """Fluent InfoBar pattern: _toast shows the floating bar with the
    message; GoldenDict Scan-Popup pattern: the hover preview is a
    rich-text article (bold headword + pronunciation)."""
    from linguamaster.app import _make_sample_pdf
    from linguamaster.ui.main_window import MainWindow

    sample = _make_sample_pdf(tmp_path / "toast.pdf")
    w = MainWindow(db_path=str(tmp_path / "toast.db"), open_path=str(sample))
    try:
        w.show()
        qapp.processEvents()
        w._toast("ذخیره شد", "success")
        qapp.processEvents()
        if w._info_bar.isVisible():
            # fallback hand-rolled bar (qfluentwidgets absent)
            assert "ذخیره شد" in w._info_bar._text.text()
            w._info_bar.hide()
        else:
            # library path: a real qfluentwidgets InfoBar was created
            # and is showing (its content carries our message).
            bars = [c for c in w.findChildren(object)
                    if type(c).__name__ == "InfoBar"]
            assert bars, "neither InfoBar implementation showed"
            assert any(not c.isHidden() for c in bars)

        hover = w._hover_text_for("achieve")
        assert "<b>achieve</b>" in hover
        assert "/" in hover  # pronunciation present
    finally:
        w.close()


def test_fluent_widgets_used_when_available(qapp, tmp_path):
    """Integration guard: when qfluentwidgets is installed the app
    must actually use it — fluent PrimaryPushButton/PushButton from
    _btn, semantic colours stay plain Qt, SegmentedWidget switches
    the side pages, and _GoalRing wraps a ProgressRing.  Skipped
    (not failed) on machines without the package: fallbacks apply."""
    pytest.importorskip("qfluentwidgets")
    from linguamaster.app import _make_sample_pdf
    from linguamaster.ui.main_window import MainWindow
    from linguamaster.ui.panels import HAVE_FLUENT, _btn

    assert HAVE_FLUENT
    assert type(_btn("x")).__name__ == "PrimaryPushButton"
    assert type(_btn("x", "secondary")).__name__ == "PushButton"
    assert type(_btn("x", "danger")).__name__ == "QPushButton"
    assert type(_btn("x", "g3")).__name__ == "QPushButton"

    sample = _make_sample_pdf(tmp_path / "fluent.pdf")
    w = MainWindow(db_path=str(tmp_path / "fluent.db"), open_path=str(sample))
    try:
        w.show()
        qapp.processEvents()
        assert w.side_segmented is not None
        assert w.side_tabs.currentWidget() is w.lesson_panel
        w.side_segmented.items["tutor"].click()
        qapp.processEvents()
        assert w.side_tabs.currentWidget() is w.tutor_panel
        w.side_segmented.items["translator"].click()
        qapp.processEvents()
        assert w.side_tabs.currentWidget() is w.translator_panel
        # goal ring is the library ProgressRing under the hood
        assert w.stats_panel.goal_ring._ring is not None
        assert type(w.stats_panel.goal_ring._ring).__name__ == "ProgressRing"
    finally:
        w.close()


def test_stats_panel_scrolls_and_reader_header_is_two_row_card(qapp, tmp_path):
    """Layout guards from the visual QA round: the stats content is
    taller than a minimum-size window, so it must live in a scroll
    area (previously charts were clipped); the reader controls live
    on one barCard frame with minimum widths that cannot overlap."""
    from linguamaster.app import _make_sample_pdf
    from linguamaster.ui.main_window import MainWindow

    sample = _make_sample_pdf(tmp_path / "hdr.pdf")
    w = MainWindow(db_path=str(tmp_path / "hdr.db"), open_path=str(sample))
    try:
        assert w.stats_panel.findChildren(QScrollArea)
        assert w.stats_panel.chart.minimumHeight() >= 140
        bars = [f for f in w.reader.findChildren(QFrame)
                if f.property("class") == "barCard"]
        assert bars, "reader header card missing"
        assert w.reader._page_spin.minimumWidth() >= 110
        assert w.reader._find_edit.minimumWidth() >= 140
    finally:
        w.close()
