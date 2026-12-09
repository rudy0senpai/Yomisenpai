# Phase 0 — Repository Comparison

**Project:** Yomisenpai  
**Scope:** Open-source foundation investigation for a commercial anime-themed desktop reading application (manga, manhwa, manhua, webtoons, novels, light novels, PDF, EPUB; immersive scene-aware TTS; Windows and Linux).  
**Date:** 2026-12-09  
**Status:** Phase 0 and Phase 1 inspection only. No repository was forked, modified, built, or packaged for this report.

## Method

I cloned the five candidate repositories at their default branches (and, for Mirah, also inspected its `windows` branch) and inspected:

- repository metadata (default branch, language, license, stars, forks, open issues, created/updated/pushed dates, size);
- the exact root license file and any third-party license/notice files;
- build manifests (`CMakeLists.txt`, Gradle files, `package.json`, lockfiles, `pyproject.toml`, Tauri/Electron configuration);
- source layout, database code, format readers, tests, and CI workflows;
- the README's actual feature claims versus what the build and code support.

The repository metadata and last-push dates come from the GitHub API. The working copies are shallow clones (`--depth 1`), except that the Mirah `windows` branch was fetched separately. History depth was not used to infer project age or activity; the dates below come from repository metadata and the checked-out commits.

**Build status:** no candidate was built or installed during this phase. Build and test claims are taken from the repositories' CI definitions and documented commands, not from a local successful build. This is a Phase 0 desk audit, not a validation build.

**Not audited:** network content, uploaded release binaries, model weights, voice files, and any content the repositories may download at runtime. Nothing in this report is legal advice.

## At-a-glance

| Candidate | Language / UI | Core formats | Database | Activity | Tests | Root license | Phase 0 fit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **SCANCORE** | C++20 / Qt 6 QML + Kotlin extension host | Comics, novels (EPUB/FB2/MOBI), PDF, anime, extensions | SQLite, migrations, WAL, backups | Active, 2026-12-08; v3.3.1 | C++/QML/Python suite; 3-OS CI | MIT, but GPL-3.0/MPL-2.0/LGPL components | Strongest feature coverage; licensing gate required |
| **Readito** | TypeScript / React 19 + Tauri 2 (Rust) | EPUB, PDF, images, CBZ/ZIP, CBR/RAR (7-Zip) | SQLite, migrations | Early, v0.2.0, last push 2026-03-01 | 4 E2E specs; no unit tests | MIT | Clean, minimal, but too thin |
| **Houdoku** | TypeScript / Electron + React 18 | Manga only (web sources via plugins; local zip/folders) | `localStorage`; thumbnails on disk | Stale, v2.16.0, last push 2025-01-17 | None | MIT | Mature manga reader, but outdated and narrow |
| **Mirah** | Kotlin / Android (main) + Compose Desktop (windows prototype) | Android: manga extensions; desktop: CBZ/ZIP only | Android: SQLDelight; desktop prototype: none | Early, no stable release; 2026-05-08 | One dummy tracker test; Android unit tests | Apache-2.0 | Not a desktop foundation as-is |
| **MangaCrisp** | Python / PySide6 | PDF, CBZ/CBR, ZIP, RAR, 7z/CB7, images; AI upscaling | SQLite schema v1, backups | Active beta/preview, v0.7.1, last push 2026-12-02 | 66 pytest files; 3-OS CI | MIT, with LGPL/CC BY components | Best clean-license comic/reader foundation; narrow feature set |

## Detailed findings

### 1. SCANCORE — `medium-gh/scancore`

- **Repository facts:** MIT © 2026 Medium Dev. Created 2026-10-13; last push 2026-12-08; v3.3.1; 109 stars, 8 forks, 2 open issues; 20,210 KB. Default branch `main`, commit `c7eb685` ("Release SCANCORE 3.3.1: Windows video player improvements").
- **1. Programming language:** C++20 core with Qt 6 (QML/Qt Quick/Qt Widgets), plus a Kotlin extension host with Java Android-compatibility sources. GitHub's primary language is reported as Java because of the large host/compat tree, but the application itself is C++/Qt.
- **2. UI framework:** Qt 6 QML (QuickControls2, QQuickWidget/Quick as applicable) with a desktop layout and a phone layout; 19 languages. Qt Widgets on desktop for the native window; Qt Quick for pages.
- **3. Application architecture:** Layered C++ application: `src/core` (HTTP, HTML parsing, SQLite, image cache, background tasks), `src/sources` (local files, servers, novels, anime), `src/app` (library, downloads, extensions, TTS, players), `src/qml` (interface), and `host/` (Kotlin extension host for Mihon/Tachiyomi, Aniyomi, CloudStream, and Echo). The extension modules are loaded by name in separate class loaders. Optional system integrations: Qt PDF, Qt Speech, libmpv/WebView video, optional ONNX Runtime/OCR.
- **4. Supported file formats:** Local comics: CBZ, CBR, CB7, 7z, CBT, TAR, RAR, image folders, and images. PDF: read and rendered page-by-page through Qt PDF (no PDF editing). Novels: EPUB, FB2/FB2.ZIP, MOBI/AZW/PRC/AZW3 (DRM and unsupported compression refused). Server/extension content: Mihon/Tachiyomi comic sources, Aniyomi anime sources, LNReader novel plugins, CloudStream plugins, Echo music extensions. The product also has anime servers and video playback.
- **5. Reading functionality:** Comic reader with page/spread reading, downloads/offline cache, library categories/favourites, bookmarks, reading positions, trackers (AniList, MyAnimeList, Kitsu, MangaUpdates, Shikimori, Bangumi, Comick), optional sync (scancore.onl, WebDAV, folder), notifications, 19 languages. Novel reader with chapter/paragraph text blocks, sentence-level text-to-speech (Qt Speech and optional Piper neural voices), voice/rate/pitch selection, sentence highlighting/follow, chapter queue, sleep timer, audiobook mode that works without the reader on screen, media controls. Anime player with resume, quality/dub choices, intro skipping, and platform-specific web/video playback. PDF is rendered into the comic reader's page flow.
- **6. Database architecture:** One SQLite database in the app data folder, WAL mode, one connection per thread, a global write lock, and ordered schema migrations. Initial tables include `series`, `units`, `library`, `progress`, `prefs`, `cache`, `downloads`; later migrations add `activity`, `library_removed`, extension repositories/installations/trust, bookmarks, series settings, and sync metadata. There are backup/round-trip tests and a schema-upgrade test.
- **7. Current development status:** Actively developed and released at 3.3.1, with a commit the day before this audit. The repository is new (created 2026-10-13) but has a production-shaped release, CI, packaging, and documentation. It is not a mature multi-year project; team size/bus factor was not assessed.
- **8. Build and packaging:** CMake 3.28+ with Ninja, C++20, Qt 6.9+ (Qt WebEngine/WebView optional/conditional), JDK 17+ for the extension host. Build presets in `CONTRIBUTING.md`. Packaging: Windows Inno Setup, macOS `.pkg`/dmg, Linux AppImage/Flatpak, Android APK, unsigned iOS build for sideloading; community package manifests (AUR, Homebrew, Scoop, WinGet). CI builds and tests Linux, Windows, and macOS; release workflow publishes packages.
- **9. Existing tests:** 17 test-related files. C++ tests cover parsing, catalogue/tracker data, library/move-series, OPDS, Jellyfin, FB2/MOBI, sentence splitting, video, player (when libmpv is present), translation, on-device OCR/upscale, extensions/plugins, and host-process integration. Python tests cover schema upgrades and backup round-trips. QML tests cover app pages/diagnostics in desktop and phone layouts, plus optional frame-budget and smoke tests. CI runs `ctest` in parallel on three operating systems, plus backup round-trip and historical schema tests. There are also live network probes run by hand/scheduled workflow.
- **10. License and third-party dependencies:** Root MIT (© 2026 Medium Dev). The repository is unusually explicit about third-party code: `host/NOTICE.md`, `resources/licenses/components.json` (40 entries), the CloudStream GPL-3.0 license, the Unabandon Public License for Echo, and a `LicencesDialog` in the app. Notable components: Qt 6 LGPL-3.0; mpv/FFmpeg LGPL-2.1-or-later; DM Sans/Space Grotesk/Literata/Selawik OFL-1.1; Lucide ISC; lexbor Apache-2.0; Anime4K MIT; Mihon/Tachiyomi and Aniyomi APIs Apache-2.0; Suwayomi AndroidCompat and Mozilla Rhino MPL-2.0; CloudStream and NiceHttp GPL-3.0; Echo Unabandon Public License (GPL-3.0 plus public-source requirement); OpenJDK runtime GPL-2.0 with Classpath Exception; optional lightnovel-crawler pack GPL-3.0; ONNX Runtime MIT. The app is designed to keep its own MIT code separate from the GPL-3.0 modules by loading them by name in separate class loaders, but that separation must be preserved and legally reviewed.

### 2. Readito — `pedroserodio1/readito-desktop-app`

- **Repository facts:** MIT © 2025 Leitor Contributors. Created 2026-02-23; last push 2026-03-01; v0.2.0; 1 star, 1 fork, 0 open issues; 1,000 KB. Default branch `main`, commit `8a39409` ("chore(release): bump version to v0.2.0").
- **1. Programming language:** TypeScript/React on the frontend; Rust on the Tauri backend.
- **2. UI framework:** React 19 + Vite 7 + TypeScript + Tailwind CSS 4; Tauri 2 window; Zustand for client state.
- **3. Application architecture:** React/TS UI with a reader adapter pattern (`AdapterFactory`, `BaseAdapter`, `EpubAdapter`, `PdfAdapter`, `ImageAdapter`, `ArchiveAdapter`) and a Rust/Tauri backend with commands, repositories, and SQLite. Data flows through Tauri `invoke`. The README describes an offline-first, local-files-only architecture with optional future sync.
- **4. Supported file formats:** EPUB, PDF, JPG/PNG/WebP, image folders, CBZ/ZIP, and CBR/RAR (RAR through a bundled/optional 7-Zip command-line tool). It also supports opening files by association. No manga-specific server sources, no novel-specific engine beyond EPUB, no TTS.
- **5. Reading functionality:** Single-page, double-page, and continuous scroll; LTR/RTL; presets (Book/Manga/Comic/PDF); dual-page spine shadow; fullscreen/cinema mode; auto-hide bottom controls; progress; book details with cover/author/description; metadata search from Open Library, LoC, AniList, Kitsu, and Jikan; shelves/collections; light/dark/system/custom CSS themes; keyboard shortcuts; Portuguese (Brazil), English, and Spanish. No TTS, no annotations beyond progress, no server sources.
- **6. Database architecture:** SQLite via Rust `rusqlite` with the bundled SQLite amalgamation. Tables include `books`, `volumes`, `chapters`, `reading_progress`, `book_settings`, `global_settings`, `shelves`, `book_shelves`, `book_metadata_flags`, `metadata_search_results`, `metadata_search_cache`, and `custom_themes`. Migrations are incremental and idempotent. A hash/dedup and sync model is documented as future work.
- **7. Current development status:** Explicitly "early development"; v0.2.0, one star, last push 2026-03-01 (about nine months before this audit). The README describes the architecture as ready for sync, Google login/Drive backup, React Native, and hash-based deduplication, but those features are not present.
- **8. Build and packaging:** Tauri 2; `npm run tauri build`. Windows NSIS, Linux deb/AppImage, and macOS bundle targets are configured (`targets: "all"`), but CI runs Linux and Windows only. 7-Zip is bundled through `src-tauri/resources/7z/` if present; the README says RAR requires 7-Zip and the files are copied there. The build is otherwise Rust + Node.
- **9. Existing tests:** Four end-to-end specs (library, navigation, reader, settings) plus a WDIO configuration and a database seed script. No unit-test suite is present. CI runs lint, TypeScript/Vite build, a debug Tauri build, and E2E on Ubuntu and Windows; macOS is not covered by CI.
- **10. License and third-party dependencies:** Root MIT (© 2025 Leitor Contributors). Direct frontend dependencies include epub.js (MIT), PDF.js (Apache-2.0), React/Vite/Tailwind/Zustand/i18next/lucide-react (MIT/ISC), and Tauri/Rust tooling (MIT/Apache-2.0). The lockfile contains 332 packages, and all 332 entries include a license field. Notable copyleft/attribution cases: JSZip `(MIT OR GPL-3.0-or-later)` (choose MIT with notice), lightningcss and its platform packages MPL-2.0 (file-level copyleft; notices/source for modified files), and caniuse-lite CC-BY-4.0 (attribution). RAR support depends on 7-Zip (LGPL-2.1-or-later, plus the unRAR restriction) if bundled. There is **no `THIRD_PARTY_NOTICES` file**, so required notices are not yet assembled.

### 3. Houdoku — `xgi/houdoku`

- **Repository facts:** MIT © 2018. Created 2018-06-13; last push 2025-01-17; v2.16.0; 1,118 stars, 61 forks, 126 open issues; 17,766 KB. Default branch `master`, commit `a0c6934` ("remove signing config from mac build").
- **1. Programming language:** TypeScript/JavaScript in the renderer and Node/Electron in the main process.
- **2. UI framework:** Electron + React 18 + Vite; Radix UI primitives/shadcn-style components; Tailwind; Recoil for state; a Node main process for window, application-directory, and extension operations.
- **3. Application architecture:** Electron main/preload/renderer. Most functionality is in the renderer; the main process handles native window/application paths and extensions. Content sources are supplied by the separate Tiyo plugin repository and loaded with `aki-plugin-manager`; the app itself has no built-in source list beyond plugin installation. Library data and settings are in `localStorage`; thumbnails are in the user-data directory.
- **4. Supported file formats:** Manga from third-party websites via Tiyo plugins, or from the filesystem as ZIP files or folders of images. No EPUB, PDF, novel, or TTS support. The README says "manga reader and library manager for the desktop."
- **5. Reading functionality:** Download chapters for offline reading; customizable reader layouts/settings; tagging and filtering; library management; cross-platform desktop. It is a focused manga reader, not a multi-format library.
- **6. Database architecture:** `localStorage` for library data and settings; thumbnails on disk. There is no SQLite schema, migration system, or server-side database in the audited tree. Backup/export code exists, but the data model is not a normalized database.
- **7. Current development status:** v2.16.0, but the last push was 2025-01-17 — roughly eleven months before this audit. It has 126 open issues. The project appears stale; no recent commits or releases were found in the metadata.
- **8. Build and packaging:** Electron + electron-builder. `package.json` defines `dist:win` (NSIS), `dist:mac` (dmg), and `dist:linux` (AppImage). CI's build workflow builds and lints on macOS only; there is a publish workflow, but the audited build matrix is not a three-OS test matrix.
- **9. Existing tests:** None. There are zero test files in the audited tree (no `*.test.ts`, `*.spec.ts`, `__tests__`, or equivalent). CI runs build and lint, not tests.
- **10. License and third-party dependencies:** Root MIT (© 2018). Direct dependencies include Electron, React, React DOM, React Router, Recoil, Radix UI packages, Tailwind, jszip, node-unrar-js, `aki-plugin-manager`, `@tiyo/common`, Discord RPC, and build tooling. Most are MIT/BSD/Apache-2.0, but the repository has **no `THIRD_PARTY_NOTICES` file** and the lockfile does not carry a complete license inventory. Tiyo plugins are separate third-party code and are not audited here. Before distribution, a full SBOM and notice generation are required.

### 4. Mirah — `MirahApp/Mirah`

- **Repository facts:** Apache-2.0 (copyright includes Javier Tomás, 2015, and the Mihon Open Source Project, 2024). Created 2026-05-03; last push 2026-05-08; 1 star, 2 forks, 0 open issues; 70,008 KB. The default branch is `main` (Android); the repository also has a `windows` branch. The README says "No stable release yet."
- **1. Programming language:** Kotlin (Android app and desktop prototype), Gradle, Java/Android APIs.
- **2. UI framework:** Jetpack Compose for Android (main branch). The `windows` branch adds a Compose Desktop module (`org.jetbrains.compose`, `compose.desktop.currentOs`) with a Compose Multiplatform-style UI.
- **3. Application architecture:** `main` is a Mihon-derived Android application: `app/` Android application module plus Kotlin libraries (`core`, `data`, `domain`, `source-api`, `source-local`, `presentation-core`, `presentation-widget`, `telemetry`, etc.), SQLDelight schemas, and the Mihon extension API. The `windows` branch adds a small `desktop/` module with `mirah.MainKt`, screens (Library, Browse, History, More, Reader), a local library scanner, and an extension pipeline (APK install, dex2jar, source loading). The desktop prototype uses Android compatibility shims (`android.app.Activity`, `android.content.Context`, preference stubs, QuickJs stubs, source API stubs) rather than a full desktop JVM stack.
- **4. Supported file formats:** The Android main branch is a manga reader with Mihon/Tachiyomi-style extensions; the desktop `windows` prototype scans only `.cbz` and `.zip` files and reads images from inside those archives. It does not support PDF, EPUB, novels, or server sources in the audited desktop code.
- **5. Reading functionality:** Android Mihon includes library management, sources, trackers (MyAnimeList, AniList, Kitsu, MangaUpdates, Shikimori, Bangumi), categories, backup/restore, and a reader through the upstream Mihon stack. The desktop prototype is much smaller: it scans `~/Mirah/Library` for CBZ/ZIP, shows a grid with covers, and opens a reader that loads all image entries into memory and navigates with left/right click zones. It has no reading-position persistence, no library database, and no extension browsing integration in the audited code.
- **6. Database architecture:** Android main: SQLDelight (with AndroidX driver, async extensions, and Paging integration) and the upstream Mihon data layer. Desktop `windows` prototype: no database; the library is an in-memory `List<LocalManga>` built by `LocalLibraryScanner`; reader state is `remember`ed and lost on close.
- **7. Current development status:** No stable release. Default `main` is an Android Mihon fork (versionName 0.19.9, applicationId `app.mihon`) with Android CI; the `windows` branch is a recent (2026-05-08) desktop prototype with 48 files. The README's `./gradlew packageMsi` command does not correspond to a `packageMsi` task in the build files, and the desktop module is not built by the audited Android CI. This is a promising-looking but unfinished Windows port.
- **8. Build and packaging:** Gradle Android build (`assembleRelease`, APK splits, mapping files), plus a Compose Desktop module with `compose.desktop.application.mainClass = "mirah.MainKt"`. The README instructs `./gradlew packageMsi`, but no MSI task or packaging script was found. Android CI builds a release APK and runs unit tests/migration verification; there is no desktop build/test CI. The `windows` branch's desktop module is not packaged by the audited workflows.
- **9. Existing tests:** One dummy tracker test (`app/src/main/java/eu/kanade/test/DummyTracker.kt`). CI runs Android `testDebugUnitTest`, SQLDelight migration verification, and a release APK build. There are no desktop tests and no meaningful reader/library tests in the audited tree.
- **10. License and third-party dependencies:** Root Apache-2.0. The Android app is a Mihon derivative and includes Apache-2.0 AndroidX/Compose/Kotlin/SQLDelight/OkHttp/RxJava/Injekt code, plus optional Firebase Analytics/Crashlytics when built with `-Pinclude-telemetry`. The desktop module adds apk-parser (BSD-2-Clause), dex2jar (Apache-2.0), ASM (BSD-3-Clause), OkHttp (Apache-2.0), Jsoup (MIT), RxJava 1 (Apache-2.0), kotlinx-serialization (Apache-2.0), Injekt (Apache-2.0), and QuickJS (MIT) stubs. There is **no `THIRD_PARTY_NOTICES` file**. Apache-2.0 requires license copies and, for NOTICE-bearing works, preservation of notices; the repository does not demonstrate a complete third-party notice set. The optional telemetry path is a privacy consideration for a commercial app.

### 5. MangaCrisp — `jydie5/MangaCrisp`

- **Repository facts:** MIT © 2026 MangaCrisp contributors. Created 2026-07-06; last push 2026-12-02; v0.7.1b0 (beta 0.7.1b0.6 macOS, Windows 0.7.1b0.7 preview, Linux 0.7.1b0.4 preview); 1 star, 0 forks, 3 open issues; 33,425 KB. Default branch `main`, commit `5922c96` (merge PR #87, page-turn platform handoff).
- **1. Programming language:** Python 3.11+.
- **2. UI framework:** PySide6 (Qt for Python) widgets; custom bookshelf, reader, controls, dialogs, and platform-specific capture windows. English and Japanese UI with OS language detection.
- **3. Application architecture:** A modular Python package (`src/mangacrisp_app`) with separate modules for library/book management, viewer/reader, page provider, page thumbnails, display/page caches, correction queue/cache, quality settings, bookmarks, reading backup/restore, and platform-specific screen capture (`platform/capture_windows.py`, `capture_macos.py`, `capture_linux.py`). It uses a managed library directory (extracted reading copies) while preserving source archives. There is no extension/source plugin framework and no server-source system.
- **4. Supported file formats:** PDF, ZIP/CBZ, RAR/CBR, 7z/CB7, image folders, and individual images. PDF is rendered lazily with pypdfium2/PDFium; archives use py7zr, rarfile, and the bundled/available 7-Zip. AI upscaling uses the Real-CUGAN ncnn Vulkan engine and models. It is a manga/comic/PDF reader, not a novel or server-source reader.
- **5. Reading functionality:** Cover-based bookshelf with multi-select, drag-and-drop, read/remove, and managed-copy deletion; two-page and single-page layouts; right-bound manga with LTR options; four page-turn effects; bookmarks with labels/notes; reading status (unread/reading/completed); continue to the next volume; fullscreen; zoom/pan/fit; adaptive prefetch and revolving cache; original/enhanced comparison; on-demand AI enhancement; sequential screen capture to PNG/CBZ/ZIP; reading-position persistence; reading backup/restore; privacy-safe diagnostics. No TTS, no metadata/trackers, no novel chapters, no extensions.
- **6. Database architecture:** SQLite (`CURRENT_SCHEMA_VERSION = 1`) with books, reading states, bookmarks, settings, caches, and import/backup bookkeeping. The library module uses SQLite for book metadata and reading state; `reading_backup.py` implements a validated, metadata-only backup format with schema/version checks and restore previews. There are storage-hygiene, archive-safety, and backup tests.
- **7. Current development status:** Active beta/preview. macOS 0.7.1b0.6 is downloadable; Windows and Linux are labeled development previews. Last push 2026-12-02. The project has release notes, handovers, platform installation guides, and explicit known limitations (unsigned builds, pending clean-account/GPU validation for some platform paths).
- **8. Build and packaging:** Python 3.11+, `uv`/hatchling, PyInstaller. Packaging: macOS `.app`, Windows one-folder portable ZIP, Linux x86_64 tar.gz with a per-user installer. CI builds and smoke-tests on Ubuntu, macOS (Apple Silicon), and Windows, including dependency installation, compile/ruff checks, the full pytest suite, packaged-app smoke tests, distribution audits, and checksums. The app is currently unsigned for the preview builds; Windows/macOS signing/notarization are noted as remaining work.
- **9. Existing tests:** 66 pytest files covering archive safety/format handling, library discovery/removal, PDF, reading state/status, bookmarks, page turns, thumbnails, display cache, correction queue/cache, capture (platform-specific), branding/i18n, storage hygiene, Windows/Linux packaging, distribution audit, and release validation. CI runs the full suite plus compileall, Ruff, packaged smoke tests, and platform builds.
- **10. License and third-party dependencies:** Root MIT (© 2026 MangaCrisp contributors). `THIRD_PARTY_NOTICES.md` is unusually thorough: 7-Zip (LGPL-2.1-or-later, BSD-3 components, unRAR restriction) for RAR/CBR; Real-CUGAN (MIT) and its models (MIT); ncnn (BSD-3), libwebp (BSD-3), MoltenVK (Apache-2.0), and LLVM OpenMP (Apache-2.0 with LLVM exception) in statically linked engines; Python (PSF), PyInstaller (GPL-2.0-or-later with the PyInstaller Bootloader Exception), PySide6/Qt (LGPL-3.0), Pillow (MIT-CMU), py7zr (LGPL-2.1-or-later), rarfile (ISC), pypdfium2/PDFium (Apache-2.0 or BSD-3), jeepney (MIT), and setuptools/packaging (MIT/Apache-2.0/BSD). Demo artwork is Pepper&Carrot by David Revoy under CC BY 4.0, with `demo/ATTRIBUTION.md`; the built-in quality-demo pages are original MangaCrisp artwork. This is the strongest asset-provenance package of the five.

## Comparison matrix

Scores are 1 (weak) to 5 (strong) for the specific commercial product vision, not general project quality. The overall fit and sub-scores are engineering estimates for comparison, not measured outputs from a build or benchmark.

| Criterion | SCANCORE | Readito | Houdoku | Mirah | MangaCrisp |
| --- | ---: | ---: | ---: | ---: | ---: |
| Commercial licensing (clean baseline) | 3 | 5 | 4 | 4 | 4 |
| Code quality / test maturity | 5 | 3 | 2 | 2 | 5 |
| Existing reading functionality | 5 | 3 | 3 | 2 | 4 |
| Extensibility | 5 | 3 | 4 | 3 | 3 |
| Cross-platform fit (Windows/Linux focus) | 5 | 4 | 4 | 3 | 5 |
| Maintainability / active development | 4 | 3 | 2 | 2 | 4 |
| Development effort to the full product | 3 | 4 | 4 | 5 | 4 |
| **Overall fit (estimate)** | **4.0** | **3.4** | **2.9** | **2.6** | **3.9** |

**Notes on the scores:**

- **SCANCORE** wins on feature coverage, architecture breadth, TTS/novel/PDF/anime support, and active 3-OS CI. Its score is held down by the GPL-3.0/MPL-2.0/Unabandon component mix and the size/complexity of the codebase.
- **Readito** has the cleanest permissive core and a modern Tauri/React/Rust architecture, but it is early, has only E2E tests, and lacks the novel/TTS/server-source/library features of the vision.
- **Houdoku** is a mature manga reader with a large community, but it is stale, has no tests, uses `localStorage`, and does not cover the novel/PDF/TTS formats.
- **Mirah** is not a desktop foundation as audited: the default branch is an Android Mihon fork, and the Windows branch is a small prototype without persistence, packaging, or desktop CI.
- **MangaCrisp** has the best code/test/packaging discipline and the cleanest provenance documentation among the candidates, but its scope is comic/PDF only. It would need a substantial novel, TTS, metadata/tracker, and library-services layer for the full vision.

## Recommendation

**Recommended foundation: SCANCORE, subject to a legal/architecture gate.**

Rationale:

1. It is the only candidate that already covers the full format vision: comics, novels (EPUB/FB2/MOBI), PDF, anime, and extension-based sources, with a desktop and mobile target.
2. It has a real architecture for the hard parts: SQLite with migrations/backups, an extension host, a novel text-block model, sentence-level TTS with system and Piper voices, downloads, trackers, sync, and a cross-platform packaging pipeline.
3. It is actively developed (2026-12-08), released (3.3.1), and built/tested on Linux, Windows, and macOS in CI. That is a stronger starting point than the stale Houdoku or the early Readito.
4. Its MIT core can be separated from the GPL-3.0 CloudStream/Echo modules by class-loader boundary, which is the right architecture for a commercial product if it is preserved and legally reviewed. The GPL modules should be treated as optional, separately licensed runtimes/plugins, not merged into the proprietary core.

**Conditions before any fork or modification:**

- Obtain legal review of the GPL-3.0 CloudStream/Echo separation, the MPL-2.0 files, LGPL Qt/mpv obligations, the Unabandon Public License's public-source requirement, and the optional GPL-3.0 novel pack.
- Do not bundle GPL-3.0 code into the proprietary app unless the combined-work analysis says it is required; prefer downloadable, separately signed runtimes or remove those features for the commercial build.
- Generate a complete SBOM and license notices from the actual build, including Qt, mpv/FFmpeg, OpenJDK, fonts, icons, and extension runtimes. The repository's 40-entry manifest is a good start but not a full transitive SBOM.
- Verify that the commercial build can disable or isolate every GPL/MPL/Unabandon module without breaking the required reading/TTS functionality.
- Keep the app's own code MIT-only or under a commercially acceptable license; do not let a GPL module's license text migrate into the core.

**Fallback / alternative:** If the GPL gate cannot be cleared or the team wants a clean permissive baseline, use **MangaCrisp** for the comic/PDF reader, UI, cache/backup, and packaging layer. It has the strongest code/test/provenance discipline and a clean MIT core. It would need new modules for novels, TTS, metadata/trackers, and a source/extension system. **Readito** is the cleanest minimal reference for a Tauri/React/Rust offline reader and could be used for a smaller product, but it is too thin for the full vision. **Houdoku** is not recommended as the foundation because it is stale, untested, manga-only, and `localStorage`-based. **Mirah** is not recommended as-is because its default branch is Android Mihon and its Windows build is an unpacked prototype without persistence, packaging, or CI.

## What this phase did not do

- No candidate was forked, modified, built, signed, or packaged.
- No release binary was inspected for bundled content or actual license files.
- No model weights, TTS voices, fonts, or extension code were downloaded or audited.
- No content repository was accessed; no copyrighted manga/manhwa/novel/PDF content was copied.
- Legal conclusions are engineering triage, not legal advice. A qualified lawyer must review the commercial build before release.

## Phase 0 acceptance checklist

- [x] All five candidate repositories inspected.
- [x] Root license files and dependency manifests inspected.
- [x] Language, UI framework, architecture, formats, reading functionality, database, status, build/packaging, tests, and license/dependency summary recorded for each.
- [x] Legal audit and foundation recommendation prepared.
- [x] No repository modified or forked.
- [ ] Commercial legal sign-off on the recommended foundation (Phase 2 gate).
