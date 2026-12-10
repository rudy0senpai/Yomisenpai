# Yomisenpai — Project Status

Last updated: 2026-12-09  
Foundation: MangaCrisp 0.7.1b0 (upstream `main` at `5922c96`), merged into branch `yomisenpai/foundation` by merge `56a9e6f`. MIT.

| Item | Current state |
| --- | --- |
| **UI toolkit** | **Widgets** — PySide6 6.11.1 QWidgets (`QMainWindow`/`QWidget`), not QML. `BookshelfWindow` is the main shell; `SpreadWindow` is the reader; dialogs use QWidgets. No QML/Qt Quick code. |
| **Entry point** | `src/mangacrisp_app/main.py` → `mangacrisp_app.viewer.main`; console script `mangacrisp`. `--smoke-test` opens an isolated bookshelf and exits after 500 ms for build validation. |
| **Reader / library / PDF code** | `library.py` (library DB, imports, migrations, settings), `bookshelf.py` (bookshelf), `viewer.py` (reader), `page_provider.py` (page source/PDF), `page_overview.py`, `page_thumbnails.py`, `page_turn.py`, `image_viewport.py`, `reader_widgets.py`, `reading_backup.py`, `archive_utils.py`, and `platform/` (OS paths/capture). PDF import/render is in `library.py`/`page_provider.py` with page overview/thumbnail helpers. |
| **Database / state** | SQLite `yomisenpai.sqlite3` plus `settings.json` in the OS app-support directory. macOS: `~/Library/Application Support/Yomisenpai`. Windows: `%APPDATA%\Yomisenpai`. Linux: `$XDG_DATA_HOME/Yomisenpai` (default `~/.local/share/Yomisenpai`). Default managed library: `~/Yomisenpai Library` on macOS/Linux or `%USERPROFILE%\Yomisenpai Library` on Windows. Caches live in the OS cache directory. Source archives are never modified; removing a book removes its managed copy and reading state, not the source. |
| **How to run tests** | `uv sync --extra dev` then `uv run pytest`. App smoke test: `QT_QPA_PLATFORM=offscreen uv run mangacrisp --smoke-test`. The smoke test opens an isolated bookshelf in a temporary directory and exits. On the Hermes host, unset the inherited `PYTHONPATH` first (`env -u PYTHONPATH ...`) so the project venv's Pillow is used. |

**Existing functionality:** cover-based bookshelf; PDF, ZIP/CBZ, RAR/CBR, 7z/CB7, image-folder, and single-image import; PDF rendering with bounded caches; two-page/single-page reader with page turns; screen capture to PNG/CBZ/ZIP; reading records, bookmarks, backup/restore; quality demo; internationalization; Windows/Linux/macOS packaging paths.

**Missing for Yomisenpai:** immersive TTS with scene-aware narration and character voices; a novel/light-novel reading engine; PDF Studio editing; Voice Studio; Personal Room; reading statistics/achievements; metadata/trackers; the new theme/shell layer. No Yomisenpai-specific application code exists yet. **About support placeholder:** the About dialog shows `TODO: Yomisenpai support page` and does not link the upstream issue tracker. **Owner decisions:** app identifier is `io.github.rudy0senpai.yomisenpai`; the About support page remains a TODO until the owner chooses one.

**Known risks/constraints:** LGPL Qt/PySide6 and 7-Zip require dynamic linking/relink and source/offer handling; PyInstaller carries GPL-2.0 with its bootloader exception; Pepper&Carrot demo art is CC BY 4.0, not MIT. New dependencies must be MIT/BSD/Apache-2.0/ISC/PSF, with MPL/LGPL flagged for owner review and GPL/AGPL/unknown rejected. Current phase is M0 setup; M1 assets have not started.

**License:** Yomisenpai license: TODO: owner decision. The bundled upstream MIT text, third-party notices, LGPL notices, demo CC BY 4.0 attribution, and CC0/OFL asset credits ship with the app; see Credits & Licenses.
