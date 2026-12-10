"""Theme application for Yomisenpai's QWidgets chrome.

Ambience/texture profiles remain in preferences.py. This module loads the
data-driven visual themes and appends token-driven rules to the existing
bookshelf, reader, and dialog stylesheets.
"""
from __future__ import annotations

import re
from typing import Any

from mangacrisp_app import theme_engine
from mangacrisp_app.preferences import DEFAULT_THEME, THEME_PROFILES

_HEX_RE = re.compile(r"^#[0-9A-Fa-f]{6}$")


def _clamp_number(value: Any, low: float, high: float, fallback: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        return fallback
    return max(low, min(high, number))


def _rgba(color: str, alpha: float) -> str:
    value = color.lstrip("#")
    if len(value) != 6:
        return color
    red, green, blue = (int(value[index:index + 2], 16) for index in (0, 2, 4))
    return f"rgba({red}, {green}, {blue}, {alpha:.3f})"


def _panel_color(
    tokens: dict[str, str | float],
    preferences: dict[str, Any],
    key: str = "surface",
) -> str:
    """Use a translucent fill only when visual effects are enabled."""
    motion = preferences.get("motion") or {}
    if not bool(motion.get("visual_effects", True)):
        return str(tokens[key])
    alpha = _clamp_number(tokens.get("glass_opacity", 0.62), 0.0, 1.0, 0.62)
    return _rgba(str(tokens[key]), alpha)


def _dim_alpha(tokens: dict[str, str | float]) -> float:
    return _clamp_number(tokens.get("background_dim", 0.0), 0.0, 0.8, 0.0)


def _theme(preferences: dict[str, Any]) -> theme_engine.Theme:
    return theme_engine.resolve_theme(
        str(preferences.get("theme", DEFAULT_THEME)),
        theme_engine.default_user_theme_dir(),
    )


def _tokens(preferences: dict[str, Any]) -> dict[str, str | float]:
    theme = _theme(preferences)
    tokens: dict[str, str | float] = dict(theme.tokens)
    appearance = preferences.get("appearance") or {}

    accent = appearance.get("accent")
    if isinstance(accent, str) and _HEX_RE.fullmatch(accent):
        tokens["accent"] = accent.upper()

    if isinstance(appearance.get("glass_opacity"), (int, float)):
        tokens["glass_opacity"] = _clamp_number(
            appearance["glass_opacity"], 0.0, 1.0, float(tokens["glass_opacity"])
        )
    if isinstance(appearance.get("blur"), (int, float)):
        tokens["blur"] = _clamp_number(
            appearance["blur"], 0.0, 40.0, float(tokens["blur"])
        )
    if isinstance(appearance.get("background_dim"), (int, float)):
        tokens["background_dim"] = _clamp_number(
            appearance["background_dim"], 0.0, 0.8, float(tokens["background_dim"])
        )
    return tokens


def _bookshelf_overlay(
    tokens: dict[str, str | float],
    preferences: dict[str, Any],
) -> str:
    void = str(tokens["void"])
    mid = str(tokens["mid"])
    royal = str(tokens["royal"])
    violet = str(tokens["violet"])
    gold = str(tokens["gold"])
    text = str(tokens["text"])
    secondary = str(tokens["text-secondary"])
    border = str(tokens["border"])
    accent = str(tokens["accent"])
    card_background = _panel_color(tokens, preferences, "surface")
    dim = _dim_alpha(tokens)
    return f"""
QWidget#bookshelfRoot {{ background-color: rgba(0, 0, 0, {dim:.3f}); color: {text}; }}
QWidget#bookshelfRoot QLabel#headerTitle {{
    color: {accent};
    font-family: 'Cormorant Garamond', Georgia, serif;
}}
QWidget#bookshelfRoot QLabel#headerSubtitle,
QWidget#bookshelfRoot QLabel#languageLabel,
QWidget#bookshelfRoot QLabel#libraryLocation,
QWidget#bookshelfRoot QLabel#statusLabel {{ color: {secondary}; }}
QWidget#bookshelfRoot QWidget#librarySummaryCard,
QWidget#bookshelfRoot QWidget#libraryInfoCard,
QWidget#bookshelfRoot QWidget#discoveryBar,
QWidget#bookshelfRoot QWidget#actionBar {{
    background: {card_background};
    border: 1px solid {border};
    border-radius: 14px;
}}
QWidget#bookshelfRoot QWidget#discoveryBar QLabel {{ color: {secondary}; }}
QWidget#bookshelfRoot QLineEdit#bookSearch,
QWidget#bookshelfRoot QComboBox#bookSort,
QWidget#bookshelfRoot QComboBox#readingStatusFilter {{
    background: {void};
    border: 1px solid {border};
    color: {text};
}}
QWidget#bookshelfRoot QLineEdit#bookSearch:focus,
QWidget#bookshelfRoot QComboBox#bookSort:focus,
QWidget#bookshelfRoot QComboBox#readingStatusFilter:focus {{
    border: 2px solid {accent};
}}
QWidget#bookshelfRoot QLineEdit#bookSearch::placeholder {{ color: {secondary}; }}
QWidget#bookshelfRoot QComboBox#bookSort QAbstractItemView,
QWidget#bookshelfRoot QComboBox#readingStatusFilter QAbstractItemView {{
    background: {mid};
    border: 1px solid {border};
    color: {text};
    selection-background-color: {accent};
    selection-color: {void};
}}
QWidget#bookshelfRoot QLabel#libraryCount {{ color: {gold}; }}
QWidget#bookshelfRoot QListWidget#bookGrid {{
    background: {void};
    border: 1px solid {border};
    border-radius: 14px;
}}
QWidget#bookshelfRoot QListWidget#bookGrid::item {{
    background: {card_background};
    border: 1px solid {border};
    border-radius: 12px;
    color: {text};
}}
QWidget#bookshelfRoot QListWidget#bookGrid::item:hover {{
    background: {royal};
    border-color: {violet};
}}
QWidget#bookshelfRoot QListWidget#bookGrid::item:selected {{
    background: {accent};
    border: 2px solid {gold};
    color: {void};
}}
QWidget#bookshelfRoot QPushButton,
QWidget#bookshelfRoot QToolButton {{
    background: {mid};
    border: 1px solid {border};
    color: {text};
}}
QWidget#bookshelfRoot QPushButton:hover,
QWidget#bookshelfRoot QToolButton:hover {{ border-color: {accent}; }}
QWidget#bookshelfRoot QPushButton:pressed,
QWidget#bookshelfRoot QToolButton:pressed {{
    background: {accent};
    color: {void};
}}
QWidget#bookshelfRoot QPushButton:focus,
QWidget#bookshelfRoot QToolButton:focus {{ border: 2px solid {accent}; }}
QWidget#bookshelfRoot QPushButton#primaryButton {{
    background: {accent};
    border: 1px solid {accent};
    color: {void};
}}
QWidget#bookshelfRoot QPushButton#primaryButton:hover {{
    background: {gold};
    border-color: {gold};
}}
QWidget#bookshelfRoot QPushButton:disabled,
QWidget#bookshelfRoot QPushButton#primaryButton:disabled {{
    background: {mid};
    border-color: {border};
    color: {secondary};
}}
QWidget#bookshelfRoot QMenu {{
    background: {mid};
    color: {text};
    border: 1px solid {border};
}}
QWidget#bookshelfRoot QMenu::item:selected {{
    background: {accent};
    color: {void};
}}
QWidget#bookshelfRoot QScrollBar:vertical {{ background: {void}; width: 10px; }}
QWidget#bookshelfRoot QScrollBar::handle:vertical {{
    background: {border};
    border-radius: 5px;
    min-height: 28px;
}}
QWidget#bookshelfRoot QScrollBar::handle:vertical:hover {{ background: {accent}; }}
"""


def _reader_overlay(
    tokens: dict[str, str | float],
    font_size: float,
    preferences: dict[str, Any],
) -> str:
    void = str(tokens["void"])
    mid = str(tokens["mid"])
    text = str(tokens["text"])
    secondary = str(tokens["text-secondary"])
    border = str(tokens["border"])
    accent = str(tokens["accent"])
    controls_background = _panel_color(tokens, preferences, "mid")
    dim = _dim_alpha(tokens)
    return f"""
QMainWindow {{ background: rgba(0, 0, 0, {dim:.3f}); color: {text}; }}
QMainWindow QWidget#controls {{
    background: {controls_background};
    border-left: 1px solid {border};
}}
QMainWindow QWidget#readingControlsOverlay {{
    background: {controls_background};
    border: 1px solid {border};
}}
QMainWindow QPushButton, QMainWindow QComboBox, QMainWindow QSpinBox {{
    background: {mid};
    border: 1px solid {border};
    color: {text};
}}
QMainWindow QPushButton:hover,
QMainWindow QComboBox:hover,
QMainWindow QSpinBox:hover {{ border-color: {accent}; }}
QMainWindow QPushButton:pressed,
QMainWindow QComboBox:pressed,
QMainWindow QSpinBox:pressed {{
    background: {accent};
    color: {void};
}}
QMainWindow QStatusBar {{ color: {secondary}; }}
QMainWindow QWidget {{ font-size: {font_size:g}px; }}
QMainWindow QLabel#pagePane {{ border: 1px solid {border}; }}
QMainWindow QWidget#controls QLabel {{ color: {text}; }}
"""


def _dialog_overlay(tokens: dict[str, str | float]) -> str:
    void = str(tokens["void"])
    mid = str(tokens["mid"])
    royal = str(tokens["royal"])
    text = str(tokens["text"])
    secondary = str(tokens["text-secondary"])
    border = str(tokens["border"])
    accent = str(tokens["accent"])
    return f"""
QDialog, QMessageBox {{ background: {mid}; color: {text}; }}
QDialog QLabel, QMessageBox QLabel {{ color: {text}; }}
QDialog QPushButton, QMessageBox QPushButton {{
    background: {mid};
    border: 1px solid {border};
    color: {text};
}}
QDialog QPushButton:hover, QMessageBox QPushButton:hover {{ border-color: {accent}; }}
QDialog QPushButton:pressed, QMessageBox QPushButton:pressed {{
    background: {accent};
    color: {void};
}}
QDialog QLineEdit, QDialog QComboBox, QDialog QSpinBox,
QMessageBox QLineEdit, QMessageBox QComboBox, QMessageBox QSpinBox {{
    background: {void};
    border: 1px solid {border};
    color: {text};
}}
QDialog QLineEdit:focus, QDialog QComboBox:focus, QDialog QSpinBox:focus,
QMessageBox QLineEdit:focus, QMessageBox QComboBox:focus, QMessageBox QSpinBox:focus {{
    border: 2px solid {accent};
}}
QDialog QTabWidget::pane {{ border: 1px solid {border}; }}
QDialog QTabBar::tab {{
    background: {mid};
    color: {secondary};
    border: 1px solid {border};
    padding: 6px 12px;
}}
QDialog QTabBar::tab:selected {{ background: {royal}; color: {text}; }}
QDialog QScrollArea {{ border: 0; background: transparent; }}
"""


def apply_bookshelf_theme(
    root: Any,
    header: Any,
    preferences: dict[str, Any],
    base_stylesheet: str,
    extra_rule: str | None = None,
) -> None:
    tokens = _tokens(preferences)
    rules = [_bookshelf_overlay(tokens, preferences)]
    if extra_rule:
        rules.append(extra_rule)
    root.setStyleSheet(base_stylesheet + "\n" + "\n".join(rules))
    header.setStyleSheet(
        f"color: {tokens['accent']}; "
        "font-family: 'Cormorant Garamond', Georgia, serif;"
    )


def apply_reader_theme(
    window: Any,
    preferences: dict[str, Any],
    base_stylesheet: str,
    extra_rule: str | None = None,
) -> None:
    tokens = _tokens(preferences)
    appearance = preferences.get("appearance") or {}
    font_size = 19.0
    if isinstance(appearance.get("reading_font_size"), (int, float)):
        font_size = _clamp_number(
            appearance["reading_font_size"], 12.0, 32.0, font_size
        )
    rules = [_reader_overlay(tokens, font_size, preferences)]
    if extra_rule:
        rules.append(extra_rule)
    window.setStyleSheet(base_stylesheet + "\n" + "\n".join(rules))


def apply_dialog_theme(
    dialog: Any,
    preferences: dict[str, Any],
    base_stylesheet: str | None = None,
) -> None:
    tokens = _tokens(preferences)
    overlay = _dialog_overlay(tokens)
    dialog.setStyleSheet(
        (base_stylesheet + "\n" + overlay).strip() if base_stylesheet else overlay
    )


def texture_for_theme(theme: str) -> str | None:
    profile = THEME_PROFILES.get(theme)
    if not profile:
        return None
    texture = profile.get("texture")
    return str(texture) if texture else None
