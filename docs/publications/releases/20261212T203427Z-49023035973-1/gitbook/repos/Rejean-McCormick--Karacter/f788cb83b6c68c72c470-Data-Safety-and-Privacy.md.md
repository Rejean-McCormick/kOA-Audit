<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Data-Safety-and-Privacy | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: 30a424529b84f532abe4b535d4c1acdbf0049278eed45edf8e3fcdfbfccc8f0c -->

# Data Safety and Privacy

Karacter is designed as an **offline-first, single-user local application**. Its ordinary editing and simulation workflows do not require an account or cloud database.

## 7.4 non-destructive migration and limits

> Source: `docs/RELEASE_7_4.md`. The scope, version and qualification limits of the cited source apply; no tests were rerun for this wiki update.

### Migration from v7.3

The previous default collections `kOA`, `King Klown · Kristal MEDIA` and `King Klown · Canon narratives` are unified into **King Klown**. The original collection metadata is retained under `extensions.previousUniverseCollections` for audit purposes. The migration occurs only once, using `extensions.universeLayout = "king-klown-blank-v1"`.

The character IDs, relationships, artwork, narrative histories, authored text and canonical source metadata remain unchanged. John Doe is only seeded once. A user who later deletes him does not see him return on reload. Previously saved sample **Mira** is preserved as an example; she is not seeded in a new installation.

Newly authored characters are assigned to the single visible universe when one is selected, otherwise the active character's universe (or King Klown). Standardized TXT/JSON/ZIP imports are aligned to the new layout, without restoring the old categories.

### Tests

Node unit and migration tests validate both the fresh and previously saved workspaces, the linked 0–6 polarity invariant, and the retained data. Chromium's isolated UI test confirms **King Klown (39)** and **Blank Universe (1)** are the only built-in universe buttons. The test environment did not allow certification of persistent IndexedDB across actual application restarts on a local HTTP origin.

## Where information lives

| Data | Normal location |
|---|---|
| Character profiles and universes | Browser IndexedDB workspace store |
| Relationships, simulations, canonical events | Same workspace store |
| Portraits and expression/action images | IndexedDB binary asset store |
| Language and active-character preferences | Workspace preferences |
| Downloaded TXT, JSON and ZIP | Folder chosen by your browser/device |

The browser origin matters: `file://...`, `http://localhost:8080`, and `http://127.0.0.1:8080` can use **different storage contexts**. Browser privacy settings or clearing site data can remove your records.

## Prevent data loss

1. Always keep a **complete backup ZIP** outside browser storage.
2. Wait for **Saved locally** after important edits.
3. If **NOT SAVED** appears, stop destructive work and use **Retry save**.
4. Before changing versions, browser profiles or ports, export a backup.
5. Verify a restoration with a real image and a story event before relying on it.

## Import, deletion and rollback

Deletion of a character and its linked images is designed to occur within one IndexedDB transaction. Import restoration is likewise designed to replace workspace data and binary assets transactionally. This protects against certain partial failures but does not protect against an erased browser profile, defective disk, malware, or loss of an unexported local collection.

A full JSON/ZIP restore **replaces** your current working workspace. Back up before confirming.

## Scope and limitations

- No built-in account synchronization, shared cloud project or multi-device merge.
- No guaranteed conflict resolution between two tabs editing the same local collection.
- No embedded image generator; a copied prompt may be submitted to an external service **only by your own action**.
- A full data-safety or accessibility certification on every real browser is **not claimed** by the current release.

For the software and supplied fictional character records, consult [Technical Reference](Technical-Reference) and [King Klown Universe](King-Klown-Universe).

**Next:** [Character Sheets and Backups](Character-Sheets-and-Backups) · [Troubleshooting](Troubleshooting)
