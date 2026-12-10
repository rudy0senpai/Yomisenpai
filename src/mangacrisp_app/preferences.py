"""Persisted Yomisenpai preferences for sound, ambience, textures, and motion.

The settings file is the same JSON document used by the library and quality
settings. This module adds a single "preferences" object and never removes
existing library or quality keys.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

SETTINGS_KEY = "preferences"

IMMERSIVE_THEMES = (
    "Celestial Library",
    "Sakura Dreams",
    "Crimson Archive",
    "Cyber Archive",
    "Traditional",
    "Midnight",
)
STANDARD_THEMES = ("Light", "Dark", "System", "High contrast")
THEME_CHOICES = IMMERSIVE_THEMES + STANDARD_THEMES
DEFAULT_THEME = "Celestial Library"

SOUND_CATEGORIES = (
    "click",
    "hover",
    "toggle",
    "confirm",
    "error",
    "import",
    "tts",
    "achievement",
)

THEME_PROFILES: dict[str, dict[str, str | None]] = {
    "Celestial Library": {
        "ambience": "celestial-wind.ogg",
        "texture": "paper",
        "accent": "#A78BFA",
        "background": "#100D1B",
    },
    "Sakura Dreams": {
        "ambience": None,
        "texture": None,
        "accent": "#E9A9D0",
        "background": "#171020",
    },
    "Crimson Archive": {
        "ambience": "crimson-fireplace.ogg",
        "texture": "wood",
        "accent": "#C97B6A",
        "background": "#1B1114",
    },
    "Cyber Archive": {
        "ambience": None,
        "texture": None,
        "accent": "#6FB7D9",
        "background": "#0C141B",
    },
    "Traditional": {
        "ambience": "crimson-fireplace.ogg",
        "texture": "wood",
        "accent": "#C9A96A",
        "background": "#17130E",
    },
    "Midnight": {
        "ambience": "celestial-wind.ogg",
        "texture": "paper",
        "accent": "#7C8DBF",
        "background": "#0B0E18",
    },
    "Light": {
        "ambience": None,
        "texture": None,
        "accent": "#5B4B8A",
        "background": "#F6F3FA",
    },
    "Dark": {
        "ambience": None,
        "texture": None,
        "accent": "#A78BFA",
        "background": "#100D1B",
    },
    "System": {
        "ambience": None,
        "texture": None,
        "accent": "#5B4B8A",
        "background": None,
    },
    "High contrast": {
        "ambience": None,
        "texture": None,
        "accent": "#000000",
        "background": "#FFFFFF",
    },
}


def default_preferences() -> dict[str, Any]:
    return {
        "theme": DEFAULT_THEME,
        "sound": {
            "enabled": True,
            "volume": 70,
            "categories": {category: category != "hover" for category in SOUND_CATEGORIES},
        },
        "ambience": {"enabled": False, "volume": 40, "muted": False},
        "textures": {"enabled": False},
        "motion": {"reduce_motion": False, "visual_effects": True},
        "appearance": {
            "accent": None,
            "glass_opacity": 0.62,
            "blur": 14.0,
            "background_dim": 0.55,
            "animation_intensity": 1.0,
            "reading_font_size": 19,
        },
    }


def _clamp_number(value: Any, low: float, high: float, default: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return default
    return max(low, min(high, number))


def _clamp_int(value: Any, low: int, high: int, default: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return default
    return max(low, min(high, number))


def _clamp_volume(value: Any, default: int) -> int:
    try:
        number = int(value)
    except (TypeError, ValueError):
        return default
    return max(0, min(100, number))


def _boolean(value: Any, default: bool) -> bool:
    return value if isinstance(value, bool) else default


def _categories(value: Any) -> dict[str, bool]:
    result = {category: category != "hover" for category in SOUND_CATEGORIES}
    if not isinstance(value, dict):
        return result
    for category in SOUND_CATEGORIES:
        if category in value:
            result[category] = _boolean(value[category], result[category])
    return result


def normalize_preferences(value: Any) -> dict[str, Any]:
    """Return a valid preferences object, filling or repairing missing keys."""
    base = default_preferences()
    if not isinstance(value, dict):
        return base
    result = copy.deepcopy(base)
    result["theme"] = value.get("theme") if value.get("theme") in THEME_CHOICES else DEFAULT_THEME

    sound = value.get("sound")
    if not isinstance(sound, dict):
        sound = {}
    result["sound"] = {
        "enabled": _boolean(sound.get("enabled"), True),
        "volume": _clamp_volume(sound.get("volume"), 70),
        "categories": _categories(sound.get("categories")),
    }

    ambience = value.get("ambience")
    if not isinstance(ambience, dict):
        ambience = {}
    result["ambience"] = {
        "enabled": _boolean(ambience.get("enabled"), False),
        "volume": _clamp_volume(ambience.get("volume"), 40),
        "muted": _boolean(ambience.get("muted"), False),
    }

    textures = value.get("textures")
    if not isinstance(textures, dict):
        textures = {}
    result["textures"] = {"enabled": _boolean(textures.get("enabled"), False)}

    motion = value.get("motion")
    if not isinstance(motion, dict):
        motion = {}
    result["motion"] = {
        "reduce_motion": _boolean(motion.get("reduce_motion"), False),
        "visual_effects": _boolean(motion.get("visual_effects"), True),
    }

    appearance = value.get("appearance")
    if not isinstance(appearance, dict):
        appearance = {}
    accent = appearance.get("accent")
    result["appearance"] = {
        "accent": accent
        if isinstance(accent, str) and len(accent) == 7 and accent.startswith("#")
        else None,
        "glass_opacity": _clamp_number(
            appearance.get("glass_opacity"), 0.0, 1.0, 0.62
        ),
        "blur": _clamp_number(appearance.get("blur"), 0.0, 40.0, 14.0),
        "background_dim": _clamp_number(
            appearance.get("background_dim"), 0.0, 0.8, 0.55
        ),
        "animation_intensity": _clamp_number(
            appearance.get("animation_intensity"), 0.0, 1.0, 1.0
        ),
        "reading_font_size": _clamp_int(
            appearance.get("reading_font_size"), 12, 32, 19
        ),
    }
    return result


def load_preferences(settings_path: Path | None) -> dict[str, Any]:
    path = (settings_path or default_settings_path()).expanduser()
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, UnicodeError, json.JSONDecodeError):
        return default_preferences()
    if not isinstance(data, dict):
        return default_preferences()
    return normalize_preferences(data.get(SETTINGS_KEY))


def save_preferences(settings_path: Path | None, preferences: dict[str, Any]) -> None:
    path = (settings_path or default_settings_path()).expanduser()
    try:
        with path.open("r", encoding="utf-8") as handle:
            data = json.load(handle)
    except (OSError, UnicodeError, json.JSONDecodeError):
        data = {}
    if not isinstance(data, dict):
        data = {}
    data[SETTINGS_KEY] = normalize_preferences(preferences)
    path.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=path.parent) as staging:
        temporary = Path(staging) / path.name
        temporary.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        temporary.replace(path)


def default_settings_path() -> Path:
    from mangacrisp_app.branding import APP_SUPPORT_DIR

    return APP_SUPPORT_DIR / "settings.json"
