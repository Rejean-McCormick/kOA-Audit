<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Personality-Polarities | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: acc0687c22f0a85d7369193c019e012c9e24fb008019bb402d77ca8c0adbff8c -->

# Personality Polarities

Karacter's defining principle: **a tendency is not automatically a strength or a flaw**. Its usefulness depends on circumstances.

## Two linked 0–6 scales

Each axis has two named poles. The two sliders are linked:

```text
Prudence  [5 / 6]    Audace  [1 / 6]    5 + 1 = 6
Prudence  [3 / 6]    Audace  [3 / 6]    3 + 3 = 6
Prudence  [0 / 6]    Audace  [6 / 6]    0 + 6 = 6
```

Moving either slider automatically updates the other. No `+` or `−` ranking is used, and **neither end is morally superior**.

## What a score means—and does not mean

A score indicates a **habitual preference within the named context**, not ability, intelligence, courage, mental health, or human worth. `Prudence 5 / Audace 1` means this character usually *prefers a cautious approach* in the situations covered by that axis. It does **not** mean the character cannot be courageous.

This is an intentionally simplified creative model. Real people can be highly cautious in planning **and** audacious in action, and many named qualities are not true psychological opposites. Choose meaningful contexts rather than treating the axis as scientific measurement.

## Every pole has trade-offs

An axis can store:

- A **left and right label**.
- A context in which the axis applies.
- Visual cues for each pole.
- Situations where **each pole** may help.
- Situations where **each pole** may complicate things.

Example:

| Pole | Can help when… | Can complicate when… |
|---|---|---|
| Prudence | A risky decision needs verification | Urgent action is required |
| Audace | The team must explore an unfamiliar option | The consequences are poorly understood |

These are narrative possibilities, not verdicts.

## Editing axes

Open **Understand**, switch to **Studio** for the full profile, then customize any axis. You can rename both poles, revise contextual/visual descriptions, create new axes, remove axes and move axes **up or down**. **Explorer** shows a simplified subset of up to four axes; hidden axes are not deleted.

John Doe begins with **zero axes** by design. Add only what serves the character.

## How polarities affect simulations and art

The simulation engine uses these preferences as **one input** among values, fears, relationships, scenario stakes and story memories. It proposes multiple paths, not a single inevitable response. The image prompt uses selected visual cues to support a recognizable design; a still portrait cannot prove a psychological trait.

**Next:** [Simulations and Comparison](Simulations-and-Comparison) · [Visual Themes and Prompts](Visual-Themes-and-Prompts)

## Référence propriétaire — snapshot du 7 décembre 2026

Domain semantics; fictional characters only.

### Context is mandatory for interpretation

A standard axis has an `appliesWhen` text, such as "when facing uncertain opportunities" for Caution ↔ Boldness. Without context, the scale risks incorrectly implying that cautious characters cannot act bravely.

Example: **Caution 5 / Boldness 1** means "when choosing how to handle uncertainty, the character usually prepares and checks risks". It DOES NOT mean "the character is incapable of brave acts".

A different context can elicit a different choice without changing the baseline. A character can be analytical *and* quick to act; the axis only says which approach is preferred when the two are meaningfully in tension.

### Standard eight starting axes (editable templates)

| Template ID | Left | Right | Example applicable context |
|---|---|---|---|
| `caution-boldness` | Caution | Boldness | Facing uncertainty or potential danger |
| `reserve-expression` | Reserve | Expressiveness | Joining or contributing to social interaction |
| `reflection-spontaneity` | Reflection | Spontaneity | Responding to unexpected events |
| `familiarity-exploration` | Familiarity | Exploration | Encountering new possibilities |
| `objectives-relationships` | Task focus | Relationship focus | Deciding where to direct attention in a group |
| `containment-expression` | Emotional containment | Emotional expression | Showing personal feelings to others |
| `speed-patience` | Quick pace | Patient pace | Deciding how much time to devote to a task |
| `practicality-imagination` | Practicality | Imagination | Developing a first approach to a problem |

These are **creative contrasts**, not scientific psychological opposites. All can be renamed. A custom axis may be a contrast rather than a strictly opposing psychological dimension.

Source du dépôt : `docs/domain/02_POLARITIES.md` (extrait documentaire ; les résultats de test mentionnés sont ceux de la source, non réexécutés pour cette mise à jour).
