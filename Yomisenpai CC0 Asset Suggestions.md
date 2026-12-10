# Yomisenpai: CC0 Asset Suggestions

Suggested CC0 assets to make the app more interactive and to give clearer feedback while it is working (loading, TTS generation, import). Only the two Kenney audio packs were confirmed directly; for everything else, check the license on the individual asset page before downloading.

## Interaction sounds

- **Kenney "Interface Sounds"** (kenney.nl): 100 separate OGG files, normalized volume, license CC0. Use it for clicks, hovers, toggles, confirmations and errors.
- **Kenney "UI Audio"** (kenney.nl): 50 files, also CC0. A good second set if you want a different feel for the immersive themes.
- Attribution to Kenney is optional, but log it in `ASSET_PROVENANCE.md` anyway.

## Reading and processing feedback

Map sounds to app events so users know what the app is doing.

| App event | Sound type | Where to find it |
| --- | --- | --- |
| Page turn, chapter change | Soft paper or book sound | Freesound, filter License: CC0, search "page turn", "book" |
| Import started, finished, failed | Short chime, soft error tone | Kenney Interface Sounds |
| TTS generation done or failed | Same chime and error tone, so users learn them | Kenney Interface Sounds |
| Achievement unlocked | Sparkle or bell | Kenney sets, or Freesound CC0 |
| Focus timer ends | Gentle bell | Freesound CC0 |

For loading and progress, avoid downloaded animations. A spinner or progress bar built in code with your theme colors is lighter and always matches the theme.

## Ambience for the immersive themes

Use OpenGameArt (filter to CC0 only) and Freesound (CC0 filter) for short loops, about 1 to 2 minutes, in OGG:

- Celestial Library: night ambience or soft wind
- Sakura Dreams: light breeze
- Crimson Archive: fireplace
- Cyber Archive: low electronic hum
- Traditional: rain or wooden creaks
- Midnight: quiet night

Make ambience off by default, with a volume slider and a mute button.

## Visual polish

- **Kenney "Particle Pack"** (kenney.nl, CC0): sparkles and dust for the particle layer.
- **Kenney "Cursor Pack"** (kenney.nl, CC0): optional custom cursors.
- **Poly Haven and ambientCG** (both CC0): paper, parchment and wood textures for the shelf view and reading panels.
- **Original SVG** for everything else: keep the prototype's procedural Grand Library scene, and draw the companion silhouette and placeholder covers yourself. Anime-style CC0 art is rare, and drawing these yourself avoids any style or provenance question.

## What to avoid

- Pixabay, Pexels and Unsplash: custom licenses, not CC0.
- game-icons.net: CC BY, not CC0.
- Kevin MacLeod music: CC BY.
- Any "free for personal use" pack.

## Practical limits

- Use OGG, keep total audio under about 15 MB, and normalize the volume.
- Add a master mute and a reduce-motion option. Reading must stay the priority, so sounds and particles should be easy to turn off.
- Ship the CC0 text file with each pack, and keep the Freesound author names even where credit is not required.
