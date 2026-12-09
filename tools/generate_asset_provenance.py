"""Append the M1.5 asset provenance register to ASSET_PROVENANCE.md."""
from __future__ import annotations

import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROVENANCE = ROOT / "ASSET_PROVENANCE.md"
KENNEY_INTERFACE = "https://kenney.nl/assets/interface-sounds"
KENNEY_UI = "https://kenney.nl/assets/ui-audio"
CC0_URL = "https://creativecommons.org/publicdomain/zero/1.0/"
CC0_NAME = "CC0 1.0 Universal"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def row(
    path: Path,
    source: str,
    author: str,
    license_name: str,
    license_url: str,
    notes: str = "",
) -> str:
    relative = path.relative_to(ROOT).as_posix()
    return (
        f"| `{relative}` | {source} | {author} | {license_name} | {license_url} | "
        f"2026-12-09 | `{sha256(path)}` | {notes} |"
    )


rows: list[str] = []


def add(
    path: Path,
    source: str,
    author: str,
    license_name: str,
    license_url: str,
    notes: str = "",
) -> None:
    rows.append(row(path, source, author, license_name, license_url, notes))


master = ROOT / "assets/branding/ICON.png"
add(
    master,
    "Owner attachment, 2026-12-09 (no external URL)",
    "Owner-supplied Yomisenpai artwork",
    "Owner-approved for Yomisenpai; no external license stated",
    "n/a",
    "Branding master; preserve artwork, proportions, colors, alpha and composition.",
)
for size in (16, 24, 32, 48, 64, 128, 256, 512, 1024):
    add(
        ROOT / f"assets/branding/icons/{size}.png",
        "Generated from assets/branding/ICON.png by tools/generate_icons.py",
        "Yomisenpai (generated)",
        "Owner-approved for Yomisenpai",
        "n/a",
        f"Generated {size}x{size} PNG variant.",
    )
add(
    ROOT / "assets/branding/Yomisenpai.ico",
    "Generated from assets/branding/ICON.png by tools/generate_icons.py",
    "Yomisenpai (generated)",
    "Owner-approved for Yomisenpai",
    "n/a",
    "Windows ICO with 16, 24, 32, 48, 64, 128 and 256 sizes.",
)

font_specs = {
    "assets/fonts/CormorantGaramond-Variable.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/cormorantgaramond/CormorantGaramond%5Bwght%5D.ttf",
        "Christian Thalmann / The Cormorant Project Authors",
        "Variable font; OFL.txt included.",
    ),
    "assets/fonts/CormorantGaramond-Italic-Variable.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/cormorantgaramond/CormorantGaramond-Italic%5Bwght%5D.ttf",
        "Christian Thalmann / The Cormorant Project Authors",
        "Variable italic font; OFL.txt included.",
    ),
    "assets/fonts/Outfit-Variable.ttf": (
        "https://raw.githubusercontent.com/google/fonts/main/ofl/outfit/Outfit%5Bwght%5D.ttf",
        "Smartsheet Inc; Rodrigo Fuenzalida / The Outfit Project Authors",
        "Variable font; OFL.txt included.",
    ),
}
for relative, (source, author, notes) in font_specs.items():
    add(
        ROOT / relative,
        source,
        author,
        "SIL Open Font License 1.1",
        "https://openfontlicense.org/",
        notes,
    )
for relative in ("assets/fonts/OFL-CormorantGaramond.txt", "assets/fonts/OFL-Outfit.txt"):
    add(
        ROOT / relative,
        "https://raw.githubusercontent.com/google/fonts/main/ofl/"
        + ("cormorantgaramond/OFL.txt" if "Cormorant" in relative else "outfit/OFL.txt"),
        "SIL International / Google Fonts",
        "SIL Open Font License 1.1",
        "https://openfontlicense.org/",
        "License text bundled with the font.",
    )
for relative in ("assets/fonts/METADATA-CormorantGaramond.pb", "assets/fonts/METADATA-Outfit.pb"):
    add(
        ROOT / relative,
        "https://github.com/google/fonts",
        "Google Fonts",
        "Metadata file, not a font license",
        "n/a",
        "Font metadata used for provenance; not a distributed font.",
    )

add(
    ROOT / "assets/audio/interface-sounds.zip",
    KENNEY_INTERFACE,
    "Kenney",
    CC0_NAME,
    CC0_URL,
    "Downloaded source archive; extracted pack retained.",
)
add(
    ROOT / "assets/audio/ui-audio.zip",
    KENNEY_UI,
    "Kenney",
    CC0_NAME,
    CC0_URL,
    "Downloaded source archive; extracted pack retained.",
)

for folder, page, pack_name in (
    ("assets/audio/interface-sounds", KENNEY_INTERFACE, "Interface Sounds"),
    ("assets/audio/ui-audio", KENNEY_UI, "UI Audio"),
):
    base = ROOT / folder
    for path in sorted(base.rglob("*")):
        if not path.is_file():
            continue
        if path.name.lower().endswith(".ogg"):
            notes = f"{pack_name} pack audio file."
        elif path.name.lower() == "license.txt":
            notes = f"{pack_name} CC0 license text."
        elif path.suffix.lower() == ".url":
            notes = f"{pack_name} pack metadata/shortcut file."
        else:
            notes = f"{pack_name} pack metadata file."
        add(path, page, "Kenney", CC0_NAME, CC0_URL, notes)

curated_events = {
    "click": ("Button click", "assets/audio/interface-sounds"),
    "hover": ("Hover (optional)", "assets/audio/ui-audio"),
    "toggle": ("Toggle", "assets/audio/interface-sounds"),
    "confirm": ("Confirmation", "assets/audio/interface-sounds"),
    "error": ("Error", "assets/audio/interface-sounds"),
    "import": ("Import completed", "assets/audio/interface-sounds"),
    "tts": ("TTS generation completed", "assets/audio/interface-sounds"),
    "achievement": ("Achievement unlocked", "assets/audio/interface-sounds"),
}
for name, (event, pack_folder) in curated_events.items():
    page = KENNEY_UI if pack_folder.endswith("ui-audio") else KENNEY_INTERFACE
    add(
        ROOT / f"assets/audio/interface/{name}.ogg",
        page,
        "Kenney",
        CC0_NAME,
        CC0_URL,
        f"Curated for {event}; extracted from the {pack_folder} pack.",
    )
add(
    ROOT / "assets/audio/interface/LICENSE.txt",
    KENNEY_INTERFACE + " ; " + KENNEY_UI,
    "Kenney",
    CC0_NAME,
    CC0_URL,
    "Combined CC0 license text for the curated interface sounds.",
)

add(
    ROOT / "assets/audio/ambience/source/wind.ogg",
    "https://opengameart.org/content/icy-heights",
    "Ecrivain",
    CC0_NAME,
    CC0_URL,
    "Original CC0 wind loop from Icy Heights.",
)
add(
    ROOT / "assets/audio/ambience/source/fire.wav",
    "https://opengameart.org/content/fireplace-sound-loop",
    "PagDev",
    CC0_NAME,
    CC0_URL,
    "Original CC0 fireplace loop from Fireplace Sound loop.",
)
add(
    ROOT / "assets/audio/ambience/celestial-wind.ogg",
    "https://opengameart.org/content/icy-heights",
    "Yomisenpai (derived from the Ecrivain CC0 wind.ogg)",
    CC0_NAME,
    CC0_URL,
    "Converted to OGG, loudness-normalized with ffmpeg/libvorbis.",
)
add(
    ROOT / "assets/audio/ambience/crimson-fireplace.ogg",
    "https://opengameart.org/content/fireplace-sound-loop",
    "Yomisenpai (derived from the PagDev CC0 fire.wav)",
    CC0_NAME,
    CC0_URL,
    "Converted to OGG, loudness-normalized with ffmpeg/libvorbis.",
)
add(
    ROOT / "assets/audio/ambience/LICENSE-CC0-1.0.txt",
    "https://creativecommons.org/publicdomain/zero/1.0/",
    "Creative Commons",
    CC0_NAME,
    CC0_URL,
    "CC0 1.0 legal code bundled with the ambience assets.",
)

add(
    ROOT / "assets/textures/paper/Paper003_1K-JPG.zip",
    "https://ambientcg.com/view?id=Paper003",
    "ambientCG (author not listed on page)",
    CC0_NAME,
    CC0_URL,
    "Downloaded 1K JPG PBR archive.",
)
for path in sorted((ROOT / "assets/textures/paper/Paper003_1K-JPG").rglob("*")):
    if not path.is_file():
        continue
    notes = "Paper 003 PBR map retained from the source archive."
    if path.name.endswith("_Color.jpg"):
        notes = "Color map used to create the subtle paper texture."
    add(
        path,
        "https://ambientcg.com/view?id=Paper003",
        "ambientCG (author not listed on page)",
        CC0_NAME,
        CC0_URL,
        notes,
    )
add(
    ROOT / "assets/textures/wood/wood_table_001_diff_1k.jpg",
    "https://polyhaven.com/a/wood_table_001",
    "Dimitrios Savva (Photography), Rico Cilliers (Processing)",
    CC0_NAME,
    CC0_URL,
    "Diffuse map used to create the subtle wood texture.",
)
add(
    ROOT / "assets/textures/paper_subtle.png",
    "https://ambientcg.com/view?id=Paper003",
    "Yomisenpai (derivative of ambientCG Paper 003)",
    CC0_NAME,
    CC0_URL,
    "512x512 tinted/desaturated paper texture with alpha for subtle backgrounds.",
)
add(
    ROOT / "assets/textures/wood_subtle.png",
    "https://polyhaven.com/a/wood_table_001",
    "Yomisenpai (derivative of Poly Haven Wood Table 001)",
    CC0_NAME,
    CC0_URL,
    "512x512 tinted wood texture with alpha for subtle backgrounds.",
)
add(
    ROOT / "assets/textures/LICENSE-CC0-1.0.txt",
    "https://creativecommons.org/publicdomain/zero/1.0/",
    "Creative Commons",
    CC0_NAME,
    CC0_URL,
    "CC0 1.0 legal code bundled with the texture assets.",
)

existing = PROVENANCE.read_text(encoding="utf-8")
marker = "## 6. M1.5 official branding and application asset register"
if marker in existing:
    existing = existing.split(marker, 1)[0].rstrip() + "\n"

section = [
    "",
    marker,
    "",
    "**Date:** 2026-12-09  ",
    "**Scope:** Owner-supplied icon and generated variants, bundled fonts, Kenney interface/UI audio, CC0 ambience, and CC0 paper/wood textures. The runtime uses the curated interface sounds, two ambience loops, the paper/wood subtle textures, and the official icon. Full Kenney packs and the Paper 003 PBR archive are retained as source/provenance.",
    "",
    "| Path | Source page URL | Author | License | License URL | Date fetched | SHA-256 | Notes |",
    "| --- | --- | --- | --- | --- | --- | --- | --- |",
    *rows,
    "",
    "The owner-supplied icon is recorded as owner-provided artwork. Hermes is not recorded as its creator. Generated icon variants are derived from the owner master and are not new artwork.",
    "",
]
PROVENANCE.write_text(existing.rstrip() + "\n" + "\n".join(section), encoding="utf-8")
print(f"provenance rows: {len(rows)}")
print(f"provenance bytes: {PROVENANCE.stat().st_size}")