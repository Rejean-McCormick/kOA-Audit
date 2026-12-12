<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Character-Sheets-and-Backups | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: 5f9527b7a53d68736a29b090aa2c0a00113189d18fdefa114d48a6b6137efc14 -->

# Character Sheets and Backups

Karacter is local-first. Your working library lives in browser storage; **external backups are essential**.

## Pick the right export

| Format | Intended use | Image bytes? | Complete shared timeline? |
|---|---|---|---|
| **Character TXT** | Edit or share one character | No | No |
| **Story TXT** | Read or share a character's accepted events | No | Not a full workspace |
| **Comparison TXT** | Share two reactions under shared conditions | No | No |
| **Prompt TXT** | Reuse image-generation instructions | No | No |
| **Complete JSON** | Restore whole working library | **Yes** | **Yes** |
| **Complete ZIP** | Portable workspace backup with companion TXT files/prompts | **Yes** (in `karacter-backup.json`) | **Yes** |

## Export a complete ZIP backup

1. Wait for **Saved locally** in the top bar.
2. Open **Backup / Export**, then choose the complete ZIP option.
3. Save the downloaded file outside the app folder, ideally with a date in your backup directory.
4. Keep more than one recent copy. Test restore in a separate browser profile or local origin before relying on it.

The full ZIP normally contains `karacter-backup.json`, a manifest, per-character sheet copies and prompts. The JSON carries **image bytes and SHA-256 checksums**, character records, story events, runs, relationships and other workspace data.

## Import a standardized file

Version 7.4 has **one Import file action**, not one import button per bundled universe.

- **Character TXT:** adds or replaces a single character after confirmation. Portrait bytes and shared story history are not contained in the TXT; be careful when replacing an existing ID.
- **Complete JSON/ZIP:** previews an import and then **replaces the current workspace** after confirmation. Take a safety backup first.
- **Earlier Karacter backups:** supported formats can be migrated; review any warnings and the character data afterward.

**Important:** the ZIP you download for this **GitHub Wiki** is *not* a Karacter application backup. Do not feed `Karacter.wiki.zip` into **Import file**.

## TXT editing details

A current character export begins:

```text
KARACTER CHARACTER SHEET v6
```

Plain-text sections such as `[NAME]` and `[MOTIVATION]` are paired with a machine-readable `[JSON_RECORD]` section. Keep the markers and JSON valid if you edit it manually. Each polarity stores an integer left score from **0 through 6**; the right score is derived as `6 - leftScore`.

The current `src/txt.js` exporter emits the unadorned header shown above and the `[JSON_RECORD]` / `[/JSON_RECORD]` delimiters; there is no closing sheet marker. The parser applies visible fields such as name and role to the decoded JSON and checks the ID, name and integer left scores (0–6). Edit nested data in the JSON record, not in invented human-readable axis blocks. The imported ID comes from the JSON, not the edited name.

**Specification drift:** `docs/technical/07_TXT_SHEETS.md` describes a different v6 header, closing marker and `[MACHINE_JSON]` block, plus named-axis matching/conflict handling. Those are documented intentions, not the current `src/txt.js` format. Do not substitute these delimiters for actual exports; the current v6 parser requires `JSON_RECORD`. The legacy parser recognizes its v4/v4.x/v5 markers separately.

The TXT sheet's **v6** label is a portable data format version, **not** the Karacter 7.4 application version.

## What happens if an import fails?

The current implementation uses IndexedDB transactions for workspace and artwork writes, aiming to avoid partially restored data. A visible **NOT SAVED** warning means local persistence has failed; do not close the tab assuming changes were committed. Save/export a safety copy and use **Retry save**.

## After restoring

Check universe counts, one edited character, one accepted story event, and at least one image in each relevant theme/mode. Local browser behavior on your device still needs direct validation after closing and reopening the browser.

**Next:** [Data Safety and Privacy](Data-Safety-and-Privacy) · [Troubleshooting](Troubleshooting)

**Sources:** `src/txt.js`, `docs/technical/07_TXT_SHEETS.md`. See [Technical Reference](Technical-Reference).
