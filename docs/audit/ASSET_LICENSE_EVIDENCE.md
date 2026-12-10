# Asset License Evidence — Yomisenpai M1.6

**Project:** Yomisenpai  
**Date:** 2026-12-10  
**Scope:** Every curated shipped sound, ambient loop, texture, and font in `assets/`, plus the shipped font metadata files and the existing dist inventory. License copies are saved under `docs/audit/licenses/`.  
**Status:** Complete for the curated build inputs. The existing dist is stale relative to A1 and still contains the rejected full packs and source files; A3 rebuilds it. C2 re-check on 2026-12-10 removed `crimson-fireplace.ogg`, `paper_subtle.png`, and `wood_subtle.png` from the build because their source pages do not literally say CC0 1.0 / Public Domain; `celestial-wind.ogg` remains because its page has public-domain wording.

## 1. Method and license copies

- Pages were fetched on 2026-12-10 in a real browser. The exact page wording is quoted in each table row.
- SHA-256 values are lowercase hexadecimal for the shipped file.
- License copies are full-text copies; their contents were not edited.
- The existing dist inventory is 189 audio/texture/font files, 19.70 MiB. It contains the full Kenney packs, the Paper003 PBR folder, the wood source map, and the ambience source loops. Those are the rejected candidates listed in §6; the dist is stale and A3 rebuilds it. The rows below cover the 15 curated build inputs.

### License copies

| Saved copy | SHA-256 | Covers |
| --- | --- | --- |
| `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `964c841dd0a5e88c1480e416a38d3240e775523978e488cec1397cc40f20353d` | Kenney Interface Sounds, and the Kenney UI Audio license text in the same file |
| `docs/audit/licenses/CC0-1.0-Universal.txt` | `a2010f343487d3f7618affe54f789f5487602331c0a8d03f49e9a7c547cf0499` | Ambience loops and paper/wood textures; the source copies `assets/audio/ambience/LICENSE-CC0-1.0.txt` and `assets/textures/LICENSE-CC0-1.0.txt` are byte-identical |
| `docs/audit/licenses/OFL-CormorantGaramond.txt` | `60700d351cac4650c51f3f9db318d2a420f8b45052dba2715eb5fec41f0f6956` | Cormorant Garamond regular and italic variable fonts |
| `docs/audit/licenses/OFL-Outfit.txt` | `c676351bf8576b9aba743cd5eaa8c0e7ee0d51f805d720447b4df4ddb6a2e416` | Outfit variable font |

## 2. Shipped interface sounds

Source page: https://kenney.nl/assets/interface-sounds  
Page wording: "CC0 License" (the page does not print the "1.0 Universal" version string).  
Saved copy: `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt`. Its text begins: "Kenney Interface Sounds — CC0 1.0" and includes "License: (Creative Commons Zero, CC0) http://creativecommons.org/publicdomain/zero/1.0/".  
Creator site: Kenney page — checked: Yes.  
Flag: Page says "CC0 License"; version string not printed. The saved copy is CC0 1.0.

| File | Source page URL | Exact page wording | License copy | SHA-256 | Creator site checked | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `assets/audio/interface/achievement.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `d21d0f0b782445db579d11e2506b24cd1ac9d664ee33aeaf807761aa7b6fd710` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/click.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `ccfb7fa0cccdd9faec0eb16033c732b1e308d139d80f799161495d58f7adcdb9` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/confirm.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `063564703b6094d70718a3e787a55cc9141611e4ecd6b6637f8828f79b4a8c3a` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/error.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `46e67425d16339772e8d328fb36a49426c9467418686e11beeb71ff84b0f6433` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/hover.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `4eb47e2e1540c44847b47a89825e21335c820a4e54cacf8c4c1eb5100e36af42` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/import.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `33b17a9a9a2397c62b285c52c33a907fdffb476909c99e42dde603f6a7a8b12c` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/toggle.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `ca1d2dde5f0b286abac4f070e23edab8f30927c8a533665cdf2ac6492a415e49` | Yes | Flag: page says "CC0 License"; version string not printed |
| `assets/audio/interface/tts.ogg` | https://kenney.nl/assets/interface-sounds | "CC0 License" | `docs/audit/licenses/Kenney-Interface-Sounds-CC0-1.0.txt` | `3091bf0be0497f825769ee0733ca7bdc3bcd59bd6c6e8f2ba8f93d580ff38022` | Yes | Flag: page says "CC0 License"; version string not printed |

## 3. Shipped ambient loops

- `assets/audio/ambience/celestial-wind.ogg` — wind by Écrivain — https://opengameart.org/content/icy-heights. Page wording: "License(s): CC0"; comments include "is public domain = perfect for my game" and "thanks for putting it under CC0".
- `assets/audio/ambience/crimson-fireplace.ogg` — fireplace by PagDev — https://opengameart.org/content/fireplace-sound-loop. Page wording: "License(s): CC0"; author comment: "It's cc0 so you can do whatever you want with it."

Saved copy for both: `docs/audit/licenses/CC0-1.0-Universal.txt` (full CC0 1.0 Universal legal code).  
Creator site: OpenGameArt upload page — checked: Yes (the creator's upload page; no separate personal site is listed).  
Flags: Wind has public-domain wording in comments, but the page does not print the "1.0 Universal" version string. Fireplace says "CC0" and "cc0", but not "CC0 1.0 Universal" or "Public Domain". The saved copy is full CC0 1.0 Universal.

| File | Source page URL | Exact page wording | License copy | SHA-256 | Creator site checked | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `assets/audio/ambience/celestial-wind.ogg` | https://opengameart.org/content/icy-heights (Écrivain) | "License(s): CC0"; comments include "is public domain = perfect for my game" and "thanks for putting it under CC0" | `docs/audit/licenses/CC0-1.0-Universal.txt` | `ae90e35900528c4e5fa85fe510b2c46e98079935fa8fb975d5a0e1df19357fc8` | Yes | No flag under public-domain wording; version string not printed |
| `assets/audio/ambience/crimson-fireplace.ogg` | https://opengameart.org/content/fireplace-sound-loop (PagDev) | "License(s): CC0"; author comment: "It's cc0 so you can do whatever you want with it." | `docs/audit/licenses/CC0-1.0-Universal.txt` | `b11ecbf9cc382e919a16f5ed9c0e55b1f9871ab7d7acb97c23e8e1465e540b55` | Yes | Flag: page says "CC0" / "cc0", not "CC0 1.0 Universal" or "Public Domain" |

## 4. Shipped textures

- `assets/textures/paper_subtle.png` — Paper 003 — https://ambientcg.com/view?id=Paper003. Page wording: "All assets are released under the Creative Commons CC0 license."
- `assets/textures/wood_subtle.png` — Wood Table 001 — https://polyhaven.com/a/wood_table_001. Page wording: "CC0" under Authors.

Saved copy for both: `docs/audit/licenses/CC0-1.0-Universal.txt` (full CC0 1.0 Universal legal code).  
Creator site: ambientCG and Poly Haven pages — checked: Yes.  
Flags: Both pages state CC0 but do not print the "1.0 Universal" version string or the words "Public Domain". The saved copy is full CC0 1.0 Universal.

| File | Source page URL | Exact page wording | License copy | SHA-256 | Creator site checked | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `assets/textures/paper_subtle.png` | https://ambientcg.com/view?id=Paper003 | "All assets are released under the Creative Commons CC0 license." | `docs/audit/licenses/CC0-1.0-Universal.txt` | `127c072d214840405b5f59fe89206d2cdf199daa19829a266c1edfe2e8a10e5c` | Yes | Flag: page says "Creative Commons CC0 license", not "CC0 1.0 Universal" or "Public Domain" |
| `assets/textures/wood_subtle.png` | https://polyhaven.com/a/wood_table_001 | "CC0" under Authors | `docs/audit/licenses/CC0-1.0-Universal.txt` | `c7e9187aa6ba822a38aa4ed3372da562fbb923ab39109d2a6f76d0cb0771ec5c` | Yes | Flag: page says "CC0", not "CC0 1.0 Universal" or "Public Domain" |

## 5. Shipped fonts

- Cormorant Garamond: distribution page https://fonts.google.com/specimen/Cormorant+Garamond — designed by Christian Thalmann. Creator's own license page: https://raw.githubusercontent.com/googlefonts/Cormorant/6d210fd3550b7358ca62d6ba3e354ec1ec940813/OFL.txt
- Outfit: distribution page https://fonts.google.com/specimen/Outfit — designed by Smartsheet Inc, Rodrigo Fuenzalida. Creator's own license page: https://raw.githubusercontent.com/googlefonts/Outfit-Fonts/902773808eb372f70fb34e8946dd1ffe604efc79/OFL.txt

Exact license wording seen on the creator's pages: "Copyright 2015 the Cormorant Project Authors..." and "This Font Software is licensed under the SIL Open Font License, Version 1.1."; the license body begins "SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007". For Outfit, the same wording with "Copyright 2021 The Outfit Project Authors...".

Saved copies: `docs/audit/licenses/OFL-CormorantGaramond.txt` and `docs/audit/licenses/OFL-Outfit.txt`.  
Creator site: GitHub at the recorded commits — checked: Yes.  
Flag: None; the pages literally state OFL Version 1.1.

| File | Source page URL | Exact page wording | License copy | SHA-256 | Creator site checked | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `assets/fonts/CormorantGaramond-Variable.ttf` | Google Fonts: https://fonts.google.com/specimen/Cormorant+Garamond; creator OFL: https://raw.githubusercontent.com/googlefonts/Cormorant/6d210fd3550b7358ca62d6ba3e354ec1ec940813/OFL.txt | "Copyright 2015 the Cormorant Project Authors..." and "This Font Software is licensed under the SIL Open Font License, Version 1.1."; body begins "SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007" | `docs/audit/licenses/OFL-CormorantGaramond.txt` | `b20b7d9626dd956b2c5e558692ad328b1f19e3275e2782db4fa07670d83f35e0` | Yes | None |
| `assets/fonts/CormorantGaramond-Italic-Variable.ttf` | Google Fonts: https://fonts.google.com/specimen/Cormorant+Garamond; creator OFL: https://raw.githubusercontent.com/googlefonts/Cormorant/6d210fd3550b7358ca62d6ba3e354ec1ec940813/OFL.txt | "Copyright 2015 the Cormorant Project Authors..." and "This Font Software is licensed under the SIL Open Font License, Version 1.1."; body begins "SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007" | `docs/audit/licenses/OFL-CormorantGaramond.txt` | `0f48ea6abb2084537854f7174c470991a463b13036309e3b50a81511611c530d` | Yes | None |
| `assets/fonts/Outfit-Variable.ttf` | Google Fonts: https://fonts.google.com/specimen/Outfit; creator OFL: https://raw.githubusercontent.com/googlefonts/Outfit-Fonts/902773808eb372f70fb34e8946dd1ffe604efc79/OFL.txt | "Copyright 2021 The Outfit Project Authors..." and "This Font Software is licensed under the SIL Open Font License, Version 1.1."; body begins "SIL OPEN FONT LICENSE Version 1.1 - 26 February 2007" | `docs/audit/licenses/OFL-Outfit.txt` | `fc7287273e66929776e2ba54f144fe699080bec29f61bf649d70d871468aeade` | Yes | None |

### Font metadata (not font binaries)

| File | SHA-256 | Note |
| --- | --- | --- |
| `assets/fonts/METADATA-CormorantGaramond.pb` | `466f46793256e2a6dceb42b87df6e2058225a6e26f142b592b1c69d64e83e1f4` | Shipped font metadata; documents the source commit and OFL; not a font binary |
| `assets/fonts/METADATA-Outfit.pb` | `af6086e3842d95c9ea0bc6f19d2ec40cdddf0b4e2eab34310a155f96abe61a41` | Shipped font metadata; documents the source commit and OFL; not a font binary |

## 6. Considered and rejected

| Candidate | Reason | Handling |
| --- | --- | --- |
| `assets/audio/interface-sounds.zip` and `assets/audio/interface-sounds/` (full Kenney Interface Sounds pack) | Build uses 8 curated sounds; the full pack is redundant and is not packaged | Moved to `assets/_sources/`; archive SHA-256 `f2193d072726d6758a5f7871b2dcc54dcce0d5c35c6f0a62f92549b327c81232`; per-file inventory in `ASSET_PROVENANCE.md` §7 |
| `assets/audio/ui-audio.zip` and `assets/audio/ui-audio/` (full Kenney UI Audio pack) | Not used by the build; not packaged | Moved to `assets/_sources/`; archive SHA-256 `946fc23a63d535d693eb31b2eabb80c8c28d6351e2186b344ceb71b2cb1d5eb6`; per-file inventory in `ASSET_PROVENANCE.md` §7 |
| `assets/textures/paper/Paper003_1K-JPG.zip` and the full Paper003 PBR folder | Only `paper_subtle.png` is used; the full PBR set is not packaged | Moved to `assets/_sources/`; archive SHA-256 `90b44da4c960ba044b37c26713c50ef1986687a522f1bbe847aeb9b471409040`; per-file inventory in `ASSET_PROVENANCE.md` §7 |
| `assets/textures/wood/wood_table_001_diff_1k.jpg` | Only `wood_subtle.png` is used; the source diffuse map is not packaged | Moved to `assets/_sources/`; SHA-256 `460dd08d240f4a1f02982415048c3c5c200f385db212da18dc7e2df68bf4d0be` |
| `assets/audio/ambience/source/wind.ogg` | Source for `celestial-wind.ogg`; the source loop is not packaged | Moved to `assets/_sources/`; SHA-256 `d71df74ac19ab6b7b17d79c7ee103da86c7b8a7ba4ec245f5558694d3b3443d5` |
| `assets/audio/ambience/source/fire.wav` | Source for `crimson-fireplace.ogg`; the source loop is not packaged | Moved to `assets/_sources/`; SHA-256 `85ca0cc60d0c037fff8b185e31ad1fcdbda6ce45eee17c3ee1318d1b8f59e330` |

No other asset candidates were considered. The two untracked markdown suggestion notes are not assets and were not added.

## 7. Verification summary

- Curated build inputs: 8 interface sounds, 1 ambient loop, 0 textures, and 3 fonts = 12 assets. All are covered by full CC0 1.0 or OFL 1.1 license copies.
- Flags: 4 pages do not print the "CC0 1.0 Universal" or "Public Domain" wording: Kenney ("CC0 License"), Fireplace ("CC0" / "It's cc0"), Paper 003 ("Creative Commons CC0 license"), and Wood Table 001 ("CC0"). The wind page has a public-domain comment and "CC0"; its version string is not printed, but its public-domain wording satisfies the criterion. The fonts are literal OFL Version 1.1.
- C2 removed Fireplace, Paper 003, and Wood Table 001 from the build because their pages do not literally say CC0 1.0 / Public Domain. The wind loop remains. The removed derived files are no longer packaged; their source archives remain in `assets/_sources/` for provenance only.
- No other asset candidates were considered. The two untracked markdown suggestion notes are not assets and were not added.

## 8. C2 license re-check (2026-12-10)

| File | Source page URL | Exact page wording | Decision |
| --- | --- | --- | --- |
| `assets/audio/ambience/celestial-wind.ogg` (Écrivain) | https://opengameart.org/content/icy-heights | `License(s): CC0`; comments include "Sounds great, loops well, is public domain = perfect for my game !" and "Nice, thanks for putting it under CC0!" | Keep: public-domain wording present. |
| `assets/audio/ambience/crimson-fireplace.ogg` (PagDev) | https://opengameart.org/content/fireplace-sound-loop | `License(s): CC0`; "Yes of course. It's cc0 so you can do whatever you want with it. A mention in your game would be nice, but not necessary" | Remove from build: no "CC0 1.0" or "Public Domain" wording. |
| `assets/textures/paper_subtle.png` (Paper 003) | https://ambientcg.com/view?id=Paper003 | "Yes. All assets are released under the Creative Commons CC0 license, making them free to use without attribution - even in commercial circumstances." | Remove from build: no "CC0 1.0" or "Public Domain" wording. |
| `assets/textures/wood_subtle.png` (Wood Table 001) | https://polyhaven.com/a/wood_table_001 | License: CC0 | Remove from build: no "CC0 1.0" or "Public Domain" wording. |
