# Linux Manual Checklist — Manjaro / CachyOS (x86_64)

**Scope:** Manual verification of the Linux x86_64 one-folder build on Manjaro/CachyOS. The build script is `scripts/build_linux_app.py`; the CI reference is `.github/workflows/linux-ci.yml`. The workflow uses Ubuntu 24.04; this checklist translates the package dependencies to Arch-based Manjaro/CachyOS and records the build/smoke commands and expected output.

## 1. CI coverage

Only `.github/workflows/linux-ci.yml` runs on Linux. It has two jobs:

- **`test` — “Test Ubuntu source”**, `runs-on: ubuntu-24.04`. Installs Python 3.13, uv 0.11.15, Qt/X11 runtime libraries and `7zip`/`xvfb`; runs `uv sync --extra dev`, then `uv run ruff check ...`, `uv run python -m compileall -q src scripts test`, `uv run pytest -q`, and `uv run python -m mangacrisp_app.main --smoke-test`.
- **`package` — “Build Ubuntu package”**, `runs-on: ubuntu-24.04`. Installs Python 3.13, uv 0.11.15, Qt runtime libraries; runs `uv sync --extra dev --extra app`, `uv run python scripts/build_linux_app.py`, then `sha256sum MangaCrisp-*-linux-x86_64.tar.gz | tee SHA256SUMS.txt`, and uploads the archive/checksum artifact.

No other workflow covers Linux: `macos-ci.yml` runs on `macos-14`, and `windows-preview.yml` runs on `windows-latest`. The workflow is Ubuntu 24.04; Manjaro/CachyOS are Arch-based, so the package names below are the Arch equivalents. The build script uses the system Vulkan loader and libgomp; it does not need a Vulkan SDK.

## 2. Dependencies

| Component | Ubuntu CI package | Manjaro/CachyOS package | Notes |
| --- | --- | --- | --- |
| Python 3.13 | `python3.13` via `actions/setup-python` | `python313` if available; otherwise use the `uv`-managed 3.13 environment from `uv sync` | The build script does not pin a Python version; the CI pins 3.13. Use the project environment rather than an arbitrary system interpreter. |
| uv | `uv` 0.11.15 (CI pins it) | `uv` (install the pinned 0.11.15 if reproducibility matters) | `uv sync --extra dev --extra app` installs the Python runtime dependencies. |
| Qt/OpenGL/X11 runtime | `libegl1 libgl1 libxkbcommon0 libfontconfig1 libdbus-1-3 libxcb-cursor0 libxtst6 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-shape0 libxcb-xinerama0 libxcb-xkb1 libxkbcommon-x11-0` | `libegl libgl libxkbcommon fontconfig dbus libxcb-cursor libxtst libxcb-icccm libxcb-image libxcb-keysyms libxcb-randr libxcb-render-util libxcb-shape libxcb-xinerama libxcb-xkb libxkbcommon-x11` | Qt and the platform windows/xkb plugins need these runtime libraries. |
| Vulkan/GL | `libvulkan1 mesa-vulkan-drivers` (skip Mesa drivers with NVIDIA) | `vulkan-loader mesa` (skip Mesa Vulkan with NVIDIA) | The Real-CUGAN engine uses the system Vulkan loader; `mesa` provides the open-source Vulkan/OpenGL drivers. |
| libgomp / libstdc++ | `libgomp1` | `gcc-libs` | The engine uses libgomp/libstdc++ from the OS; the Linux notices record this. |
| 7-Zip | `7zip` | `7zip` | The pinned `7zz` backend is downloaded/verified by the build for RAR/CBR fallback. |
| xvfb / headless | `xvfb` | `xvfb` | Used by the CI offscreen smoke tests; not required for a real desktop session. |
| Build tools | Git/curl/unzip/tar as needed by the pinned downloads | Same | The build downloads and SHA-256-verifies the pinned 7-Zip/Real-CUGAN archives; the Qt LGPL text is fetched from the pinned URL. Network access is required for those pinned downloads. |
| Python packages | `uv sync --extra dev --extra app` | Same | PyInstaller, PySide6, Pillow, py7zr, pypdfium2, and the other runtime dependencies come from the project lockfile. |

The Linux build does not need a Vulkan SDK or a bundled Vulkan loader; the engine uses the system loader and libgomp. A Vulkan GPU/driver is needed for AI enhancement; without one, pages are shown at original quality.

## 3. Build commands

From the repository root, for the release build:

```bash
uv sync --extra dev --extra app
uv run python scripts/build_linux_app.py
```

The build script defaults to including the pinned 7-Zip backend, the Real-CUGAN engine/models, and the `.tar.gz` archive. Its options are:

- `--skip-smoke-test`: build without launching the packaged smoke test.
- `--without-archive-tool`: omit the pinned 7-Zip backend.
- `--without-engine`: omit Real-CUGAN from a diagnostic build.
- `--no-archive`: build the one-folder app without creating the `.tar.gz` archive.

Expected final output on success:

```text
built: <repo>/dist/MangaCrisp
archive: <repo>/dist/MangaCrisp-<version>-linux-x86_64.tar.gz
```

Exit 0. A non-zero exit, missing `dist/MangaCrisp/MangaCrisp`, or a failed smoke test is a build failure; do not treat it as successful.

Checksum the archive as the CI `package` job does:

```bash
cd dist
sha256sum MangaCrisp-*-linux-x86_64.tar.gz | tee SHA256SUMS.txt
```

Expected: a SHA-256 line for the archive and `SHA256SUMS.txt` containing the same hash.

## 4. Smoke-test commands

**Source smoke** (the CI `test` job):

```bash
uv run python -m mangacrisp_app.main --smoke-test
```

Expected: exit 0 and no traceback. The command opens an isolated bookshelf and exits.

**Packaged smoke** (the build script runs this automatically; repeat manually):

```bash
QT_QPA_PLATFORM=offscreen MANGACRISP_LANGUAGE=en \
HOME="$(mktemp -d)" XDG_DATA_HOME="$HOME/data" XDG_CACHE_HOME="$HOME/cache" \
./dist/MangaCrisp/MangaCrisp --smoke-test
```

Expected: exit 0 and no traceback. The build script uses the same isolated `HOME`/`XDG_DATA_HOME`/`XDG_CACHE_HOME` and `QT_QPA_PLATFORM=offscreen` environment, with a 60-second timeout. The smoke test does not require a display; a real desktop launch is a separate manual check.

**Build-script smoke behavior:** `scripts/build_linux_app.py` runs `smoke_test(DIST_EXECUTABLE)` unless `--skip-smoke-test` is passed; the smoke test uses a temporary `HOME`, `XDG_DATA_HOME`, and `XDG_CACHE_HOME`, `MANGACRISP_LANGUAGE=en`, and `QT_QPA_PLATFORM=offscreen`. A non-zero exit stops the build.

## 5. Install/launch and data locations

From an extracted release archive:

```bash
tar xf MangaCrisp-*-linux-x86_64.tar.gz
MangaCrisp/install.sh
```

Expected: the app is copied to `~/.local/opt/MangaCrisp`, a desktop entry is installed, and the `mangacrisp` command is linked into `~/.local/bin`. You can also run the executable directly from the extracted folder, but Wayland screen-capture permissions are tied to the installed desktop entry. Run `~/.local/opt/MangaCrisp/uninstall.sh` to remove it; library and settings are kept.

Data locations:

| Purpose | Location |
| --- | --- |
| Settings and library data | `$XDG_DATA_HOME/MangaCrisp` (default `~/.local/share/MangaCrisp`) |
| AI cache | `$XDG_CACHE_HOME/MangaCrisp` (default `~/.cache/MangaCrisp`) |
| Default library | `~/MangaCrisp Library` |

The packaged smoke test uses isolated `HOME`/`XDG_*` directories so it does not touch the user's real data.

## 6. Expected output / result summary

- Build: exit 0; final `built:` and `archive:` lines; `dist/MangaCrisp/MangaCrisp` exists; the archive exists.
- Checksum: `SHA256SUMS.txt` contains the archive hash.
- Source smoke: exit 0; no traceback.
- Packaged smoke: exit 0; no traceback; no required stdout.
- Install/launch: desktop entry/command present; app opens; data under the XDG paths.

Record the build hash, date, tester, Manjaro/CachyOS kernel/desktop, display server (Wayland/X11), and GPU/Vulkan status. Any non-zero exit or missing expected artifact is Fail; a blocked GPU/Vulkan item is not a Pass.