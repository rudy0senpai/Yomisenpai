"""Settings dialog coverage for appearance controls and theme import/export."""
from __future__ import annotations

from pathlib import Path

from PySide6.QtWidgets import QLabel, QMainWindow, QWidget

from mangacrisp_app.preferences import default_preferences
from mangacrisp_app.settings_dialog import SettingsDialog
from mangacrisp_app.theme import apply_bookshelf_theme, apply_reader_theme


def test_settings_dialog_collects_appearance(qapp, tmp_path: Path) -> None:
    preferences = default_preferences()
    preferences["theme"] = "Crimson Archive"
    preferences["appearance"]["blur"] = 22.0
    preferences["appearance"]["animation_intensity"] = 0.25
    dialog = SettingsDialog(preferences, tmp_path / "settings.json")
    try:
        assert dialog.accent_hex == "#C97B6A"

        dialog.glass_slider.setValue(35)
        dialog.dim_slider.setValue(60)
        dialog.font_size_spin.setValue(24)
        dialog.visual_effects.setChecked(False)

        collected = dialog._collect()
        appearance = collected["appearance"]
        assert appearance["accent"] == "#C97B6A"
        assert appearance["glass_opacity"] == 0.35
        assert appearance["background_dim"] == 0.60
        assert appearance["reading_font_size"] == 24
        # Hidden settings keep their stored values and schema.
        assert not hasattr(dialog, "blur_slider")
        assert not hasattr(dialog, "animation_slider")
        assert not hasattr(dialog, "reduce_motion")
        assert appearance["blur"] == 22.0
        assert appearance["animation_intensity"] == 0.25
        assert collected["motion"]["visual_effects"] is False

        dialog.theme_appearance.setCurrentText("Sakura Dreams")
        assert dialog.accent_hex == "#D98FB5"
    finally:
        dialog.close()

def test_hidden_appearance_settings_keep_stored_values(qapp, tmp_path: Path) -> None:
    preferences = default_preferences()
    preferences["appearance"]["blur"] = 33.0
    preferences["appearance"]["animation_intensity"] = 0.25
    preferences["motion"]["reduce_motion"] = True
    dialog = SettingsDialog(preferences, tmp_path / "settings.json")
    try:
        collected = dialog._collect()
        assert collected["appearance"]["blur"] == 33.0
        assert collected["appearance"]["animation_intensity"] == 0.25
        assert collected["motion"]["reduce_motion"] is True
        assert not hasattr(dialog, "blur_slider")
        assert not hasattr(dialog, "animation_slider")
        assert not hasattr(dialog, "reduce_motion")
    finally:
        dialog.close()


def test_bookshelf_glass_dim_and_visual_effects_change_stylesheet(qapp) -> None:
    root = QWidget()
    root.setObjectName("bookshelfRoot")
    header = QLabel()

    preferences = default_preferences()
    preferences["appearance"]["glass_opacity"] = 0.20
    preferences["appearance"]["background_dim"] = 0.20
    preferences["motion"]["visual_effects"] = True
    apply_bookshelf_theme(root, header, preferences, "")
    sheet = root.styleSheet()
    assert "background: rgba(29, 24, 48, 0.200)" in sheet
    assert "background-color: rgba(0, 0, 0, 0.200)" in sheet

    preferences["appearance"]["glass_opacity"] = 0.90
    preferences["appearance"]["background_dim"] = 0.80
    preferences["motion"]["visual_effects"] = False
    apply_bookshelf_theme(root, header, preferences, "")
    sheet = root.styleSheet()
    assert "background: #1D1830;" in sheet
    assert "rgba(29, 24, 48" not in sheet
    assert "background-color: rgba(0, 0, 0, 0.800)" in sheet


def test_reader_font_glass_and_dim_change_stylesheet(qapp) -> None:
    window = QMainWindow()
    preferences = default_preferences()
    preferences["appearance"]["reading_font_size"] = 27
    preferences["appearance"]["glass_opacity"] = 0.40
    preferences["appearance"]["background_dim"] = 0.30
    preferences["motion"]["visual_effects"] = True
    apply_reader_theme(window, preferences, "")
    sheet = window.styleSheet()
    assert "font-size: 27px" in sheet
    assert "background: rgba(29, 24, 48, 0.400)" in sheet
    assert "background: rgba(0, 0, 0, 0.300)" in sheet


def test_theme_and_accent_change_bookshelf_palette(qapp) -> None:
    root = QWidget()
    root.setObjectName("bookshelfRoot")
    header = QLabel()
    preferences = default_preferences()
    apply_bookshelf_theme(root, header, preferences, "")
    assert "#A78BFA" in root.styleSheet()
    assert "#1D1830" in root.styleSheet()

    preferences["theme"] = "Crimson Archive"
    preferences["appearance"]["accent"] = "#123456"
    apply_bookshelf_theme(root, header, preferences, "")
    sheet = root.styleSheet()
    assert "#123456" in sheet
    assert "border-color: #123456" in sheet
    assert "#2A1A1E" in sheet
