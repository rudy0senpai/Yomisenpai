# Yomisenpai for Windows

Yomisenpai `0.1.0.dev0` is a Windows 10/11 x64 desktop manga and comic reader.
This document covers the current source build; it is not a public installer or
stable release.

## Run a built copy

Build the one-folder application with:

```powershell
uv sync --extra app --extra dev
uv run python scripts/build_windows_app.py
```

The executable is `dist/Yomisenpai/Yomisenpai.exe`. Keep the complete
`dist/Yomisenpai` folder together; copying only the executable will not work.
The build includes the application metadata at
`dist/Yomisenpai/_internal/yomisenpai-0.1.0.dev0.dist-info`.

Run the packaged smoke test with:

```powershell
dist\Yomisenpai\Yomisenpai.exe --smoke-test
```

The command should exit with code 0. The build script runs this smoke test by
default. There is no installer, file-association registration, or updater in
this build.

## Windows data locations

- Settings and database: `%APPDATA%\Yomisenpai`
- AI, PDF, and display cache: `%LOCALAPPDATA%\Yomisenpai`
- Default library: `%USERPROFILE%\Yomisenpai Library`

Removing a book removes Yomisenpai's managed copy, PDF render cache, and reading
state. It does not delete the source PDF, ZIP, RAR, or 7z archive.

## Build requirements

Build on Windows x64 with Python 3.11+ and uv. The build resolves pinned build
tools and the optional Real-CUGAN engine; keep network access available for that
step. The optional engine can be omitted with `--without-engine` for a diagnostic
build, but a release build should include it.

## Known limitations

- This is a development build, not a stable release.
- The executable is unsigned; Windows may show a security warning.
- Intel and AMD Vulkan validation for the optional Real-CUGAN engine remains
  pending. Original images are still readable when enhancement is unavailable.
- There is no installer, file association, or automatic update.