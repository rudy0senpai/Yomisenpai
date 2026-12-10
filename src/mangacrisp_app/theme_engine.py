"""Data-driven theme loading, validation, import, and export.

Theme files are inert JSON. This module never imports, compiles, or executes
theme contents: it parses JSON, validates the schema, clamps numeric ranges,
and returns plain token values.
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from mangacrisp_app.branding import APP_SUPPORT_DIR

MAX_THEME_BYTES = 64 * 1024

TOKEN_KEYS = (
    "void",
    "mid",
    "royal",
    "violet",
    "gold",
    "text",
    "text-secondary",
    "surface",
    "border",
    "accent",
    "glass_opacity",
    "blur",
    "background_dim",
)
COLOR_KEYS = TOKEN_KEYS[:10]
NUMBER_KEYS = TOKEN_KEYS[10:]
HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")

BUILTIN_THEMES = {
    "Celestial Library": "celestial_library.json",
    "Sakura Dreams": "sakura_dreams.json",
    "Crimson Archive": "crimson_archive.json",
    "Cyber Archive": "cyber_archive.json",
    "Traditional": "traditional.json",
    "Midnight": "midnight.json",
    "Light": "light.json",
    "Dark": "dark.json",
    "System": "system.json",
    "High contrast": "high_contrast.json",
}
BUILTIN_THEME_NAMES = tuple(BUILTIN_THEMES)


class ThemeError(ValueError):
    """Raised when a theme file is missing, malformed, or invalid."""


@dataclass(frozen=True)
class Theme:
    name: str
    tokens: dict[str, str | float]

    def color(self, key: str) -> str:
        return str(self.tokens[key])

    def number(self, key: str) -> float:
        return float(self.tokens[key])


def _safe_stem(name: str) -> str:
    value = re.sub(r"[^A-Za-z0-9._ -]+", "-", name).strip(" .-")
    return (value or "theme")[:80]


def _validate_document(document: Any, source: str) -> Theme:
    if not isinstance(document, dict):
        raise ThemeError(f"Theme root must be a JSON object ({source}).")

    unknown = sorted(set(document) - {"name", "tokens"})
    if unknown:
        raise ThemeError(f"Unknown theme key(s) in {source}: {', '.join(unknown)}")

    name = document.get("name")
    if not isinstance(name, str) or not name.strip():
        raise ThemeError(f"Theme 'name' must be a non-empty string ({source}).")

    tokens = document.get("tokens")
    if not isinstance(tokens, dict):
        raise ThemeError(f"Theme 'tokens' must be a JSON object ({source}).")

    unknown = sorted(set(tokens) - set(TOKEN_KEYS))
    if unknown:
        raise ThemeError(
            f"Unknown theme token(s) in {source}: {', '.join(unknown)}"
        )

    missing = [key for key in TOKEN_KEYS if key not in tokens]
    if missing:
        raise ThemeError(
            f"Missing theme token(s) in {source}: {', '.join(missing)}"
        )

    clean: dict[str, str | float] = {}
    for key in COLOR_KEYS:
        value = tokens[key]
        if not isinstance(value, str) or not HEX_RE.fullmatch(value):
            raise ThemeError(
                f"Theme token '{key}' must be a 6-digit hex color such as "
                f"'#A78BFA' ({source})."
            )
        clean[key] = value.upper()

    for key in NUMBER_KEYS:
        value = tokens[key]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ThemeError(f"Theme token '{key}' must be a number ({source}).")
        number = float(value)
        if key == "glass_opacity":
            number = max(0.0, min(1.0, number))
        elif key == "blur":
            number = max(0.0, min(40.0, number))
        else:
            number = max(0.0, min(0.8, number))
        clean[key] = number

    return Theme(name=name.strip(), tokens=clean)


def load_theme_file(path: str | Path) -> Theme:
    """Load and validate one theme JSON file without executing it."""
    theme_path = Path(path)
    if not theme_path.is_file():
        raise ThemeError(f"Theme file not found: {theme_path}")
    try:
        size = theme_path.stat().st_size
    except OSError as exc:
        raise ThemeError(f"Cannot read theme file {theme_path}: {exc}") from exc
    if size > MAX_THEME_BYTES:
        raise ThemeError(
            f"Theme file is too large: {size} bytes (limit {MAX_THEME_BYTES})."
        )
    try:
        raw = theme_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as exc:
        raise ThemeError(f"Cannot read theme file {theme_path}: {exc}") from exc
    try:
        document = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ThemeError(
            f"Invalid theme JSON in {theme_path.name}: {exc.msg} "
            f"(line {exc.lineno}, column {exc.colno})."
        ) from exc
    return _validate_document(document, theme_path.name)


def load_builtin_theme(name: str) -> Theme:
    from mangacrisp_app import resources

    filename = BUILTIN_THEMES.get(name)
    if filename is None:
        raise ThemeError(f"Unknown built-in theme: {name}")
    return load_theme_file(resources.theme_root() / filename)


def default_user_theme_dir() -> Path:
    return APP_SUPPORT_DIR / "themes"


def _user_theme_map(user_theme_dir: str | Path | None) -> dict[str, Theme]:
    directory = Path(user_theme_dir or default_user_theme_dir())
    themes: dict[str, Theme] = {}
    if not directory.is_dir():
        return themes
    for path in sorted(directory.glob("*.json")):
        try:
            theme = load_theme_file(path)
        except ThemeError:
            # An invalid user theme must not prevent the built-in themes from
            # loading; the import dialog reports the specific file on next use.
            continue
        themes[theme.name] = theme
    return themes


def list_builtin_themes() -> tuple[str, ...]:
    return BUILTIN_THEME_NAMES


def list_user_themes(user_theme_dir: str | Path | None = None) -> list[Theme]:
    return list(_user_theme_map(user_theme_dir).values())


def resolve_theme(
    name: str,
    user_theme_dir: str | Path | None = None,
) -> Theme:
    if name == "System":
        # Qt 6 exposes the OS colour scheme through QStyleHints. Without a
        # QApplication (for example in a pure unit test), fall back to the
        # shipped System tokens rather than importing Qt at module load.
        try:
            from PySide6.QtCore import Qt
            from PySide6.QtWidgets import QApplication

            app = QApplication.instance()
            if app is not None:
                name = (
                    "Dark"
                    if app.styleHints().colorScheme() == Qt.ColorScheme.Dark
                    else "Light"
                )
        except Exception:
            pass
    if name in BUILTIN_THEMES:
        return load_builtin_theme(name)
    themes = _user_theme_map(user_theme_dir)
    if name in themes:
        return themes[name]
    raise ThemeError(f"Theme not found: {name}")


def export_theme(theme: Theme, destination: str | Path) -> Path:
    target = Path(destination)
    if target.is_dir():
        target = target / f"{_safe_stem(theme.name)}.json"
    elif target.suffix.lower() != ".json":
        target = target.with_suffix(".json")
    target.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "name": theme.name,
        "tokens": {key: theme.tokens[key] for key in TOKEN_KEYS},
    }
    target.write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    return target


def import_theme(
    source: str | Path,
    user_theme_dir: str | Path | None = None,
) -> Theme:
    theme = load_theme_file(source)
    directory = Path(user_theme_dir or default_user_theme_dir())
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / f"{_safe_stem(theme.name)}.json"
    if target.exists():
        stem = target.stem
        index = 2
        while True:
            candidate = directory / f"{stem}-{index}.json"
            if not candidate.exists():
                target = candidate
                break
            index += 1
    export_theme(theme, target)
    return theme


def _hex_rgb(value: str) -> tuple[float, float, float]:
    value = value.lstrip("#")
    return tuple(int(value[index : index + 2], 16) / 255 for index in (0, 2, 4))


def relative_luminance(color: str) -> float:
    red, green, blue = _hex_rgb(color)
    values: list[float] = []
    for channel in (red, green, blue):
        values.append(
            channel / 12.92
            if channel <= 0.04045
            else ((channel + 0.055) / 1.055) ** 2.4
        )
    red_value, green_value, blue_value = values
    return 0.2126 * red_value + 0.7152 * green_value + 0.0722 * blue_value


def contrast_ratio(foreground: str, background: str) -> float:
    light = max(relative_luminance(foreground), relative_luminance(background))
    dark = min(relative_luminance(foreground), relative_luminance(background))
    return (light + 0.05) / (dark + 0.05)