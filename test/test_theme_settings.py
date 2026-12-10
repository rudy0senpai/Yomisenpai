"""Settings dialog coverage for appearance controls and theme import/export."""
from __future__ import annotations

from pathlib import Path

from mangacrisp_app.preferences import default_preferences
from mangacrisp_app.settings_dialog import SettingsDialog


def test_settings_dialog_collects_appearance(qapp, tmp_path: Path) -> None:
    preferences = default_preferences()
    preferences["theme"] = "Crimson Archive"
    dialog = SettingsDialog(preferences, tmp_path / "settings.json")
    try:
        assert dialog.accent_hex == "#C97B6A"

        dialog.glass_slider.setValue(35)
        dialog.blur_slider.setValue(22)
        dialog.dim_slider.setValue(60)
        dialog.animation_slider.setValue(0)
        dialog.font_size_spin.setValue(24)

        collected = dialog._collect()
        appearance = collected["appearance"]
        assert appearance["accent"] == "#C97B6A"
        assert appearance["glass_opacity"] == 0.35
        assert appearance["blur"] == 22.0
        assert appearance["background_dim"] == 0.60
        assert appearance["animation_intensity"] == 0.0
        assert appearance["reading_font_size"] == 24

        dialog.theme_appearance.setCurrentText("Sakura Dreams")
        assert dialog.accent_hex == "#D98FB5"
    finally:
        dialog.close()