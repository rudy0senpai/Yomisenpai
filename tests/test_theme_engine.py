"""Tests for the data-driven theme engine."""
from __future__ import annotations

import json
import tempfile
from pathlib import Path

import pytest

from mangacrisp_app import preferences, theme_engine


def _tokens() -> dict[str, str | float]:
    return dict(theme_engine.load_builtin_theme("Celestial Library").tokens)


def _write_theme(directory: Path, document: dict) -> Path:
    path = directory / "theme.json"
    path.write_text(json.dumps(document), encoding="utf-8")
    return path


def test_builtin_themes_match_choices_and_contrast() -> None:
    assert theme_engine.list_builtin_themes() == preferences.THEME_CHOICES
    assert theme_engine.load_builtin_theme("Celestial Library").name == "Celestial Library"

    for name in theme_engine.list_builtin_themes():
        theme = theme_engine.load_builtin_theme(name)
        ratio = theme_engine.contrast_ratio(theme.color("text"), theme.color("surface"))
        minimum = 7.0 if name == "High contrast" else 4.5
        assert ratio >= minimum, f"{name} text/surface contrast {ratio:.2f} < {minimum}"


def test_valid_theme_round_trip_export_import() -> None:
    source = theme_engine.load_builtin_theme("Cyber Archive")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        exported = theme_engine.export_theme(source, root / "export.json")
        loaded = theme_engine.load_theme_file(exported)
        assert loaded.name == source.name
        assert loaded.tokens == source.tokens

        user_dir = root / "themes"
        imported = theme_engine.import_theme(exported, user_dir)
        assert imported.name == source.name
        assert list(user_dir.glob("*.json"))
        assert theme_engine.resolve_theme(source.name, user_dir) == source


def test_rejects_unknown_top_level_key(tmp_path: Path) -> None:
    document = {"name": "Bad", "tokens": _tokens(), "extra": 1}
    path = _write_theme(tmp_path, document)
    with pytest.raises(theme_engine.ThemeError, match="Unknown theme key"):
        theme_engine.load_theme_file(path)


def test_rejects_unknown_token_key(tmp_path: Path) -> None:
    tokens = _tokens()
    tokens["unknown"] = "#123456"
    path = _write_theme(tmp_path, {"name": "Bad", "tokens": tokens})
    with pytest.raises(theme_engine.ThemeError, match="Unknown theme token"):
        theme_engine.load_theme_file(path)


def test_rejects_missing_token(tmp_path: Path) -> None:
    tokens = _tokens()
    del tokens["gold"]
    path = _write_theme(tmp_path, {"name": "Bad", "tokens": tokens})
    with pytest.raises(theme_engine.ThemeError, match="Missing theme token"):
        theme_engine.load_theme_file(path)


def test_rejects_invalid_hex(tmp_path: Path) -> None:
    tokens = _tokens()
    tokens["accent"] = "violet"
    path = _write_theme(tmp_path, {"name": "Bad", "tokens": tokens})
    with pytest.raises(theme_engine.ThemeError, match="6-digit hex color"):
        theme_engine.load_theme_file(path)


def test_clamps_out_of_range_numbers(tmp_path: Path) -> None:
    tokens = _tokens()
    tokens["glass_opacity"] = -5
    tokens["blur"] = 999
    tokens["background_dim"] = 2
    path = _write_theme(tmp_path, {"name": "Clamped", "tokens": tokens})
    theme = theme_engine.load_theme_file(path)
    assert theme.number("glass_opacity") == 0.0
    assert theme.number("blur") == 40.0
    assert theme.number("background_dim") == 0.8


def test_rejects_oversized_file(tmp_path: Path) -> None:
    path = tmp_path / "huge.json"
    path.write_text("x" * (theme_engine.MAX_THEME_BYTES + 1), encoding="utf-8")
    with pytest.raises(theme_engine.ThemeError, match="too large"):
        theme_engine.load_theme_file(path)


def test_rejects_invalid_json(tmp_path: Path) -> None:
    path = tmp_path / "broken.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(theme_engine.ThemeError, match="Invalid theme JSON"):
        theme_engine.load_theme_file(path)


def test_theme_not_found() -> None:
    with pytest.raises(theme_engine.ThemeError, match="Theme not found"):
        theme_engine.resolve_theme("No Such Theme")


def test_preferences_appearance_defaults_and_clamps() -> None:
    defaults = preferences.default_preferences()["appearance"]
    assert defaults["accent"] is None
    assert defaults["glass_opacity"] == 0.62
    assert defaults["blur"] == 14.0
    assert defaults["background_dim"] == 0.55
    assert defaults["animation_intensity"] == 1.0
    assert defaults["reading_font_size"] == 19

    repaired = preferences.normalize_preferences(
        {
            "appearance": {
                "glass_opacity": 12,
                "blur": -3,
                "background_dim": 9,
                "animation_intensity": 4,
                "reading_font_size": 999,
            }
        }
    )["appearance"]
    assert repaired["glass_opacity"] == 1.0
    assert repaired["blur"] == 0.0
    assert repaired["background_dim"] == 0.8
    assert repaired["animation_intensity"] == 1.0
    assert repaired["reading_font_size"] == 32