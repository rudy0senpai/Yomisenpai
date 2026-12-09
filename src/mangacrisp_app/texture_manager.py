"""Optional paper/wood texture application for Yomisenpai.

Textures are deliberately subtle, optional, and applied only to the bookshelf
or reader window background. They are never placed behind reading text.
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

from mangacrisp_app import resources
from mangacrisp_app.theme import texture_for_theme


class TextureManager:
    def __init__(self, preferences: dict[str, Any], asset_root: Path | None = None) -> None:
        self.preferences = preferences
        self.asset_root = Path(asset_root) if asset_root is not None else resources.texture_root()

    def configure(self, preferences: dict[str, Any]) -> None:
        self.preferences = preferences

    def enabled(self) -> bool:
        return bool(self.preferences.get("textures", {}).get("enabled", False))

    def texture_name(self) -> str | None:
        if not self.enabled():
            return None
        theme = self.preferences.get("theme", "Celestial Library")
        return texture_for_theme(theme)

    def _path(self, name: str) -> Path:
        return self.asset_root / f"{name}_subtle.png"

    def _rule(self, selector: str, preferences: dict[str, Any]) -> str | None:
        if not self.enabled():
            return None
        theme = preferences.get("theme", "Celestial Library")
        name = texture_for_theme(theme)
        if name is None:
            return None
        path = self._path(name)
        if not path.is_file():
            resources.warn_missing(f"texture:{name}", path)
            return None
        return (
            f"{selector} {{"
            f" background-image: url({path.as_uri()});"
            " background-repeat: repeat;"
            " }"
        )

    def root_rule(self, preferences: dict[str, Any]) -> str | None:
        return self._rule("QWidget#bookshelfRoot", preferences)

    def reader_rule(self, preferences: dict[str, Any]) -> str | None:
        return self._rule("QMainWindow", preferences)

    def apply_bookshelf_theme(
        self,
        root: Any,
        header: Any,
        preferences: dict[str, Any],
        base_stylesheet: str,
    ) -> None:
        from mangacrisp_app.theme import apply_bookshelf_theme

        apply_bookshelf_theme(
            root,
            header,
            preferences,
            base_stylesheet,
            self.root_rule(preferences),
        )

    def apply_reader_theme(
        self,
        window: Any,
        preferences: dict[str, Any],
        base_stylesheet: str,
    ) -> None:
        from mangacrisp_app.theme import apply_reader_theme

        apply_reader_theme(
            window,
            preferences,
            base_stylesheet,
            self.reader_rule(preferences),
        )
