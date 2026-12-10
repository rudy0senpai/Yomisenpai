# Phase 1 — Asset Provenance

**Project:** Yomisenpai  
**Date:** 2026-12-10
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

## 6. M1.5 official branding and application asset register

**Date:** 2026-12-10
**Scope:** Owner-supplied icon and generated variants, bundled fonts, Kenney interface/UI audio, CC0 ambience, and CC0 paper/wood textures. The runtime uses the curated interface sounds, two ambience loops, the paper/wood subtle textures, and the official icon. Full Kenney packs and the Paper 003 PBR archive are retained in the git-ignored `assets/_sources/` tree for source/provenance.

| Path | Source page URL | Author | License | License URL | Date fetched | SHA-256 | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `assets/branding/ICON.png` | Owner attachment, 2026-12-09 (no external URL) | Owner-supplied Yomisenpai artwork | Owner-approved for Yomisenpai; no external license stated | n/a | 2026-12-09 | `4c9198692b589af87909a2c73bbac0d3010a0c7deb9db5a5f482a2238ce7865c` | Branding master; preserve artwork, proportions, colors, alpha and composition. |
| `assets/branding/icons/16.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `973ea4c72531a50d5293d83a4412525b14a82a0cf18c21fc4c3d6038414bc560` | Generated 16x16 PNG variant. |
| `assets/branding/icons/24.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `e99c333988b29e76685c22268268a17cdb6c09ff0bef7d4e78b8792a02c3ab8d` | Generated 24x24 PNG variant. |
| `assets/branding/icons/32.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `f763d664b0db5d0ad44536b8626e22e44655f8166a06fd557ab3404057762217` | Generated 32x32 PNG variant. |
| `assets/branding/icons/48.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `30c3af9c304051018081861e5d8302efa91912358dd725e4bd1edea2034b09d0` | Generated 48x48 PNG variant. |
| `assets/branding/icons/64.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `2c6f87b3f40fe762d8d6b04e4555452dd2db7ddc9c7b482ed87d6ae22ba07b15` | Generated 64x64 PNG variant. |
| `assets/branding/icons/128.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `39a4cc8b832abd167c09e3633f9dbd85076d41313d9741e77b56cdac61f73b27` | Generated 128x128 PNG variant. |
| `assets/branding/icons/256.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `69ba9a8665d5452d8364b808d41177dbda053ca5d127124e2ff9ddf2233fee69` | Generated 256x256 PNG variant. |
| `assets/branding/icons/512.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `5f25758230a171991307ed39af66a8959023f13eeb06897a4034528d132c18cf` | Generated 512x512 PNG variant. |
| `assets/branding/icons/1024.png` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `127e08c77429d366c8add664dd8bb8b84a8b4fd28f19e56d46f7dd80a8ea95cd` | Generated 1024x1024 PNG variant. |
| `assets/branding/Yomisenpai.ico` | Generated from assets/branding/ICON.png by tools/generate_icons.py | Yomisenpai (generated) | Owner-approved for Yomisenpai | n/a | 2026-12-09 | `e0a2bcdaca79181f408451eb6735cbf3ed7b83ce8bc772525e41f2b38a5dd9f7` | Windows ICO with 16, 24, 32, 48, 64, 128 and 256 sizes. |
| `assets/fonts/CormorantGaramond-Variable.ttf` | https://raw.githubusercontent.com/google/fonts/main/ofl/cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf | Christian Thalmann / The Cormorant Project Authors | SIL Open Font License 1.1 | https://openfontlicense.org/ | 2026-12-09 | `b20b7d9626dd956b2c5e558692ad328b1f19e3275e2782db4fa07670d83f35e0` | Variable font; OFL.txt included. |
| `assets/fonts/CormorantGaramond-Italic-Variable.ttf` | https://raw.githubusercontent.com/google/fonts/main/ofl/cormorantgaramond/CormorantGaramond-Italic%5Bwght%5D.ttf | Christian Thalmann / The Cormorant Project Authors | SIL Open Font License 1.1 | https://openfontlicense.org/ | 2026-12-09 | `0f48ea6abb2084537854f7174c470991a463b13036309e3b50a81511611c530d` | Variable italic font; OFL.txt included. |
| `assets/fonts/Outfit-Variable.ttf` | https://raw.githubusercontent.com/google/fonts/main/ofl/outfit/Outfit%5Bwght%5D.ttf | Smartsheet Inc; Rodrigo Fuenzalida / The Outfit Project Authors | SIL Open Font License 1.1 | https://openfontlicense.org/ | 2026-12-09 | `fc7287273e66929776e2ba54f144fe699080bec29f61bf649d70d871468aeade` | Variable font; OFL.txt included. |
| `assets/fonts/OFL-CormorantGaramond.txt` | https://raw.githubusercontent.com/google/fonts/main/ofl/cormorantgaramond/OFL.txt | SIL International / Google Fonts | SIL Open Font License 1.1 | https://openfontlicense.org/ | 2026-12-09 | `60700d351cac4650c51f3f9db318d2a420f8b45052dba2715eb5fec41f0f6956` | License text bundled with the font. |
| `assets/fonts/OFL-Outfit.txt` | https://raw.githubusercontent.com/google/fonts/main/ofl/outfit/OFL.txt | SIL International / Google Fonts | SIL Open Font License 1.1 | https://openfontlicense.org/ | 2026-12-09 | `c676351bf8576b9aba743cd5eaa8c0e7ee0d51f805d720447b4df4ddb6a2e416` | License text bundled with the font. |
| `assets/fonts/METADATA-CormorantGaramond.pb` | https://github.com/google/fonts | Google Fonts | Metadata file, not a font license | n/a | 2026-12-09 | `466f46793256e2a6dceb42b87df6e2058225a6e26f142b592b1c69d64e83e1f4` | Font metadata used for provenance; not a distributed font. |
| `assets/fonts/METADATA-Outfit.pb` | https://github.com/google/fonts | Google Fonts | Metadata file, not a font license | n/a | 2026-12-09 | `af6086e3842d95c9ea0bc6f19d2ec40cdddf0b4e2eab34310a155f96abe61a41` | Font metadata used for provenance; not a distributed font. |
| `assets/audio/interface/click.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `ccfb7fa0cccdd9faec0eb16033c732b1e308d139d80f799161495d58f7adcdb9` | Curated for Button click; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/hover.ogg` | https://kenney.nl/assets/ui-audio | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `4eb47e2e1540c44847b47a89825e21335c820a4e54cacf8c4c1eb5100e36af42` | Curated for Hover (optional); extracted from the assets/audio/ui-audio pack. |
| `assets/audio/interface/toggle.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `ca1d2dde5f0b286abac4f070e23edab8f30927c8a533665cdf2ac6492a415e49` | Curated for Toggle; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/confirm.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `063564703b6094d70718a3e787a55cc9141611e4ecd6b6637f8828f79b4a8c3a` | Curated for Confirmation; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/error.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `46e67425d16339772e8d328fb36a49426c9467418686e11beeb71ff84b0f6433` | Curated for Error; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/import.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `33b17a9a9a2397c62b285c52c33a907fdffb476909c99e42dde603f6a7a8b12c` | Curated for Import completed; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/tts.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `3091bf0be0497f825769ee0733ca7bdc3bcd59bd6c6e8f2ba8f93d580ff38022` | Curated for TTS generation completed; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/achievement.ogg` | https://kenney.nl/assets/interface-sounds | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `d21d0f0b782445db579d11e2506b24cd1ac9d664ee33aeaf807761aa7b6fd710` | Curated for Achievement unlocked; extracted from the assets/audio/interface-sounds pack. |
| `assets/audio/interface/LICENSE.txt` | https://kenney.nl/assets/interface-sounds ; https://kenney.nl/assets/ui-audio | Kenney | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `964c841dd0a5e88c1480e416a38d3240e775523978e488cec1397cc40f20353d` | Combined CC0 license text for the curated interface sounds. |
| `assets/audio/ambience/celestial-wind.ogg` | https://opengameart.org/content/icy-heights | Yomisenpai (derived from the Ecrivain CC0 wind.ogg) | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `ae90e35900528c4e5fa85fe510b2c46e98079935fa8fb975d5a0e1df19357fc8` | Converted to OGG, loudness-normalized with ffmpeg/libvorbis. |
| `assets/audio/ambience/crimson-fireplace.ogg` | https://opengameart.org/content/fireplace-sound-loop | Yomisenpai (derived from the PagDev CC0 fire.wav) | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `b11ecbf9cc382e919a16f5ed9c0e55b1f9871ab7d7acb97c23e8e1465e540b55` | Converted to OGG, loudness-normalized with ffmpeg/libvorbis. |
| `assets/audio/ambience/LICENSE-CC0-1.0.txt` | https://creativecommons.org/publicdomain/zero/1.0/ | Creative Commons | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499` | CC0 1.0 legal code bundled with the ambience assets. |
| `assets/textures/paper_subtle.png` | https://ambientcg.com/view?id=Paper003 | Yomisenpai (derivative of ambientCG Paper 003) | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `127c072d214840405b5f59fe89206d2cdf199daa19829a266c1edfe2e8a10e5c` | 512x512 tinted/desaturated paper texture with alpha for subtle backgrounds. |
| `assets/textures/wood_subtle.png` | https://polyhaven.com/a/wood_table_001 | Yomisenpai (derivative of Poly Haven Wood Table 001) | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `c7e9187aa6ba822a38aa4ed3372da562fbb923ab39109d2a6f76d0cb0771ec5c` | 512x512 tinted wood texture with alpha for subtle backgrounds. |
| `assets/textures/LICENSE-CC0-1.0.txt` | https://creativecommons.org/publicdomain/zero/1.0/ | Creative Commons | CC0 1.0 Universal | https://creativecommons.org/publicdomain/zero/1.0/ | 2026-12-09 | `a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499` | CC0 1.0 legal code bundled with the texture assets. |

## 7. Source archives and source files

The full Kenney packs, the Paper 003 PBR archive, the wood diffuse map, and the ambience source loops were moved out of tracking into the git-ignored `assets/_sources/` tree. They are retained for provenance only; they are not shipped or packaged. Curated/shipped rows above remain in the register.

| Archive / source path | Working location after move | Source page URL | License | Date | SHA-256 | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| `assets/audio/interface-sounds.zip` | `assets/_sources/archives/interface-sounds.zip`; full pack at `assets/_sources/kenney/interface-sounds/` | https://kenney.nl/assets/interface-sounds | CC0 1.0 Universal | 2026-12-09 | `f2193d072726d6758a5f7871b2dcc54dcce0d5c35c6f0a62f92549b327c81232` | Kenney Interface Sounds archive; all per-file source rows moved here. |
| `assets/audio/ui-audio.zip` | `assets/_sources/archives/ui-audio.zip`; full pack at `assets/_sources/kenney/ui-audio/` | https://kenney.nl/assets/ui-audio | CC0 1.0 Universal | 2026-12-09 | `946fc23a63d535d693eb31b2eabb80c8c28d6351e2186b344ceb71b2cb1d5eb6` | Kenney UI Audio archive; all per-file source rows moved here. |
| `assets/textures/paper/Paper003_1K-JPG.zip` | `assets/_sources/archives/Paper003_1K-JPG.zip`; full PBR folder at `assets/_sources/ambientcg/Paper003_1K-JPG/` | https://ambientcg.com/view?id=Paper003 | CC0 1.0 Universal | 2026-12-09 | `90b44da4c960ba044b37c26713c50ef1986687a522f1bbe847aeb9b471409040` | ambientCG Paper 003 archive; all per-file source rows moved here. |
| `assets/textures/wood/wood_table_001_diff_1k.jpg` | `assets/_sources/polyhaven/wood/wood_table_001_diff_1k.jpg` | https://polyhaven.com/a/wood_table_001 | CC0 1.0 Universal | 2026-12-09 | `460dd08d240f4a1f02982415048c3c5c200f385db212da18dc7e2df68bf4d0be` | Poly Haven wood diffuse source used for the curated subtle wood texture. |
| `assets/audio/ambience/source/wind.ogg` | `assets/_sources/ambience/source/wind.ogg` | https://opengameart.org/content/icy-heights | CC0 1.0 Universal | 2026-12-09 | `d71df74ac19ab6b7b17d79c7ee103da86c7b8a7ba4ec245f5558694d3b3443d5` | Ecrivain CC0 wind source used for the curated celestial-wind loop. |
| `assets/audio/ambience/source/fire.wav` | `assets/_sources/ambience/source/fire.wav` | https://opengameart.org/content/fireplace-sound-loop | CC0 1.0 Universal | 2026-12-09 | `85ca0cc60d0c037fff8b185e31ad1fcdbda6ce45eee17c3ee1318d1b8f59e330` | PagDev CC0 fireplace source used for the curated crimson-fireplace loop. |

The owner-supplied icon is recorded as owner-provided artwork. Hermes is not recorded as its creator. Generated icon variants are derived from the owner master and are not new artwork.

## 8. C2 re-check and F1 restoration (2026-12-10)

The owner corrected the CC0 rule: a license field or statement saying "CC0" on the asset's own page is sufficient evidence for CC0 1.0 Universal. The three derived assets below were rejected under the old literal-version rule; they are restored in F1 and are no longer rejected. The exact page wording is:

| File | Source page URL | Exact page wording | Decision |
| --- | --- | --- | --- |
| `assets/audio/ambience/crimson-fireplace.ogg` (PagDev) | https://opengameart.org/content/fireplace-sound-loop | `License(s): CC0`; "Yes of course. It's cc0 so you can do whatever you want with it. A mention in your game would be nice, but not necessary" | Restored in F1; page-level CC0 is sufficient. |
| `assets/textures/paper_subtle.png` (Paper 003) | https://ambientcg.com/view?id=Paper003 | "Yes. All assets are released under the Creative Commons CC0 license, making them free to use without attribution - even in commercial circumstances." | Restored in F1; page-level CC0 is sufficient. |
| `assets/textures/wood_subtle.png` (Wood Table 001) | https://polyhaven.com/a/wood_table_001 | License: CC0 | Restored in F1; page-level CC0 is sufficient. |

`assets/audio/ambience/celestial-wind.ogg` (Écrivain) was retained because its page has "License(s): CC0" and the comment "Sounds great, loops well, is public domain = perfect for my game !". The restored files are exact historical blobs; their hashes are unchanged.
