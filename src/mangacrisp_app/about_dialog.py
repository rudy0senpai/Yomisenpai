"""About dialog for Yomisenpai."""
from __future__ import annotations

import importlib.metadata
from typing import Any

from mangacrisp_app.branding import APP_BUNDLE_IDENTIFIER, APP_NAME
from mangacrisp_app.preferences import default_preferences, normalize_preferences
from mangacrisp_app.resources import app_icon

try:
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QIcon, QPixmap
    from PySide6.QtWidgets import (
        QDialog,
        QDialogButtonBox,
        QLabel,
        QPushButton,
        QVBoxLayout,
    )
except ImportError:  # pragma: no cover - the app requires Qt
    Qt = None  # type: ignore[assignment]
    QIcon = QPixmap = None  # type: ignore[assignment]
    QDialog = QDialogButtonBox = QLabel = QPushButton = QVBoxLayout = object


def app_version() -> str:
    try:
        return importlib.metadata.version("mangacrisp")
    except importlib.metadata.PackageNotFoundError:
        return "0.7.1b0"


class AboutDialog(QDialog):
    def __init__(
        self,
        parent: Any | None = None,
        preferences: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(parent)
        self.preferences = normalize_preferences(preferences or default_preferences())
        self.setWindowTitle(f"About {APP_NAME}")
        self.setMinimumWidth(420)
        layout = QVBoxLayout(self)

        icon = app_icon()
        label = QLabel(self)
        if isinstance(icon, QIcon):
            image = icon.pixmap(256, 256).toImage()
            if not image.isNull():
                label.setPixmap(QPixmap.fromImage(image))
        if Qt is not None:
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(label)

        title = QLabel(APP_NAME, self)
        title.setStyleSheet(
            "font-size: 22px; font-family: 'Cormorant Garamond', Georgia, serif;"
        )
        layout.addWidget(title)
        layout.addWidget(QLabel(f"Version {app_version()}", self))
        layout.addWidget(QLabel(f"Identifier: {APP_BUNDLE_IDENTIFIER}", self))
        layout.addWidget(QLabel("Project: Yomisenpai", self))
        layout.addWidget(QLabel("Support: TODO: Yomisenpai support page", self))
        layout.addWidget(
            QLabel(
                "Yomisenpai is an anime-themed reading application for manga, manhwa, "
                "manhua, webtoons, novels, light novels, PDFs, and EPUB books.",
                self,
            )
        )
        layout.addWidget(
            QLabel(
                "Local files remain user-owned. Optional assets may be disabled in Settings.",
                self,
            )
        )

        credits_button = QPushButton("Credits & Licenses", self)
        credits_button.clicked.connect(self.show_credits)
        layout.addWidget(credits_button)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok, parent=self)
        buttons.accepted.connect(self.accept)
        layout.addWidget(buttons)

        from mangacrisp_app.theme import apply_dialog_theme

        apply_dialog_theme(self, self.preferences)

    def show_credits(self) -> None:
        from mangacrisp_app.credits_dialog import CreditsDialog

        CreditsDialog(self, self.preferences).exec()
