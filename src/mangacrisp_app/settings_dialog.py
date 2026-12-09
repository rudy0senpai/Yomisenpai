"""Yomisenpai settings dialog for sound, ambience, textures, and motion."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from mangacrisp_app import resources
from mangacrisp_app.preferences import (
    SOUND_CATEGORIES,
    THEME_CHOICES,
    THEME_PROFILES,
    default_preferences,
    load_preferences,
    normalize_preferences,
    save_preferences,
)

try:
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QIcon
    from PySide6.QtWidgets import (
        QCheckBox,
        QComboBox,
        QDialog,
        QDialogButtonBox,
        QFormLayout,
        QHBoxLayout,
        QLabel,
        QPushButton,
        QSlider,
        QTabWidget,
        QVBoxLayout,
        QWidget,
    )
except ImportError:  # pragma: no cover - the app requires Qt
    Qt = None  # type: ignore[assignment]
    QIcon = None  # type: ignore[assignment]
    QCheckBox = QComboBox = QDialog = QDialogButtonBox = QFormLayout = QHBoxLayout = None
    QLabel = QPushButton = QSlider = QTabWidget = QVBoxLayout = QWidget = object


CATEGORY_LABELS = {
    "click": "Button click",
    "hover": "Hover (optional)",
    "toggle": "Toggle",
    "confirm": "Confirmation",
    "error": "Error",
    "import": "Import completed",
    "tts": "TTS generation completed",
    "achievement": "Achievement unlocked",
}


class SettingsDialog(QDialog):
    def __init__(
        self,
        preferences: dict[str, Any],
        settings_path: Path | None,
        parent: Any | None = None,
        on_applied: Callable[[dict[str, Any]], None] | None = None,
    ) -> None:
        super().__init__(parent)
        self.setWindowTitle("Yomisenpai Settings")
        self.setMinimumSize(560, 560)
        self.settings_path = settings_path
        self.on_applied = on_applied
        self.preferences = normalize_preferences(preferences or default_preferences())
        self._build()

    def _build(self) -> None:
        root = QWidget(self)
        layout = QVBoxLayout(root)
        tabs = QTabWidget(root)
        layout.addWidget(tabs)
        self._build_sound_tab(tabs)
        self._build_ambience_tab(tabs)
        self._build_appearance_tab(tabs)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Save | QDialogButtonBox.StandardButton.Cancel, parent=self)
        buttons.button(QDialogButtonBox.StandardButton.Save).setText("Save Changes")
        buttons.button(QDialogButtonBox.StandardButton.Cancel).setText("Cancel")
        buttons.accepted.connect(self._save)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        icon = resources.app_icon()
        if isinstance(icon, QIcon):
            self.setWindowIcon(icon)

    def _build_sound_tab(self, tabs: QTabWidget) -> None:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(10)

        self.sound_enabled = QCheckBox("Enable interface sounds", page)
        self.sound_enabled.setChecked(bool(self.preferences["sound"]["enabled"]))
        layout.addWidget(self.sound_enabled)

        sound_row = QHBoxLayout()
        sound_row.addWidget(QLabel("Master volume", page))
        self.sound_volume = QSlider(Qt.Orientation.Horizontal, page)
        self.sound_volume.setRange(0, 100)
        self.sound_volume.setValue(int(self.preferences["sound"]["volume"]))
        sound_row.addWidget(self.sound_volume, 1)
        self.sound_volume_label = QLabel(f"{self.sound_volume.value()}%", page)
        sound_row.addWidget(self.sound_volume_label)
        layout.addLayout(sound_row)
        self.sound_volume.valueChanged.connect(
            lambda value: self.sound_volume_label.setText(f"{value}%")
        )

        layout.addWidget(QLabel("Sound categories", page))
        self.category_boxes: dict[str, QCheckBox] = {}
        for category in SOUND_CATEGORIES:
            box = QCheckBox(CATEGORY_LABELS.get(category, category), page)
            box.setChecked(bool(self.preferences["sound"]["categories"].get(category, category != "hover")))
            self.category_boxes[category] = box
            layout.addWidget(box)

        layout.addStretch(1)
        tabs.addTab(page, "Sound")

    def _build_ambience_tab(self, tabs: QTabWidget) -> None:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(10)

        self.theme_ambience = QComboBox(page)
        self.theme_ambience.addItems(THEME_CHOICES)
        self.theme_ambience.setCurrentText(self.preferences.get("theme", "Celestial Library"))
        layout.addWidget(QLabel("Theme", page))
        layout.addWidget(self.theme_ambience)

        self.ambience_enabled = QCheckBox("Enable ambient audio (off by default)", page)
        self.ambience_enabled.setChecked(bool(self.preferences["ambience"]["enabled"]))
        layout.addWidget(self.ambience_enabled)

        self.ambience_muted = QCheckBox("Mute ambience", page)
        self.ambience_muted.setChecked(bool(self.preferences["ambience"].get("muted", False)))
        layout.addWidget(self.ambience_muted)

        ambience_row = QHBoxLayout()
        ambience_row.addWidget(QLabel("Ambient volume", page))
        self.ambience_volume = QSlider(Qt.Orientation.Horizontal, page)
        self.ambience_volume.setRange(0, 100)
        self.ambience_volume.setValue(int(self.preferences["ambience"]["volume"]))
        ambience_row.addWidget(self.ambience_volume, 1)
        self.ambience_volume_label = QLabel(f"{self.ambience_volume.value()}%", page)
        ambience_row.addWidget(self.ambience_volume_label)
        layout.addLayout(ambience_row)
        self.ambience_volume.valueChanged.connect(
            lambda value: self.ambience_volume_label.setText(f"{value}%")
        )

        self.ambience_note = QLabel("", page)
        self.ambience_note.setWordWrap(True)
        layout.addWidget(self.ambience_note)
        self.theme_ambience.currentTextChanged.connect(self._update_ambience_note)
        self.ambience_enabled.toggled.connect(self._update_ambience_note)
        self._update_ambience_note(self.theme_ambience.currentText())

        layout.addStretch(1)
        tabs.addTab(page, "Ambience")

    def _build_appearance_tab(self, tabs: QTabWidget) -> None:
        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setSpacing(10)

        self.theme_appearance = QComboBox(page)
        self.theme_appearance.addItems(THEME_CHOICES)
        self.theme_appearance.setCurrentText(self.preferences.get("theme", "Celestial Library"))
        layout.addWidget(QLabel("Theme", page))
        layout.addWidget(self.theme_appearance)

        self.textures_enabled = QCheckBox("Use ambient textures (optional)", page)
        self.textures_enabled.setChecked(bool(self.preferences["textures"]["enabled"]))
        layout.addWidget(self.textures_enabled)

        self.reduce_motion = QCheckBox("Reduce motion", page)
        self.reduce_motion.setChecked(bool(self.preferences["motion"]["reduce_motion"]))
        layout.addWidget(self.reduce_motion)

        self.visual_effects = QCheckBox("Visual effects", page)
        self.visual_effects.setChecked(bool(self.preferences["motion"]["visual_effects"]))
        layout.addWidget(self.visual_effects)

        self.asset_check_button = QPushButton("Check assets", page)
        layout.addWidget(self.asset_check_button)
        self.asset_check_button.clicked.connect(self._check_assets)

        self.asset_status = QLabel("", page)
        self.asset_status.setWordWrap(True)
        layout.addWidget(self.asset_status)

        layout.addStretch(1)
        tabs.addTab(page, "Appearance")

    def _update_ambience_note(self, theme: str) -> None:
        profile = THEME_PROFILES.get(theme, {})
        name = profile.get("ambience")
        if not self.ambience_enabled.isChecked():
            self.ambience_note.setText("Ambient audio is disabled.")
        elif self.ambience_muted.isChecked():
            self.ambience_note.setText("Ambient audio is muted.")
        elif not name:
            self.ambience_note.setText("This theme has no bundled ambience loop. Ambience stays silent.")
        else:
            self.ambience_note.setText(f"Playing: {name} (loops; muted while TTS narration is active).")

    def _collect(self) -> dict[str, Any]:
        preferences = normalize_preferences(self.preferences)
        preferences["theme"] = self.theme_appearance.currentText()
        preferences["sound"]["enabled"] = self.sound_enabled.isChecked()
        preferences["sound"]["volume"] = self.sound_volume.value()
        preferences["sound"]["categories"] = {
            category: box.isChecked() for category, box in self.category_boxes.items()
        }
        preferences["ambience"]["enabled"] = self.ambience_enabled.isChecked()
        preferences["ambience"]["volume"] = self.ambience_volume.value()
        preferences["ambience"]["muted"] = self.ambience_muted.isChecked()
        preferences["textures"]["enabled"] = self.textures_enabled.isChecked()
        preferences["motion"]["reduce_motion"] = self.reduce_motion.isChecked()
        preferences["motion"]["visual_effects"] = self.visual_effects.isChecked()
        return normalize_preferences(preferences)

    def _check_assets(self) -> None:
        missing: list[str] = []
        for key, path in resources.font_entries().items():
            if not path.is_file():
                missing.append(f"font:{key}")
        for icon_name in ("256", "1024", "master"):
            path = resources.icon(icon_name)
            if not path.is_file():
                missing.append(f"icon:{icon_name}")
        for category in SOUND_CATEGORIES:
            path = resources.sound({"click": "click.ogg", "hover": "hover.ogg", "toggle": "toggle.ogg", "confirm": "confirm.ogg", "error": "error.ogg", "import": "import.ogg", "tts": "tts.ogg", "achievement": "achievement.ogg"}[category])
            if not path.is_file():
                missing.append(f"sound:{category}")
        theme = self.theme_appearance.currentText()
        ambience_name = THEME_PROFILES.get(theme, {}).get("ambience")
        if ambience_name and not (resources.ambience_root() / str(ambience_name)).is_file():
            missing.append(f"ambience:{theme}")
        texture_name = None
        if self.textures_enabled.isChecked():
            from mangacrisp_app.theme import texture_for_theme

            texture_name = texture_for_theme(theme)
        if texture_name and not (resources.texture_root() / f"{texture_name}_subtle.png").is_file():
            missing.append(f"texture:{texture_name}")
        if missing:
            self.asset_status.setText("Missing optional assets: " + ", ".join(missing))
        else:
            self.asset_status.setText("All bundled assets found.")

    def _save(self) -> None:
        if self.settings_path is not None:
            save_preferences(self.settings_path, self._collect())
        self.preferences = normalize_preferences(self._collect())
        if self.on_applied is not None:
            self.on_applied(self.preferences)
        self.accept()
