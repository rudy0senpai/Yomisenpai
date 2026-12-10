from __future__ import annotations

import ast
import inspect
from pathlib import Path

from mangacrisp_app import branding
from mangacrisp_app.library import LibraryPaths

REPO = Path(__file__).resolve().parents[1]
SRC = REPO / "src" / "mangacrisp_app"


def _called_names(source: str) -> set[str]:
    tree = ast.parse(source)
    return {
        node.func.id
        for node in ast.walk(tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }


def test_new_data_and_settings_names() -> None:
    assert branding.APP_NAME == "Yomisenpai"
    assert branding.APP_SUPPORT_DIR.name == "Yomisenpai"
    assert branding.CACHE_DIR.name == "Yomisenpai"
    assert branding.DEFAULT_LIBRARY_DIR.name == "Yomisenpai Library"

    paths = LibraryPaths.default()
    assert paths.database_path.name == "yomisenpai.sqlite3"
    assert paths.settings_path.name == "settings.json"
    assert paths.cache_dir == branding.CACHE_DIR


def test_default_library_has_no_migration_call() -> None:
    default_source = inspect.getsource(LibraryPaths.default)
    assert "migrate_legacy_application_state" not in default_source

    viewer = (SRC / "viewer.py").read_text(encoding="utf-8")
    viewer_calls = _called_names(viewer)
    assert "migrate_legacy_application_state" not in viewer_calls
    assert "remove_legacy_display_cache" not in viewer_calls


def test_no_automatic_update_or_network() -> None:
    patterns = (
        "QNetworkAccessManager",
        "urllib.request.urlopen",
        "http.client",
        "requests.get",
        "requests.post",
    )
    for path in SRC.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        for pattern in patterns:
            assert pattern not in text, f"{path.relative_to(REPO)}: {pattern}"


def test_new_executable_and_dist_names() -> None:
    build = (REPO / "scripts" / "build_windows_app.py").read_text(encoding="utf-8")
    assert 'DIST_APP = ROOT_DIR / "dist" / "Yomisenpai"' in build
    assert 'DIST_EXE = DIST_APP / "Yomisenpai.exe"' in build
    assert '"--name",\n        "Yomisenpai"' in build

    install = (REPO / "packaging" / "linux" / "install.sh").read_text(
        encoding="utf-8"
    )
    assert "$BIN_DIR/yomisenpai" in install
    assert 'APP_ID="io.github.rudy0senpai.yomisenpai"' in install
    assert "$APP_ID.desktop" in install
    assert (REPO / "packaging" / "linux" / "io.github.rudy0senpai.yomisenpai.desktop").is_file()


def test_owner_decision_identifier() -> None:
    assert branding.APP_BUNDLE_IDENTIFIER == "io.github.rudy0senpai.yomisenpai"

    status = (REPO / "docs" / "PROJECT_STATUS.md").read_text(encoding="utf-8")
    assert "io.github.rudy0senpai.yomisenpai" in status
    assert "TODO: Yomisenpai support page" in status

    for relative in ("about_dialog.py", "viewer.py", "platform/capture_linux.py"):
        source = (SRC / relative).read_text(encoding="utf-8")
        assert "APP_BUNDLE_IDENTIFIER" in source, relative


def test_exact_upstream_copyright_line_and_bundle() -> None:
    license_text = (REPO / "LICENSE").read_text(encoding="utf-8")
    assert "Copyright (c) 2026 MangaCrisp contributors" in license_text

    credits = (SRC / "credits_dialog.py").read_text(encoding="utf-8")
    assert "Copyright (c) 2026 MangaCrisp contributors" in credits

    for script in (
        REPO / "scripts" / "build_windows_app.py",
        REPO / "scripts" / "build_linux_app.py",
        REPO / "scripts" / "build_macos_app.py",
    ):
        text = script.read_text(encoding="utf-8")
        assert "LICENSE-MangaCrisp.txt" in text, script