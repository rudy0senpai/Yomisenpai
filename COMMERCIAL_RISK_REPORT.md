# Phase 1 — Commercial Risk Report

**Project:** Yomisenpai  
**Date:** 2026-12-09  
**Scope:** Commercial risks of adopting each candidate as the foundation for a paid/commercial anime-themed desktop reading app. This is an engineering/legal-triage risk register, not legal advice.

**Decision context:** Phase 0/1 are complete. No repository has been forked, modified, built, or packaged. The recommendation is **SCANCORE as the primary foundation, subject to a legal/architecture gate**, with **MangaCrisp as the clean-license fallback** and **Readito as a clean minimal reference**. Houdoku and Mirah are not recommended as-is.

## 1. Risk method

Risk is rated as:

- **Severity:** impact if the risk materializes (Legal/commercial, product, security, maintenance).
- **Likelihood:** likelihood in the next 12 months given the repository's current state.
- **Rating:** Critical / High / Medium / Low.

The biggest risks are not the root MIT/Apache-2.0 licenses. They are:

1. copyleft modules bundled in the same distribution (SCANCORE's GPL-3.0/Unabandon, MangaCrisp's LGPL components),
2. missing third-party notices and SBOMs (Readito, Houdoku, Mirah),
3. feature/architecture mismatch with the full product (Readito/Houdoku/Mirah),
4. stale or unfinished code (Houdoku, Mirah),
5. TTS/model/voice licensing, which is a new risk for this product and not fully evidenced by any candidate.

## 2. Risk register

| ID | Risk | Candidates affected | Severity | Likelihood | Mitigation |
| --- | --- | --- | --- | --- | --- |
| R1 | GPL-3.0/Unabandon code linked or merged into a proprietary app | SCANCORE | Critical if unmanaged | Medium | Keep GPL modules in separate class loaders/processes; do not link/merge; legal review; ship only optional runtimes or remove for the commercial build; provide source/license/public source as required |
| R2 | LGPL Qt/mpv/FFmpeg/7-Zip/PySide6 compliance gap | SCANCORE, MangaCrisp, Readito (7-Zip) | High | Medium | Dynamic linkage; license texts; source/offer; relinkability; symbol/version scripts where needed; verify the actual build; do not static-link LGPL libraries into a proprietary blob |
| R3 | Missing third-party notices / no SBOM | Readito, Houdoku, Mirah | High | High (now) | Generate a CycloneDX/SPDX SBOM and `THIRD_PARTY_NOTICES.md` before release; add an in-app licenses screen; CI license scan |
| R4 | Transitive copyleft/attribution overlooked (MPL, CC-BY, dual licenses) | Readito, MangaCrisp, SCANCORE | Medium/High | Medium | License-scan the lockfiles/uv.lock/Gradle graphs; review every non-permissive entry; pin versions; record exceptions |
| R5 | Bundled demo/model/voice/content without a clear license | MangaCrisp (CC BY demo), SCANCORE (Piper voices/optional runtimes), Mirah (icon provenance) | Medium | Medium | Asset provenance register; include attribution/license; verify model/voice commercial terms; make downloads optional/removable |
| R6 | TTS/model/voice licensing and data-use risk for the core differentiator | All; highest for SCANCORE/MangaCrisp if adding AI | Critical if unlicensed | Medium/High | Use only permissively/commercially licensed voices/models; inspect terms; make downloads optional; no training on user content without opt-in; document data flow |
| R7 | Content-source policy violation (bundled/scraped/DRM-circumventing content) | All, especially extensions/sources | Critical if unmanaged | Medium | Implement `CONTENT_SOURCE_POLICY.md`; no default copyrighted sources; user consent; source/extension review; takedown process; no DRM circumvention |
| R8 | Architecture/feature mismatch: the candidate does not cover the full vision | Readito, Houdoku, Mirah | High | High | Use SCANCORE for coverage; or use MangaCrisp and build novel/TTS/library layers; do not expect a small reader to become a full product without major work |
| R9 | Stale/unmaintained codebase (security, build breakage, dependency risk) | Houdoku (2025-01), Mirah (Android-only default; desktop prototype) | High | High | Do not use as-is; upgrade/modernize or choose SCANCORE/MangaCrisp; add dependency updates, CI, tests |
| R10 | Thin testing / unknown quality | Readito (E2E only), Houdoku (none), Mirah (one dummy test) | High/Medium | High | Add unit/integration/UI tests before commercial use; run the full suite on all target OSes; fuzz parsers/archives; test corruption/partial downloads |
| R11 | Packaging/signing/release complexity | All; SCANCORE (multi-platform), MangaCrisp (unsigned previews), Readito (Tauri) | Medium/High | Medium | Use the project's packaging pipeline; add signing/notarization, reproducible builds, checksums, upgrade paths, crash reporting; test clean installs |
| R12 | Privacy/telemetry (analytics, crash reports, sync, telemetry in extensions) | Mirah (optional Firebase), SCANCORE (sync/telemetry), all | Medium | Medium | Default off/minimum; opt-in; no content/path telemetry; document; DPAs; platform privacy manifests |
| R13 | Extension/plugin security (malicious extensions, APK parsing, dex2jar, sandbox escape) | SCANCORE, Mirah, Houdoku (Tiyo) | High | Medium | Signature verification, isolation (separate process/container), least privilege, static/dynamic scanning, user warnings, blocklist, no native code execution from untrusted content |
| R14 | AI/OCR/upscaling model licensing and patent risk | MangaCrisp (Real-CUGAN/ncnn), SCANCORE (ONNX/OCR optional) | Medium | Low/Medium | Verify model licenses and patents; document; keep models optional/removable; prefer permissive models |
| R15 | Trademark/brand risk (anime-themed name/logos, character imagery) | All | Medium | Low/Medium | Use original branding; avoid copyrighted character art; legal review of name/logo; no implied endorsement |
| R16 | Bus factor / single-maintainer risk | SCANCORE (new, 109 stars), Readito (1 star), MangaCrisp (1 star), Mirah (1 star) | High | Medium | Assess governance/contributors; retain a maintainer agreement; keep build/source reproducible; plan for upstream changes; do not depend on a single unreleased branch |
| R17 | Legal review gap (no counsel yet) | All | Critical if skipped | High | Engage IP/licensing counsel before commercial release; document the GPL/LGPL analysis; get sign-off |

## 3. Candidate risk profiles

### 3.1 SCANCORE — highest feature coverage, highest copyleft/complexity risk

**Strengths:** MIT core; explicit notices and a 40-component manifest; active 3-OS CI; 3.3.1 release; SQLite migrations/backups; extension host; TTS/novel/PDF/anime coverage; serious architecture.

**Risks:**
- **GPL-3.0/Unabandon modules (Critical if mishandled).** CloudStream and Echo are separate class loaders by design, but the commercial build must prove they remain separate works. If bundled, provide corresponding source/license and comply with the Unabandon public-source requirement. If linked/merged, the proprietary core may be affected. This is the #1 gate.
- **LGPL Qt/mpv/FFmpeg (High).** License texts are present; source/offer/relink obligations are not fully evidenced. Verify the actual build and platform packages.
- **Optional GPL novel pack (Medium).** Separate download; keep it optional and clearly licensed, or omit it from the commercial build.
- **Size/complexity (High).** 20+ MB source, C++/Qt/Kotlin, multi-platform. Development effort is high, but much exists. A small change can touch many layers.
- **Bus factor (Medium/High).** New repository (created 2026-10-13), 109 stars, active. Assess contributors/governance before a multi-year commercial commitment.
- **TTS maturity (Medium).** System + Piper and sentence-level playback are strong for a first pass, but scene-aware emotion/character voices are not evidenced. That is Phase 3 work.
- **Content/extension policy (Medium).** The README says it hosts no content and extensions are user-chosen. The build needs the formal policy, signature/isolation, and takedown process.

**Risk rating if adopted without gate: High. With gate: Medium.**

### 3.2 MangaCrisp — cleanest license/provenance discipline, narrow scope

**Strengths:** MIT core; excellent `THIRD_PARTY_NOTICES.md` and `demo/ATTRIBUTION.md`; 66 tests; 3-OS CI; builds/smoke-tests packages; robust SQLite/backup/archive handling; strong UI/reader/PDF/AI implementation.

**Risks:**
- **LGPL Qt/PySide6 and 7-Zip (High).** Notices are excellent; the build must preserve dynamic linkage/relinkability and include source/offer obligations. PyInstaller's GPL-2.0 bootloader exception must be included correctly.
- **CC BY demo artwork (Medium).** Attribution/license must travel with demo content; the artwork is not MIT. The quality-demo pages are original/MIT per the project.
- **Scope gap (High).** No novels, TTS, metadata/trackers, or extension/source framework. The full product would require substantial new layers. That is the main reason it is a fallback, not the overall recommendation.
- **Unsigned previews (Medium).** Windows/macOS previews are unsigned; signing/notarization and clean-account/GPU validation are pending. Not a legal risk, but a distribution/security risk.
- **AI upscaling (Low/Medium).** Real-CUGAN/ncnn are MIT/BSD; verify patent/commercial terms and keep the engine optional/removable.

**Risk rating if adopted as the full product: High due to scope. As a comic/PDF/UI foundation: Medium, with LGPL compliance work.**

### 3.2.1 Readito — clean core, early and thin

**Strengths:** MIT; modern Tauri/React/Rust; clean adapter/SQLite design; offline-first; EPUB/PDF/images/CBZ/RAR; simple enough to understand.

**Risks:**
- **Feature gap (High).** No novels-specific engine, TTS, servers, trackers, annotations, or manga extension ecosystem. The full product would be a large build.
- **Testing (High).** Four E2E specs, no unit tests; CI on Linux/Windows only. Risk of regressions in readers/archive handling.
- **Notices/SBOM (High).** No `THIRD_PARTY_NOTICES.md`; 332 npm packages plus Cargo deps; MPL-2.0/CC-BY/dual licenses; optional 7-Zip. Must generate before distribution.
- **Early/stale (Medium).** v0.2.0, one star, last push 2026-03-01. The roadmap features are not implemented. Bus factor is a concern.
- **7-Zip/RAR (Medium).** LGPL/unRAR if bundled; optional.

**Risk rating: Medium-High as a full-product foundation; Low-Medium as a clean minimal reader reference.**

### 3.3 Houdoku — mature manga reader, stale and untested

**Strengths:** MIT; 1,118 stars; long-lived project; manga reader/downloads/tags/plugins; Electron/React; three-OS packaging targets.

**Risks:**
- **Stale (High).** Last push 2025-01-17; 126 open issues. Dependency/security/build risk is high.
- **No tests (High).** Zero test files. CI is build/lint only (macOS in the audited workflow).
- **Storage (Medium).** `localStorage` for library/settings; not a robust database for large libraries/sync/backup. Thumbnails on disk.
- **Scope (High).** Manga only; no EPUB/PDF/novels/TTS. Does not meet the vision without major work.
- **Notices/SBOM (High).** No third-party notice file; 105+ direct deps; no license manifest. Tiyo plugins are separate.
- **Plugin ecosystem (Medium).** Tiyo/aki-plugin-manager is external; plugin security/content policy must be audited.

**Risk rating: High as a foundation. Not recommended.**

### 3.4 Mirah — Apache-2.0 but not a desktop product as audited

**Strengths:** Apache-2.0; Kotlin/Compose; Android Mihon feature set (library/sources/trackers/backup) if the Android app is used; a `windows` branch with a Compose Desktop prototype and extension pipeline.

**Risks:**
- **Not desktop-ready (Critical/High).** Default `main` is an Android Mihon fork (`app.mihon`, versionName 0.19.9). The `windows` branch is a 48-file prototype: no database/persistence, loads all pages into memory, no `packageMsi` task despite the README, no desktop CI. README's build command does not exist in the build files.
- **No stable release (High).** README says "No stable release yet"; 1 star.
- **Testing (High).** One dummy tracker test; Android unit tests/SQLDelight migration checks only; no desktop tests.
- **Notices/SBOM (High).** No `THIRD_PARTY_NOTICES.md`; Apache-2.0/MIT/BSD dependencies need notices; optional Firebase telemetry is a privacy issue.
- **Architecture debt (Medium/High).** Android compatibility shims, APK/dex parsing, and Mihon APIs make a clean desktop product difficult; the prototype is not a layered foundation.
- **Content/extension policy (Medium).** Mihon extension ecosystem is powerful but requires the same source/extension/signature controls.

**Risk rating: High/Critical as a desktop foundation. Not recommended as-is.**

## 4. Recommendation and gate criteria

**Recommendation:** Adopt **SCANCORE** as the primary foundation for the full product, conditional on the following gate. If the gate cannot be satisfied, adopt **MangaCrisp** for the comic/PDF/reader/UI layer and build the novel/TTS/metadata/library services separately. Do not adopt Houdoku or Mirah as-is. Use Readito only for a small offline reader or as a reference architecture.

**Gate 1 — Legal/licensing:**
- [ ] Counsel reviews the SCANCORE MIT core vs GPL-3.0/Unabandon CloudStream/Echo separation and the optional GPL novel pack.
- [ ] The commercial build's actual package list is produced; GPL/MPL/Unabandon/LGPL components are classified as core, optional, or removed.
- [ ] LGPL Qt/mpv/FFmpeg (and MangaCrisp's LGPL Qt/7-Zip, if used) are dynamically linked with relinkability and source/offer obligations documented.
- [ ] A complete SBOM and `THIRD_PARTY_NOTICES.md` are generated from the actual build; in-app licenses screen exists.
- [ ] Fonts/icons/models/voices/demo assets have provenance and commercial-use clearance.
- [ ] TTS/OCR/upscaling model and voice licenses are cleared for commercial distribution, including any patent/attribution terms.

**Gate 2 — Architecture/content:**
- [ ] GPL modules are isolated from the proprietary code and cannot be linked/merged by the build.
- [ ] `CONTENT_SOURCE_POLICY.md` is implemented: user-local default, no bundled copyrighted content, explicit extension consent, signature/isolation, takedown path, metadata terms.
- [ ] No DRM circumvention or scraping that violates terms; source/extension allowlist or review process.
- [ ] Sync/backup/telemetry are opt-in and do not expose content/paths by default.

**Gate 3 — Engineering:**
- [ ] Builds and tests pass on Windows and Linux (and macOS if in scope) from clean checkouts.
- [ ] The full test suite runs, including parser/archive fuzz, migration, backup/restore, reader, TTS, packaging, and clean-install tests.
- [ ] Package signing/notarization, checksums, upgrade/rollback, and crash reporting are implemented.
- [ ] Performance/resource limits are measured for large libraries, long PDFs, archive extraction, and TTS queues.
- [ ] A 4–6 week spike validates the recommended foundation's critical path: build, licensing isolation, reader/PDF/novel/TTS integration, packaging, and the top risks.

**Gate 4 — Business:**
- [ ] Maintenance/bus-factor plan for the upstream project and the new commercial product.
- [ ] Support/update model, app-store/distribution plan, and privacy policy are ready.
- [ ] Cost model includes licensing/compliance, signing, CI, TTS/models, and legal review.

## 5. Do-not-do list

- Do not fork or modify any candidate before the recommendation is approved.
- Do not bundle GPL-3.0/Unabandon code into the proprietary app without a written legal analysis and a separate-work/process design.
- Do not assume a permissive root license covers bundled fonts, models, voices, demo art, or extension runtimes.
- Do not ship an app without a build-generated SBOM and notice bundle.
- Do not mark untested features as complete; the Phase 0 audit is a desk review, not a build validation.
- Do not use Houdoku or Mirah as-is because of staleness/testing/desktop-readiness gaps.
- Do not use Readito as the full-product foundation without a major feature/architecture plan.

## 6. Bottom line

SCANCORE is the only candidate that can deliver the full reading/TTS/novel/PDF/anime vision with a credible architecture and active 3-OS CI. Its commercial risk is manageable only if the GPL-3.0/Unabandon modules are kept strictly separate and the LGPL/source-notice obligations are executed. MangaCrisp is the better legal/quality baseline for a comic/PDF reader and the best fallback, but it is not a full-product foundation. Readito is clean but early and thin. Houdoku is stale and untested. Mirah is an Android/Mihon fork with an unfinished Windows prototype.

The next step is a Phase 2 decision: approve SCANCORE with the gate, or approve MangaCrisp as a fallback. No code should be forked or modified until that decision is made.

**This report is not legal advice.**
