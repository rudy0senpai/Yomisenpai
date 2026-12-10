from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from unittest.mock import Mock

import pytest
from PIL import Image
from PySide6.QtCore import QEvent
from PySide6.QtWidgets import QCheckBox, QPushButton

from mangacrisp_app.about_dialog import AboutDialog
from mangacrisp_app.bookshelf import BookshelfWindow, _SoundEventFilter
from mangacrisp_app.library import LibraryPaths, LibraryService, save_library_settings
from mangacrisp_app.preferences import (
    SOUND_CATEGORIES,
    default_preferences,
    load_preferences,
    normalize_preferences,
    save_preferences,
)
from mangacrisp_app.resources import (
    apply_typography,
    font_files,
    icon,
    register_fonts,
    resource,
)
from mangacrisp_app.settings_dialog import SettingsDialog
from mangacrisp_app.sound_manager import SoundManager
from mangacrisp_app.ambience_manager import AmbienceManager
from mangacrisp_app.texture_manager import TextureManager


@pytest.fixture
def bookshelf(qapp, tmp_path: Path):
    paths = LibraryPaths.for_base_dir(tmp_path / "state")
    save_library_settings(paths, library_dir_confirmed=True)
    library = LibraryService.open(paths)
    window = BookshelfWindow(library)
    yield window, library, paths
    window.close()
    library.close()
    qapp.processEvents()


def test_icon_master_variants_and_windows_ico() -> None:
    master = resource("branding", "ICON.png")
    assert master.is_file()
    with Image.open(master) as image:
        assert image.mode == "RGBA"
        assert image.getchannel("A").getextrema() == (0, 255)

    for size in (16, 24, 32, 48, 64, 128, 256, 512, 1024):
        path = resource("branding", "icons", f"{size}.png")
        assert path.is_file()
        with Image.open(path) as image:
            assert image.size == (size, size)
            assert image.mode == "RGBA"

    assert icon("windows").is_file()
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, "tools/generate_icons.py", "--verify"],
        cwd=root,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr


def test_fonts_are_bundled_and_applied(qapp) -> None:
    paths = list(font_files())
    assert len(paths) == 3
    assert all(path.is_file() for path in paths)
    registered = register_fonts()
    assert registered.get("outfit") is not None
    assert registered.get("cormorant") is not None
    apply_typography(qapp)
    from PySide6.QtWidgets import QLabel

    probe = QLabel("font probe")
    assert probe.font().family() == "Outfit"
    assert probe.font().pointSize() == 10


def test_preferences_roundtrip_and_repair(tmp_path: Path) -> None:
    path = tmp_path / "settings.json"
    preferences = default_preferences()
    preferences["theme"] = "Crimson Archive"
    preferences["sound"]["volume"] = 33
    preferences["ambience"]["enabled"] = True
    preferences["textures"]["enabled"] = True
    preferences["motion"]["reduce_motion"] = True
    save_preferences(path, preferences)
    assert load_preferences(path) == preferences

    path.write_text("{not valid json", encoding="utf-8")
    assert load_preferences(path) == default_preferences()

    repaired = normalize_preferences(
        {
            "theme": "Not A Theme",
            "sound": {"volume": -5, "categories": {"click": False}},
            "ambience": {"volume": 999},
        }
    )
    assert repaired["theme"] == "Celestial Library"
    assert repaired["sound"]["volume"] == 0
    assert repaired["sound"]["categories"]["click"] is False
    assert repaired["ambience"]["volume"] == 100


def test_sound_manager_loads_and_respects_disabled_state() -> None:
    manager = SoundManager(default_preferences())
    try:
        for category in SOUND_CATEGORIES:
            assert manager.is_available(category)
        manager.play("click")
        disabled = default_preferences()
        disabled["sound"]["enabled"] = False
        manager.configure(disabled)
        manager.play("click")
    finally:
        manager.shutdown()


def test_ambience_manager_disabled_by_default_and_tts_ducking() -> None:
    manager = AmbienceManager(default_preferences())
    try:
        assert manager.should_play() is False

        preferences = default_preferences()
        preferences["ambience"]["enabled"] = True
        preferences["theme"] = "Celestial Library"
        manager.configure(preferences)
        assert manager.should_play() is True

        manager.set_tts_active(True)
        assert manager.should_play() is False
        manager.set_tts_active(False)
        assert manager.should_play() is True

        manager.set_muted(True)
        assert manager.should_play() is False
        manager.set_muted(False)
        assert manager.should_play() is True

        manager.set_theme("Sakura Dreams")
        assert manager.should_play() is False
        manager.set_theme("Midnight")
        assert manager.should_play() is True
    finally:
        manager.shutdown()


def test_texture_manager_maps_paper_and_wood_to_their_themes(qapp) -> None:
    manager = TextureManager(default_preferences())
    cases = {
        "Celestial Library": "paper",
        "Midnight": "paper",
        "Crimson Archive": "wood",
        "Traditional": "wood",
        "Sakura Dreams": None,
    }
    for theme, expected in cases.items():
        preferences = default_preferences()
        preferences["textures"]["enabled"] = expected is not None
        preferences["theme"] = theme
        manager.configure(preferences)
        assert manager.texture_name() == expected
        if expected is None:
            assert manager.root_rule(preferences) is None
            continue
        rule = manager.root_rule(preferences)
        assert rule is not None
        assert f"{expected}_subtle.png" in rule


def test_ambience_manager_maps_themes_to_cc0_beds() -> None:
    cases = {
        "Celestial Library": "celestial-wind.ogg",
        "Midnight": "celestial-wind.ogg",
        "Crimson Archive": "crimson-fireplace.ogg",
        "Traditional": "crimson-fireplace.ogg",
    }
    for theme, expected in cases.items():
        manager = AmbienceManager(default_preferences())
        preferences = default_preferences()
        preferences["ambience"]["enabled"] = True
        preferences["theme"] = theme
        manager.configure(preferences)
        assert manager._ambience_name() == expected
        assert manager.should_play() is True
        assert manager._path().name == expected
        assert manager._path().is_file()
        manager.shutdown()


def test_settings_dialog_persists_and_applies(qapp, bookshelf) -> None:
    window, library, paths = bookshelf
    applied = []

    def apply(preferences) -> None:
        applied.append(preferences)
        window._apply_preferences(preferences)

    dialog = SettingsDialog(
        window.preferences,
        paths.settings_path,
        window,
        on_applied=apply,
    )
    dialog.theme_appearance.setCurrentText("Crimson Archive")
    dialog.ambience_enabled.setChecked(True)
    dialog.ambience_volume.setValue(60)
    dialog.ambience_muted.setChecked(True)
    dialog.textures_enabled.setChecked(True)
    dialog.sound_enabled.setChecked(False)
    dialog.sound_volume.setValue(42)
    dialog.category_boxes["click"].setChecked(False)

    dialog._save()

    assert applied
    saved = json.loads(paths.settings_path.read_text(encoding="utf-8"))["preferences"]
    assert saved["theme"] == "Crimson Archive"
    assert saved["sound"]["enabled"] is False
    assert saved["sound"]["volume"] == 42
    assert saved["sound"]["categories"]["click"] is False
    assert saved["ambience"] == {"enabled": True, "volume": 60, "muted": True}
    assert saved["textures"]["enabled"] is True
    assert saved["motion"]["reduce_motion"] is False
    assert window.preferences["theme"] == "Crimson Archive"
    assert window.texture_manager.texture_name() == "wood"
    assert "#C97B6A" in window.header.styleSheet()


def test_settings_dialog_check_assets(qapp, bookshelf) -> None:
    window, library, paths = bookshelf
    dialog = SettingsDialog(window.preferences, paths.settings_path, window)
    dialog.asset_check_button.click()
    assert "All bundled assets found" in dialog.asset_status.text()
    dialog.close()


def test_bookshelf_icon_and_default_theme(qapp, bookshelf) -> None:
    window, library, paths = bookshelf
    assert not window.windowIcon().isNull()
    assert "#A78BFA" in window.header.styleSheet()
    assert "Cormorant Garamond" in window.header.styleSheet()

    preferences = default_preferences()
    preferences["theme"] = "Crimson Archive"
    preferences["textures"]["enabled"] = True
    window._apply_preferences(preferences)
    assert window.preferences["theme"] == "Crimson Archive"
    assert window.texture_manager.texture_name() == "wood"
    assert "wood_subtle.png" in window.bookshelf_page.styleSheet()
    assert "#C97B6A" in window.header.styleSheet()


def test_about_dialog_constructs(qapp, bookshelf) -> None:
    window, library, paths = bookshelf
    dialog = AboutDialog(window)
    assert dialog is not None
    dialog.close()


def test_sound_event_filter_click_toggle_and_hover(qapp, bookshelf) -> None:
    window, library, paths = bookshelf
    manager = window.sound_manager
    manager.play_click = Mock()
    manager.play_toggle = Mock()
    manager.play_hover = Mock()
    event_filter = _SoundEventFilter(manager)

    button = QPushButton("Click")
    toggle = QCheckBox("Toggle")
    event_filter.eventFilter(button, QEvent(QEvent.Type.MouseButtonRelease))
    event_filter.eventFilter(toggle, QEvent(QEvent.Type.MouseButtonRelease))
    event_filter.eventFilter(button, QEvent(QEvent.Type.Enter))

    manager.play_click.assert_called_once_with()
    manager.play_toggle.assert_called_once_with()
    manager.play_hover.assert_called_once_with()
