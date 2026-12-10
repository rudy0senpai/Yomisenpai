from __future__ import annotations

import argparse
import importlib.metadata
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from build_realcugan_windows import ensure_built_realcugan
from fetch_7zip_windows import ensure_7zip, write_provenance
from PIL import Image

ROOT_DIR = Path(__file__).resolve().parents[1]
ENTRYPOINT = ROOT_DIR / "src" / "mangacrisp_app" / "main.py"
APP_ICON_SOURCE = ROOT_DIR / "assets" / "branding" / "ICON.png"
BUILD_DIR = ROOT_DIR / "build" / "windows"
APP_ICON = BUILD_DIR / "Yomisenpai.ico"
LICENSES_DIR = BUILD_DIR / "licenses"
DIST_APP = ROOT_DIR / "dist" / "Yomisenpai"
DIST_EXE = DIST_APP / "Yomisenpai.exe"
RUNTIME_DISTRIBUTIONS = (
    "PyInstaller",
    "setuptools",
    "packaging",
    "PySide6",
    "shiboken6",
    "Pillow",
    "py7zr",
    "backports-zstd",
    "brotli",
    "inflate64",
    "multivolumefile",
    "psutil",
    "pybcj",
    "pycryptodomex",
    "pyppmd",
    "texttable",
    "rarfile",
    "pypdfium2",
)


def resolve_git() -> str:
    """Return the git executable, preferring PATH, GIT_EXE, then Git installs."""
    found = shutil.which("git")
    if found:
        return found
    git_exe = os.environ.get("GIT_EXE")
    if git_exe:
        return git_exe
    for candidate in (
        r"C:\Program Files\Git\bin\git.exe",
        r"C:\Program Files\Git\cmd\git.exe",
    ):
        if Path(candidate).is_file():
            return candidate
    raise RuntimeError("git executable not found; install Git or set GIT_EXE")


def build_app_icon() -> Path:
    if not APP_ICON_SOURCE.is_file():
        raise RuntimeError(f"app icon source was not found: {APP_ICON_SOURCE}")
    BUILD_DIR.mkdir(parents=True, exist_ok=True)
    with Image.open(APP_ICON_SOURCE) as image:
        image.save(
            APP_ICON,
            format="ICO",
            sizes=[(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)],
        )
    return APP_ICON


def copy_distribution_licenses(destination: Path) -> int:
    copied = 0
    for package_name in RUNTIME_DISTRIBUTIONS:
        distribution = importlib.metadata.distribution(package_name)
        sources = []
        for relative_path in distribution.files or []:
            path_text = str(relative_path).lower()
            if not any(term in path_text for term in ("license", "copying", "notice")):
                continue
            source = Path(distribution.locate_file(relative_path))
            if source.is_file():
                sources.append(source)
        if not sources:
            raise RuntimeError(
                f"no license file found for runtime dependency: {package_name}"
            )
        for index, source in enumerate(sources, start=1):
            suffix = "" if len(sources) == 1 else f"-{index}"
            filename = (
                f"Python-{package_name}-{distribution.version}{suffix}-{source.name}"
            )
            shutil.copy2(source, destination / filename)
            copied += 1
    return copied


def copy_python_license(destination: Path) -> Path:
    candidates = (
        Path(sys.base_prefix) / "LICENSE.txt",
        Path(sys.base_prefix) / "LICENSE",
        Path(sys.base_prefix) / "Doc" / "license.rst",
    )
    source = next((path for path in candidates if path.is_file()), None)
    if source is None:
        raise RuntimeError(
            f"Python runtime license was not found under {sys.base_prefix}"
        )
    target = destination / f"Python-{platform.python_version()}-{source.name}"
    shutil.copy2(source, target)
    return target


def write_qt_source_notice(destination: Path) -> None:
    pyside_version = importlib.metadata.version("PySide6")
    (destination / "Qt-PySide6-source-and-relinking.txt").write_text(
        "Yomisenpai uses PySide6 and Qt under the LGPL v3 option.\n\n"
        f"Bundled PySide6 version: {pyside_version}\n"
        f"PySide6 source: https://github.com/qtproject/pyside-pyside-setup/tree/v{pyside_version}\n"
        f"Qt source: https://github.com/qt/qtbase/tree/v{pyside_version}\n"
        "Upstream application source (license provenance): https://github.com/jydie5/MangaCrisp\n\n"
        "The dynamically linked Qt libraries are stored under:\n"
        "Yomisenpai/_internal/PySide6/Qt/\n\n"
        "Compatible Qt/PySide6 DLLs may be replaced for relinking. If a future "
        "release is code-signed, replacing DLLs invalidates that signature.\n",
        encoding="utf-8",
    )



def copy_asset_credits(licenses_dir: Path) -> None:
    for source, name in (
        (ROOT_DIR / "demo" / "ATTRIBUTION.md", "DEMO_ATTRIBUTION.md"),
        (ROOT_DIR / "docs" / "audit" / "ASSET_LICENSE_EVIDENCE.md", "ASSET_LICENSE_EVIDENCE.md"),
        (ROOT_DIR / "ASSET_PROVENANCE.md", "ASSET_PROVENANCE.md"),
    ):
        if source.is_file():
            shutil.copy2(source, licenses_dir / name)

def prepare_license_files(
    archive_tool_dir: Path | None,
    engine_dir: Path | None,
) -> Path:
    shutil.rmtree(LICENSES_DIR, ignore_errors=True)
    LICENSES_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ROOT_DIR / "LICENSE", LICENSES_DIR / "LICENSE-MangaCrisp.txt")
    shutil.copy2(
        ROOT_DIR / "THIRD_PARTY_NOTICES.md",
        LICENSES_DIR / "THIRD_PARTY_NOTICES.md",
    )
    copy_distribution_licenses(LICENSES_DIR)
    copy_asset_credits(LICENSES_DIR)
    copy_python_license(LICENSES_DIR)
    write_qt_source_notice(LICENSES_DIR)
    if archive_tool_dir is not None:
        shutil.copy2(
            archive_tool_dir / "License.txt",
            LICENSES_DIR / "7-Zip-License.txt",
        )
        shutil.copy2(
            archive_tool_dir / "readme.txt",
            LICENSES_DIR / "7-Zip-readme.txt",
        )
        write_provenance(LICENSES_DIR, archive_tool_dir)
    if engine_dir is not None:
        shutil.copy2(
            engine_dir / "realcugan-provenance.json",
            LICENSES_DIR / "realcugan-provenance.json",
        )
        for source in sorted((engine_dir / "licenses").iterdir()):
            if source.is_file():
                shutil.copy2(source, LICENSES_DIR / source.name)
    archive_summary = (
        "The pinned 7-Zip command-line backend is bundled for RAR/CBR fallback extraction. "
        if archive_tool_dir is not None
        else "The 7-Zip archive backend is omitted from this diagnostic build. "
    )
    engine_summary = (
        "The pinned Zig-built Real-CUGAN engine, model files, provenance, "
        "and notices are bundled without a Microsoft VC/OpenMP runtime DLL.\n"
        if engine_dir is not None
        else "Real-CUGAN is omitted from this diagnostic build.\n"
    )

    (LICENSES_DIR / "README.txt").write_text(
        "Yomisenpai third-party notices for the Windows one-folder build.\n\n"
        "Keep every file in this directory with redistributed builds.\n"
        f"{archive_summary}{engine_summary}",
        encoding="utf-8",
    )
    return LICENSES_DIR


def copy_public_files(
    licenses_dir: Path,
    archive_tool_dir: Path | None,
    engine_dir: Path | None,
) -> None:
    shutil.copytree(licenses_dir, DIST_APP / "licenses")
    if archive_tool_dir is not None:
        shutil.copytree(archive_tool_dir, DIST_APP / "tools" / "7zip")
    if engine_dir is not None:
        shutil.copytree(
            engine_dir,
            DIST_APP / "_internal" / "engines" / "realcugan-ncnn-vulkan",
        )
    for filename in (
        "LICENSE",
        "THIRD_PARTY_NOTICES.md",
        "INSTALL.windows.md",
        "INSTALL.windows.ja.md",
    ):
        source = ROOT_DIR / filename
        if source.is_file():
            shutil.copy2(source, DIST_APP / filename)


def write_windows_version_file(version: str) -> Path:
    """Write a PyInstaller version resource with the Yomisenpai identity."""
    match = re.match(r"(\d+)\.(\d+)\.(\d+)", version)
    if match is None:
        raise ValueError(f"unsupported app version for version resource: {version!r}")
    file_version = tuple(int(part) for part in match.groups()) + (0,)
    numeric_version = ".".join(str(part) for part in file_version[:3])
    display_version = (
        version
        if re.fullmatch(r"\d+\.\d+\.\d+(?:[.-][0-9A-Za-z]+)?", version)
        else numeric_version
    )
    path = BUILD_DIR / "Yomisenpai.version.txt"
    path.write_text(
        "VSVersionInfo(\n"
        "  ffi=FixedFileInfo(\n"
        f"    filevers={file_version!r},\n"
        f"    prodvers={file_version!r},\n"
        "    mask=0x3f,\n"
        "    flags=0x0,\n"
        "    OS=0x40004,\n"
        "    fileType=0x1,\n"
        "    subtype=0x0,\n"
        "    date=(0, 0)\n"
        "  ),\n"
        "  kids=[\n"
        "    StringFileInfo([\n"
        "      StringTable('040904B0', [\n"
        "        StringStruct('CompanyName', 'Yomisenpai'),\n"
        "        StringStruct('FileDescription', 'Yomisenpai manga and comic reader'),\n"
        f"        StringStruct('FileVersion', '{numeric_version}.0'),\n"
        "        StringStruct('InternalName', 'Yomisenpai'),\n"
        "        StringStruct('OriginalFilename', 'Yomisenpai.exe'),\n"
        "        StringStruct('ProductName', 'Yomisenpai'),\n"
        f"        StringStruct('ProductVersion', '{display_version}'),\n"
        "        StringStruct('LegalCopyright', 'Copyright (c) 2026 Yomisenpai contributors'),\n"
        "      ])\n"
        "    ]),\n"
        "    VarFileInfo([VarStruct('Translation', [1033, 1200])])\n"
        "  ]\n"
        ")\n",
        encoding="utf-8",
    )
    return path


def yomisenpai_metadata_payload(version: str) -> Path:
    """Copy distribution metadata without local editable-install paths."""
    source = (
        Path(importlib.metadata.distribution("yomisenpai").locate_file(""))
        / f"yomisenpai-{version}.dist-info"
    )
    destination = BUILD_DIR / "yomisenpai-dist-info"
    shutil.rmtree(destination, ignore_errors=True)
    shutil.copytree(
        source,
        destination,
        ignore=shutil.ignore_patterns("direct_url.json", "RECORD"),
    )
    return destination


def smoke_test(executable: Path) -> None:
    with TemporaryDirectory(prefix="yomisenpai-windows-build-") as temporary:
        temporary_path = Path(temporary)
        environment = os.environ.copy()
        environment.update(
            {
                "APPDATA": str(temporary_path / "AppData" / "Roaming"),
                "LOCALAPPDATA": str(temporary_path / "AppData" / "Local"),
                "MANGACRISP_LANGUAGE": "en",
                "QT_QPA_PLATFORM": "offscreen",
                "USERPROFILE": str(temporary_path),
            }
        )
        subprocess.run(
            [str(executable), "--smoke-test"],
            cwd=DIST_APP,
            env=environment,
            check=True,
            timeout=30,
        )


def pyinstaller_environment() -> dict[str, str]:
    environment = os.environ.copy()
    for key in (
        "PYTHONHOME",
        "PYTHONPATH",
        "QT_PLUGIN_PATH",
        "QT_QPA_PLATFORM_PLUGIN_PATH",
    ):
        environment.pop(key, None)
    system_root = Path(environment.get("SystemRoot", r"C:\Windows"))
    # Qt uses the Windows ICU DLL. Unrelated tools on PATH may supply an ICU
    # with incompatible exports that PyInstaller would otherwise bundle.
    paths = (
        system_root / "System32",
        system_root,
        Path(sys.executable).resolve().parent,
        Path(sys.base_prefix),
        Path(sys.base_prefix) / "DLLs",
    )
    environment["PATH"] = os.pathsep.join(dict.fromkeys(str(path) for path in paths))
    return environment


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build the Windows x64 Yomisenpai one-folder application."
    )
    parser.add_argument(
        "--skip-smoke-test",
        action="store_true",
        help="build without launching the isolated packaged-app smoke test",
    )
    parser.add_argument(
        "--without-archive-tool",
        action="store_true",
        help="omit the pinned 7-Zip RAR/CBR backend (audit will reject the baseline)",
    )
    parser.add_argument(
        "--without-engine",
        action="store_true",
        help="omit Real-CUGAN from a diagnostic build (release audit will reject it)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if platform.system() != "Windows":
        raise SystemExit("Windows one-folder builds must run on Windows.")
    if platform.machine().lower() not in {"amd64", "x86_64"}:
        raise SystemExit(f"Windows x64 is required, found: {platform.machine()}")
    if not ENTRYPOINT.is_file():
        raise SystemExit(f"missing entrypoint: {ENTRYPOINT}")

    shutil.rmtree(BUILD_DIR / "pyinstaller", ignore_errors=True)
    shutil.rmtree(LICENSES_DIR, ignore_errors=True)
    APP_ICON.unlink(missing_ok=True)
    (BUILD_DIR / "Yomisenpai.spec").unlink(missing_ok=True)
    shutil.rmtree(DIST_APP, ignore_errors=True)
    app_icon = build_app_icon()
    yomisenpai_version = importlib.metadata.version("yomisenpai")
    yomisenpai_metadata = yomisenpai_metadata_payload(yomisenpai_version)
    version_file = write_windows_version_file(yomisenpai_version)
    archive_tool_dir = (
        None
        if args.without_archive_tool
        else ensure_7zip(ROOT_DIR / "build" / "vendor")
    )
    engine_dir = None if args.without_engine else ensure_built_realcugan()
    licenses_dir = prepare_license_files(archive_tool_dir, engine_dir)
    command = [
        sys.executable,
        "-m",
        "PyInstaller",
        "--noconfirm",
        "--clean",
        "--windowed",
        "--onedir",
        "--noupx",
        "--name",
        "Yomisenpai",
        "--icon",
        str(app_icon),
        "--version-file",
        str(version_file),
        "--paths",
        str(ROOT_DIR / "src"),
        "--distpath",
        str(ROOT_DIR / "dist"),
        "--workpath",
        str(BUILD_DIR / "pyinstaller"),
        "--specpath",
        str(BUILD_DIR),
        "--hidden-import",
        "mangacrisp_app.bookshelf",
        "--collect-data",
        "mangacrisp_app",
        "--collect-all",
        "PySide6.QtMultimedia",
        "--add-data",
        f"{ROOT_DIR / 'assets/branding'};assets/branding",
        "--add-data",
        f"{ROOT_DIR / 'assets/fonts'};assets/fonts",
        "--add-data",
        f"{ROOT_DIR / 'assets/audio'};assets/audio",
        "--add-data",
        f"{ROOT_DIR / 'assets/themes'};assets/themes",
        "--add-data",
        f"{ROOT_DIR / 'assets/textures'};assets/textures",
        "--add-data",
        f"{yomisenpai_metadata};yomisenpai-{yomisenpai_version}.dist-info",
        "--hidden-import",
        "mangacrisp_app.library",
        "--hidden-import",
        "mangacrisp_app.page_provider",
        "--hidden-import",
        "mangacrisp_app.platform.windows",
        "--exclude-module",
        "numpy",
        "--exclude-module",
        "cv2",
        str(ENTRYPOINT),
    ]
    subprocess.run(command, cwd=ROOT_DIR, env=pyinstaller_environment(), check=True)
    if not DIST_EXE.is_file():
        raise SystemExit(f"build did not create {DIST_EXE}")
    # PyInstaller copies installed distribution metadata. Remove the old
    # mangacrisp metadata so the package ships only the yomisenpai identity.
    for stale in (DIST_APP / "_internal").glob("mangacrisp-*.dist-info"):
        shutil.rmtree(stale)
    copy_public_files(licenses_dir, archive_tool_dir, engine_dir)
    if not args.skip_smoke_test:
        smoke_test(DIST_EXE)
    print(f"built: {DIST_APP}")
    print(f"executable: {DIST_EXE}")


if __name__ == "__main__":
    main()
