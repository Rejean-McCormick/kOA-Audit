<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Technical-Reference | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: bcd940863cceea366b03a21153de6babec95fae8c5dac2e18f9509b18f1b86ab -->

# Technical Reference — Karacter 7.4

## Universe migration and creative output (7.4)

Clean installation has King Klown (39 profiles) and Blank Universe (one intentionally minimal John Doe); All universes is a filter, not a universe. Migration merges the former default collections, retaining previous metadata, stable character IDs, authored content, relationships and visual assets. User-created universes are not deleted. John Doe is seeded once; deletion is respected. The 6.x proposed module layout in historical design notes is not the distributed 7.4 layout.

The browser workspace separates canonical/authored character state, simulation candidates, storage and explicit exports. A simulation or visual brief is not a change to the character canon. The optional UCKK candidate handoff is additive to the existing Ékole export; neither a candidate index nor a local review proves rights or publication approval. See [Creative Asset Candidates](Creative-Asset-Candidates) and [Character Sheets and Backups](Character-Sheets-and-Backups).

### Snapshot code landmarks (static review)

- `src/universes.js` — `johnDoe`, `align`, `ensureInstalled`, `visible`
- `src/storage.js` — `openDB`, `transaction`, `listAssets`, `openIfNeeded`
- `src/core.js` — `createCharacter`, `cloneCharacter`, `validate`, `updateAxis`
- `src/engine.js` — `normalized`, `sha256`, `sha256Fallback`, `relevantAxes`
- `src/creative-handoff.js` — `karacterCreativeCandidate`
- `src/ekole-export.js` — `karacterEkoleExcerpt`
- `tests/ui_smoke.py` — `inline_document`, `main`

Owner documentation: `docs/technical/01_ARCHITECTURE.md`, `docs/RELEASE_7_4.md`. Test files are present in the snapshot; their execution was not repeated for this wiki review.

## Snapshot contract reference

[Contract shapes in the snapshot](Snapshot-Contract-Reference). Local data descriptors; creative candidate review is not canonical acceptance.

**Snapshot references:** `docs/schemas/character.schema.json`, `docs/schemas/image-asset.schema.json`, `docs/schemas/backup.schema.json`.


This page summarizes the **current implementation**, not an earlier 4.5 file layout. For versioned contracts and detailed design rationale, use the main repository's `docs/` directory.

## Architecture

Karacter is a **client-side, no-build application** built with plain JavaScript and CSS. `index.html` loads the modules in `src/`. No cloud backend, login, or mandatory external image service is required.

```text
Karacter7/
├── index.html
├── assets/logo.svg
├── src/
│   ├── app.js                 # UI, screens, import/export flows
│   ├── core.js                # Character/workspace model and migration
│   ├── engine.js              # Explainable simulations and prompt logic
│   ├── narrative.js           # Canon events, memory, growth
│   ├── universes.js           # King Klown / Blank Universe alignment
│   ├── seed.js                # Initial examples
│   ├── kristal-pack.js        # Media-derived built-in profiles
│   ├── kristal-integration.js
│   ├── canon-pack.js          # Canon-derived built-in profiles
│   ├── canon-integration.js
│   ├── presets.js             # Twelve starting archetypes
│   ├── batch.js               # Image filename matching
│   ├── storage.js             # IndexedDB and JSON/ZIP backups
│   ├── txt.js                 # Character TXT import/export
│   ├── i18n.js                # FR/EN UI strings
│   └── styles.css
├── data/                       # Bundled JSON source packs
├── fiches/                     # Individual source-derived TXT sheets
├── docs/                       # Product and schema reference
├── tests/                      # Regression & optional UI tests
└── package.json
```

## Key data structures

A *workspace* contains characters, universes (collections), relationships, scenarios, simulation runs, comparisons, story events, visual themes, image metadata, and preferences. The stable **character ID** is the link target; display names can change.

A polarity stores a left score in **0–6**, and the right score is derived as **`6 - leftScore`**. Meaning is contextual; no moral ranking follows.

## Persistence model

**IndexedDB** is authoritative for the active workspace and image assets. Ordinary edits are coalesced; critical operations (image and workspace changes, deletion, full restoration) use transactions. Save-state feedback reports pending/saved/error. A small legacy localStorage reader is retained for one-time migration from older releases; localStorage is not the current primary workspace store.

## Backup formats

- **Application 7.4** exports **KaracterBackup schema v6** intentionally.
- Complete JSON includes workspace plus base64 image assets with SHA-256 integrity metadata.
- Complete ZIP contains an application JSON backup plus supporting TXT sheets and prompts.
- Individual TXT exports use `KARACTER CHARACTER SHEET v6` and include machine-readable JSON, but no artwork bytes or shared story timeline.

Custom compressed ZIPs may be unsupported by the built-in reader. Prefer an export generated by Karacter itself or import the extracted JSON.

## Tests

From the app root, with Node.js 20+ installed:

```sh
npm test
```

The `npm test` script runs the included Node-based model, narrative, storage, pack and universe tests without `npm install`. Optional Python browser smoke tests require a compatible Playwright/Chromium setup.

**Caveat:** isolated browser tests and IndexedDB test doubles do not certify persistence after a real browser is closed and reopened; test this on the actual target device.

## Wiki vs. repository documentation

The GitHub Wiki is a **separate Git repository**, typically `OWNER/REPO.wiki.git`. This wiki provides navigable user documentation. The main source repository's **`docs/`** holds versioned architecture decisions, requirements, JSON schemas and release notes. Keep them in sync when behavior changes.

**Next:** [Contributing and Development](Contributing-and-Development) · [Publishing the Wiki](Publishing-the-Wiki)
