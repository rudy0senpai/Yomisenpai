"""Generate Yomisenpai icon variants from the owner-supplied master.

The master is assets/branding/ICON.png. This tool never edits the master and
never crops or stretches it; every variant is a resized copy that preserves
the original alpha channel.
"""
from __future__ import annotations

import argparse
import hashlib
import struct
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
MASTER = ROOT / "assets" / "branding" / "ICON.png"
ICON_DIR = ROOT / "assets" / "branding" / "icons"
WINDOWS_ICO = ROOT / "assets" / "branding" / "Yomisenpai.ico"

PNG_SIZES = (16, 24, 32, 48, 64, 128, 256, 512, 1024)
ICO_SIZES = (16, 24, 32, 48, 64, 128, 256)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def ico_sizes(path: Path) -> tuple[int, ...]:
    """Return the dimensions stored in an ICO directory, without decoding images."""
    data = path.read_bytes()
    if len(data) < 6:
        raise ValueError(f"Truncated ICO file: {path}")
    reserved, image_type = struct.unpack("<HH", data[:4])
    if (reserved, image_type) != (0, 1):
        raise ValueError(f"Not a valid ICO file: {path}")
    count = struct.unpack("<H", data[4:6])[0]
    sizes: list[int] = []
    offset = 6
    for _ in range(count):
        if offset + 16 > len(data):
            raise ValueError(f"Truncated ICO directory: {path}")
        width, height = data[offset], data[offset + 1]
        # ICO stores 0 for 256x256.
        sizes.append(256 if width == 0 else width)
        offset += 16
    return tuple(sizes)


def generate() -> int:
    if not MASTER.is_file():
        print(f"Missing master icon: {MASTER}", file=sys.stderr)
        return 1
    ICON_DIR.mkdir(parents=True, exist_ok=True)
    with Image.open(MASTER) as source:
        source.load()
        if source.mode != "RGBA":
            source = source.convert("RGBA")
        for size in PNG_SIZES:
            target = ICON_DIR / f"{size}.png"
            resized = source.resize((size, size), Image.Resampling.LANCZOS)
            resized.save(target, "PNG", optimize=True)
        with Image.open(MASTER) as ico_source:
            ico_source.load()
            if ico_source.mode != "RGBA":
                ico_source = ico_source.convert("RGBA")
            ico_source.save(WINDOWS_ICO, format="ICO", sizes=[(size, size) for size in ICO_SIZES])

    print(f"master: {MASTER} ({MASTER.stat().st_size} bytes, sha256 {sha256(MASTER)})")
    for size in PNG_SIZES:
        path = ICON_DIR / f"{size}.png"
        with Image.open(path) as icon:
            print(f"png {size:4d}: {icon.size[0]}x{icon.size[1]} mode={icon.mode} sha256={sha256(path)}")
    print(f"ico: {WINDOWS_ICO} ({WINDOWS_ICO.stat().st_size} bytes, sizes={ico_sizes(WINDOWS_ICO)})")
    return 0


def verify() -> int:
    errors: list[str] = []
    if not MASTER.is_file():
        errors.append(f"missing master {MASTER}")
    for size in PNG_SIZES:
        path = ICON_DIR / f"{size}.png"
        if not path.is_file():
            errors.append(f"missing {path}")
            continue
        with Image.open(path) as icon:
            if icon.size != (size, size):
                errors.append(f"{path.name}: expected {(size, size)}, got {icon.size}")
            if icon.mode != "RGBA":
                errors.append(f"{path.name}: expected RGBA, got {icon.mode}")
            alpha = icon.getchannel("A")
            if alpha.getextrema() != (0, 255):
                # A fully opaque icon is allowed, but the master has alpha.
                # Flag only if every pixel is opaque, to catch accidental flattening.
                if alpha.getextrema() == (255, 255):
                    errors.append(f"{path.name}: alpha was flattened to opaque")
    if not WINDOWS_ICO.is_file():
        errors.append(f"missing {WINDOWS_ICO}")
    else:
        try:
            sizes = ico_sizes(WINDOWS_ICO)
            missing = [size for size in ICO_SIZES if size not in sizes]
            if missing:
                errors.append(f"ICO missing sizes: {missing}")
        except Exception as exc:
            errors.append(f"ICO verification failed: {exc}")
    if errors:
        for error in errors:
            print(f"FAIL {error}", file=sys.stderr)
        return 1
    print("icon verification: PASS")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verify", action="store_true", help="verify generated variants without regenerating")
    args = parser.parse_args()
    return verify() if args.verify else generate()


if __name__ == "__main__":
    raise SystemExit(main())
