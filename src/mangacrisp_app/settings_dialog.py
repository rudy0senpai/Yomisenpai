"""Yomisenpai settings dialog for sound, ambience, textures, and motion."""
from __future__ import annotations

from pathlib import Path
from typing import Any, Callable

from mangacrisp_app import resources, theme_engine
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
    from PySide6.QtGui import QColor, QIcon
    from PySide6.QtWidgets import (
        QCheckBox,
        QComboBox,
        QColorDialog,
        QDialog,
        QDialogButtonBox,
        QFileDialog,
        QFormLayout,
        QHBoxLayout,
        QLabel,
        QMessageBox,
        QPushButton,
        QSlider,
        QSpinBox,
        QTabWidget,
        QVBoxLayout,
        QWidget,
    )
except ImportError:  # pragma: no cover - the app requires Qt
    Qt = None  # type: ignore[assignment]
    QColor = QColorDialog = QFileDialog = QMessageBox = QSpinBox = object  # type: ignore[assignment]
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
        self.setMinimumSize(640, 760)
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
        from mangacrisp_app.theme import apply_dialog_theme

        apply_dialog_theme(self, self.preferences)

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
        for user_theme in theme_engine.list_user_themes(
            theme_engine.default_user_theme_dir()
        ):
            if user_theme.name not in THEME_CHOICES:
                self.theme_appearance.addItem(user_theme.name)
        self.theme_appearance.setCurrentText(self.preferences.get("theme", "Celestial Library"))
        layout.addWidget(QLabel("Theme", page))
        layout.addWidget(self.theme_appearance)
        self.theme_appearance.currentTextChanged.connect(self._on_theme_changed)

        self.accent_hex = str(
            (self.preferences.get("appearance") or {}).get("accent") or ""
        ).upper()
        if not self.accent_hex:
            try:
                self.accent_hex = theme_engine.resolve_theme(
                    self.theme_appearance.currentText(),
                    theme_engine.default_user_theme_dir(),
                ).color("accent")
            except theme_engine.ThemeError:
                self.accent_hex = "#A78BFA"
        self.accent_hex = self.accent_hex.upper()
        self.accent_button = QPushButton("Choose accent color", page)
        self.accent_button.clicked.connect(self._pick_accent)
        layout.addWidget(self.accent_button)

        self.glass_slider = QSlider(Qt.Orientation.Horizontal, page)
        self.glass_slider.setRange(0, 100)
        self.glass_slider.setValue(
            int(round(float(self.preferences["appearance"]["glass_opacity"]) * 100))
        )
        self.glass_slider_label = QLabel("", page)
        glass_row = QHBoxLayout()
        glass_row.addWidget(QLabel("Glass opacity", page))
        glass_row.addWidget(self.glass_slider, 1)
        glass_row.addWidget(self.glass_slider_label)
        layout.addLayout(glass_row)

        self.blur_slider = QSlider(Qt.Orientation.Horizontal, page)
        self.blur_slider.setRange(0, 40)
        self.blur_slider.setValue(int(float(self.preferences["appearance"]["blur"])))
        self.blur_label = QLabel("", page)
        blur_row = QHBoxLayout()
        blur_row.addWidget(QLabel("Blur (px)", page))
        blur_row.addWidget(self.blur_slider, 1)
        blur_row.addWidget(self.blur_label)
        layout.addLayout(blur_row)

        self.dim_slider = QSlider(Qt.Orientation.Horizontal, page)
        self.dim_slider.setRange(0, 80)
        self.dim_slider.setValue(
            int(round(float(self.preferences["appearance"]["background_dim"]) * 100))
        )
        self.dim_label = QLabel("", page)
        dim_row = QHBoxLayout()
        dim_row.addWidget(QLabel("Background dim", page))
        dim_row.addWidget(self.dim_slider, 1)
        dim_row.addWidget(self.dim_label)
        layout.addLayout(dim_row)

        self.animation_slider = QSlider(Qt.Orientation.Horizontal, page)
        self.animation_slider.setRange(0, 100)
        self.animation_slider.setValue(
            int(round(float(self.preferences["appearance"]["animation_intensity"]) * 100))
        )
        self.animation_label = QLabel("", page)
        animation_row = QHBoxLayout()
        animation_row.addWidget(QLabel("Animation intensity (0 = off)", page))
        animation_row.addWidget(self.animation_slider, 1)
        animation_row.addWidget(self.animation_label)
        layout.addLayout(animation_row)

        self.font_size_spin = QSpinBox(page)
        self.font_size_spin.setRange(12, 32)
        self.font_size_spin.setValue(int(self.preferences["appearance"]["reading_font_size"]))
        font_row = QHBoxLayout()
        font_row.addWidget(QLabel("Reading font size", page))
        font_row.addWidget(self.font_size_spin)
        layout.addLayout(font_row)

        self.glass_slider.valueChanged.connect(self._update_appearance_labels)
        self.blur_slider.valueChanged.connect(self._update_appearance_labels)
        self.dim_slider.valueChanged.connect(self._update_appearance_labels)
        self.animation_slider.valueChanged.connect(self._update_appearance_labels)
        self.font_size_spin.valueChanged.connect(self._update_appearance_labels)
        self._update_appearance_labels()
        self._update_accent_button()

        theme_row = QHBoxLayout()
        import_button = QPushButton("Import theme", page)
        export_button = QPushButton("Export theme", page)
        import_button.clicked.connect(self._import_theme)
        export_button.clicked.connect(self._export_theme)
        theme_row.addWidget(import_button)
        theme_row.addWidget(export_button)
        layout.addLayout(theme_row)

        self.appearance_status = QLabel("", page)
        self.appearance_status.setWordWrap(True)
        layout.addWidget(self.appearance_status)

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

    def _on_theme_changed(self, theme: str) -> None:
        try:
            resolved = theme_engine.resolve_theme(
                theme, theme_engine.default_user_theme_dir()
            )
        except theme_engine.ThemeError:
            return
        self.accent_hex = resolved.color("accent")
        self._update_accent_button()

    def _update_accent_button(self) -> None:
        self.accent_button.setProperty("accent", self.accent_hex)
        self.accent_button.setStyleSheet(
            f"background: {self.accent_hex}; color: #100D1B; border: 1px solid #6D5A9E;"
        )

    def _pick_accent(self) -> None:
        color = QColorDialog.getColor(QColor(self.accent_hex), self, "Accent color")
        if color.isValid() and color.name():
            self.accent_hex = color.name().upper()
            self._update_accent_button()

    def _update_appearance_labels(self) -> None:
        self.glass_slider_label.setText(f"{self.glass_slider.value()}%")
        self.blur_label.setText(f"{self.blur_slider.value()} px")
        self.dim_label.setText(f"{self.dim_slider.value()}%")
        if self.animation_slider.value() == 0:
            self.animation_label.setText("0% (off)")
        else:
            self.animation_label.setText(f"{self.animation_slider.value()}%")
        self.font_size_spin.setToolTip(f"{self.font_size_spin.value()} pt")

    def _import_theme(self) -> None:
        selected, _ = QFileDialog.getOpenFileName(
            self,
            "Import theme",
            str(theme_engine.default_user_theme_dir()),
            "Theme JSON (*.json);;All files (*)",
        )
        if not selected:
            return
        try:
            theme = theme_engine.import_theme(
                selected, theme_engine.default_user_theme_dir()
            )
        except theme_engine.ThemeError as exc:
            QMessageBox.critical(self, "Import theme", str(exc))
            return
        if theme.name not in self.theme_appearance.findItems(theme.name, Qt.MatchFlag.MatchExactly):
            self.theme_appearance.addItem(theme.name)
        self.theme_appearance.setCurrentText(theme.name)
        self.appearance_status.setText(f"Imported theme: {theme.name}")

    def _export_theme(self) -> None:
        try:
            theme = theme_engine.resolve_theme(
                self.theme_appearance.currentText(),
                theme_engine.default_user_theme_dir(),
            )
        except theme_engine.ThemeError as exc:
            QMessageBox.critical(self, "Export theme", str(exc))
            return
        default_path = theme_engine.default_user_theme_dir() / f"{theme.name}.json"
        selected, _ = QFileDialog.getSaveFileName(
            self,
            "Export theme",
            str(default_path),
            "Theme JSON (*.json)",
        )
        if not selected:
            return
        try:
            theme_engine.export_theme(theme, selected)
        except (OSError, theme_engine.ThemeError) as exc:
            QMessageBox.critical(self, "Export theme", str(exc))
            return
        self.appearance_status.setText(f"Exported theme: {theme.name}")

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
        appearance = preferences["appearance"]
        appearance["accent"] = self.accent_hex
        appearance["glass_opacity"] = self.glass_slider.value() / 100
        appearance["blur"] = float(self.blur_slider.value())
        appearance["background_dim"] = self.dim_slider.value() / 100
        appearance["animation_intensity"] = self.animation_slider.value() / 100
        appearance["reading_font_size"] = self.font_size_spin.value()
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
