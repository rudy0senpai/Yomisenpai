from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import patch

from mangacrisp_app.branding import (
    APP_BUNDLE_IDENTIFIER,
    APP_NAME,
    APP_SUPPORT_DIR,
    CACHE_DIR,
    DEFAULT_LIBRARY_DIR,
    PROJECT_URL,
)
from mangacrisp_app.library import (
    Book,
    BookshelfRepository,
    LibraryDatabase,
    LibraryPaths,
    LibraryService,
    archive_group_key_from_source_uri,
    archive_group_source_uri,
    managed_book_dir_for_book,
    migrate_legacy_application_state,
    rewrite_path_prefix,
)


def test_public_branding_constants() -> None:
    assert APP_NAME == "Yomisenpai"
    assert APP_BUNDLE_IDENTIFIER == "io.github.rudy0senpai.yomisenpai"
    assert PROJECT_URL == "https://github.com/jydie5/MangaCrisp"
    assert APP_SUPPORT_DIR.name == "Yomisenpai"
    assert CACHE_DIR.name == "Yomisenpai"
    assert DEFAULT_LIBRARY_DIR.name == "Yomisenpai Library"


def test_legacy_state_migration_preserves_settings_and_cache(tmp_path: Path) -> None:
    legacy_support = tmp_path / "Application Support" / "RAIV"
    current_support = tmp_path / "Application Support" / "Yomisenpai"
    legacy_cache = tmp_path / "Caches" / "RAIV"
    current_cache = tmp_path / "Caches" / "Yomisenpai"
    legacy_support.mkdir(parents=True)
    legacy_cache.mkdir(parents=True)
    (legacy_support / "Library" / "book" / "pages").mkdir(parents=True)
    (legacy_support / "Library" / "book" / "pages" / "0001.png").write_bytes(b"page")
    (legacy_support / "settings.json").write_text(
        json.dumps({"library_dir": str(tmp_path / "RAIV Library")}),
        encoding="utf-8",
    )
    (legacy_support / "raiv.sqlite3").write_bytes(b"database")
    (legacy_cache / "enhanced.png").write_bytes(b"cache")

    migrate_legacy_application_state(
        current_support,
        legacy_app_support=legacy_support,
        cache_dir=current_cache,
        legacy_cache_dir=legacy_cache,
    )

    assert (current_support / "settings.json").is_file()
    assert (current_support / "yomisenpai.sqlite3").read_bytes() == b"database"
    assert not (current_support / "raiv.sqlite3").exists()
    assert not (current_support / "Library").exists()
    assert (legacy_support / "Library" / "book" / "pages" / "0001.png").is_file()
    assert (current_cache / "enhanced.png").read_bytes() == b"cache"


def test_legacy_state_does_not_overwrite_existing_state(tmp_path: Path) -> None:
    legacy_support = tmp_path / "legacy"
    current_support = tmp_path / "current"
    legacy_cache = tmp_path / "legacy-cache"
    current_cache = tmp_path / "current-cache"
    legacy_support.mkdir()
    current_support.mkdir()
    (legacy_cache / "upscale").mkdir(parents=True)
    (current_cache / "vendor").mkdir(parents=True)
    (legacy_support / "settings.json").write_text("legacy", encoding="utf-8")
    (current_support / "settings.json").write_text("current", encoding="utf-8")
    (legacy_cache / "upscale" / "page.png").write_bytes(b"corrected")
    (current_cache / "vendor" / "engine.zip").write_bytes(b"engine")

    migrate_legacy_application_state(
        current_support,
        legacy_app_support=legacy_support,
        cache_dir=current_cache,
        legacy_cache_dir=legacy_cache,
    )

    assert (current_support / "settings.json").read_text(encoding="utf-8") == "current"
    assert (current_cache / "upscale" / "page.png").read_bytes() == b"corrected"
    assert (current_cache / "vendor" / "engine.zip").read_bytes() == b"engine"
    assert not legacy_cache.exists()


def test_archive_group_uri_uses_current_name_and_reads_legacy_marker(tmp_path: Path) -> None:
    current_uri = archive_group_source_uri(tmp_path / "book.rar", "volume-2")

    assert "#yomisenpai-group=volume-2" in current_uri
    assert archive_group_key_from_source_uri(current_uri) == "volume-2"
    assert archive_group_key_from_source_uri(f"{tmp_path / 'book.rar'}#raiv-group=volume-2") != "volume-2"

    database = LibraryDatabase(tmp_path / "state" / "yomisenpai.sqlite3")
    repository = BookshelfRepository(database)
    repository.upsert(
        Book(
            id="local-archive-group:1234",
            title="Volume 2",
            source_uri=f"{tmp_path / 'book.rar'}#yomisenpai-group=volume-2",
            local_path=str(tmp_path / "pages"),
            source_kind="local",
            file_kind="archive",
        )
    )
    database.migrate()
    migrated = repository.get("local-archive-group:1234")
    database.close()

    assert migrated is not None
    assert "#yomisenpai-group=volume-2" in migrated.source_uri
    assert "#raiv-group=" not in migrated.source_uri


def test_default_library_does_not_migrate_legacy_storage(tmp_path: Path) -> None:
    legacy_library = tmp_path / "RAIV Library"
    current_library = tmp_path / "Yomisenpai Library"
    support_dir = tmp_path / "Application Support" / "Yomisenpai"
    database_path = support_dir / "yomisenpai.sqlite3"
    support_dir.mkdir(parents=True)
    legacy_library.mkdir()
    (legacy_library / "0001.png").write_bytes(b"page")
    settings_path = support_dir / "settings.json"
    settings_path.write_text(
        json.dumps(
            {
                "library_dir": str(legacy_library),
                "library_dir_confirmed": True,
            }
        ),
        encoding="utf-8",
    )

    with (
        patch("mangacrisp_app.library.APP_SUPPORT_DIR", support_dir),
        patch("mangacrisp_app.library.CACHE_DIR", tmp_path / "Caches" / "Yomisenpai"),
        patch("mangacrisp_app.library.DEFAULT_LIBRARY_DIR", current_library),
    ):
        paths = LibraryPaths.default()

    assert paths.database_path == database_path
    assert paths.library_dir == legacy_library
    assert paths.library_dir != current_library
    assert paths.legacy_library_dir is None
    assert legacy_library.exists()
    assert not database_path.exists()

def test_rewrite_path_prefix_respects_path_component_boundaries(tmp_path: Path) -> None:
    legacy_library = tmp_path / "RAIV Library"
    current_library = tmp_path / "Yomisenpai Library"
    managed_path = legacy_library / "Volume 1" / "pages"
    unrelated_path = tmp_path / "RAIV Library Backup" / "Volume 1" / "pages"

    assert rewrite_path_prefix(str(managed_path), legacy_library, current_library) == str(
        current_library / "Volume 1" / "pages"
    )
    assert rewrite_path_prefix(str(unrelated_path), legacy_library, current_library) == str(
        unrelated_path
    )
