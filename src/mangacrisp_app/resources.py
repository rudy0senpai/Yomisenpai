"""Asset discovery, font loading, and typography for Yomisenpai.

The same layout is used in a source checkout and in PyInstaller one-folder
builds: assets live under <root>/assets in development and under
sys._MEIPASS/assets when bundled with --add-data.
"""
from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable

PACKAGE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PACKAGE_DIR.parents[1]
FROZEN = bool(getattr(sys, "frozen", False))
BASE_DIR = Path(getattr(sys, "_MEIPASS", PROJECT_ROOT)) if FROZEN else PROJECT_ROOT
ASSET_ROOT = BASE_DIR / "assets"

_FONT_FILES = {
    "cormorant": ASSET_ROOT / "fonts" / "CormorantGaramond-Variable.ttf",
    "cormorant-italic": ASSET_ROOT / "fonts" / "CormorantGaramond-Italic-Variable.ttf",
    "outfit": ASSET_ROOT / "fonts" / "Outfit-Variable.ttf",
}
_ICON_FILES = {
    "256": ASSET_ROOT / "branding" / "icons" / "256.png",
    "1024": ASSET_ROOT / "branding" / "icons" / "1024.png",
    "master": ASSET_ROOT / "branding" / "ICON.png",
    "windows": ASSET_ROOT / "branding" / "Yomisenpai.ico",
}
_SOUND_DIR = ASSET_ROOT / "audio" / "interface"
_AMBIENCE_DIR = ASSET_ROOT / "audio" / "ambience"
_TEXTURE_DIR = ASSET_ROOT / "textures"
_THEME_DIR = ASSET_ROOT / "themes"

_LOGGED: set[str] = set()


def resource(*parts: str) -> Path:
    """Return a project or packaged asset path without requiring it to exist."""
    return ASSET_ROOT.joinpath(*parts)


def sound(name: str) -> Path:
    return _SOUND_DIR / name


def ambience(name: str) -> Path:
    return _AMBIENCE_DIR / name


def texture(name: str) -> Path:
    return _TEXTURE_DIR / name


def sound_root() -> Path:
    return _SOUND_DIR


def ambience_root() -> Path:
    return _AMBIENCE_DIR


def texture_root() -> Path:
    return _TEXTURE_DIR


def theme_root() -> Path:
    return _THEME_DIR


def icon(name: str) -> Path:
    return _ICON_FILES[name]


def warn_missing(label: str, path: Path) -> None:
    if label in _LOGGED:
        return
    _LOGGED.add(label)
    print(f"[Yomisenpai assets] missing optional asset {label}: {path}", file=sys.stderr)


def require_asset(label: str, path: Path) -> Path:
    """Return an existing asset or log a useful diagnostic and return the path."""
    if not path.is_file():
        warn_missing(label, path)
    return path


def register_fonts() -> dict[str, int]:
    """Register bundled fonts with Qt. Missing fonts are skipped, not fatal."""
    try:
        from PySide6.QtGui import QFontDatabase
    except ImportError:
        return {}
    database = QFontDatabase
    registered: dict[str, int] = {}
    for key, path in _FONT_FILES.items():
        if not path.is_file():
            warn_missing(f"font:{key}", path)
            continue
        font_id = database.addApplicationFont(str(path))
        if font_id < 0:
            warn_missing(f"font-load:{key}", path)
            continue
        registered[key] = font_id
    return registered


def apply_typography(app: object) -> None:
    """Set Outfit as the UI font and keep Cormorant Garamond for headings.

    Call after QApplication exists. Missing fonts are skipped by register_fonts.
    """
    register_fonts()
    try:
        from PySide6.QtGui import QFont
    except ImportError:
        return

    ui_families = ["Outfit", "Segoe UI", "Noto Sans", "sans-serif"]
    ui = QFont("Outfit")
    ui.setFamilies(ui_families)
    ui.setPointSize(10)
    app.setFont(ui)


def app_icon() -> object:
    """Return a QIcon from the highest-resolution available official icon."""
    try:
        from PySide6.QtGui import QIcon
    except ImportError:
        return None
    for key in ("256", "1024", "master"):
        path = _ICON_FILES[key]
        if path.is_file():
            return QIcon(str(path))
    warn_missing("icon", _ICON_FILES["master"])
    return QIcon()


def font_files() -> Iterable[Path]:
    return _FONT_FILES.values()


def font_entries() -> dict[str, Path]:
    return _FONT_FILES


def icon_paths() -> Iterable[Path]:
    return _ICON_FILES.values()
