# ADR-0002 — UI Toolkit for the Yomisenpai Shell

- **Status:** Proposed — owner approval required before any shell build.
- **Date:** 2026-12-10
- **Decider:** Owner
- **Related:** `0001-foundation.md`, `0003-fork-policy.md`, `../../docs/design/prototype.html`, `../../docs/PROJECT_STATUS.md`, `../../pyproject.toml`

## Context

Yomisenpai is a PySide6/QWidgets application. The existing application is a working reader/library/PDF baseline: bookshelf, reader, page provider, archive/import, settings, and diagnostics. M1.5 added ambience/texture profiles and restrained background/heading theming; this phase adds validated JSON themes, appearance settings, and a data-driven theme engine. The visual prototype is a standalone HTML/CSS/JS page (`docs/design/prototype.html`) with a fixed dark scene, glass cards, SVG icons, a canvas particle layer, and animated layout transitions. It is a design reference, not a hosted web UI.

There is no React/JSX/TSX application or web runtime in this checkout. `src/animevault/` is not present. The only prototype assets are the static HTML page and the local OFL fonts; the app does not host a browser, web server, or renderer. The AniListVault React application mentioned in the project memory belongs to a different repository and is not part of Yomisenpai.

The current Windows build is a PyInstaller onedir bundle at roughly 221 MB, including Qt Widgets, PDFium, multimedia, and the app assets. Replacing or adding a shell changes that size; the figures below are relative and should be measured in a spike, not treated as final.

The question is how to add the prototype's visual character—glass, layered background, SVG scene, particles, and motion—without discarding the working reader/library/PDF code or introducing an unnecessary browser runtime.

## Options

### (A) Qt Quick/QML shell on the existing Python backend

A new QML/Qt Quick front end would own navigation, home/library/discover/settings, and the visual scene. Python backend services would stay and be exposed through Qt/QML boundaries or a small bridge. The reader/PDF/import code could remain Python/QWidgets for now, or be ported later.

- **Prototype closeness:** High. QML is declarative and animation-first; Qt Quick's Scene Graph, ShaderEffect/MultiEffect, Particle System, Qt SVG/QML image support, and translucent items can approximate glass, layered scenes, and motion more directly than QWidgets. QML's visual language still differs from the HTML prototype's exact typography and layout, but the gap is smaller than the other options.
- **Modest hardware:** Best potential for animated scenes when a usable GPU/driver is present; the Scene Graph is hardware accelerated and particles/blur can run on the GPU. Software fallback and weak GPU drivers are the risk. Memory and startup depend on QML modules and assets.
- **Packaging:** Qt Quick/QML runtime and modules add size; if the existing QWidgets reader remains, both Qt Widgets and Qt Quick may ship, so the bundle may grow rather than shrink. A full replacement could reduce some Widgets modules but is a larger change.
- **Licensing:** Qt Quick/QML and Qt modules are generally LGPLv3 (or commercial), same family as Qt Widgets/PySide6. LGPL obligations remain: dynamic linking/relinkability, notices, and source/offer compliance. No Chromium runtime is introduced. Qt Quick Controls/additional modules may have their own licensing terms; commercial modules would need review.
- **Effort:** High. New QML shell, screen-by-screen port, QML/backend boundary, theming integration, and migration/testing of reader/PDF behavior. The existing QWidgets code is not deleted by default, so the migration path needs an explicit cutover.
- **Existing assets:** QML not used today; no QML modules in the current dependency set. The prototype's HTML/CSS/JS would need a visual translation, not direct reuse.

### (B) Existing Qt Widgets with custom painting

Keep the current QWidgets architecture and extend it: custom-painted chrome, custom controls, stylesheet-driven tokens, and incremental prototype screens. The new theme engine already supplies JSON tokens and settings; this option builds on it.

- **Prototype closeness:** Medium to medium-low. QWidgets can reproduce colors, rounded cards, borders, iconography, layouts, and many transitions with stylesheets and custom `paintEvent` code. True backdrop blur is not a native QWidgets feature; glass must be simulated with translucency/shadows or a custom painted layer. SVG scene/particles are possible via QPainter/QSvg and QTimer/QPropertyAnimation, but per-frame CPU work and layout integration are more manual. The prototype's cinematic density is the hardest part.
- **Modest hardware:** Predictable and generally light for static chrome and moderate content; painting is CPU-bound. Animated particles/full-window blur can throttle on low-end hardware, and blur must be approximated. Good fit for a bookshelf/reader shell; less ideal for a constantly animated cinematic scene.
- **Packaging:** Roughly neutral. The Qt Widgets runtime is already present; custom painting and QML/JS assets add little. If the QWidgets reader remains, the bundle stays close to the current size. This is the lowest packaging-risk option.
- **Licensing:** No new runtime license surface. Qt Widgets/PySide6 remain LGPLv3/commercial; the existing dynamic-linking/relink and notice obligations continue. PyInstaller's bootloader exception and third-party notices remain as today. No Chromium.
- **Effort:** Medium-low for a shell/chrome increment; medium-high for full prototype parity. Reuses the existing bookshelf/reader/settings code, theming engine, and test suite. Custom painting and animation are more code than QML, but the integration boundary is familiar.
- **Existing assets:** Directly compatible with QWidgets, the current stylesheets, and the new JSON theme engine. The prototype is a visual reference; its HTML/CSS/JS is not executed.

### (C) QWebEngine hosting an HTML/React UI based on the prototype

A QWebEngine web view would host an HTML/CSS/React (or plain HTML/JS) implementation of the prototype, with a Python/Qt bridge for library/reader/PDF actions. The existing QWidgets backend remains.

- **Prototype closeness:** Highest for the visual layer. The prototype is already HTML/CSS/JS with SVG, canvas particles, CSS glass/backdrop-filter, and responsive layouts; React/HTML can reuse that structure almost directly. The bridge and app integration are the harder part.
- **Modest hardware:** The browser compositor can handle CSS/HTML and canvas well, but QWebEngine adds a full browser process, Chromium, JS engine, and memory footprint. Startup, RAM, and particle/blur costs on low-end hardware are higher than Widgets/QML; still feasible, but less predictable. Remote rendering is not assumed.
- **Packaging:** Largest. Qt WebEngine plus Chromium/ICU/rendering libraries and codec/component DLLs typically add a large amount to the bundle; if the QWidgets reader remains, both stacks ship. Current ~221 MB would grow materially; measure exactly.
- **Licensing:** Qt WebEngine is LGPLv3 (or commercial), so the same Qt LGPL obligations apply. Chromium is not GPL; it is BSD-3 with many third-party components, and the specific Qt WebEngine build may include proprietary codecs or licensed components. Bundling Chromium brings a much larger third-party notice/codec/licensing review, including any H.264/AAC or other codec DLLs. React/JS build tooling is MIT-licensed, but the runtime bundle is the app's responsibility. Legal review is required before packaging.
- **Effort:** High. React/HTML UI, routing/state, QWebEngine bridge, IPC/security policy, asset bundling, theming JSON consumption, accessibility, and packaging/legal review. UI development can be fast; integration and packaging are the long pole. The existing QWidgets reader/library would remain unless ported.
- **Existing assets:** The prototype is directly usable as a starting point; local OFL fonts and assets can be bundled. No web UI exists today; this would add one. The app must not fetch remote content at runtime; all assets must be local.

## Comparison

| Criterion | (A) Qt Quick/QML | (B) QWidgets + custom painting | (C) QWebEngine + HTML/React |
|---|---|---|---|
| Prototype closeness | High for glass/scene/motion; QML visual language differs | Medium-medium-low; no native backdrop blur; particles/blur custom | Highest; prototype is HTML/CSS/JS |
| Glass / blur | Translucent items + Qt effects/shaders; good | Simulated translucency/shadows; no native backdrop blur | CSS `backdrop-filter`; closest |
| SVG scene / particles | QML/ShaderEffect/Particle; strong | QPainter/QSvg + timers; capable but CPU/manual | SVG/canvas/HTML; direct |
| Modest hardware | Best with GPU; software fallback risk | Predictable; CPU-bound; heavy effects risk | Good browser compositor; high memory/startup |
| Windows/Linux packaging | Adds Qt Quick modules; may add Widgets if reader remains | Roughly neutral | Adds Qt WebEngine/Chromium; largest |
| LGPL / licensing | Qt LGPLv3; no Chromium | Qt LGPLv3; no new surface | Qt WebEngine LGPLv3 + Chromium/component notices and codec review |
| Effort | High (new shell/port) | Medium-low increment, medium-high parity | High (web UI + bridge + legal/packaging) |
| Reuse of current code | Backend reuse; widgets shell replaced/extended | Direct reuse of bookshelf/reader/settings/theme engine | Backend reuse; new web front end; widgets reader remains |

## Recommendation

Choose **(B) existing Qt Widgets with custom painting** for the M3b shell increment.

Reasons:

1. It preserves the working reader/library/PDF baseline and the existing test/settings/theme architecture, with the smallest integration and packaging risk.
2. The new JSON theme engine and appearance settings are already in place; B extends them without a second UI stack.
3. It avoids adding Chromium/Qt WebEngine and its licensing/notice/codec review surface, and avoids a full QML migration before the prototype's actual requirements are measured.
4. It can deliver the prototype's colors, cards, icons, layouts, and motion incrementally. The unresolved gap is true backdrop blur and a dense always-animated scene/particle layer; those should be measured with a small custom-painted spike before promising full parity.

If the owner decides the prototype's cinematic scene/particles are a hard release requirement, run a short QML spike (A) before committing; do not adopt C for the first shell unless the team also accepts the Chromium/packaging/legal burden. C is the closest visual match but the highest-risk change.

## Consequences

- M3b should be treated as an incremental QWidgets shell/chrome project, not a rewrite. The reader/PDF/library/import code stays.
- Custom painting must remain accessibility- and DPI-aware; tests should cover scaling, high contrast, and reduced motion.
- The new theme engine's JSON schema, 64 KB cap, unknown-key rejection, numeric clamping, import/export, and contrast tests remain the source of truth for visual tokens.
- Any QWebEngine/QML adoption later must re-run licensing, packaging, audit, and manual-Gate checks; this ADR does not authorize either.
- No shell build starts until the owner approves this ADR. The existing QWidgets app remains the shipped baseline.

## Verification

- This document is a proposal only; no shell, QML, QWebEngine, React, or new packaging has been added.
- Current full test suite: 487 passed, 8 skipped, 12 subtests passed (after the theme engine/settings work).
- Packaged Windows build: `dist/Yomisenpai/Yomisenpai.exe` built with the theme assets; `--smoke-test` exits 0.
- Next step: owner approval/rejection of B; only then implement the chosen shell increment and its tests.