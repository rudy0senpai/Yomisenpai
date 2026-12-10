# Yomisenpai: CC0 Pets, Characters and Animation Assets

A realistic picture of what is available for companions, pets and animation. CC0 anime-style characters are rare, and the licensing around them is messier than for sounds or textures, so every asset needs its own license check.

## Animated pets and mascots (best CC0 coverage)

- **Quaternius animal and creature packs** (quaternius.com, mirrored on OpenGameArt). Several packs are listed as CC0 there, including animated wolf, dog, cat, eagle and piranha models, a pack of 5 low-poly animated animals, and 21 cute animated monsters, each with their own animations and textures. The cute monsters are the best fit for an optional mascot or desk pet.
- **Kenney's character and animal packs** (kenney.nl). Kenney publishes 2D and 3D packs under CC0, but check the license line on each pack page before downloading.
- **2D sprite pets.** Search OpenGameArt with the CC0 filter ("cat", "fox", "slime", "chibi"). Sprite sheets are the lightest option: idle, sleep, walk and happy states cost little to render.

## Anime-style characters

- **VRoid Studio sample models.** OpenGameArt hosts a set that came from alpha versions of VRoid Studio and was explicitly released by VRoid under CC0. The catch is that the models are not consistent: some .vrm files say "CC0" in their metadata, while others link to Pixiv's customizable license page. Only use a model if both the source page and the file's own license metadata clearly allow it.
- **Make your own with VRoid Studio.** Pixiv's guidelines allow commercial use of its meshes, textures and presets, unless the license indicates special clauses. A character you design yourself is also more original, which helps the brand, and the 3D model is a better source for 2D expression renders than a random download.
- **VRoid Hub models.** Some are CC0, but every model has its own license. Treat each one as a separate legal check.
- **Skip Live2D sample models.** They have their own license and are not CC0.

## Animations

- **Quaternius and Kenney animated characters** include walk, idle and wave cycles under CC0. Confirm on each pack's page.
- **Mixamo** is popular, but it uses Adobe's license, not CC0. Do not bundle it without reviewing those terms.
- Humanoid animations from one rig need retargeting onto a VRM, which is extra work. For a small companion, a few simple idle, greeting and sleeping loops are enough.
- **Avoid Lottie and animation marketplaces** unless the file is explicitly CC0.

## Warnings

- **Sketchfab and mirror sites can contradict the creator.** Quaternius's Sketchfab page for the Ultimate Monsters Pack says CC0 in its description, but its license field says Creative Commons Attribution. Always download from the creator's own site or OpenGameArt, and record the exact page you used.
- **Save proof.** When you download an asset, save a copy of its license page or text next to it, plus the file hash in `ASSET_PROVENANCE.md`. Pages change later.
- **Real or licensed characters are off limits.** Avoid anything that resembles a known anime character.

## Recommended approach for Yomisenpai

1. **Start 2D.** A sprite-sheet companion with six states (idle, reading, greeting, thinking, celebrating, sleeping) works with the PySide6 stack and runs on modest hardware.
2. **Add a 3D VRM companion later.** It needs a web view with three.js and `three-vrm`, or Qt Quick 3D, which does not support the MToon anime shader. It is a real architecture decision, so it should go through the same approval step as the UI toolkit decision.
3. **Keep the companion optional**, as the project spec requires, and keep a master "reduce motion" setting.
