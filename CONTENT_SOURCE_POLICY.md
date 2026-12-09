# Phase 1 — Content Source Policy

**Project:** Yomisenpai  
**Date:** 2026-12-09  
**Scope:** What the application may import, display, cache, download, search, and redistribute; how user content and third-party sources are handled; and what must be true before the commercial product launches.

**Status:** A product policy for implementation. It is not a substitute for copyright-law advice or for the terms of individual services.

## 1. Purpose and principles

Yomisenpai is a local, user-owned reading application for manga, manhwa, manhua, webtoons, novels, light novels, PDFs, and EPUBs. The policy exists to ensure that the app:

1. Keeps user files under the user's control.
2. Does not bundle, host, or redistribute copyrighted content it is not licensed to distribute.
3. Uses metadata and discovery services only within their terms.
4. Treats extensions/plugins as separately licensed, user-consented code and content.
5. Provides clear takedown/report and deletion paths.
6. Keeps reading offline and avoids unnecessary network access to content.

**Core rule:** the app may read files the user chooses to import. It may not acquire copyrighted reading material from the internet without a license or other lawful right, and it must not help users circumvent DRM, paywalls, or access controls.

## 2. User content

- **Local import is the default.** The user selects a file or folder. The app records a source path, a content hash (where practical), import time, and display metadata. The app does not upload the content by default.
- **User ownership.** The user retains ownership of their files. The app claims a limited license to store, cache, render, back up, and synchronize the content only as needed for the app's features and only with the user's consent.
- **No content hosting.** The app must not become a host or distribution channel for user-uploaded copyrighted content. Any cloud sync/backup feature must be opt-in, encrypted in transit and at rest, scoped to the user's account, and subject to the same rules as local content.
- **Deletion.** Removing a book must remove app-managed caches, thumbnails, reading state, and backup entries unless the user explicitly chooses to retain them. Source files outside the app's library must not be deleted without explicit confirmation. Destructive operations require confirmation and, where feasible, a recycle-bin/trash path.
- **Backup/export.** Backups must be metadata-only by default (as MangaCrisp's reading backup is designed) or explicitly user-chosen to include content. A metadata backup must not include source paths, personal notes, or other sensitive data unless the user opts in.
- **Sharing.** The app must not share, sell, or license user content. Any analytics/telemetry must not include file paths, titles, or page content without explicit opt-in and clear disclosure.

## 3. What the app may bundle

The application may bundle only:

- its own original code and assets;
- open-source code/assets under licenses that permit the intended distribution (see `LICENSE_AUDIT.md` and `THIRD_PARTY_LICENSES.md`);
- demo/sample content with a license that clearly permits redistribution and attribution (for example, the Pepper&Carrot CC BY 4.0 pages in MangaCrisp, with `demo/ATTRIBUTION.md`);
- permissively licensed fonts/icons/models/voices with their notices;
- publicly licensed or explicitly licensed sample content.

The app must not bundle:

- copyrighted manga/manhwa/manhua/webtoon/novel/PDF chapters;
- scanned pages or fan translations without permission;
- unlicensed TTS voices or AI model weights;
- content from a source that prohibits redistribution or scraping;
- DRM-restricted content in a form that bypasses access controls.

## 4. Discovery, metadata, and sources

### 4.1 Metadata

- Metadata services (for example Open Library, Library of Congress, AniList, Kitsu, Jikan, MangaUpdates, Shikimori, Bangumi) may be used for identification, covers, descriptions, and tracking, subject to their terms, rate limits, and attribution requirements.
- Metadata is not a license to display or distribute the underlying content. A cover image returned by a metadata service may still be copyrighted; display it only as permitted by the service/license, and cache it only as needed.
- The app must not present metadata-derived covers or descriptions as its own.

### 4.2 Built-in sources

- If the app ships built-in sources, each must have a documented license/permission, a source of truth, an update policy, and a takedown path.
- Sources that require scraping, login automation, CAPTCHA solving, or access-control circumvention are prohibited unless the app has explicit permission and legal review.
- The app must not include sources whose terms prohibit commercial use or redistribution.

### 4.3 User-installed extensions/plugins

Extensions are separately licensed code/content. The app should:

- require an explicit user action to install a repository/extension;
- display the extension's source, author, license (if declared), permissions, and what it can access;
- verify signatures/checksums where the extension ecosystem supports them;
- run extensions in a separate process/container with least privilege where feasible;
- keep extensions out of the app's proprietary license boundary and out of the app's code distribution;
- warn that the user is responsible for the content and the extension's compliance;
- provide an easy uninstall and a blocklist/report path.

**No default content sources.** The app should not ship a default library of copyrighted sources. If it does, each source must be reviewed and labeled as such.

## 5. Downloads and caching

- Downloads are for offline reading of content the user has a right to access. The app must not bypass DRM, region locks, paywalls, or rate limits.
- Cached pages/chapters are app-local unless the user explicitly enables cloud sync. Caches must be purgeable and must not be uploaded for analytics.
- The app must not use downloaded content to train models or share it with third parties without explicit consent.
- If the app supports PDF/EPUB conversion or editing, the output must remain the user's document and must not silently add third-party content or watermarks.

## 6. AI, TTS, and generated content

- TTS voices and models must be permissively or commercially licensed. The app must not bundle unlicensed voices. It should show the voice/model source and license.
- Scene-aware narration, emotion classification, and character voices are feature work. Any model used for emotion/character classification must be inspected for commercial use, data retention, and output licensing. If a model is downloaded, it must be optional and removable.
- AI-generated covers/art used as demo assets must be disclosed if the app's policy requires it, and the underlying tool's terms must permit commercial use.
- The app must not use user content to train third-party models without explicit opt-in.

## 7. Prohibited content and conduct

The app must not facilitate:

- copyright infringement, piracy, or unauthorized redistribution;
- circumvention of DRM, technical protection measures, paywalls, or access controls;
- scraping that violates a site's terms or robots/copyright law;
- hate speech, sexual content involving minors, or other prohibited content;
- illegal gambling, weapons, or other prohibited content;
- malware, malicious extensions, or code execution from untrusted content.

The app should include clear prohibited-content and reporting channels, and a takedown process for rights holders.

## 8. Rights-holder and takedown process

- Publish a visible takedown/report contact and a simple process.
- On receiving a valid notice, remove or block the identified content/source, preserve minimal records as required by law, and notify the user where appropriate.
- Provide a counter-notice path consistent with applicable law.
- Keep a log of actions (without retaining unnecessary content).
- Do not use the presence of a user's local file as a reason to contact or surveil the user beyond a lawful takedown response.

## 9. User controls and transparency

- Show what the app stores, where, and for how long.
- Provide library export/import, cache clearing, backup/restore, and account/data deletion.
- Make cloud sync, telemetry, crash reports, and AI model downloads opt-in where they involve content or personal data.
- Use plain-language labels for "local only," "downloads," "sync," and "AI voice/model."
- Do not use dark patterns to keep content or data after deletion.

## 10. Implementation acceptance criteria

Before the commercial build is considered compliant, the implementation must demonstrate:

- [ ] No copyrighted content is bundled in the default installer; demo assets are separately attributed.
- [ ] A content manifest/hash records imported user files and app-managed caches.
- [ ] Removal of a book removes app-managed caches/state by default and preserves the user's source file.
- [ ] Metadata sources are documented with terms/rate limits/attribution.
- [ ] Extension installation is explicit, shows source/license/permissions, and isolates execution.
- [ ] Takedown/report contact is visible and the process is documented.
- [ ] Cloud sync/backup is opt-in, encrypted, and documented; metadata backups do not include source paths by default.
- [ ] TTS voices/models are licensed and identifiable; model downloads are optional/removable.
- [ ] Telemetry/analytics never includes content or file paths without explicit opt-in.
- [ ] Automated tests cover: local-only default, deletion/purge, metadata source config, extension consent, backup scope, and prohibited-content guardrails (where testable).
- [ ] Legal review of the final source list, extension policy, and sync/backup design is complete.

## 11. Relationship to the candidate foundations

- **SCANCORE:** already states it hosts no content and that extensions are user-chosen. The commercial build must preserve that policy, verify extension signatures/isolation, and ensure the GPL-3.0/Unabandon runtimes are separate and properly licensed. Its optional novel pack and server sources must be reviewed for content/licensing.
- **MangaCrisp:** local-file only, with a strong metadata-only backup design. It is a good baseline for a user-content-first policy. It has no source/extension system, so the app must add one under this policy.
- **Readito:** local-file/offline-first, with metadata lookup. Good fit for the policy; add source/extension controls if it expands.
- **Houdoku:** manga sources via Tiyo plugins. The policy must be applied to plugin installation and content-source review; the current app has no visible takedown/consent framework in the audited tree.
- **Mirah:** Android Mihon extension ecosystem is powerful but requires the same source/extension policy; the desktop prototype is local-only.

## 12. Policy ownership and review

- Owner: product/legal lead for Yomisenpai.
- Review: before each major release, when adding a source/extension, when changing sync/backup/AI behavior, and when a takedown/legal issue occurs.
- Record: source name, URL, license/permission, date reviewed, reviewer, and remaining risk.

**This document is a product policy, not legal advice.** Copyright, trademark, privacy, and antitrust/contract issues must be reviewed by qualified counsel for the target jurisdictions.
