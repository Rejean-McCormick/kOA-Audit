<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/blob/e91a6a2bffc4e88f5a5e7ce67df49eec0b00ec94/docs/IMPLEMENTATION_STATUS.md | commit: e91a6a2bffc4e88f5a5e7ce67df49eec0b00ec94 | SHA-256: bf9df3005ee23e7c764c927168a4a8afe33d1111171dc67b9819e06dc69501bd -->

# Karacter 7.0 — Historical implementation status

> **Historical evidence (7.0–7.1):** the current source version in the 23 November 2026 capture is **7.4.0**. This page retains its original local-test limitations and does not establish fresh 7.4 runtime qualification. See [release 7.4](RELEASE_7_4.md) and [root README](../README.md).

## Implemented in the repository

The following code is present and exercised by automated checks: linked 0–6 polarities, authored character information, 12 templates, custom axes and ordering, context-sensitive candidate reactions, two-character comparisons, canonical story events, later-memory references, explicit belief-growth apply/undo, relationship notes, three prompt modes, themes, crop preview, batch file matching, local gallery, bilingual interface, character TXT, full JSON/ZIP, v5/v6 migration and transactional IndexedDB APIs.

## Verification performed here

- `npm test`: core, engine, migration, old/new TXT, ZIP, SHA-256, transactional storage double, narrative memory and safe batch association.
- `python tests/ui_smoke.py`: isolated Chromium UI, axes, simulations, FR/EN and small viewport.
- `python tests/ui_story.py`: isolated Chromium, accepted story event, later memory, axis ordering, 12 templates and five main views, using **mocked storage**.
- JSON schemas and a representative story-extended workspace validated with a local JSON schema resolver.

## Not yet independently verified

- IndexedDB close/reopen from a genuine localhost or HTTPS origin on a physical machine. The browser automation sandbox blocks local navigation; isolated UI smoke tests use an in-memory or unavailable DB.
- Cross-device restore with real photos and very large ZIP files.
- Screen-reader and physical device keyboard/touch audit.
- Concurrent-tab merge handling: the application is intended for single-tab editing.
- Long-running stress/performance profiling on thousands of story events and large pictures.

## Honest release classification

**Feature-complete local creative release candidate**, not security-audited production software or psychological software. Keep exporting full ZIP backups; avoid treating the browser database as the only copy of your work.

## 7.1 Kristal import (2026-10-30)

The King Klown MEDIA 4.2.0 archive supplied by the user has been converted into a **creative and source-aware 19-profile pack** with 18 relationship records. Each record contains evidence references and explicit creative-proposal markings. New workspaces include the pack. Existing workspaces can import it without losing edited profile text or portraits; repeat imports are idempotent. No original image assets were available. This is a **downstream editorial interpretation**, not an update to the Kristal canonical repository. See `RELEASE_7_1.md`.
