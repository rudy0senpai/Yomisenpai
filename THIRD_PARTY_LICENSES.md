# Phase 1 — Third-Party Licenses and Notices

**Project:** Yomisenpai  
**Date:** 2026-12-09  
**Scope:** Third-party components bundled with, or reachable from, the five Phase 0 candidates. This document identifies licenses and where the license text/notice lives. It does not replace a build-time SBOM or legal review.

**Rule:** a permissive root license does not cover bundled code, fonts, models, icons, or runtime downloads. Each component below must be included in the commercial build's notices and, where required, its source/offer.

## 1. Notice/license-text availability

| Repository | Root license text | Third-party notices | Component manifest | Assessment |
| --- | --- | --- | --- | --- |
| SCANCORE | `LICENSE` (MIT) | `host/NOTICE.md`; app `LicencesDialog`; `resources/licenses/` | `resources/licenses/components.json` (40 entries) | Strongest in the set: component manifest + notices, but not a full transitive SBOM |
| Readito | `LICENSE` (MIT) | None | None | Gap: 332 npm packages and optional 7-Zip need generated notices |
| Houdoku | `LICENSE.txt` (MIT) | None | None | Gap: 105+ direct UI/desktop dependencies need generated notices |
| Mirah | `LICENSE` (Apache-2.0) | None | None | Gap: AndroidX/Compose/Kotlin/desktop dependencies need generated notices |
| MangaCrisp | `LICENSE` (MIT) | `THIRD_PARTY_NOTICES.md`; `demo/ATTRIBUTION.md`; `docs/images/README.md` | `pyproject.toml` / `uv.lock` plus notices | Strongest provenance documentation; verify the built bundle includes every referenced license file |

## 2. SCANCORE — 40 components from `resources/licenses/components.json`

| # | Component | License | Use | Distribution / isolation | License text |
| ---: | --- | --- | --- | --- | --- |
| 1 | SCANCORE | MIT | The app | Core | `MIT.txt` |
| 2 | Qt 6 | LGPL-3.0 | Interface, network, storage, speech, web views | Dynamic linkage expected; source/relink obligations | `LGPL-3.0-only.txt` |
| 3 | lexbor | Apache-2.0 | HTML parsing | Permissive | `Apache-2.0.txt` |
| 4 | DM Sans, Space Grotesk, Literata, Selawik | OFL-1.1 | Fonts | Include license/notice; reserved-font rules may apply | `OFL-1.1.txt` |
| 5 | Lucide | ISC | Icons | Permissive | `ISC.txt` |
| 6 | mpv, FFmpeg and libraries | LGPL-2.1-or-later | Video player | Dynamic linkage; source/relink obligations | `LGPL-2.1-only.txt` |
| 7 | Anime4K | MIT | Player sharpening/upscaling | Permissive | `Anime4K.txt` |
| 8 | Mihon / Tachiyomi source API | Apache-2.0 | Comic extension host | Permissive | `Apache-2.0.txt` |
| 9 | Aniyomi source API / extensions-lib | Apache-2.0 | Anime extension host | Permissive | `Apache-2.0.txt` |
| 10 | Suwayomi-Server AndroidCompat | MPL-2.0 | Desktop Android stand-ins | File-level copyleft; modified-file source | `MPL-2.0.txt` |
| 11 | Kotlin, kotlinx.coroutines, kotlinx.serialization | Apache-2.0 | Extension host | Permissive | `Apache-2.0.txt` |
| 12 | OkHttp, Okio | Apache-2.0 | Extension-host networking | Permissive | `Apache-2.0.txt` |
| 13 | Brotli | MIT | Extension-host networking | Permissive | `MIT.txt` |
| 14 | Jsoup | MIT | Extension-host HTML | Permissive | `MIT.txt` |
| 15 | RxJava, Injekt | Apache-2.0 | Extension host | Permissive | `Apache-2.0.txt` |
| 16 | AndroidX Preference | Apache-2.0 | Android extension settings | Permissive | `Apache-2.0.txt` |
| 17 | AndroidX WebKit | Apache-2.0 | Android player menus | Permissive | `Apache-2.0.txt` |
| 18 | QuickJS / quickjs-java | MIT / Apache-2.0 | Android extension JS | Permissive | `Apache-2.0.txt` |
| 19 | Mozilla Rhino | MPL-2.0 | Desktop extension JS | File-level copyleft | `MPL-2.0.txt` |
| 20 | CloudStream library | GPL-3.0 | Running CloudStream plugins | Strong copyleft; separate class loader; source/license obligations | `GPL-3.0-only.txt` |
| 21 | Echo common library | Unabandon Public License (GPL-3.0 + public source) | Running Echo music extensions | Strong copyleft + public source; separate runtime | `Unabandon-Public-License.txt` |
| 22 | Protocol Buffers for Java | BSD-3-Clause | Echo extensions | Permissive | `BSD-3-Clause.txt` |
| 23 | NiceHttp | GPL-3.0 | CloudStream plugin requests | Strong copyleft; part of CloudStream runtime | `GPL-3.0-only.txt` |
| 24 | Jackson, Ktor HTTP, kotlinx-datetime, kotlinx-io, atomicfu, cryptography-kotlin, Stately | Apache-2.0 | CloudStream plugins | Permissive | `Apache-2.0.txt` |
| 25 | Ksoup | MIT | CloudStream plugins | Permissive | `MIT.txt` |
| 26 | dex2jar, apksig, AOSP android.jar stubs | Apache-2.0 | Extension loading | Permissive | `Apache-2.0.txt` |
| 27 | apk-parser | BSD-2-Clause | Reading extension packages | Permissive | `BSD-2-Clause.txt` |
| 28 | multiplatform-settings, webp-imageio, sqlite-jdbc | Apache-2.0 | Desktop extension host | Permissive | `Apache-2.0.txt` |
| 29 | TwelveMonkeys ImageIO | BSD-3-Clause | Desktop extension images | Permissive | `BSD-3-Clause.txt` |
| 30 | ICU4J | Unicode-3.0 | Desktop extension text | Permissive | `Unicode-3.0.txt` |
| 31 | SLF4J | MIT | Extension-host logging | Permissive | `MIT.txt` |
| 32 | JetBrains JCEF | BSD-3-Clause | Desktop web view | Permissive | `BSD-3-Clause.txt` |
| 33 | CEF / Chromium (in JetBrains Runtime) | BSD-3-Clause (Chromium: various) | Optional downloaded web view | Permissive with Chromium notices | `BSD-3-Clause.txt` |
| 34 | OpenJDK runtime | GPL-2.0-only with Classpath Exception | Desktop extension runtime (separate download) | Classpath Exception; GPL-2.0 source/notice for runtime | `GPL-2.0-only.txt`, `Classpath-exception-2.0.txt` |
| 35 | OpenJDK Classpath Exception | Classpath-exception-2.0 | With OpenJDK | Exception text | `Classpath-exception-2.0.txt` |
| 36 | Novel plugin libraries (cheerio, dayjs, etc.) | MIT and others | LNReader plugins | Permissive | `plugin-libraries.txt` |
| 37 | lightnovel-crawler | GPL-3.0 | Optional novel pack (separate download) | Strong copyleft; optional download | `GPL-3.0-only.txt` |
| 38 | FreeType | FTL | Subtitle fonts in player | Permissive with exception | `FTL.txt` |
| 39 | ONNX Runtime (C API headers) | MIT | On-device translation; runtime optional download | Permissive headers; runtime separate | `MIT.txt` |
| 40 | zlib | Zlib | Compression in video player | Permissive | `Zlib.txt` |

Additional SCANCORE notices:

- `host/cloudstream/library/LICENSE` — GPL-3.0 (CloudStream library).
- `host/echo/README.md` and `resources/licenses/Unabandon-Public-License.txt` — Unabandon Public License (GPL-3.0 plus public-source requirement).
- `host/NOTICE.md` — maps Suwayomi-Server (MPL-2.0), Mihon/Aniyomi (Apache-2.0), CloudStream (GPL-3.0), Echo (Unabandon), and runtime libraries (Kotlin, OkHttp, Jsoup, RxJava, Injekt, NanoHTTPD, dex2jar, apk-parser, apksig, AOSP stubs, xmlpull, settings, ICU4J, TwelveMonkeys, webp-imageio, sqlite-jdbc, SLF4J, Rhino, JCEF, OpenJDK, Chromium).
- `src/third_party/onnxruntime/LICENSE` — ONNX Runtime license.
- `resources/icons/LICENSE-lucide.txt` — Lucide license.

**SCANCORE notice action:** the app has a `LicencesDialog` and a component manifest, but the commercial build must verify that the dialog and the packaged license directory include every component actually shipped, including optional downloads (Piper, Piper voices, OpenJDK, libmpv, ONNX Runtime, novel pack, Chromium/JCEF). The 40-entry manifest is not a full transitive SBOM.

## 3. Readito

There is no `THIRD_PARTY_NOTICES.md`. The root `LICENSE` is MIT. The package-lock contains 332 packages, all with license fields. The lockfile license summary is:

- MIT: 252 packages
- ISC: 22
- Apache-2.0: 17
- Apache-2.0 OR MIT: 13
- MPL-2.0: 12 (all `lightningcss` platform packages)
- BSD-2-Clause: 7
- MIT OR Apache-2.0: 3
- BSD-3-Clause: 2
- Python-2.0: 1
- CC-BY-4.0: 1 (`caniuse-lite`)
- `(MIT OR GPL-3.0-or-later)`: 1 (`jszip`)
- `(MIT AND Zlib)`: 1

Notable components:

| Component | License | Use | Notice action |
| --- | --- | --- | --- |
| epub.js | MIT | EPUB rendering | Include MIT notice |
| PDF.js / pdfjs-dist | Apache-2.0 | PDF rendering | Include Apache-2.0 notice |
| React, React DOM, Vite, Tailwind, Zustand, i18next, lucide-react | MIT / ISC | UI | Include notices |
| Tauri, Rust toolchain, rusqlite, reqwest, zip, serde, regex, uuid, log, natord, urlencoding | MIT / Apache-2.0 / BSD variants | Backend | Generate Cargo/npm SBOM; include notices |
| JSZip | `(MIT OR GPL-3.0-or-later)` | Archive handling | Choose MIT; include MIT notice. Do not rely on GPL option |
| lightningcss + platform packages | MPL-2.0 | CSS/lighting engine | Include MPL-2.0 notice; source for modified files |
| caniuse-lite | CC-BY-4.0 | Browser data | Attribution |
| 7-Zip (`7z.exe`/`7z.dll`) | LGPL-2.1-or-later + unRAR restriction | RAR/CBR extraction, only if bundled | Include LGPL text, source/offer, relink notice, unRAR notice |

**Readito notice action:** generate an npm SBOM and a Cargo SBOM, aggregate licenses, and add a `THIRD_PARTY_NOTICES.md`/in-app notices screen before release. Decide whether RAR/7-Zip is in the commercial build.

## 4. Houdoku

There is no `THIRD_PARTY_NOTICES.md` and no license manifest. The root `LICENSE.txt` is MIT. The desktop app has 74 direct dependencies and the UI package has 31; `pnpm-lock.yaml` records versions but not licenses. Main stack:

| Component family | License | Use | Notice action |
| --- | --- | --- | --- |
| Electron | MIT | App runtime | Include MIT notice |
| React 18, React DOM, React Router | MIT | UI | Include notices |
| Radix UI packages | MIT | UI primitives | Include notices |
| Tailwind, Recoil, jszip, node-unrar-js, aki-plugin-manager, @tiyo/common | MIT / verify each | UI/state/archetypes/plugins | Generate notices; verify plugin licenses |
| Electron Builder, Vite, Biome, TypeScript, PostCSS, Autoprefixer | MIT / Apache-2.0 / ISC | Build | Include if shipped; otherwise build-time |
| Tiyo plugins | Not audited | Content sources | Separate third-party; user-installed |

**Houdoku notice action:** run a full license scan over `pnpm-lock.yaml`, generate a `THIRD_PARTY_NOTICES.md`, and add an in-app notices screen. The absence of notices is the main compliance gap; the root MIT license is clean.

## 5. Mirah

There is no `THIRD_PARTY_NOTICES.md`. Root `LICENSE` is Apache-2.0. The Android app is a Mihon derivative; the desktop prototype adds its own dependencies.

| Component family | License | Use | Notice action |
| --- | --- | --- | --- |
| Mirah / Mihon-derived code | Apache-2.0 | Android app / desktop prototype | Include Apache-2.0; preserve Javier Tomás 2015 and Mihon 2024 notices |
| AndroidX, Compose, Kotlin, SQLDelight, OkHttp, RxJava, Injekt | Apache-2.0 | Android app / extension APIs | Include notices |
| QuickJS / quickjs-java | MIT | JS engine | Include MIT notice |
| apk-parser | BSD-2-Clause | Extension packages | Include BSD-2 notice |
| dex2jar | Apache-2.0 | Dex conversion | Include Apache-2.0 notice |
| ASM | BSD-3-Clause | Bytecode manipulation | Include BSD-3 notice |
| Jsoup | MIT | HTML parsing | Include MIT notice |
| Firebase Analytics / Crashlytics (optional) | Apache-2.0 | Telemetry when `-Pinclude-telemetry` | Include notices; privacy review |
| AOSP/android.jar stubs | Apache-2.0 | Compatibility | Include notices |

**Mirah notice action:** generate a Gradle/Cargo-style dependency notice set, include the Apache-2.0 text and Mihon/Javier Tomás notices, and decide whether the optional Firebase telemetry is in the commercial build.

## 6. MangaCrisp

`THIRD_PARTY_NOTICES.md` is the authoritative third-party document. Key entries:

| Component / asset | License | Use | Notice action |
| --- | --- | --- | --- |
| MangaCrisp | MIT | The app | Include MIT |
| 7-Zip (Windows/Linux) | LGPL-2.1-or-later, BSD-3 components, unRAR restriction | RAR/CBR extraction | Include LGPL/BSD texts, source/offer, relink notice, unRAR notice |
| Real-CUGAN engine and models | MIT | AI upscaling | Include MIT |
| ncnn | BSD-3-Clause | Inference | Include BSD-3 |
| libwebp | BSD-3-Clause plus patent license | Image decoding | Include BSD-3/patent notice |
| MoltenVK | Apache-2.0 | Vulkan on macOS | Include Apache-2.0 |
| LLVM OpenMP 11.0.0 | Apache-2.0 with LLVM Exception | Runtime OpenMP | Include Apache-2.0 + exception |
| Python | PSF License | Runtime | Include PSF |
| PyInstaller | GPL-2.0-or-later with PyInstaller Bootloader Exception | Packager/bootloader | Include exception/notice |
| PySide6 / Qt | LGPL-3.0 (or offered license) | UI | Include LGPL-3.0, source/offer, relink notice |
| Pillow | MIT-CMU | Image processing | Include MIT-CMU |
| py7zr and compression libraries | LGPL-2.1-or-later | Archive handling | Include LGPL notices/source/offer |
| rarfile | ISC | RAR helper | Include ISC |
| pypdfium2 / PDFium | Apache-2.0 or BSD-3-Clause | PDF rendering | Include notices |
| jeepney | MIT | Linux D-Bus/XDG portal | Include MIT |
| setuptools / packaging | MIT / Apache-2.0 / BSD | Python packaging | Include notices |
| Pepper&Carrot demo pages | CC BY 4.0 | Demo bookshelf/screenshots | Attribution, license notice, indicate changes; artwork not MIT |
| Quality-demo pages | Original MangaCrisp artwork | Built-in quality demo | MIT per `demo/ATTRIBUTION.md` |

**MangaCrisp notice action:** verify that the packaged macOS app, Windows portable, and Linux tar.gz each include the license files listed in `THIRD_PARTY_NOTICES.md` and that the CC BY demo attribution travels with any demo content. The project already documents provenance; the remaining work is bundle verification.

## 7. License text locations in the candidate repositories

| Repository | Where license texts/notices live |
| --- | --- |
| SCANCORE | `LICENSE`, `host/NOTICE.md`, `host/cloudstream/library/LICENSE`, `resources/licenses/*.txt`, `resources/licenses/components.json`, `src/third_party/onnxruntime/LICENSE`, `resources/icons/LICENSE-lucide.txt`, `src/qml/components/LicencesDialog.qml` |
| Readito | `LICENSE` only; no notices file; 7-Zip README at `src-tauri/resources/7z/README.md` |
| Houdoku | `LICENSE.txt` only; no notices file |
| Mirah | `LICENSE` only; no notices file |
| MangaCrisp | `LICENSE`, `THIRD_PARTY_NOTICES.md`, `demo/ATTRIBUTION.md`, `docs/images/README.md` |

## 8. Required notice bundle for a commercial build

Before distribution, each build should include:

1. The root license and copyright notice.
2. A `THIRD_PARTY_NOTICES.md` or equivalent in-app screen listing every shipped component, version, license, copyright, and use.
3. Full license texts (not just names) for MIT, Apache-2.0, BSD, ISC, LGPL, MPL, GPL, Unabandon, CC BY, PSF, and any exception.
4. Source-code offers or corresponding-source links for LGPL/GPL/Unabandon components that are shipped or downloaded as part of the product.
5. Attribution for CC BY demo artwork and any model/font/icon licenses.
6. A build-time SBOM that matches the actual artifact, not just the source tree.
7. A change-control process: adding a dependency, model, font, or extension runtime must update the notices and SBOM.

**This document is not legal advice.** It records the licenses and notice gaps found in the repositories as of 2026-12-09.

## 9. M1.6 Windows one-folder build — binary artifact inventory (2026-12-10)

Scope: the current Windows one-folder build at `dist/MangaCrisp/` (the `dist/Yomisenpai/` path is the post-B2 target). It is 463 files and 231,370,265 bytes (220.7 MiB), with `MangaCrisp.exe` plus a `_internal` folder; it is not a single-file executable. The full per-file inventory, including SHA-256, is `docs/testing/M1.6_windows_dist_manifest.csv` (463 rows, 0 missing).

| Component | Version | Source URL | License | Copyleft | License text in `dist/` | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| Real-CUGAN ncnn Vulkan engine | 20220728 | https://github.com/nihui/realcugan-ncnn-vulkan | MIT | No | `dist/MangaCrisp/_internal/engines/realcugan-ncnn-vulkan/licenses/realcugan-ncnn-vulkan-MIT.txt` | — |
| Real-CUGAN models-se/pro/nose (36 files) | 20220728 | https://github.com/bilibili/ailab/tree/main/Real-CUGAN | MIT | No | Same MIT text | — |
| ncnn | 20220728 | https://github.com/Tencent/ncnn | BSD-3-Clause + third-party notices | No | `.../licenses/ncnn-BSD-3-Clause-and-third-party.txt` | engine-license |
| glslang | 20220728 | https://github.com/KhronosGroup/glslang | Apache-2.0 / BSD-3-Clause per notices | No | `.../licenses/glslang-license-notices.txt` | engine-license |
| libwebp | 20220728 (submodule b9d2f9c) | https://github.com/webmproject/libwebp | BSD-3-Clause + patent | No | `libwebp-COPYING.txt`, `libwebp-PATENTS.txt` | patent |
| LLVM libcxx / libcxxabi / libunwind | 11.0.0 | https://github.com/llvm/llvm-project | Apache-2.0 with LLVM Exceptions | Yes (Apache with exception) | `LLVM-libcxx-LICENSE.txt`, `LLVM-libcxxabi-LICENSE.txt`, `LLVM-libunwind-LICENSE.txt` | engine-license |
| Zig | 0.16.0 | https://ziglang.org | MIT | No | `Zig-MIT.txt` | engine-license |
| MinGW-w64 | 0.16.0 toolchain | https://www.mingw-w64.org | Zlib / BSD-3-Clause per COPYING | No | `Zig-MinGW-w64-COPYING.txt` | engine-license |
| 7-Zip | 26.02 x64 | https://www.7-zip.org/ | GNU LGPL-2.1-or-later / BSD-3-Clause / unRAR restriction | Yes (LGPL) | `7-Zip-License.txt`, `7-Zip-readme.txt`, `7zip-provenance.json` | license-review |
| Python | 3.13.17 | https://www.python.org | PSF License | No | `Python-3.13.17-LICENSE.txt` | — |
| PySide6 / Qt | 6.11.1 | https://pypi.org/project/PySide6/ and https://github.com/qtproject/pyside-pyside-setup/tree/v6.11.1 | LGPL-3.0 (or commercial) | Yes (LGPL) | `Python-PySide6-6.11.1-LicenseRef-Qt-Commercial.txt`, `Qt-PySide6-source-and-relinking.txt` | license-review; full LGPL-3.0 text is not separately in the top-level licenses folder — verify before distribution |
| PyInstaller | 6.20.0 | https://pyinstaller.org | GPL-2.0-or-later with PyInstaller Bootloader Exception | Yes (GPL with exception) | `Python-PyInstaller-6.20.0-COPYING.txt` | license-review |
| py7zr | 1.1.0 | https://github.com/py7zr/py7zr | LGPL-2.1-or-later | Yes (LGPL) | `Python-py7zr-1.1.0-LICENSE` | license-review |
| Pillow | 12.2.0 | https://python-pillow.org | MIT-CMU | No | `Python-Pillow-12.2.0-LICENSE` | — |
| pypdfium2 / PDFium | 5.12.1 | https://github.com/bblanchon/pypdfium2 | Apache-2.0 / BSD-3-Clause; PDFium per bundled notices | No (Apache/BSD) | `Python-pypdfium2-5.12.1-*` and `-16-pdfium-binaries.txt` | — |
| rarfile | 4.2 | https://github.com/rarfile/rarfile | ISC | No | `Python-rarfile-4.2-LICENSE` | — |
| setuptools | 82.0.1 | https://setuptools.pypa.io | MIT / Apache-2.0 / BSD | No | `Python-setuptools-82.0.1-*` | — |
| psutil | 7.2.2 | https://github.com/giampaolo/psutil | BSD-3-Clause | No | `Python-psutil-7.2.2-LICENSE` | — |
| packaging | 26.2 | https://pypa.io/packaging | Apache-2.0 / BSD | No | `Python-packaging-26.2-*` | — |
| texttable | 1.7.0 | https://github.com/shlomif/texttable | MIT | No | `Python-texttable-1.7.0-LICENSE` | — |
| pycryptodomex | 3.23.0 | https://github.com/Legrandin/pycryptodome | BSD-2-Clause per LICENSE.rst | No | `Python-pycryptodomex-3.23.0-LICENSE.rst` | — |
| Additional bundled Python libraries (backports/zstd, brotli, inflate64, multivolumefile, pybcj, pyppmd, etc.) | versions in manifest | respective upstream | per bundled license text | Varies | `licenses/Python-*` | see-license |
| MangaCrisp app / Yomisenpai build | 0.7.1b0 | upstream GitHub / local source | Upstream MangaCrisp MIT; Yomisenpai license owner decision TODO | TODO | `MangaCrisp-MIT.txt` | owner-decision |
| Vulkan loader | not bundled; system GPU driver | GPU driver vendor | System driver license | N/A | No file; `realcugan-provenance.json` records `vulkan_loader_from_gpu_driver: true` | system-loader (not bundled) |

**Owner-review flags**

- **PyInstaller 6.20.0:** GPL-2.0-or-later with the PyInstaller Bootloader Exception. The bootloader is embedded in the app executable; include the exception/notice and confirm the exception applies to the bootloader while the application remains permitted.
- **PySide6 / Qt 6.11.1:** LGPL-3.0 (or commercial). The build dynamically links Qt and the `Qt-PySide6-source-and-relinking.txt` note records the Qt directory and relinking rule. The dist includes the PySide6 commercial reference and the build-time source/relinking note, but the full LGPL-3.0 text is not separately in the top-level `licenses/` folder; verify or add it before distribution.
- **7-Zip 26.02:** GNU LGPL-2.1-or-later with BSD-3-Clause components and the unRAR restriction. The build uses it only for RAR/CBR fallback extraction; the license/readme and provenance are in `licenses/`.
- **py7zr 1.1.0:** LGPL-2.1-or-later. Include the LGPL notices/source/offer in the distribution.
- **libwebp:** BSD-3-Clause plus the additional patent notice. `libwebp-PATENTS.txt` is bundled; the patent issue is present.
- **Yomisenpai app license:** no license is chosen for Yomisenpai. `MangaCrisp-MIT.txt` is the upstream MangaCrisp license; the owner decision is tracked in `docs/PROJECT_STATUS.md`.
- **Vulkan loader:** not bundled. The engine imports `vulkan-1.dll` from the GPU driver; the provenance records that the Vulkan SDK is build-time only. No vendor license text is included.
- No AGPL or unclear license was found in the key components. The manifest's `license-review` rows are the owner-review set; the table above covers the key copyleft/patent items.

The manifest contains 463 rows: 132 `owner-decision`, 9 `see-license`, 277 `license-review`, 3 `engine-license`, and 4 `patent`; there is no `vulkan-1.dll` row because that loader is not bundled. The `license-review` rows are mostly PySide6/Qt binaries and license texts; the key copyleft items are the table above.
