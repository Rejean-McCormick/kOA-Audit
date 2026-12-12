<!-- Frozen source: https://github.com/Rejean-McCormick/Karacter/wiki/Inner-World-and-Relationships | commit: bf5dee0ff636f6c8cadaa9405c7aa1b24ff4f86c | SHA-256: a817058e57a14930990a2cfd497c365630ea2eadbcbc0ce7cfb1df1b1a4fe1d9 -->

# Inner World and Relationships

A convincing character is more than their slider positions. Their desires, fears, contradictions and relationships explain **why** they may choose one action over another.

## Inner world and narrative core

Use **Understand** to describe:

| Field | Creative question |
|---|---|
| **Motivation** | What usually gives this character momentum? |
| **Values** | What matters even when there is a cost? |
| **Fear** | What loss or uncertainty is especially difficult? |
| **Habitual reaction** | What is the first pattern we tend to see? |
| **Desire** | What do they consciously want? |
| **Need** | What might they need to learn or accept? |
| **Limiting belief** | What assumption is holding them back? |
| **Contradiction** | Where do their intentions and actions conflict? |
| **Turning point** | What event might challenge their worldview? |
| **Possible growth** | What change could follow? |

These fields are **author-created interpretations**; Karacter does not infer an objective diagnosis.

## Example: a paradox for King Klown

- **Desire:** protect the collective's freedom.
- **Method:** influence outcomes through playful misdirection.
- **Contradiction:** defending others' freedom while quietly influencing their choices.

This tension is narratively interesting even if his linked polarities are balanced. It is an **illustrative creative reading**, not a declaration that every source text confirms the same interpretation.

## Relationships

In **Understand → Studio**, add a link from one character to another. Supported relationship types include **friend, ally, mentor, protégé, family, rival, adversary, complex,** and **custom**. You can describe context, history, trust and sources of tension.

Relations link character **IDs**, not display names. Two characters can have the same name but remain different records. Deleting a character also affects connected relationships; back up before destructive edits.

## Relationships and simulations

In **Simulate**, optionally choose another character involved in the situation. Relationship context and approved events may influence candidate reactions. The engine does **not** automatically rewrite the relationship when it proposes a response; the author decides which event becomes canon.

## Growth and milestones

A milestone can describe an event and a possible shift in behavior or belief. Applying growth is a separate explicit action that updates the character's **limiting belief**, with an undo option. Polarity scores do not move automatically because a story event happened.

**Next:** [Story Memory and Growth](Story-Memory-and-Growth) · [Simulations and Comparison](Simulations-and-Comparison)

## Référence propriétaire — snapshot du 7 décembre 2026

Fictional character modelling, not psychological assessment.

### Emotion model

- `recurringEmotions[]` represents emotions that are familiar to a character, not immutable personality traits.
- `SceneReaction.feelings[]` represents emotions arising in one scene; these can be different and even contradictory.
- Multiple simultaneous emotions are valid (e.g., excitement and fear).
- Emotions are described with words; intensity MAY be an optional editorial tag but MUST NOT claim physiological precision.
- User-written emotion labels are allowed; predefined language-neutral IDs map to French/English visible labels.

### Relationship model

A relationship is an author-maintained narrative connection, not a measured compatibility score. Schema uses a **canonical workspace-level record** to avoid contradictory copies in two character records.

Proposed fields: `id`, `sourceCharacterId`, `targetCharacterId`, `type`, `label`, `context`, `history`, `trustNote`, `tensionNote`, `isReciprocalDescription`, `updatedAt`.

- `type` can be ally, rival, mentor, protege, family, friend, adversary, complex, custom.
- A directed relationship can exist from A to B without forcing B's feelings toward A.
- A reciprocal claim is explicit and may be described asymmetrically using notes.
- Personal relationship data does not vary when switching visual themes.
- A scenario can optionally reference one `targetCharacterId` to situate its stakes.

Source du dépôt : `docs/domain/04_EMOTIONS_AND_RELATIONSHIPS.md` (extrait documentaire ; les résultats de test mentionnés sont ceux de la source, non réexécutés pour cette mise à jour).
