<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Blank-Universe | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: e1b8fcc1e33a510112adab9094d4bc9f3b782eb7392619cf44a27be2c5fea615 -->

# Blank Universe

**Blank Universe** is the second default universe in Karacter 7.4. It is intentionally open-ended: no story, species, genre or visual aesthetic is imposed.

## 7.4 starter and retention rules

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

## John Doe: the minimal starting point

A clean installation includes **one character**, **John Doe**, in Blank Universe.

The default profile deliberately has:

- A name, universe membership and stable ID.
- **No polarities**.
- **No emotions** selected.
- **No motivation, values, fear, internal conflict, growth or visual signature** defined.

This is not an error or unfinished character. John Doe is a blank slate for creating your own personality model.

## A good first exercise

1. Select **Blank Universe** and **John Doe**.
2. Give John Doe a new name and role if you wish.
3. Under **Understand**, add just **two or three relevant polarity pairs**. You do not need to fill every possible axis.
4. Add one desire and one fear that can create tension.
5. Write a small relationship context and run a low-stakes scenario.
6. Decide whether any result belongs in **Story**.

You can also click **New character** to leave John Doe untouched and create additional Blank Universe profiles.

## Does Blank Universe stay blank?

Only the initial **starter profile** is minimal. Once you edit it or add more characters, the universe naturally becomes your own project. Karacter does not wipe changes during ordinary launches, and a deliberate deletion should not be undone by automatic reseeding after the initial migration.

## Template choice

A template is optional. If you use one, it supplies some defaults; it does not make Blank Universe part of King Klown. Universe membership and character personality remain separate concepts.

**Next:** [Universe Navigation](Universe-Navigation) · [Personality Polarities](Personality-Polarities)
