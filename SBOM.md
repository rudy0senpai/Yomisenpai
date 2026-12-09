# Phase 1 — Software Bill of Materials (SBOM)

**Project:** Yomisenpai  
**Date:** 2026-12-09  
**Scope:** Direct and documented transitive dependencies for the five Phase 0 candidates, plus the recommended/fallback foundation components. This is a source/manifest SBOM, not a binary artifact SBOM. It identifies what the build declares and what the repositories document; it does not prove that every transitive dependency is present, hashed, or license-cleared in a final installer.

**Method:** parsed `package.json`/lockfiles, `pyproject.toml`/`uv.lock`, Gradle version catalogs, CMake manifests, and each repository's own component/license manifests. Where a repository did not record versions or licenses for a component, that is stated explicitly rather than inferred.

**Limitations:** no build was run, so no frozen binary SBOM was produced. Lockfiles can be incomplete or omit optional platform packages. Some manifests use version ranges (for example `PySide6>=6.7`), so the exact built version is not fixed by the manifest alone. A release pipeline should generate a signed SBOM (SPDX or CycloneDX) from the actual artifact. Dependency counts and versions quoted below are read from the manifests named in each section; the 40 SCANCORE entries and the 40 `uv.lock` entries are complete inventories of those manifests.

## 1. SBOM maturity summary

| Candidate | Package manager | Lockfile | Direct deps | Lockfile packages | License data available | SBOM readiness |
| --- | --- | --- | --- | --- | --- | --- |
| SCANCORE | CMake + Gradle (Kotlin) | `host/gradle/libs.versions.toml`; Gradle lockfiles not audited | 64 version-catalog entries | Not counted | `components.json` 40 components; licenses mostly named | Good manifest; no full transitive SBOM |
| Readito | npm + Cargo | `package-lock.json`, `src-tauri/Cargo.lock` | 15 runtime / 13 dev (npm) | 332 npm entries | All 332 npm entries have license fields; Cargo licenses not enumerated | Good for npm; Cargo SBOM required |
| Houdoku | pnpm | `pnpm-lock.yaml` | 74 desktop / 31 UI | Not counted | No license manifest; lockfile has versions, not licenses | Weak; generate before distribution |
| Mirah | Gradle | Gradle version catalogs; no lockfile audited | Android: many; desktop: ~10 direct | Not counted | Apache-2.0/MIT/BSD families; no notice manifest | Weak; generate before distribution |
| MangaCrisp | uv/hatchling | `uv.lock` | 5 runtime / 5 optional app groups | 40 `[[package]]` entries | Licenses in `THIRD_PARTY_NOTICES.md`; not per uv package | Good for Python; verify bundled engines |

## 2. SCANCORE — documented components (40)

`resources/licenses/components.json` lists 40 components. Versions are not included in that manifest; the build-time SBOM must add exact versions/hashes. Licenses are as recorded in the manifest and `host/NOTICE.md`.

| # | Component | License | Use | Version in manifest? |
| ---: | --- | --- | --- | --- |
| 1 | SCANCORE | MIT | The app | N/A (project) |
| 2 | Qt 6 | LGPL-3.0 | UI/network/storage/speech/web views | No |
| 3 | lexbor | Apache-2.0 | HTML parsing | No |
| 4 | DM Sans, Space Grotesk, Literata, Selawik | OFL-1.1 | Fonts | No |
| 5 | Lucide | ISC | Icons | No |
| 6 | mpv, FFmpeg and libraries | LGPL-2.1-or-later | Video player | No |
| 7 | Anime4K | MIT | Player shaders | No |
| 8 | Mihon / Tachiyomi source API | Apache-2.0 | Comic extension host | No |
| 9 | Aniyomi source API / extensions-lib | Apache-2.0 | Anime extension host | No |
| 10 | Suwayomi-Server AndroidCompat | MPL-2.0 | Desktop Android stand-ins | No |
| 11 | Kotlin, kotlinx.coroutines, kotlinx.serialization | Apache-2.0 | Extension host | No |
| 12 | OkHttp, Okio | Apache-2.0 | Extension-host networking | No |
| 13 | Brotli | MIT | Extension-host networking | No |
| 14 | Jsoup | MIT | Extension-host HTML | No |
| 15 | RxJava, Injekt | Apache-2.0 | Extension host | No |
| 16 | AndroidX Preference | Apache-2.0 | Android extension settings | No |
| 17 | AndroidX WebKit | Apache-2.0 | Android player menus | No |
| 18 | QuickJS / quickjs-java | MIT / Apache-2.0 | Android extension JS | No |
| 19 | Mozilla Rhino | MPL-2.0 | Desktop extension JS | No |
| 20 | CloudStream library | GPL-3.0 | CloudStream plugins | No |
| 21 | Echo common library | Unabandon Public License | Echo music extensions | No |
| 22 | Protocol Buffers for Java | BSD-3-Clause | Echo extensions | No |
| 23 | NiceHttp | GPL-3.0 | CloudStream requests | No |
| 24 | Jackson, Ktor HTTP, kotlinx-datetime, kotlinx-io, atomicfu, cryptography-kotlin, Stately | Apache-2.0 | CloudStream plugins | No |
| 25 | Ksoup | MIT | CloudStream plugins | No |
| 26 | dex2jar, apksig, AOSP android.jar stubs | Apache-2.0 | Extension loading | No |
| 27 | apk-parser | BSD-2-Clause | Extension packages | No |
| 28 | multiplatform-settings, webp-imageio, sqlite-jdbc | Apache-2.0 | Desktop extension host | No |
| 29 | TwelveMonkeys ImageIO | BSD-3-Clause | Desktop extension images | No |
| 30 | ICU4J | Unicode-3.0 | Desktop extension text | No |
| 31 | SLF4J | MIT | Extension-host logging | No |
| 32 | JetBrains JCEF | BSD-3-Clause | Desktop web view | No |
| 33 | CEF / Chromium | BSD-3-Clause (Chromium: various) | Optional web view | No |
| 34 | OpenJDK runtime | GPL-2.0-only + Classpath Exception | Desktop extension runtime | No |
| 35 | OpenJDK Classpath Exception | Classpath-exception-2.0 | With OpenJDK | No |
| 36 | Novel plugin libraries | MIT and others | LNReader plugins | No |
| 37 | lightnovel-crawler | GPL-3.0 | Optional novel pack | No |
| 38 | FreeType | FTL | Subtitle fonts | No |
| 39 | ONNX Runtime (C API headers) | MIT | On-device translation | No |
| 40 | zlib | Zlib | Video player compression | No |

**SCANCORE SBOM actions:** add exact versions and hashes for Qt, FFmpeg/mpv, OpenJDK, Piper, ONNX Runtime, JCEF/Chromium, and the extension runtimes; record optional/downloaded components separately; generate a CycloneDX/SPDX SBOM per platform package.

## 3. Readito — npm and Rust

**npm direct runtime dependencies (15):** `@tailwindcss/vite`, `@tanstack/react-virtual`, `@tauri-apps/api`, `@tauri-apps/plugin-dialog`, `@tauri-apps/plugin-fs`, `@tauri-apps/plugin-opener`, `epubjs`, `i18next`, `lucide-react`, `pdfjs-dist`, `react`, `react-dom`, `react-i18next`, `tailwindcss`, `zustand`.

**npm direct dev dependencies (13):** `@eslint/js`, `@tauri-apps/cli`, `@types/node`, `@types/react`, `@types/react-dom`, `@vitejs/plugin-react`, `eslint`, `eslint-plugin-react-hooks`, `eslint-plugin-react-refresh`, `globals`, `typescript`, `typescript-eslint`, `vite`.

**Lockfile:** 332 packages, all with license fields. License counts: MIT 252, ISC 22, Apache-2.0 17, Apache-2.0 OR MIT 13, MPL-2.0 12, BSD-2-Clause 7, MIT OR Apache-2.0 3, BSD-3-Clause 2, Python-2.0 1, CC-BY-4.0 1, `(MIT OR GPL-3.0-or-later)` 1, `(MIT AND Zlib)` 1. Notable MPL-2.0/CC-BY/dual components: `lightningcss` + platform packages, `caniuse-lite`, `jszip`.

**Rust (`src-tauri/Cargo.toml`):** `tauri` 2.10.0, `tauri-build` 2.5.4, `tauri-plugin-log` 2, `tauri-plugin-dialog` 2, `tauri-plugin-fs` 2, `tauri-plugin-opener` 2, `rusqlite` 0.32 (bundled SQLite), `reqwest` 0.12 (rustls), `serde` 1.0, `serde_json` 1.0, `zip` 2.2, `natord` 1.0, `regex` 1.10, `urlencoding` 2.1, `uuid` 1 (v4), `log` 0.4.

**Readito SBOM actions:** generate `cyclonedx-npm` and `cargo-cyclonedx`/SBOM output; include the 332-package npm license counts and the Cargo dependency list; add the optional 7-Zip binary and its LGPL/unRAR notices if RAR support is shipped.

## 4. Houdoku — pnpm

**Direct dependencies:** `apps/desktop/package.json` has 74 dependencies; `packages/ui/package.json` has 31. Root `package.json` has 4 dev dependencies (Biome, Prettier, Turbo, TypeScript). The lockfile is `pnpm-lock.yaml` (lockfileVersion 9.0).

Key desktop dependencies include Electron, React, React DOM, React Router, Recoil, Radix UI packages, Tailwind, jszip, node-unrar-js, `aki-plugin-manager`, `@tiyo/common`, Discord RPC, Electron Builder, Electron Updater, Vite, Electron-Vite, and TypeScript. UI dependencies are mostly Radix primitives and class-variance-authority/tailwind utilities.

**License data:** the lockfile records versions but not licenses; there is no `THIRD_PARTY_NOTICES.md`. The root is MIT. The main stack is expected to be MIT/BSD/Apache-2.0, but this was not exhaustively verified.

**Houdoku SBOM actions:** run `pnpm licenses list`/a CycloneDX pnpm scanner, resolve transitive licenses, generate a notice file, and add an in-app licenses screen. Include Tiyo plugin licenses only when a plugin is actually installed/shipped with the app.

## 5. Mirah — Gradle

**Android (`app/build.gradle.kts`):** Compose BOM, AndroidX activity/foundation/material3/animation/ui/paging/sqlite, Kotlin coroutines, SQLDelight (async/coroutines/AndroidX driver), AndroidX lifecycle/preference/biometric/constraintlayout/core/splashscreen/profile-installer/work, Coil 3, LeakCanary (debug), AboutLibraries, Kotlin serialization, plus Mihon project modules (`core:archive`, `core:common`, `core-metadata`, `data`, `domain`, `source-api`, `source-local`, `presentation-core`, `presentation-widget`, `telemetry`, `i18n`).

**Desktop (`desktop/build.gradle.kts`):** Compose Desktop current OS, Material3, MaterialIconsExtended, apk-parser 2.6.10, dex2jar 2.4.20, ASM 9.6 (core/commons), OkHttp 5.0.0-alpha.14, Jsoup 1.17.2, RxJava 1.3.8, kotlinx-serialization-json 1.6.3, Injekt core 1.16.1.

**Version catalog:** `gradle/mihon.versions.toml` has 12 top-level assignments; `gradle/libs.versions.toml` is large. No lockfile was audited.

**License data:** root Apache-2.0; no `THIRD_PARTY_NOTICES.md`. Apache-2.0/MIT/BSD families dominate; optional Firebase is Apache-2.0.

**Mirah SBOM actions:** generate a Gradle dependency report (`dependencies`/`dependencyInsight`) and a CycloneDX Gradle plugin output; include AndroidX/Compose/Kotlin/SQLDelight/OkHttp/Jsoup/RxJava/Injekt/ASM/apk-parser/dex2jar/QuickJS notices; decide on optional Firebase telemetry.

## 6. MangaCrisp — uv/Python

**Direct runtime dependencies (5):** `jeepney>=0.9` (Linux), `pillow>=10`, `py7zr>=0.22`, `pypdfium2>=5,<6`, `rarfile>=4.2`.

**Optional groups:** `gui` = PySide6>=6.7; `opencv` = numpy>=1.26, opencv-python-headless>=4.9; `dev` = PySide6, CMake 4.4.0, Ninja 1.13.0, numpy, OpenCV, pefile, pytest>=8, Ruff 0.16.0; `app` = PyInstaller>=6.10, PySide6.

**`uv.lock` has 40 `[[package]]` entries**, including the project itself and the resolved Python dependency tree (Pillow 12.2.0, PySide6 6.11.1, pypdfium2 5.12.1, py7zr 1.1.0, rarfile 4.2, pyinstaller 6.20.0, pytest 9.1.1, Ruff 0.16.0, numpy 2.4.6, OpenCV 4.13.0.92, etc.).

**Bundled non-Python components:** 7-Zip (LGPL-2.1+/BSD-3/unRAR), Real-CUGAN engine/models (MIT), ncnn (BSD-3), libwebp (BSD-3 + patent), MoltenVK (Apache-2.0), LLVM OpenMP (Apache-2.0 + LLVM exception), Python runtime (PSF), PyInstaller bootloader (GPL-2.0+Bootloader Exception), Qt/PySide6 (LGPL-3.0), and the CC BY 4.0 Pepper&Carrot demo pages. `THIRD_PARTY_NOTICES.md` records hashes/provenance for the bundled engines.

**MangaCrisp SBOM actions:** generate a CycloneDX/SPDX SBOM from `uv.lock`; add exact versions/hashes for bundled 7-Zip, Real-CUGAN, ncnn, libwebp, MoltenVK, LLVM OpenMP, PySide6/Qt, and PyInstaller; verify each platform package includes the license files and CC BY attribution.

## 7. Recommended foundation SBOM (SCANCORE, subject to legal gate)

If SCANCORE is approved, the release SBOM should contain at least:

1. **App/core:** SCANCORE (MIT), Qt 6 (LGPL-3.0), lexbor (Apache-2.0), fonts (OFL-1.1), Lucide (ISC), mpv/FFmpeg (LGPL-2.1+), Anime4K (MIT), ONNX Runtime headers (MIT), zlib (Zlib), FreeType (FTL).
2. **Extension host:** Mihon/Tachiyomi/Aniyomi APIs (Apache-2.0), Kotlin/kotlinx/OkHttp/Okio/RxJava/Injekt (Apache-2.0), Brotli/Jsoup/Ksoup (MIT), apk-parser (BSD-2), dex2jar/apksig/AOSP stubs (Apache-2.0), TwelveMonkeys (BSD-3), ICU4J (Unicode-3.0), SLF4J (MIT), Rhino (MPL-2.0), JCEF (BSD-3), QuickJS (MIT/Apache-2.0).
3. **Optional runtimes, separately identified:** CloudStream/NiceHttp (GPL-3.0), Echo common (Unabandon), lightnovel-crawler (GPL-3.0, optional), OpenJDK (GPL-2.0+CE), CEF/Chromium (BSD), Piper (MIT; phonemizer GPL-3 note), Piper voices (per-voice license).
4. **Platform packages:** include the exact Qt/FFmpeg/OpenJDK build variants and any platform-specific DLLs/frameworks; do not use a single Linux SBOM for Windows/macOS.

Each entry should record: name, version, supplier, license, copyright, source URL, hashes, distribution path (bundled/downloaded/optional), and obligations (notices/source offer/relink/public source).

## 8. Recommended fallback SBOM (MangaCrisp)

If MangaCrisp is used as the reading/UI foundation, the SBOM should contain the 40 `uv.lock` packages plus the bundled engines/components in section 6, with exact versions and hashes. The project's `THIRD_PARTY_NOTICES.md` is the starting point; the release build must verify that the macOS app, Windows portable, and Linux tar.gz each include the referenced license texts and CC BY attribution.

## 9. Regeneration commands (examples)

- npm: `npm sbom --sbom-format cyclonedx` (or `cyclonedx-npm --output-file sbom.json`)
- Cargo: `cargo cyclonedx --format json --output-file sbom.cdx.json`
- pnpm: `pnpm licenses list --json` plus a CycloneDX pnpm scanner; `pnpm-lock.yaml` is the version source.
- uv: `uv export --format requirements-txt` plus `syft dir:. -o cyclonedx-json=sbom.json` or `uv lock --check`; use a Python SBOM tool for the full tree.
- Gradle: `gradle dependencies`, `gradle dependencyInsight`, or a CycloneDX Gradle plugin; include Android and desktop modules separately.
- Generic: `syft <image/directory> -o cyclonedx-json=sbom.json`, `cdxgen`, or `scancode` for license scanning; then review every copyleft/CC-BY entry.

**This SBOM is a source/manifest inventory, not a legal clearance or a binary attestation.** Every commercial release should regenerate it from the actual packaged artifact and review all non-permissive entries.
