"""About dialog for Yomisenpai."""
from __future__ import annotations

import importlib.metadata
from typing import Any

from mangacrisp_app.branding import APP_BUNDLE_IDENTIFIER, APP_NAME, PROJECT_URL, SUPPORT_URL
from mangacrisp_app.resources import app_icon

try:
    from PySide6.QtCore import Qt
    from PySide6.QtGui import QIcon, QPixmap
    from PySide6.QtWidgets import (
        QDialog,
        QDialogButtonBox,
        QHBoxLayout,
        QLabel,
        QVBoxLayout,
    )
except ImportError:  # pragma: no cover - the app requires Qt
    Qt = None  # type: ignore[assignment]
    QIcon = QPixmap = None  # type: ignore[assignment]
    QDialog = QDialogButtonBox = QHBoxLayout = QLabel = QVBoxLayout = object


def app_version() -> str:
    try:
        return importlib.metadata.version("mangacrisp")
    except importlib.metadata.PackageNotFoundError:
        return "0.7.1b0"


class AboutDialog(QDialog):
    def __init__(self, parent: Any | None = None) -> None:
        super().__init__(parent)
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
        layout.addWidget(QLabel(f"Project: {PROJECT_URL}", self))
        layout.addWidget(QLabel(f"Support: {SUPPORT_URL}", self))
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

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok, parent=self)
        buttons.accepted.connect(self.accept)
        layout.addWidget(buttons)
