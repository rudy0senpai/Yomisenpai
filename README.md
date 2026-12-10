# Yomisenpai

Built on MangaCrisp (MIT License). The upstream MIT text is in
[LICENSE-MangaCrisp.txt](LICENSE-MangaCrisp.txt).

Yomisenpai is a desktop manga and comic reader for Windows, macOS, and Linux.
It opens PDF, CBZ, CBR, ZIP, RAR, 7z, image folders, and individual images. It
provides a bookshelf, two-page reading, bookmarks, reading status, search, page
overview, zoom/pan, and optional Real-CUGAN AI upscaling. Manual sequential
screen capture and a single-page reader layout are included on supported
platforms.

## Current state

- Version: `0.1.0.dev0` (placeholder; the owner will confirm).
- Yomisenpai is a hard fork of MangaCrisp. Upstream merges are stopped; only
  security fixes are cherry-picked.
- Windows one-folder builds are produced by the project build script and smoke
  tested. They are not a stable release, installer, or public download.
- The application uses the import package `mangacrisp_app` while the Python
  distribution, console script, and build metadata use `yomisenpai`.
- Upstream README and installation documents were archived without edits under
  [docs/upstream/](docs/upstream/).

## Run from source

Requirements: Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```powershell
git clone <this-fork-repository> Yomisenpai
Set-Location Yomisenpai
uv sync --extra app --extra dev
uv run yomisenpai --bookshelf
```

Run the tests with:

```powershell
uv run pytest
```

## Build for Windows

Build on Windows x64. The build fetches pinned build tools and the optional
Real-CUGAN engine, then runs the packaged smoke test:

```powershell
uv sync --extra app --extra dev
uv run python scripts/build_windows_app.py
```

The application is written to `dist/Yomisenpai/Yomisenpai.exe`. Keep the entire
`dist/Yomisenpai` folder together; copying only the executable is not supported.
The build output includes
`dist/Yomisenpai/_internal/yomisenpai-0.1.0.dev0.dist-info` and an EXE version
resource showing product version `0.1.0.dev0`.

## Data locations

- Settings and database: `%APPDATA%\Yomisenpai`
- AI, PDF, and display cache: `%LOCALAPPDATA%\Yomisenpai`
- Default library: `%USERPROFILE%\Yomisenpai Library`

Legacy `MangaCrisp` and `RAIV` locations are migrated on first launch when the
user has not chosen a custom library.

## License

Code: MIT, see [LICENSE](LICENSE). Built on MangaCrisp (MIT License); the
upstream text is in [LICENSE-MangaCrisp.txt](LICENSE-MangaCrisp.txt). Bundled
Real-CUGAN and third-party dependencies have their own notices in the build's
`licenses/` directory and in `THIRD_PARTY_NOTICES.md`.

License TODO: the owner must confirm the fork's release license and the final
third-party notice set before publishing. This README does not replace that
confirmation.