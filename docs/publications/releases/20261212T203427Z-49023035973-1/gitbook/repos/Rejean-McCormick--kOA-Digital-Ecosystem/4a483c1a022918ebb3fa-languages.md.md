<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/multilingual/languages.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: 108d91d48f2c1b2125ba0677015f14cfd5a7d08a0cbd62cf46a65eb4050b9ae4 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../../../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../../../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# Language scope and capability matrix

> **Architecture cible — décision du 28 novembre 2026.** La cible commune est un diK fondé sur le miroir lexical universel Wikidata ; les matrices de capacités et états ci-dessous restent des observations historiques, pas les limites de la cible. Voir [la nouvelle référence](ARCHITECTURE_CIBLE_LANGUES_2026-11-28.md). Le texte historique ci-dessous décrit son contexte d’origine ; il ne doit pas être interprété comme la cible finale. Les contrats effectivement adoptés restent applicables jusqu’à leur révision explicite.


**DOCUMENTED, not a language certification register.** Scope membership is not capability proof. `outside_scope` and `outside_target` are not claims that a language is unsupported everywhere. Unknown is not false. The 25-code union is only the union of documented pilot/focus/active16 scopes, not the complete RGL. The Compendium's 15 model profiles describe engineering examples, not production support.

- Wordbench practical20: 14 focus languages plus Sqi Cze Pol Rus Hrv Gre (diagnostic selection); 15 probes each, 300 potential probes. The 14 focus languages reportedly produced 15 candidate outputs each on 3 November, not reviewed golds.
- Observatory: the same 14-language practical pilot intake, 210 candidates; no canonical release admission inferred.
- diK: 13 target locales, historical `no` retained; the GF `Nor` row is an orientation association only, not an approved locale mapping (`no`/`nb` must not be substituted).
- Phrase Ops active16: policy 128 technical probes, 121 advertised, 7 disabled. No fresh execution or per-language linguistic review established here.
- Defluens: 28 automated FR/EN candidates, 14 parity pairs, zero human linguistic reviews in the reported 5 November run; no release or activation reported for that run.
- Spek: FR/EN/IT fixture output, not certified SA output or publication permission.

| GF code | WB20 | WB focus / Observatory | diK target | Phrase Ops16 | Defluens FR/EN | Spek fixture |
|---|---|---|---|---|---|---|
| Afr | yes | candidate / intake | af | — | — | — |
| Cat | — | — | — | yes | — | — |
| Cze | yes | — | — | — | — | — |
| Dan | yes | candidate / intake | da | yes | — | — |
| Dut | yes | candidate / intake | nl | yes | — | — |
| Eng | yes | candidate / intake | en | yes | candidate | fixture |
| Est | yes | candidate / intake | et | yes | — | — |
| Fin | yes | candidate / intake | fi | yes | — | — |
| Fre | yes | candidate / intake | fr | yes | candidate | fixture |
| Ger | yes | candidate / intake | de | — | — | — |
| Gre | yes | — | — | — | — | — |
| Hin | — | — | — | yes | — | — |
| Hrv | yes | — | — | — | — | — |
| Ita | yes | candidate / intake | it | yes | — | fixture |
| Jpn | — | — | — | yes | — | — |
| Nno | yes | candidate / intake | nn | — | — | — |
| Nor | yes | candidate / intake | historical_no | yes | — | — |
| Pol | yes | — | — | — | — | — |
| Por | yes | candidate / intake | pt | yes | — | — |
| Rus | yes | — | — | — | — | — |
| Spa | yes | candidate / intake | es | yes | — | — |
| Sqi | yes | — | — | — | — | — |
| Swe | yes | candidate / intake | sv | yes | — | — |
| Tha | — | — | — | yes | — | — |
| Urd | — | — | — | yes | — | — |

The [CSV](languages.csv) also separates grammar evidence, lexical coverage, human review, activation and publication. Sqi has a specific historical compile/scenario checkpoint. Other per-language grammar census, approved lexical coverage, human review and active RuntimeSet are not established by this corpus. No row is marked certified. Owner exact language mapping and current runtime must be checked before use.
