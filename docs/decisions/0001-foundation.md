# ADR-0001 — Yomisenpai Foundation: MangaCrisp

- **Status:** Accepted
- **Date:** 2026-12-09
- **Decider:** Owner (approved in the Phase 2 brief)
- **Supersedes:** Phase 0/1 recommendation of SCANCORE as primary and MangaCrisp as fallback
- **Related audits:** `../../REPOSITORY_COMPARISON.md`, `../../LICENSE_AUDIT.md`, `../../THIRD_PARTY_LICENSES.md`, `../../ASSET_PROVENANCE.md`, `../../CONTENT_SOURCE_POLICY.md`, `../../COMMERCIAL_RISK_REPORT.md`, `../../SBOM.md`

## Context

Phase 0 inspected five candidate repositories. Phase 1 audited their licenses and dependencies. SCANCORE had the broadest feature coverage but the highest copyleft/complexity risk: MIT core with GPL-3.0/Unabandon CloudStream/Echo modules and LGPL Qt/mpv/FFmpeg. MangaCrisp was the clean-license fallback: MIT core, explicit `LICENSE` and `THIRD_PARTY_NOTICES.md`, `demo/ATTRIBUTION.md` for its CC BY 4.0 demo art, 65 test files, three-OS CI, an active 0.7.1b0.6-era release line, SQLite schema/backups, and a complete reader/PDF/archive implementation.

## Decision

Adopt **MangaCrisp** (`https://github.com/jydie5/MangaCrisp`, MIT, PySide6) as the foundation for Yomisenpai.

- Work on branch `yomisenpai/foundation`.
- Keep MangaCrisp as the `upstream` remote and preserve its history/tags.
- Do not modify upstream. All Yomisenpai work happens in this repository.
- The merged tree is upstream `main` at `5922c96`, merged into `yomisenpai/foundation` by `56a9e6f` with no conflicts. The fetched upstream history is 197 commits and 19 tags.
- No Yomisenpai-specific application code exists yet. The merged application is upstream MangaCrisp; the audit documents and this decision record are the only Yomisenpai-specific files.

## Why

1. **Commercial licensing.** MIT core with a present license and third-party notice file. The main obligations are LGPL-3.0 Qt/PySide6 dynamic linking/relink and source/offer, LGPL/unRAR for 7-Zip, PyInstaller GPL-2.0 with the bootloader exception, and CC BY 4.0 attribution for the Pepper&Carrot demo books. See `../../LICENSE_AUDIT.md` and `../../THIRD_PARTY_LICENSES.md`.
2. **Code quality and tests.** 65 test files, three-OS CI, SQLite migrations/backups, reader/page-turn/capture/import tests, and packaging/distribution audits. The upstream history is intact (197 commits, 19 tags).
3. **Feature coverage.** Bookshelf, PDF/CBZ/CBR/RAR/7z/CB7/image-folder imports, reader with page turns, screen capture, reading records/backup, quality demo, and internationalization. The gaps are exactly the later Yomisenpai scope: immersive TTS, novels/light novels, PDF Studio, Voice Studio, Personal Room, metadata/trackers, achievements, and the new shell/themes.
4. **Extensibility.** A Python package (`src/mangacrisp_app`) with separate library, bookshelf, viewer, page-provider, backup, archive, and platform modules. M3a will choose the shell toolkit (QML/Qt Quick, QWidgets with custom painting, or QWebEngine) without discarding the existing reader/library code.
5. **Cross-platform fit.** Windows, Linux, and macOS packaging exists; this Windows host can execute the Windows/Linux-side code and offscreen smoke test, but cannot validate macOS or real Linux display/GPU behavior.
6. **Development effort.** Reuse the upstream reader/library/PDF implementation rather than rebuilding it. Add the new shell, theme engine, assets, TTS, novel engine, PDF Studio, voice management, and room in later milestones.

## Consequences

- The upstream QWidgets application remains the working reader/library/PDF baseline until M3b replaces or extends the shell. Existing content and behavior must keep working.
- Preserve `LICENSE`, `THIRD_PARTY_NOTICES.md`, and `demo/ATTRIBUTION.md`; never remove copyright notices. LGPL components must remain dynamically linked/relinkable with source/offer obligations. PyInstaller's GPL-2.0 bootloader exception must be included correctly. Demo art remains CC BY 4.0, not MIT.
- New assets must be CC0/public domain or OFL-1.1 fonts, downloaded from the allowed sources, hashed, and recorded in `ASSET_PROVENANCE.md`. No CDN fonts at runtime. No AI-generated, ripped, or real-character art.
- User-imported files remain user-owned; no copyrighted content is bundled; extension/source use requires consent and a takedown path.
- No feature is marked complete without a run. Tests must pass or failures must be reported honestly.
- Git rule: branch `yomisenpai/foundation`, commit per task, no force-push, no destructive action without approval.

## Superseded or ambiguous instructions

- `CLAUDE.md` is an older pre-Phase-2 assessment note. Its "first task is PROJECT_STATUS" and "do not install dependencies" constraints are superseded by the Phase 2 M0 acceptance criteria for this milestone. This ADR and the Phase 2 brief control.
- The specified `docs/design/prototype.html` was absent. The real prototype is `Downloads/prototype.html` (46,668 bytes; title "Yomisenpai — UI/UX prototype"); `Downloads/Yomisenpai-Prototype/prototype.html` is 0 bytes. M0 copied the real prototype to `docs/design/prototype.html` (SHA-256 `3b9e4211e52947cb69b92482394cf0e4281f2332db222568c764f1d1d2392dde`) as a stable reference. The empty file is not used.

## Verification

- `git status` clean on `yomisenpai/foundation` after the merge.
- `LICENSE`, `THIRD_PARTY_NOTICES.md`, and `demo/ATTRIBUTION.md` are tracked.
- M0 commands, test counts, and app-launch results are reported in the milestone report after the test run.

## Follow-ups

- **M1 assets:** fetch fonts and a small CC0 set, add `tools/verify_assets.py`, update `ASSET_PROVENANCE.md`, `THIRD_PARTY_LICENSES.md`, and `SBOM.md`; reject unverifiable assets.
- **M2 themes:** six immersive themes, four standard themes, validated JSON schema, clamping, unit tests.
- **M3a:** UI-toolkit architecture proposal; stop for owner approval.
- **M3b:** app shell only after approval.
