<!-- Frozen source: https://github.com/Rejean-McCormick/SemantiK-Architect/blob/a90c3832f3afb269ad8829b597cb0b2913588d3c/docs/22_DIK_FEDERATED_REGISTRY_READONLY.md | commit: a90c3832f3afb269ad8829b597cb0b2913588d3c | SHA-256: 2b49cd11416a0512bb38fbfe671c1597e0c483208eb7bc2535f096b1f3c31768 -->

<!-- kOA-dik-v6-cible-20261128:begin -->
> **Architecture cible kOA / diK V6 — 28 novembre 2026.** Lire [la cible de ce dépôt](ARCHITECTURE_CIBLE_DIK_V6.md). Wikidata exhaustif est le socle de diK ; les 14 langues de référence et l’alignement namespacé constituent la cible, non une activation. Les états de version et contrats ci-dessous restent applicables à l’exécution jusqu’à leur révision explicite.
<!-- kOA-dik-v6-cible-20261128:end -->

# SemantiK Architect ↔ diK — précontrôle sémantique candidat

**Statut : contrat d'ingénierie à qualifier, pas un changement des locks existants.**

L'ADR-0013 *Wikidata primary generic lexical authority* reste applicable au
lexique générique : Wikidata L/S/F ≠ Wikidata Q/P ≠ KQ/KP des Kristals.
Le nouveau registre diK référence des `Q/P` exacts et revus en provenance du
Framework ; il ne sert ni de grammaire, ni de réalisation textuelle, ni de
preuve d'acceptation de candidat lexical.

`python tools/dik_federation_preflight.py --dir <dossier diK>` vérifie le
manifeste et la base dérivée **en lecture seule**. Une réponse
`validation=INTEGRITY_ONLY` n'équivaut pas à une disponibilité dans
`LexicalKnowledgePort`, ne crée pas de LexicalBinding, ne contourne pas le
policy order `demande > domaine > projet > Wikidata > GF générique`, ne valide
aucun RuntimeSet et n'active aucun fallback linguistique.

Le périmètre diK cible 13 langues (`en fr es de nl sv da nn fi et af it pt`),
mais les anciens artefacts 14 langues (y compris `no`) demeurent historiques.
Le domaine de SemantiK ne doit ni remplacer `no` par `nb`, ni déclarer une
langue supportée sur la simple présence d'une entrée de registre.

Une intégration ultérieure exige contrat propriétaire de port, conformance,
sens lexical vérifié, provenance/licence et tests d'intégration explicites.
