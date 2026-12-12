<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/02_ARCHITECTURE.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 95b1d09cf3831189c1dcbb0261f81db83f6825a14e69a7406187f8dddfc9ffae -->

# 02 — Architecture logicielle et données

Monolithe Python modulaire, registre SQLite local, adaptateurs aux référentiels en lecture seule et interface navigateur locale. Les modules échangent par des ports explicites et partagent une frontière transactionnelle.

```mermaid
flowchart TD
UI[Station / CLI / SDK] --> APP[Services applicatifs]
APP --> ACQ[Acquisition et ordonnanceur]
APP --> EXP[Exploration et audit]
ACQ --> ID[Identités et Human Mesh]
ACQ --> SRC[Sources et provenance]
ACQ --> KR[Assertions et facettes]
EXP --> KR
EXP --> ID
ID --> REF[Ports des référentiels]
SRC --> REF
KR --> STORE[Registre V9 / écriture sérialisée]
ID --> STORE
SRC --> STORE
ACQ --> STORE
KR --> PROJ[Projections en lecture seule]
```

## 2.1 Modules et responsabilités

Les noms ci-dessous sont des frontières cibles, non des fichiers déjà présents. Un module expose une petite interface publique, ne modifie pas directement les tables privées de ses voisins. Un service applicatif peut orchestrer une transaction commune ; aucun HTTP interne obligatoire.

| Domaine | Responsabilité | Interfaces conceptuelles |
|---|---|---|
| catalog | Branches, concepts, hiérarchies, labels, mappings candidats et version | resolve_concept, branch_concepts, catalog_epoch |
| identity | IDs internes, références externes, classification, résolution sûre | resolve_external, register_verified_ref, identity_context |
| mesh | Relations et contributions, événements, lieux, périodes ; lecture inverse | neighbors, contributions, timeline, locate |
| sources | Révisions, texte exact, localisation, intégrité, droits | resolve_page, fetch_revision, verify_quote |
| knowledge | Assertions, preuves, occurrences, facettes ; identités exactes | add_assertion, attach_evidence, attach_facet |
| discovery | Routes, candidats, budgets de travail locaux, checkpoints | discover, eligible_stock |
| noise | Exclusions contextualisées, simulations, apprentissage | simulate_rules, apply_rules |
| production | Modes, postes, missions, réservations, réception | start, pause, prepare, ingest, cancel_ready |
| quality | Couverture, signaux, revue et audit | inspect, compare, report |
| projections | Lecture dérivée pour les partenaires | export_view, resolve_lineage |
| platform | SQLite, chemins, verrous, fichiers, journal, configuration | transaction, publish_file, backup, health |

Organisation : `encyk_v9/domain`, `application`, `adapters/{sqlite,wikidata,wikipedia,zip}`, `station`, `sdk`, `tests`, `docs/v9`. Les contrats, le schéma et les mises à jour de schéma V9 sont versionnés dans le dépôt.

## 2.2 Modèle logique minimal

| Objet | Clé et contraintes cibles |
|---|---|
| Node | ID interne stable ; type(s) et qualification ; label non unique |
| ExternalRef | namespace + identifiant externe ; résolution non ambiguë ; provenance et époque |
| SourceRevision | origine + page + révision, texte exact et hash ; immuable |
| Claim | ID déterminé par identité exacte ; sujet, prédicat, objet typé, contexte et énoncé ; privé |
| Evidence | assertion + révision + position ; citation exacte ; plusieurs preuves possibles |
| Occurrence | mission + index de fait ; conserve l'observation d'acquisition et sa provenance |
| Facet | assertion + branche + concept ; couple du catalogue valide |
| Contribution / Event | projection ou objet identifié relié aux assertions justificatives ; rôle, participants, lieu, intervalle |
| Candidate / Route | source potentielle globale + routes multiples (branche, concept, méthode, ancre, chemin, version) |
| Mission / Manifest | ID, génération, contrat, sources, périmètre, empreinte ; immuable après création |
| Reservation | clé page globale (origine + page) pour une mission active, avec révision fixée |
| Receipt | mission + hash retour + résultat durable ; import unique |
| Lane / Mode | affectation persistante séparée de la mission et de la connaissance |
| Coverage | mission + source ; déclaration et mesure distinctes |
| Operation | événement opérationnel borné, résultat et corrélation par lot |

Une source peut être liée à plusieurs assertions et plusieurs candidats/routes ; une assertion peut recevoir plusieurs sources. Une vue de branche compte les assertions distinctes associées à la branche, non les occurrences. Les totaux de branches peuvent se chevaucher. L'index du graphe est dérivé des assertions ; une arête inverse est un parcours, pas une nouvelle affirmation.

## 2.3 Stockage physique et cohérence

SQLite : clés étrangères activées sur chaque connexion ; un écrivain autorisé à la fois, transactions courtes, `BEGIN IMMEDIATE` pour réservation et import, WAL si qualifié sur disque local, `busy_timeout` borné, lecture cohérente. Indexer identité externe, sujet, objet entity, facettes, candidats admissibles, réservations, révisions, reçus et occurrences. Vérifier les plans de requête avant d'ajouter des optimisations. Ne pas scanner le dump à chaque poste ni lire l'ensemble du patrimoine pour un voisinage.

Stocker le texte exact dans `source_revisions.body` pour la première implémentation. Externaliser les gros textes en blobs adressés par hash seulement si les mesures le justifient ; publier alors atomiquement le fichier avant sa référence, vérifier sa présence et préserver son immutabilité. Une seule autorité des sources ; contexte commun fourni une fois par conversation.

La configuration de mode, les affectations et l'identifiant de génération doivent être durables. Un registre contient son identifiant, sa version de schéma, ses références d'époque et sa marque d'initialisation. Le lanceur vérifie cette identité et le chemin attendu avant toute écriture. Un registre absent ou incompatible ne doit jamais être recréé silencieusement.

## 2.4 Patterns proportionnés

Modular Monolith et Ports & Adapters structurent le code. Idempotency et Claim Check structurent les échanges ZIP. Bulkhead isole les erreurs locales ; la base conserve une cohérence transactionnelle unique. Budgets techniques, dégradation explicite et métriques limitent les attentes. Livrer une tranche verticale qualifiée avant généralisation ; ne pas multiplier les couches par anticipation.
