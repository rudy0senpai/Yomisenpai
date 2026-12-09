# Phase 1 — License Audit

**Project:** Yomisenpai  
**Date:** 2026-12-09  
**Scope:** Exact license files and dependency manifests for the five Phase 0 candidates. This is a desk audit for commercial-risk triage, not legal advice. A qualified lawyer must review the actual commercial build.

**Method:** Read each repository's root license, any `LICENSE`/`LICENSE.txt`/`COPYING`/`NOTICE` files, build manifests, lockfiles where present, and the repositories' own third-party notices. Where a repository shipped a component manifest (SCANCORE's `resources/licenses/components.json` or MangaCrisp's `THIRD_PARTY_NOTICES.md`), that manifest was used as the authoritative list. Where no such manifest existed, the audit records that gap rather than inferring that every dependency is permissively licensed.

**Key rule applied:** the root license does not automatically cover bundled assets or dependencies. Each component is assessed separately.

## 1. Root license inventory

| Repository | Root license file | Copyright / holder | SPDX | Scope claimed by the file | Distribution status |
| --- | --- | --- | --- | --- | --- |
| SCANCORE | `LICENSE` | © 2026 Medium Dev | MIT | The SCANCORE app / original code | Root MIT; bundled GPL/MPL/LGPL components are separately licensed |
| Readito | `LICENSE` | © 2025 Leitor Contributors | MIT | The Readito app | Root MIT; dependency/bundled 7-Zip separately licensed |
| Houdoku | `LICENSE.txt` | © 2018 (no named entity) | MIT | The Houdoku app | Root MIT; no third-party notice file |
| Mirah (main) | `LICENSE` | © 2015 Javier Tomás; © 2024 Mihon Open Source Project | Apache-2.0 | The Mihon-derived Android app | Root Apache-2.0; optional Firebase; no notice file |
| Mirah (windows) | `LICENSE` | Same Apache-2.0 header | Apache-2.0 | The repository, including the desktop prototype | Root Apache-2.0; no notice file |
| MangaCrisp | `LICENSE` | © 2026 MangaCrisp contributors | MIT | The MangaCrisp app | Root MIT; bundled engines/7-Zip/demo art separately licensed |

**Observation:** four of the five use a permissive root license (MIT or Apache-2.0). None uses a copyleft root license. The commercial risk comes from bundled/dependent components, not from the root license.

## 2. Component license inventory

### 2.1 SCANCORE

Authoritative manifests: `resources/licenses/components.json` (40 entries) and `host/NOTICE.md`. The GPL-3.0 CloudStream library has its own `host/cloudstream/library/LICENSE`; the Echo module uses the Unabandon Public License (GPL-3.0 plus public-source requirement) in `resources/licenses/Unabandon-Public-License.txt`.

| Component | License | Use in the build | Distribution / isolation note |
| --- | --- | --- | --- |
| SCANCORE | MIT | The app | Core |
| Qt 6 | LGPL-3.0 | UI, network, storage, speech, web views | Dynamic linkage expected; license text shipped; source/relink obligations apply |
| lexbor | Apache-2.0 | HTML parsing | Permissive |
| DM Sans, Space Grotesk, Literata, Selawik | OFL-1.1 | Fonts | Include license/notice; reserved-font rules may apply |
| Lucide | ISC | Icons | Permissive |
| mpv, FFmpeg and libraries | LGPL-2.1-or-later | Video player | Dynamic linkage expected; source/relink obligations |
| Anime4K | MIT | Player sharpening/upscaling shaders | Permissive |
| Mihon / Tachiyomi source API | Apache-2.0 | Comic extension host | Permissive |
| Aniyomi source API / extensions-lib | Apache-2.0 | Anime extension host | Permissive |
| Suwayomi-Server AndroidCompat | MPL-2.0 | Android stand-ins on desktop | File-level copyleft; modified files' source must be available |
| Kotlin, kotlinx.coroutines, kotlinx.serialization | Apache-2.0 | Extension host | Permissive |
| OkHttp, Okio | Apache-2.0 | Extension-host networking | Permissive |
| Brotli | MIT | Extension-host networking | Permissive |
| Jsoup | MIT | Extension-host HTML | Permissive |
| RxJava, Injekt | Apache-2.0 | Extension host | Permissive |
| AndroidX Preference | Apache-2.0 | Android extension settings | Permissive |
| AndroidX WebKit | Apache-2.0 | Android player menus | Permissive |
| QuickJS / quickjs-java | MIT / Apache-2.0 | Android extension JS | Permissive |
| Mozilla Rhino | MPL-2.0 | Desktop extension JS | File-level copyleft |
| CloudStream library and app classes | GPL-3.0 | Running CloudStream plugins | Strong copyleft; loaded by name in a separate class loader; source/license obligations for that runtime |
| Echo common library | Unabandon Public License (GPL-3.0 + public source) | Running Echo music extensions | Strong copyleft plus mandatory public availability; separate runtime |
| Protocol Buffers for Java | BSD-3-Clause | Echo extensions | Permissive |
| NiceHttp | GPL-3.0 | CloudStream plugin requests | Strong copyleft; part of the CloudStream runtime |
| Jackson, Ktor HTTP, kotlinx-datetime, kotlinx-io, atomicfu, cryptography-kotlin, Stately | Apache-2.0 | CloudStream plugins | Permissive |
| Ksoup | MIT | CloudStream plugins | Permissive |
| dex2jar, apksig, AOSP android.jar stubs | Apache-2.0 | Extension loading | Permissive |
| apk-parser | BSD-2-Clause | Reading extension packages | Permissive |
| multiplatform-settings, webp-imageio, sqlite-jdbc | Apache-2.0 | Desktop extension host | Permissive |
| TwelveMonkeys ImageIO | BSD-3-Clause | Desktop extension images | Permissive |
| ICU4J | Unicode-3.0 | Desktop extension text | Permissive |
| SLF4J | MIT | Extension-host logging | Permissive |
| JetBrains JCEF | BSD-3-Clause | Desktop web view | Permissive |
| Chromium Embedded Framework / Chromium (in JetBrains Runtime) | BSD-3-Clause (Chromium: various) | Optional downloaded web view | Permissive with Chromium's own notices |
| OpenJDK runtime | GPL-2.0-only with Classpath Exception | Desktop extension runtime, separate download | Classpath Exception permits proprietary linking; GPL-2.0 source/notice obligations for the runtime |
| OpenJDK Classpath Exception | Classpath-exception-2.0 | With OpenJDK | Exception text included |
| Novel plugin libraries (cheerio, dayjs, etc.) | MIT and others | LNReader plugins | Permissive; `plugin-libraries.txt` |
| lightnovel-crawler | GPL-3.0 | Optional novel pack (separate download) | Strong copyleft; optional download, not part of the core |
| FreeType | FTL | Subtitle fonts in player | Permissive with exception |
| ONNX Runtime (C API headers) | MIT | On-device translation; runtime optional download | Permissive headers; runtime separately downloaded |
| zlib | Zlib | Compression in video player | Permissive |

**SCANCORE-specific legal structure:** the app states that its own code remains MIT and that the CloudStream and Echo modules/runtimes are GPL-3.0/Unabandon, loaded by name in their own class loaders. The `host/NOTICE.md` says the rest of the host is not linked to them. This is a good separation architecture, but it is only as good as its enforcement: the commercial build must not link, static-link, or merge those modules, and the distribution must include the corresponding source/license for any GPL-3.0/Unabandon runtime that is shipped or downloaded as part of the product.

**Finding:** MIT core, but the repository contains GPL-3.0 and Unabandon modules. This is a commercial risk, not automatically a bar. It requires a deliberate packaging/legal decision.

### 2.2 Readito

Authoritative manifest: `package-lock.json` (332 packages, all with license fields). Root `LICENSE` is MIT. The 7-Zip resource is a separate binary dependency, described in `src-tauri/resources/7z/README.md`.

| Component / family | License | Use | Note |
| --- | --- | --- | --- |
| Readito | MIT | The app | Core |
| epub.js | MIT | EPUB rendering | Permissive |
| PDF.js / pdfjs-dist | Apache-2.0 | PDF rendering | Permissive |
| React, React DOM, Vite, Tailwind, Zustand, i18next, lucide-react | MIT / ISC | UI | Permissive |
| Tauri, Rust toolchain, rusqlite, reqwest, zip, serde, regex, uuid, log, natord, urlencoding | MIT / Apache-2.0 / BSD variants | Backend | Permissive; exact transitive licenses require a Cargo SBOM |
| JSZip | `(MIT OR GPL-3.0-or-later)` | Archive handling | Choose MIT and include the MIT notice; do not rely on the GPL option |
| lightningcss and platform packages | MPL-2.0 | CSS/lighting engine | File-level copyleft; include notices and source for modified files |
| caniuse-lite | CC-BY-4.0 | Browser data | Attribution required |
| 7-Zip (`7z.exe`/`7z.dll`) | LGPL-2.1-or-later, with unRAR restriction | RAR/CBR extraction | Only if bundled; dynamic linkage/relink and notice obligations; unRAR restriction applies to RAR decompression only |

**Finding:** the root and the main frontend/backend stack are permissive. The risk is in the transitive/optional components and the absence of a consolidated notice file. JSZip's dual license is manageable by choosing MIT; lightningcss MPL-2.0 and caniuse-lite CC-BY-4.0 need notices/attribution; 7-Zip needs LGPL compliance if RAR support is shipped.

### 2.3 Houdoku

Authoritative manifest: `apps/desktop/package.json` (74 dependencies) and `packages/ui/package.json` (31 dependencies), plus `pnpm-lock.yaml`. There is no `THIRD_PARTY_NOTICES` file and no license manifest.

| Component family | License | Use | Note |
| --- | --- | --- | --- |
| Houdoku | MIT | The app | Core |
| Electron | MIT | App runtime | Permissive; include notice |
| React 18, React DOM, React Router | MIT | UI | Permissive |
| Radix UI packages | MIT | UI primitives | Permissive |
| Tailwind, Recoil, jszip, node-unrar-js, aki-plugin-manager, @tiyo/common | MIT (verify each) | UI/state/archetypes/plugins | Permissive in the main stack; plugin code is separate |
| Electron Builder / Vite / Biome / TypeScript etc. | MIT / Apache-2.0 | Build | Build-time; still include in distribution notices if shipped |
| Tiyo plugins | Not audited | Content sources | Separate third-party code; user-installed |

**Finding:** the root is MIT and the main stack appears permissive, but the repository does not demonstrate a complete third-party notice set. The lockfile records versions but not licenses, and no SBOM/notice generation is configured. This is a compliance gap before distribution, not a proven copyleft problem.

### 2.4 Mirah

Authoritative manifest: `LICENSE` (Apache-2.0), `gradle/libs.versions.toml`, `gradle/mihon.versions.toml`, and the desktop `build.gradle.kts`. There is no `THIRD_PARTY_NOTICES` file.

| Component family | License | Use | Note |
| --- | --- | --- | --- |
| Mirah / Mihon-derived code | Apache-2.0 | Android app and desktop prototype | Permissive with patent grant; include license/notice |
| AndroidX, Compose, Kotlin, SQLDelight, OkHttp, RxJava, Injekt | Apache-2.0 | Android app and extension APIs | Permissive |
| QuickJS / quickjs-java | MIT | JS engine | Permissive |
| apk-parser | BSD-2-Clause | Extension package reading | Permissive |
| dex2jar | Apache-2.0 | Extension dex conversion | Permissive |
| ASM | BSD-3-Clause | Bytecode manipulation | Permissive |
| Jsoup | MIT | HTML parsing | Permissive |
| Firebase Analytics / Crashlytics (optional) | Apache-2.0 | Telemetry only when `-Pinclude-telemetry` | Privacy/notice; optional |
| Android system / AOSP stubs | Apache-2.0 | Compatibility shims | Permissive |

**Finding:** Apache-2.0 is commercially usable, but the repository does not include a third-party notice set, and the desktop prototype is incomplete. The Android branch's optional Firebase path is a privacy consideration, not a license bar. Apache-2.0 requires license copies and NOTICE preservation where applicable.

### 2.5 MangaCrisp

Authoritative manifest: `THIRD_PARTY_NOTICES.md`, `demo/ATTRIBUTION.md`, `pyproject.toml`, `uv.lock`. Root `LICENSE` is MIT.

| Component / asset | License | Use | Note |
| --- | --- | --- | --- |
| MangaCrisp | MIT | The app | Core |
| 7-Zip (Windows/Linux) | LGPL-2.1-or-later, BSD-3 components, unRAR restriction | RAR/CBR extraction | Dynamic linkage; notices/source/relink; unRAR restriction for RAR decompression only |
| Real-CUGAN engine and models | MIT | AI upscaling | Permissive |
| ncnn | BSD-3-Clause | Inference engine | Permissive |
| libwebp | BSD-3-Clause plus patent license | Image decoding | Permissive with patent terms |
| MoltenVK | Apache-2.0 | Vulkan on macOS | Permissive |
| LLVM OpenMP 11.0.0 | Apache-2.0 with LLVM Exception | Runtime OpenMP | Permissive with exception |
| Python | PSF License | Runtime | Permissive |
| PyInstaller | GPL-2.0-or-later with the PyInstaller Bootloader Exception | Packager/bootloader | Exception permits proprietary apps with the bootloader; include exception/notice |
| PySide6 / Qt | LGPL-3.0 (or each project's offered license) | UI | Dynamic linkage; license/source/relink obligations |
| Pillow | MIT-CMU | Image processing | Permissive |
| py7zr and compression libraries | LGPL-2.1-or-later | Archive handling | Dynamic linkage/notice obligations |
| rarfile | ISC | RAR reading helper | Permissive |
| pypdfium2 / PDFium | Apache-2.0 or BSD-3-Clause | PDF rendering | Permissive |
| jeepney | MIT | Linux D-Bus/XDG portal | Permissive |
| setuptools / packaging | MIT / Apache-2.0 / BSD | Python packaging | Permissive |
| Pepper&Carrot demo pages | CC BY 4.0 | Demo/demo bookshelf/screenshots | Attribution, license notice, no additional restrictions; artwork not covered by MIT |
| Quality-demo pages | Original MangaCrisp artwork | Built-in quality demo | Covered by MIT per `demo/ATTRIBUTION.md` |

**Finding:** the root is MIT and the bundled components are unusually well documented. The LGPL Qt/PySide6 and 7-Zip obligations, the PyInstaller bootloader exception, and the CC BY demo artwork are the main compliance items. The project has the best asset-provenance discipline of the five.

## 3. License compatibility rules used

| License | Commercial proprietary linking? | Key obligations |
| --- | --- | --- |
| MIT, BSD-2/3, ISC, PSF, ISC, Zlib, Unicode, FTL (with exception) | Yes | Preserve copyright/license notices; comply with any exception/reserved-font terms |
| Apache-2.0 | Yes | Include license; preserve NOTICE; state changes; patent grant/termination |
| LGPL-2.1-or-later / LGPL-3.0 | Yes with dynamic linkage and relinkability | Include license/notices; provide corresponding source for the LGPL library or a written offer; allow user relinking; static linking is risky |
| MPL-2.0 | Yes | File-level copyleft: source for modified MPL files; include notices; other files can stay proprietary |
| GPL-3.0 | No for linking into a proprietary work | Strong copyleft; separate works/processes may be possible, but distribution requires corresponding source and license for the GPL work; linking merges the work |
| Unabandon Public License | Same as GPL-3.0 plus public-source requirement | GPL-3.0 terms plus source must be publicly accessible without fees/restrictions |
| CC BY 4.0 | Yes for the artwork, with conditions | Attribution, license notice, indicate changes, no additional restrictions; does not cover patents/trademarks separately |
| PyInstaller Bootloader Exception | Yes for apps using PyInstaller | Include the exception/notice; the exception allows proprietary use of the bootloader |
| Apache-2.0 WITH LLVM Exception | Yes | Include the exception/notice; permissive with explicit LLVM exception |

## 4. Findings and required actions

### High severity

1. **SCANCORE contains GPL-3.0 and Unabandon Public License modules.** CloudStream/Echo are loaded by name in separate class loaders, which is the right architecture, but the commercial build must verify and document that they remain separate works. If they are shipped, the product must provide their source/license and comply with the Unabandon public-source requirement. If they are linked or merged, the proprietary core may be affected.
2. **SCANCORE ships LGPL Qt 6 and LGPL mpv/FFmpeg.** The repo includes license text, but a commercial distributor must provide corresponding source or a written offer and preserve relinkability. The 40-entry manifest is not a full transitive SBOM.
3. **MangaCrisp ships LGPL Qt/PySide6 and LGPL 7-Zip.** The notices are excellent, but the commercial build must preserve dynamic linking/relinkability, include the LGPL texts and source offers, and handle the 7-Zip unRAR restriction. PyInstaller's bootloader exception must be included.
4. **Readito has no third-party notice file.** Even though the main stack is permissive, the build must generate notices for 332 npm packages (including MPL-2.0, CC-BY-4.0, and the JSZip dual license) and for any bundled 7-Zip.

### Medium severity

5. **Houdoku has no tests and no third-party notices.** The MIT root is fine, but the dependency set is large and un-noticed. The stale codebase also increases maintenance/security risk.
6. **Mirah has no third-party notices and no stable desktop release.** Apache-2.0 is permissive, but the Android/Mihon derivative and desktop prototype need a notice set. The optional Firebase telemetry path needs privacy review. The desktop module is not packaged or CI-built.
7. **Readito's 7-Zip is optional but bundled by Tauri if present.** The commercial build must decide whether to include RAR support. If included, LGPL/unRAR obligations apply; if not, the default build is cleaner.
8. **MangaCrisp's demo artwork is CC BY 4.0, not MIT.** It must be attributed and licensed separately in the app/demo; the MIT license does not cover it. The quality-demo artwork is original and MIT-covered.

### Low severity / informational

9. SCANCORE's `components.json` lists 40 entries but is not a full transitive SBOM; Qt/FFmpeg/Chromium/OpenJDK subcomponents may add notices.
10. Houdoku's `LICENSE.txt` says only "© 2018" with no named entity; confirm the copyright holder before a commercial release.
11. Mirah's `LICENSE` is Apache-2.0 but the README's copyright header is a snippet; use the full Apache-2.0 text and preserve the Mihon/Javier Tomás notices.
12. All candidates should pin and scan dependencies in CI; lockfiles exist for Readito, Houdoku, and MangaCrisp, but not all transitive license metadata is available without a tool.

## 5. Commercial conclusion

- **Cleanest permissive core:** Readito (MIT) and MangaCrisp (MIT), with MangaCrisp having the stronger notices/provenance. SCANCORE's core is MIT but its repository contains GPL-3.0/Unabandon modules; that is the main licensing gate.
- **Apache-2.0 usable:** Mirah, but the desktop product is not ready and notices are missing.
- **No candidate is a pure "copy and ship proprietary" repository without work.** The commercial build should be a composed product with a clear boundary between permissively licensed app code and separately licensed runtimes/plugins.
- **Recommended sequencing:** use SCANCORE's MIT core/architecture only after a GPL isolation review; or use MangaCrisp's MIT reader/UI layer for a clean baseline. Do not fork any repository until that decision is approved.

**This document is not legal advice.** It records the exact licenses and observed distribution structures found in the repositories as of 2026-12-09.
