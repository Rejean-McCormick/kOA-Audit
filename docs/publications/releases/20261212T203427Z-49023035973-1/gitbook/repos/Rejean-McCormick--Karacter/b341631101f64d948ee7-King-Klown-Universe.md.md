<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/King-Klown-Universe | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: 7d1bd3f7167b21875a561af2fe01f3398db77d7b4750e06eb30bb3c98f29cd9b -->

# King Klown Universe

**King Klown** is the unified built-in universe in Karacter 7.4. Its 39 profiles on a clean installation come from two separately documented source-based packs: **Kristal MEDIA** and **King Clown Canon**.

The former `kOA`, Kristal MEDIA, and Canon navigation groups are now a **single universe filter**. The provenance behind each character has *not* been collapsed.

## 7.4 unified King Klown collections

> Source: `docs/RELEASE_7_4.md`. The scope, version and qualification limits of the cited source apply; no tests were rerun for this wiki update.

### Product decision

The default universe navigation now has exactly two entries, ordered as:

1. **King Klown** — 39 profiles from Kristal MEDIA and King Clown Canon on a clean installation.
2. **Blank Universe** — **John Doe**, an intentionally minimal starter character (no polarities, no defined emotions, values, motivations, narrative conflict or visual signature).

The **All universes** filter is a view control, not an additional universe. Other universes created by an end user remain available and are never deleted by this migration.

### Migration from v7.3

The previous default collections `kOA`, `King Klown · Kristal MEDIA` and `King Klown · Canon narratives` are unified into **King Klown**. The original collection metadata is retained under `extensions.previousUniverseCollections` for audit purposes. The migration occurs only once, using `extensions.universeLayout = "king-klown-blank-v1"`.

The character IDs, relationships, artwork, narrative histories, authored text and canonical source metadata remain unchanged. John Doe is only seeded once. A user who later deletes him does not see him return on reload. Previously saved sample **Mira** is preserved as an example; she is not seeded in a new installation.

Newly authored characters are assigned to the single visible universe when one is selected, otherwise the active character's universe (or King Klown). Standardized TXT/JSON/ZIP imports are aligned to the new layout, without restoring the old categories.

## What is in the catalogue?

The incorporated profiles include King Klown and linked narrative manifestations, characters mentioned in media/story materials, and figures from the narrative canon. Some examples:

| Area | Examples |
|---|---|
| King Klown continuity | King Klown, Colin Row, other linked manifestations, Réjean McCormick |
| Narrative characters | Aïda Mansour, Aïda Éloïse, Elias, Gabriel Lajoie, other source-mentioned figures |
| Mythic narrative figures | Thot, Loki, Anansi, Amaterasu, Quetzalcoatl, Sun Wukong, among others |

The application also retains source-specific notes. **Not all named figures share one identity.** In particular, King Klown, Colin Row and Réjean McCormick must not be flattened into one interchangeable biography, even where the source describes a continuity between them.

## Canon vs. imaginative enrichment

The supplied records contain both **source-supported observations** and **creative interpretations** added for character design. These must remain distinguishable:

- **Source evidence:** references and descriptions traceable to the supplied canon/media archives.
- **Creative proposals:** personality scales, inferred motivations, aesthetic details, possible growth or fears added to make a playable character.
- **Unresolved questions:** ambiguities that should not be silently resolved as if established.

Where available, open the character's **Source and creative proposals** panel in **Create**. It displays the source summary, creative note and reference paths.

The 39 entries are **not an exhaustive claim** about every person mentioned in all unpublished or long-form manuscripts. Additional characters may be identified later through deeper source analysis.

## Relationships and manifestations

Relationships are links between distinct character records. A manifestation of one continuity should be distinguished from an independent person or an abstract concept. Places, works, publication records and worldbuilding systems are not automatically characters.

## Where is the detailed source documentation?

In the **main Karacter code repository**, see:

- `docs/universe/CHARACTER_INDEX.md` — initial media-derived character index.
- `docs/universe/KING_CLOWN_CANON_CATALOGUE.md` — canon-derived profiles.
- `docs/universe/SOURCE_MAP.md` — source mapping and provenance.
- `docs/universe/canon-profiles/` and `docs/universe/characters/` — individual profile notes.
- `data/king-klown-canon-character-pack.json` and `data/kristal-kk-media-pack.json` — bundled app data.

The **GitHub Wiki is a separate repository**, so these code files are cited as paths rather than broken relative wiki links.

**Next:** [Universe Navigation](Universe-Navigation) · [Inner World and Relationships](Inner-World-and-Relationships)
