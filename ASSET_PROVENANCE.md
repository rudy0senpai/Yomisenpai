# Phase 1 — Asset Provenance

**Project:** Yomisenpai  
**Date:** 2026-12-09  
**Scope:** Provenance of non-code assets: fonts, icons, images, demo content, models, voice data, and any bundled or downloaded media. This is an engineering provenance register, not a legal opinion.

**Principle:** user-owned local files must remain under user control. The application must not bundle copyrighted manga/manhwa/manhua/webtoon/novel/PDF content. Any bundled or downloaded asset must have a documented source, license, and redistribution status.

## 1. Asset classes and rules

| Asset class | Default rule | Required record |
| --- | --- | --- |
| User's manga/manhwa/manhua/webtoon/novel/PDF/EPUB files | Imported by the user; never redistributed by the app | Source path, hash, import date, user consent, deletion/backup behavior |
| Cover/page thumbnails derived from user files | Cached locally; derived from user content | Cache path, purge rules, no upload without consent |
| Demo/sample books | Only with explicit license/attribution; never presented as user content | Source, author, license, attribution, redistribution status |
| Fonts | OFL/Apache/MIT/etc. only; include license/notice | Font name, version, source, license, embedding/redistribution terms |
| Icons | MIT/ISC/Apache/BSD/etc. only; include notice | Icon set, source, license, modification |
| Models (AI upscaling, OCR, translation, TTS) | Permissive or commercially licensed only; weights must be inspected | Model name, version, source, license, size, download/activation, commercial terms |
| TTS voices | Permissive/commercial licenses only; no unlicensed voices | Voice name, source, license, download/activation, commercial terms |
| Extension/plugin code | User-installed; separate licenses and signatures | Extension ID, version, source, license, signature, trust status |
| App icons/brand assets | Original or licensed; no copied copyrighted art | Owner, source, license, trademark status |
| Screenshots/documentation | Demo assets only; redact personal data | Source, license, redaction method |

## 2. Per-candidate asset provenance

### 2.1 SCANCORE

- **Bundled fonts:** DM Sans, Space Grotesk, Literata, and Selawik, all OFL-1.1. License text is in `resources/licenses/OFL-1.1.txt`; `components.json` lists the font family. Check reserved-font names and any modified-font obligations before redistribution.
- **Icons:** Lucide, ISC; `resources/icons/LICENSE-lucide.txt` and `components.json` entry 5. The app also uses SVG assets in `resources/` and `docs/screenshots/`; treat those as project/original assets unless a notice says otherwise.
- **Code/parser assets:** lexbor (Apache-2.0), Anime4K shaders (MIT), ONNX Runtime C API headers (MIT), zlib (Zlib), FreeType (FTL) for subtitle fonts. These are code/assets, not content.
- **TTS voices:** Piper voices are downloaded from the Piper voices catalogue at runtime; the program is a separate download. The audit did not download or inspect any voice. The commercial build must verify each voice's license (Piper voices are generally permissive, but individual voice metadata should be checked) and must not bundle an unlicensed voice.
- **Content:** SCANCORE hosts no content and states that it is not affiliated with any site or extension. It does not bundle manga/novel/PDF content. Extensions and server sources are user-chosen. No copyrighted content was bundled during this audit.
- **Optional runtimes:** Piper (MIT) with a GPL-3 phonemizer note; OpenJDK (GPL-2.0+CE) and Chromium/CEF (BSD) are separate downloads; libmpv/FFmpeg (LGPL) are build/runtime dependencies. These are licenses/runtimes, not content assets.
- **Docs/screenshots:** `docs/screenshots/` are product screenshots; if they include real content, they must be treated as potentially copyrighted and not redistributed without permission. The audit did not inspect every screenshot.

### 2.2 Readito

- **Bundled assets:** The repository includes app icons and a Tauri icon set, plus the optional 7-Zip binary resources under `src-tauri/resources/7z/` if present. There is no bundled comic/novel/PDF content. The 7-Zip binary is a tool, not content, and is LGPL/unRAR-restricted.
- **Fonts:** No bundled font files were identified in the audit; the app likely uses system fonts. Verify the final build before distribution.
- **Content:** Readito is a local-file reader; it does not bundle or fetch content. Metadata lookups (Open Library, LoC, AniList, Kitsu, Jikan) return metadata, not copyrighted content. The app must not scrape or redistribute content without authorization.
- **Demo/sample content:** None identified in the audited tree.
- **Screenshots/docs:** If README screenshots include real books, treat them as potentially copyrighted; the audit did not inspect every image.

### 2.3 Houdoku

- **Bundled assets:** App icons/brand assets in `assets/`; no manga/novel/PDF content. The Tiyo plugin system can load user-installed plugins and content sources; those are separate third-party assets and are not audited here.
- **Fonts:** No bundled font files identified; likely system fonts. Verify the packaged build.
- **Content:** Houdoku is a manga reader/library manager; it does not bundle content. Content sources are via Tiyo plugins. The app must not host or redistribute content.
- **Screenshots/docs:** `assets/houdoku_screenshot.webp` and docs may include real manga pages; treat as potentially copyrighted and do not redistribute without permission. The audit did not inspect every image.

### 2.4 Mirah

- **Bundled assets:** `desktop/src/main/resources/icon-1024.png` and `Mirah.ico`, plus Android resources in `app/src/main/res`. The icon/brand provenance is not documented in a third-party notices file. If the icon derives from Mihon/Mirah branding, verify the upstream license/trademark status. The Apache-2.0 license covers code, not necessarily brand icons or logos.
- **Fonts:** No bundled font files identified in the desktop prototype; Android may use system fonts. Verify the APK/desktop build.
- **Content:** The desktop prototype scans user CBZ/ZIP files and reads images from them; it does not bundle content. The Android Mihon fork supports user-installed extensions and user libraries. No copyrighted content was bundled during this audit.
- **Screenshots/docs:** README assets may include UI screenshots; treat any real content as potentially copyrighted. The audit did not inspect every image.

### 2.5 MangaCrisp

- **Demo artwork:** `demo/` contains Pepper&Carrot pages by David Revoy under CC BY 4.0. `demo/ATTRIBUTION.md` records the episodes, source URLs, proofreaders, license, and the fact that the artwork is not covered by MangaCrisp's MIT license. The app redistributes exported page images unchanged (only renamed/packaged). Any commercial build that includes the demo must carry this attribution and license notice.
- **Quality-demo artwork:** `src/mangacrisp_app/assets/quality_demo/01.png`–`03.png` are original MangaCrisp artwork. `demo/ATTRIBUTION.md` says the first page was generated with OpenAI's image-generation tool from a MangaCrisp prompt; the rest are original line art/typography. No third-party characters, photographs, stock art, or bundled fonts. These may be redistributed under the repository's MIT license per that document.
- **AI models:** Real-CUGAN engine and models are MIT (nihui/realcugan-ncnn-vulkan; bilibili/ailab Real-CUGAN). `THIRD_PARTY_NOTICES.md` records archive SHA-256 hashes, executable hashes, and the Windows/Linux build provenance. The models are not content; they are permissively licensed tools.
- **Bundled engines/runtime:** 7-Zip (LGPL/BSD/unRAR), ncnn (BSD-3), libwebp (BSD-3 + patent), MoltenVK (Apache-2.0), LLVM OpenMP (Apache-2.0 + exception), Python (PSF), PyInstaller (GPL-2.0+bootloader exception), PySide6/Qt (LGPL-3.0), Pillow (MIT-CMU), py7zr (LGPL-2.1+), rarfile (ISC), pypdfium2/PDFium (Apache-2.0/BSD-3), jeepney (MIT), setuptools/packaging (MIT/Apache/BSD). These are tools/runtimes, not content.
- **User content:** MangaCrisp keeps source archives untouched and stores an extracted reading copy in `~/MangaCrisp Library` (or a user-selected location). It must not upload or redistribute user content. The backup format is metadata-only (book IDs, reading state, bookmarks) and excludes source paths/files/caches by design.
- **Screenshots/docs:** `docs/images/` screenshots use the Pepper&Carrot demo pages; `demo/ATTRIBUTION.md` and `docs/images/README.md` cover this. The quality-demo pages are original. Any other screenshots should be checked for personal data or third-party content.

## 3. Asset register (summary)

| Asset | SCANCORE | Readito | Houdoku | Mirah | MangaCrisp |
| --- | --- | --- | --- | --- | --- |
| Comic/novel/PDF content | None bundled; user/extension content | None bundled; user files | None bundled; plugin/user content | None bundled; user/extension content | None bundled; user files |
| Demo/sample books | None identified | None identified | None identified | None identified | Pepper&Carrot CC BY 4.0 + original quality demo |
| Fonts | OFL-1.1 fonts | System/verify | System/verify | System/verify | System/verify; quality demo states no bundled fonts |
| Icons | Lucide ISC + project SVG | Project icons | Project icons | Project icon/ICO, provenance undocumented | Project icons |
| Models/voices | Piper voices downloaded; ONNX optional; none bundled | None | None | QuickJS (engine, not model) | Real-CUGAN MIT models/engine |
| Third-party runtimes | Qt/mpv/OpenJDK/etc. licenses | 7-Zip optional | Electron etc. | AndroidX/Compose etc. | 7-Zip/ncnn/libwebp/etc. |
| Screenshots/docs | Product screenshots; check content | README images; check content | Screenshot; check content | README assets; check content | CC BY demo + original quality demo |

## 4. Content source policy (summary)

The full policy is in `CONTENT_SOURCE_POLICY.md`. In summary:

- The app is a local reading tool. The user owns and controls their files.
- The app must not bundle, host, or redistribute copyrighted manga/manhwa/manhua/webtoon/novel/PDF content.
- Metadata sources may be used for identification/display, subject to their terms and rate limits.
- Extensions/sources are user-installed and user-configured; the app should verify signatures, isolate them, warn about untrusted sources, and provide a takedown/report path.
- Demo assets are allowed only with clear attribution and a license that permits the intended redistribution.
- No copyrighted content was copied or bundled during this audit.

## 5. Required actions before implementation

1. Add an asset provenance register to the chosen foundation, including every bundled font, icon, model, voice, and demo file.
2. Verify the commercial build includes the corresponding license/notice files and that no unlicensed voice/model/content is bundled.
3. For demo assets, include attribution in the app's About/Licenses screen and in the distribution package.
4. For user content, implement local-only storage by default, clear cache/export rules, and no telemetry that exposes file paths or content without consent.
5. For downloaded models/voices, make them optional, signed, and removable; record their license and update/removal behavior.
6. Treat extension/plugin code as separate works: user consent, signature verification, sandboxing/isolation, and a source/license notice.

**This document is not legal advice.** It records the asset provenance observed in the repositories as of 2026-12-09.
