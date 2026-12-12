<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal/wiki/Private-Care-Episode | commit: ce7bf859c2d59e5b7b4302e741120a305d415d60 | SHA-256: d3822d7c4f40ad48dbe5b045d0008faf1c735fa1d59e3ccc0c0a17835276ae8f -->

# Private care episode

An episode follows a consultation or problem and its subsequent work. MediKristal stores the current intake under `EpisodeIntake` in `mk_entities` and keeps its revisions in `mk_entity_revisions`. The unified demonstration activates the workflow on that same record. Clinical and operational contexts, corrections and decisions can be read at their relevant revision.

| Arketype candidate | Use in the dossier |
|---|---|
| ARK-19 · dossier-suivi | Organizes reasons, questionnaire answers, exams, results and decisions. |
| ARK-11 · registre-evenementiel | Preserves the chronology and references to individual revisions. |
| ARK-08 · diagnostic-causal | Structures the relationship between hypotheses and the observations or results used to evaluate them. The 2.2 evaluation is synthetic. |

The composition follows the candidate `dossier-medical` recipe. PostgreSQL remains the authoritative record. **Dossier d’épisode privé** derives a view and JSON export from the episode. The export identifies its revision and carries a SHA-256 digest. The payload is available only to actors who have access to the episode and the corresponding read and export rights.

The route is `GET /api/v2/intake/episodes/{id}/casefile`. The `revision` parameter selects an earlier view. Profile 2.0 includes the demonstration workflow. The intake-only projection remains available in profile 1.0. The corresponding 2.0 schema is `contracts/episode-de-soins-v2.schema.json` in the release.

A native Kristal export would require a pinned artifact profile and verification in its intended private reader. Public knowledge publication follows a separate, governed workflow for shareable material.

[Run the episode](Unified-Episode-Demo) · [Knowledge lifecycle](Kristal-Lifecycle-in-MediKristal)
