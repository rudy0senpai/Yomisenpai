"""Small visual theme profiles for Yomisenpai.

The profiles drive ambience selection, optional texture selection, and a
restrained background/heading tint. Full visual theming belongs to the later
shell work; this keeps the existing QWidgets layout intact.
"""
from __future__ import annotations

from typing import Any

from mangacrisp_app.preferences import DEFAULT_THEME, THEME_PROFILES


def _profile(preferences: dict[str, Any]) -> dict[str, str | None]:
    theme = preferences.get("theme", DEFAULT_THEME)
    return THEME_PROFILES.get(theme, THEME_PROFILES[DEFAULT_THEME])


def texture_for_theme(theme: str) -> str | None:
    profile = THEME_PROFILES.get(theme)
    if not profile:
        return None
    texture = profile.get("texture")
    return str(texture) if texture else None


def apply_bookshelf_theme(
    root: Any,
    header: Any,
    preferences: dict[str, Any],
    base_stylesheet: str,
    extra_rule: str | None = None,
) -> None:
    profile = _profile(preferences)
    background = str(profile.get("background") or "#100D1B")
    accent = str(profile.get("accent") or "#A78BFA")
    rules = [
        f"QWidget#bookshelfRoot {{ background-color: {background}; }}",
        "QLabel#headerTitle {"
        f" color: {accent};"
        " font-family: 'Cormorant Garamond', Georgia, serif;",
        "}",
    ]
    if extra_rule:
        rules.append(extra_rule)
    root.setStyleSheet(base_stylesheet + "\n" + "\n".join(rules))
    header.setStyleSheet(
        f"color: {accent}; font-family: 'Cormorant Garamond', Georgia, serif;"
    )


def apply_reader_theme(
    window: Any,
    preferences: dict[str, Any],
    base_stylesheet: str,
    extra_rule: str | None = None,
) -> None:
    profile = _profile(preferences)
    background = str(profile.get("background") or "#100D1B")
    rules = [f"QMainWindow {{ background-color: {background}; }}"]
    if extra_rule:
        rules.append(extra_rule)
    window.setStyleSheet(base_stylesheet + "\n" + "\n".join(rules))
