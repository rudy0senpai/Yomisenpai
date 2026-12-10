<p align="center">
  <img src="assets/branding/ICON.png" alt="Yomisenpai icon" width="160">
</p>

<h1 align="center">Yomisenpai</h1>

<p align="center">
  An anime-inspired desktop reading environment for manga, novels, PDFs and, eventually, expressive narration.
</p>

<p align="center">
  <b>Status:</b> early development, not released yet &nbsp;|&nbsp; <b>Platforms:</b> Windows (verified), Linux (planned) &nbsp;|&nbsp; <b>By:</b> Rudy0senpai
</p>

---

## What is Yomisenpai?

Yomisenpai aims to be more than another reader. It is meant to be one calm, offline-first place to organize your own digital library, read comfortably, and listen to your stories, wrapped in a dark, midnight-purple look that stays out of the way of the page.

Reading always comes first. Atmosphere, sound and visual effects are optional and can be turned off.

## Current state

Yomisenpai is built on top of the open-source [MangaCrisp](https://github.com/jydie5/MangaCrisp) reader (MIT License). What works today comes mostly from that foundation, plus the Yomisenpai additions listed below.

**Reading and library (inherited from the foundation)**
- Comic and manga reading from CBZ, CBR, ZIP, RAR, 7z / CB7 archives and image folders
- PDF reading
- A local library with reading-progress records and backup/restore
- Optional AI image upscaling (Real-CUGAN via Vulkan; needs a compatible GPU)

**Added by Yomisenpai so far**
- New identity: name, official icon, and a Credits & Licenses screen
- Ten data-driven themes (six immersive, four standard), validated JSON with safe import and export
- Bundled local fonts (Cormorant Garamond and Outfit) that work offline
- Interface sounds and optional ambient audio, off by default, with volume and mute controls
- Optional paper and wood textures, off by default
- Privacy by default: no telemetry and no automatic update checks

## Planned (not implemented yet)

These are goals, not features you can use today:

- Novel, light novel and EPUB reading
- PDF Studio: annotation, page organization and editing
- Narration Studio: text-to-speech with scene-aware delivery, configurable narrator voices and optional character voices
- The "Grand Library" and reading-sanctuary environments from the design prototype
- Optional character companion
- Reading statistics, goals and recommendations
- Linux packages

The design target is the interactive prototype in [`docs/design/prototype.html`](docs/design/prototype.html). It is a visual reference, not the application.

## Getting started (from source)

Requirements: Python 3.13 and [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/rudy0senpai/Yomisenpai.git
cd Yomisenpai
uv sync --python 3.13 --extra dev
uv run yomisenpai
```

Run the tests:

```bash
uv run pytest -q
```

### Build for Windows

```bash
uv run python scripts/build_windows_app.py
```

The result is `dist/Yomisenpai/Yomisenpai.exe`, built as a folder (onedir) so that the Qt libraries stay replaceable. The build downloads some third-party pieces at build time (such as the Vulkan SDK, 7-Zip and the Real-CUGAN engine), so it needs an internet connection and Git.

Linux build scripts exist but have not been verified yet.

## Your files, your library

Yomisenpai reads files you already own. It does not include, sell or distribute manga, novels or other copyrighted works, and it does not ship with piracy sources. See [`CONTENT_SOURCE_POLICY.md`](CONTENT_SOURCE_POLICY.md). Your original files are never modified; reading progress is stored separately.

## Project layout

| Path | Contents |
|---|---|
| `src/mangacrisp_app/` | Application code (the internal package name is kept from the foundation for now) |
| `assets/` | Branding, fonts, themes, sounds and textures, each with recorded provenance |
| `docs/design/` | The visual prototype |
| `docs/decisions/` | Architecture decision records |
| `docs/audit/` | License evidence for shipped assets |
| `docs/upstream/` | The original MangaCrisp documentation, unchanged |
| `scripts/` | Build and packaging scripts |
| `test/`, `tests/` | Automated tests |

## Licenses and credits

- **Yomisenpai's own license has not been chosen yet.** Until it is, the Yomisenpai-specific changes are all rights reserved.
- Yomisenpai is built on **MangaCrisp** (MIT License), Copyright (c) 2026 MangaCrisp contributors. The upstream license text is in [`LICENSE`](LICENSE).
- Qt and PySide6 are used under the LGPL-3.0; 7-Zip and other bundled components carry their own licenses. See [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md) and [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).
- Fonts (Cormorant Garamond, Outfit) are under the SIL Open Font License 1.1.
- Sounds and textures come from CC0 sources. Every file is listed with its source in [`ASSET_PROVENANCE.md`](ASSET_PROVENANCE.md) and [`docs/audit/ASSET_LICENSE_EVIDENCE.md`](docs/audit/ASSET_LICENSE_EVIDENCE.md).
- The Yomisenpai icon is artwork supplied by the project owner.
- The same information is available inside the app under **About > Credits & Licenses**.

Full dependency and risk documentation: [`LICENSE_AUDIT.md`](LICENSE_AUDIT.md), [`SBOM.md`](SBOM.md), [`COMMERCIAL_RISK_REPORT.md`](COMMERCIAL_RISK_REPORT.md).

## Status of this repository

This is a private, in-progress project. Things change often, and the architecture decisions in `docs/decisions/` are not all final.
