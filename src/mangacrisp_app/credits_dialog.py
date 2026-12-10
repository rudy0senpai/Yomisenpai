"""Credits & Licenses dialog for Yomisenpai."""

from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable

from PySide6.QtWidgets import (
    QDialog,
    QDialogButtonBox,
    QLabel,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
)

from mangacrisp_app.branding import PROJECT_URL
from mangacrisp_app.preferences import default_preferences, normalize_preferences


UPSTREAM_CREDITS = (
    "Yomisenpai is built on MangaCrisp (MIT License)\n"
    "Copyright (c) 2026 MangaCrisp contributors"
)

LGPL_STATEMENT = (
    "Qt/PySide6 and 7-Zip are LGPL components. Qt/PySide6 are offered under "
    "LGPLv3 (or the option selected by each project). 7-Zip is offered under "
    "GNU LGPL 2.1-or-later, with BSD-3-Clause components and an unRAR "
    "restriction. Full license texts and source pointers are in the "
    "third-party notices and the licenses directory."
)

YOMISENPAI_LICENSE_TODO = "Yomisenpai license: TODO: owner decision."


def _search_roots() -> list[Path]:
    roots: list[Path] = []
    executable = Path(sys.executable).resolve()
    roots.extend((executable.parent / "licenses", executable.parent / "_internal" / "licenses"))
    meipass = getattr(sys, "_MEIPASS", None)
    if meipass:
        roots.append(Path(meipass) / "licenses")
    here = Path(__file__).resolve()
    roots.extend(
        (
            here.parent / "licenses",
            here.parent.parent / "licenses",
            here.parents[2] / "licenses",
        )
    )
    repo_root = here.parents[2]
    roots.extend((repo_root / "licenses", repo_root / "demo", repo_root / "docs" / "audit"))
    unique: list[Path] = []
    for root in roots:
        try:
            resolved = root.resolve()
        except OSError:
            continue
        if resolved not in unique:
            unique.append(resolved)
    return unique


def _find(filename: str) -> Path | None:
    for root in _search_roots():
        candidate = root / filename
        if candidate.is_file():
            return candidate
    repo_root = Path(__file__).resolve().parents[2]
    fallbacks = {
        "DEMO_ATTRIBUTION.md": repo_root / "demo" / "ATTRIBUTION.md",
        "ASSET_LICENSE_EVIDENCE.md": repo_root / "docs" / "audit" / "ASSET_LICENSE_EVIDENCE.md",
        "ASSET_PROVENANCE.md": repo_root / "ASSET_PROVENANCE.md",
    }
    fallback = fallbacks.get(filename)
    if fallback is not None and fallback.is_file():
        return fallback
    return None


def _show_files(parent: QDialog, title: str, filenames: Iterable[str]) -> None:
    found: list[tuple[str, str]] = []
    missing: list[str] = []
    for filename in filenames:
        path = _find(filename)
        if path is None:
            missing.append(filename)
            continue
        try:
            found.append((filename, path.read_text(encoding="utf-8", errors="replace")))
        except OSError:
            missing.append(filename)
    if missing:
        QMessageBox.warning(
            parent,
            title,
            "These files were not found:\n\n" + "\n".join(missing),
        )
        if not found:
            return
    dialog = QDialog(parent)
    dialog.setWindowTitle(title)
    dialog.resize(900, 700)
    layout = QVBoxLayout(dialog)
    editor = QTextEdit(dialog)
    editor.setReadOnly(True)
    editor.setLineWrapMode(QTextEdit.LineWrapMode.WidgetWidth)
    parts = [f"{name}\n{'-' * len(name)}\n{text}" for name, text in found]
    editor.setPlainText("\n\n".join(parts))
    layout.addWidget(editor, 1)
    buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok, parent=dialog)
    buttons.accepted.connect(dialog.accept)
    layout.addWidget(buttons)
    dialog.exec()


class CreditsDialog(QDialog):
    def __init__(
        self,
        parent: QDialog | None = None,
        preferences: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(parent)
        self.preferences = normalize_preferences(preferences or default_preferences())
        self.setWindowTitle("Credits & Licenses")
        self.setMinimumSize(760, 680)
        layout = QVBoxLayout(self)

        intro = QLabel(UPSTREAM_CREDITS, self)
        intro.setWordWrap(True)
        intro.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(intro)

        detail = QLabel(
            LGPL_STATEMENT
            + "\n\n"
            + YOMISENPAI_LICENSE_TODO
            + "\n\n"
            "Demo artwork is CC BY 4.0; see the demo attribution. CC0 and OFL "
            "asset credits are in the asset credits file.",
            self,
        )
        detail.setWordWrap(True)
        layout.addWidget(detail)

        buttons_layout = QVBoxLayout()
        view_license = QPushButton("View LICENSE-MangaCrisp.txt", self)
        view_license.clicked.connect(
            lambda: _show_files(self, "Upstream License", ("LICENSE-MangaCrisp.txt",))
        )
        view_notices = QPushButton("View third-party notices", self)
        view_notices.clicked.connect(
            lambda: _show_files(
                self,
                "Third-Party Notices",
                ("THIRD_PARTY_NOTICES.md",),
            )
        )
        view_lgpl = QPushButton("View LGPL/source notices", self)
        view_lgpl.clicked.connect(
            lambda: _show_files(
                self,
                "LGPL and Source Notices",
                (
                    "THIRD_PARTY_NOTICES.md",
                    "Qt-PySide6-source-and-relinking.txt",
                    "7-Zip-License.txt",
                ),
            )
        )
        view_demo = QPushButton("View demo attribution", self)
        view_demo.clicked.connect(
            lambda: _show_files(self, "Demo Attribution", ("DEMO_ATTRIBUTION.md",))
        )
        view_assets = QPushButton("View asset credits", self)
        view_assets.clicked.connect(
            lambda: _show_files(
                self,
                "Asset Credits",
                (
                    "ASSET_LICENSE_EVIDENCE.md",
                    "ASSET_PROVENANCE.md",
                ),
            )
        )
        for button in (
            view_license,
            view_notices,
            view_lgpl,
            view_demo,
            view_assets,
        ):
            buttons_layout.addWidget(button)
        layout.addLayout(buttons_layout)

        links = QLabel(f"Project: {PROJECT_URL}", self)
        links.setWordWrap(True)
        layout.addWidget(links)

        buttons = QDialogButtonBox(QDialogButtonBox.StandardButton.Ok, parent=self)
        buttons.accepted.connect(self.accept)
        layout.addWidget(buttons)

        from mangacrisp_app.theme import apply_dialog_theme

        apply_dialog_theme(self, self.preferences)