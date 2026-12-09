"""Theme ambience playback for Yomisenpai.

Ambience is off by default. It loops the selected theme's CC0 bed, ducks to
silence while TTS narration is active, and stops when the user disables it or
the window closes. Missing optional files never crash the app.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from mangacrisp_app import resources
from mangacrisp_app.preferences import (
    DEFAULT_THEME,
    THEME_PROFILES,
)

try:
    from PySide6.QtCore import QUrl
    from PySide6.QtMultimedia import QSoundEffect

    MULTIMEDIA_OK = True
except ImportError:  # pragma: no cover - depends on the Qt build
    QUrl = None  # type: ignore[assignment]
    QSoundEffect = None  # type: ignore[assignment]
    MULTIMEDIA_OK = False


class AmbienceManager:
    def __init__(self, preferences: dict[str, Any], asset_root: Path | None = None) -> None:
        self.preferences = preferences
        self.asset_root = Path(asset_root) if asset_root is not None else resources.ambience_root()
        self._effect: Any = None
        self._loaded_key: tuple[str, str] | None = None
        self._tts_active = False
        if MULTIMEDIA_OK:
            self._effect = QSoundEffect()

    def configure(self, preferences: dict[str, Any]) -> None:
        self.preferences = preferences
        self.refresh()

    def _theme(self) -> str:
        theme = self.preferences.get("theme", DEFAULT_THEME)
        return theme if theme in THEME_PROFILES else DEFAULT_THEME

    def _profile(self) -> dict[str, str | None]:
        return THEME_PROFILES.get(self._theme(), {})

    def _ambience_name(self) -> str | None:
        name = self._profile().get("ambience")
        return str(name) if name else None

    def _path(self) -> Path | None:
        name = self._ambience_name()
        if name is None:
            return None
        return self.asset_root / name

    def _volume(self) -> float:
        ambience = self.preferences.get("ambience", {})
        master = max(0.0, min(1.0, int(ambience.get("volume", 40)) / 100.0))
        return master * 0.8

    def _desired(self) -> bool:
        ambience = self.preferences.get("ambience", {})
        return (
            bool(ambience.get("enabled", False))
            and not bool(ambience.get("muted", False))
            and self._volume() > 0.0
            and not self._tts_active
            and self._path() is not None
        )

    def refresh(self) -> None:
        if not MULTIMEDIA_OK or self._effect is None:
            return
        if not self._desired():
            self.stop()
            return
        path = self._path()
        assert path is not None
        if not path.is_file():
            resources.warn_missing(f"ambience:{self._theme()}", path)
            self.stop()
            return
        key = (self._theme(), path.name)
        if key != self._loaded_key:
            self._effect.stop()
            self._effect.setSource(QUrl.fromLocalFile(str(path)))
            self._effect.setLoopCount(QSoundEffect.Loop.Infinite.value)
            self._loaded_key = key
        self._effect.setVolume(self._volume())
        if not self._effect.isPlaying():
            self._effect.play()

    def set_theme(self, theme: str) -> None:
        preferences = dict(self.preferences)
        preferences["theme"] = theme if theme in THEME_PROFILES else DEFAULT_THEME
        self.configure(preferences)

    def set_enabled(self, enabled: bool) -> None:
        preferences = dict(self.preferences)
        ambience = dict(preferences.get("ambience", {}))
        ambience["enabled"] = bool(enabled)
        preferences["ambience"] = ambience
        self.configure(preferences)

    def set_volume(self, volume: int) -> None:
        preferences = dict(self.preferences)
        ambience = dict(preferences.get("ambience", {}))
        ambience["volume"] = max(0, min(100, int(volume)))
        preferences["ambience"] = ambience
        self.configure(preferences)

    def set_muted(self, muted: bool) -> None:
        preferences = dict(self.preferences)
        ambience = dict(preferences.get("ambience", {}))
        ambience["muted"] = bool(muted)
        preferences["ambience"] = ambience
        self.configure(preferences)

    def set_tts_active(self, active: bool) -> None:
        self._tts_active = bool(active)
        if self._tts_active:
            self.stop()
        else:
            self.refresh()

    def stop(self) -> None:
        if self._effect is not None:
            self._effect.stop()
        self._loaded_key = None

    def shutdown(self) -> None:
        self.stop()

    def is_playing(self) -> bool:
        return self._effect is not None and self._effect.isPlaying()

    def should_play(self) -> bool:
        """True when the manager wants to play, independent of the audio backend."""
        return self._desired()

    def status(self) -> str:
        if self._effect is None:
            return "unavailable"
        return str(self._effect.status())
