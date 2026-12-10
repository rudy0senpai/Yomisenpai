from __future__ import annotations

import importlib.metadata
import tomllib
from pathlib import Path

from mangacrisp_app.diagnostics import app_version


def test_pyproject_identity_uses_yomisenpai() -> None:
    project = tomllib.loads(Path("pyproject.toml").read_text(encoding="utf-8"))["project"]
    assert project["name"] == "yomisenpai"
    assert project["version"] == "0.1.0.dev0"
    assert project["scripts"] == {"yomisenpai": "mangacrisp_app.main:main"}


def test_diagnostics_reports_installed_distribution_version() -> None:
    assert app_version() == importlib.metadata.version("yomisenpai")