"""Central, lightweight sound playback for Yomisenpai.

Uses one QSoundEffect per category and stops the previous global sound before
playing a new one. This keeps UI feedback quick and prevents overlapping
effects. Missing optional files are skipped with a diagnostic; the app still
runs.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from mangacrisp_app import resources
from mangacrisp_app.preferences import SOUND_CATEGORIES

try:
    from PySide6.QtCore import QUrl
    from PySide6.QtMultimedia import QSoundEffect

    MULTIMEDIA_OK = True
except ImportError:  # pragma: no cover - depends on the Qt build
    QUrl = None  # type: ignore[assignment]
    QSoundEffect = None  # type: ignore[assignment]
    MULTIMEDIA_OK = False


SOUND_FILES = {
    "click": "click.ogg",
    "hover": "hover.ogg",
    "toggle": "toggle.ogg",
    "confirm": "confirm.ogg",
    "error": "error.ogg",
    "import": "import.ogg",
    "tts": "tts.ogg",
    "achievement": "achievement.ogg",
}

CATEGORY_GAIN = {
    "click": 0.60,
    "hover": 0.35,
    "toggle": 0.70,
    "confirm": 0.80,
    "error": 0.90,
    "import": 0.80,
    "tts": 0.80,
    "achievement": 0.90,
}


class SoundManager:
    def __init__(self, preferences: dict[str, Any], asset_root: Path | None = None) -> None:
        self.preferences = preferences
        self.asset_root = Path(asset_root) if asset_root is not None else resources.sound_root()
        self._effects: dict[str, Any] = {}
        self._available: dict[str, bool] = {}
        self._current: Any = None
        self._load()

    def _load(self) -> None:
        if not MULTIMEDIA_OK:
            return
        for category in SOUND_CATEGORIES:
            filename = SOUND_FILES.get(category)
            if filename is None:
                self._available[category] = False
                continue
            path = self.asset_root / filename
            if not path.is_file():
                self._available[category] = False
                resources.warn_missing(f"sound:{category}", path)
                continue
            effect = QSoundEffect()
            effect.setSource(QUrl.fromLocalFile(str(path)))
            self._effects[category] = effect
            self._available[category] = True

    def configure(self, preferences: dict[str, Any]) -> None:
        self.preferences = preferences

    def _volume_for(self, category: str) -> float:
        sound = self.preferences.get("sound", {})
        master = max(0.0, min(1.0, int(sound.get("volume", 70)) / 100.0))
        gain = CATEGORY_GAIN.get(category, 0.8)
        return master * gain

    def play(self, category: str, volume_scale: float = 1.0) -> None:
        sound = self.preferences.get("sound", {})
        if not sound.get("enabled", True):
            return
        if not sound.get("categories", {}).get(category, True):
            return
        effect = self._effects.get(category)
        if effect is None or not self._available.get(category, False):
            return
        if self._current is not None and self._current is not effect:
            self._current.stop()
        effect.setVolume(max(0.0, min(1.0, self._volume_for(category) * volume_scale)))
        effect.play()
        self._current = effect

    def play_click(self) -> None:
        self.play("click")

    def play_hover(self) -> None:
        self.play("hover")

    def play_toggle(self) -> None:
        self.play("toggle")

    def play_confirm(self) -> None:
        self.play("confirm")

    def play_error(self) -> None:
        self.play("error")

    def play_import(self) -> None:
        self.play("import")

    def play_tts_completed(self) -> None:
        self.play("tts")

    def play_achievement(self) -> None:
        self.play("achievement")

    def stop_all(self) -> None:
        if self._current is not None:
            self._current.stop()
            self._current = None

    def shutdown(self) -> None:
        self.stop_all()
        for effect in self._effects.values():
            effect.stop()

    def is_available(self, category: str) -> bool:
        return self._available.get(category, False)
