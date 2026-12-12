<!-- Frozen source: https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/22e152421883d7985d912714449859833313c0fe/docs/2-Technical-Reference/40-integration/multilingual/ARCHITECTURE_CIBLE_LANGUES_2026-11-28.md | commit: 22e152421883d7985d912714449859833313c0fe | SHA-256: a850d22098ca5f08b17550007beec3265c8e9e9fc81290bc6a1382f605a94988 -->

# Architecture cible inter-applications

La spécification de référence est [ARCHITECTURE_MULTILINGUE_REFERENCE.md](ARCHITECTURE_MULTILINGUE_REFERENCE.md). Elle remplace l’ancienne stratégie d’extraction et distingue réserve universelle, profils de compilation, locale d’interface, connaissance et réalisation. Les travaux code sont dans [le registre séparé](CODE_A_METTRE_A_JOUR_MULTILINGUE.md). Les décisions historiques restent consultables dans les révisions Git.

# kOA — architecture multilingue de référence

**Référentiel de développement cible — 29 novembre 2026 (heure locale), export du 30 novembre UTC.** Les énoncés fonctionnels décrivent le système achevé à construire; ils ne sont pas un rapport de mise en service. Les seuls écarts, vérifications et adaptations de code sont recensés dans [registre consolidé](CODE_A_METTRE_A_JOUR_MULTILINGUE.md). Les anciens guides de version et rapports demeurent des preuves historiques. Les contrats versionnés, pins, locks, autorisations et décisions propriétaires en vigueur gouvernent l'exécution jusqu'à adoption formelle de leur révision.

## Architecture et flux de responsabilités

```mermaid
flowchart LR
 W[Wikidata Q/P] --> D[diK réserve et dictionnaires]
 E[EncyKlopedia / Skope / Médiathèque] --> D
 L[Lexèmes L/S/F et lexiques institutionnels] --> D
 K[Kristals / Framework / Kit] -->|références sémantiques| R[Résolution diK]
 D --> R
 R --> V[Konstellation]
 R --> P[Projection autorisée]
 K --> V
 K --> S[SemantiK Architect]
 R --> S
 S --> G[GF / RuntimeSet qualifié]
 G --> A[Spek]
 K --> A
 T[Arketype / recettes et slots] --> A
 A --> P
 P --> C[kristal-public / Konstellation Light]
 A --> O[Publications autorisées]
```

Les Kristals détiennent les connaissances, Framework leurs contrats et Kit leurs contributions; Manager inventorie, Kompiler compile, Kontainer conditionne, Kristalizer prépare les rapprochements. diK résout les représentations lexicales et ne possède pas les assertions. EncyKlopedia acquiert et indexe les ressources; Skope cherche/extrait; Médiathèque conserve les sources originales. Konstellation explore et affiche les graphes autorisés, Light consomme les projections publiques hors ligne. Spek compose les articles à partir des mêmes références et des recettes Arketype, avec réalisations SemantiK ou textes préconstruits revus. GF réalise la grammaire; WordBench qualifie les candidats, Defluens et Phrase Ops orchestrent, Observatory/LevelUpDiag observent, Runtime Orchestrator admet les RuntimeSets. DaaT/IK transfèrent des références et preuves sous profils; ni traduction, ni fusion canonique. Koali, Koali Spaces et Konfid gouvernent admission/composition/sécurité, non le sens. Les produits pédagogiques, opérationnels, narratifs et documentaires réutilisent les représentations pertinentes sans transférer leur autorité métier à diK. Le lecteur ne devient pas éditeur; le publisher ne devient pas source canonique.

## diK V6 — réserve permanente et matérialisation

Wikidata est la fondation lexicale universelle, pas un complément à une liste de Kristals. Le référentiel contient toutes les identités Q/P du snapshot, y compris celles sans libellé. Les numéros Wikidata se projettent dans l'espace réservé à cet alignement (`Q5 ↔ KQ5`, `P31 ↔ KP31`), selon le contrat propriétaire; `(namespace_id, semantic_id)` demeure l'identité complète. Un ancien KQ/KP ayant le même numéro dans un autre espace n'est pas automatiquement équivalent. KA/KS, assertions, valeurs et liens restent sous autorité Kristal. Redirections, suppressions et révisions sont des événements versionnés; les correspondances historiques acceptées, exactes et typées sont réutilisées. Une éventuelle migration est explicite et réversible.

Le dump local BZIP2 est extrait **une seule fois par snapshot**, toutes langues, dans une réserve compressée permanente par code exact. Les dictionnaires SQLite sont matérialisés à la demande (un par code plus registre commun), d'abord 6, 14, 80 ou toutes. La réserve subsiste après compilation; aucun nouveau parcours du dump pour une extension après validation complète. L/S/F sont des objets distincts de Q/P, avec liens de sens/lexèmes/formes et provenance. Les enrichissements et préférences natives sont séparés du miroir immuable; les libellés existants ne sont jamais écrasés silencieusement. La fédération réutilise V5.7/V5.8, Wiktionary/Kaikki, UniMorph, GF et les ressources EncyKlopedia attestées; aucun nouvel achat/téléchargement ni modèle IA local par défaut. ChatGPT ne complète que les lacunes et ambiguïtés réelles. Droits de redistribution distincts des preuves lexicales.

Stockage local : D: sources; W: copie vérifiée du dump, réserve et SQLite fermés; C: NVMe transactions, catalogue et atelier d'une langue à la fois. Contrôles de volumes, lots scellés, SHA-1 source, SHA-256 trames et sorties, reprise, réserve d'espace et audit. Relecture du préfixe compressé si interruption avant extraction complète. Aucun SQLite actif en écriture sur USB. Catalogue et sources sauvegardés; pas de suppression des anciennes données ni garantie de réparation matérielle. La copie W: alpha5 est réutilisée; les dérivés alpha7 sont indépendants des générations antérieures.

## Contrat multilingue commun

**La langue est une représentation, pas une identité.** Les objets, assertions, rôles, règles, références et autorisations gardent les mêmes identifiants et révisions lors d’un changement de langue. Les applications distinguent : (1) locale d’interface et messages, (2) langue des connaissances et termes (diK), (3) langue des textes sources, (4) langue de réalisation grammaticale ou éditoriale (SemantiK/GF/Spek). Ces quatre dimensions peuvent différer. Les libellés d'interface propres à un produit restent dans ses ressources i18n, non dans un dictionnaire sémantique concurrent.

Les profils sont **6 langues** (`fr en es it fi de`), **14 langues** (les six + `nl sv da no nn et af pt`), **80 langues** (sélection configurable) et **Toutes les langues**. Les profils applicatifs sont des engagements explicites par surface, pas des plafonds techniques. Une application peut consommer plus de langues si son contrat, ses ressources et ses gates le permettent. Les profils de compilation de diK ne portent pas les noms des applications. `mul` est hors quota, `nb` est un code auxiliaire de `no` et `nn` reste distinct. Les variantes et systèmes d'écriture sont conservés; le code source exact et la locale normalisée autorisée restent traçables. UTF-8, BCP 47 pour les locales applicatives, gestion du sens d'écriture, formatage des nombres/dates/unités, tri et recherche adaptés; ne jamais utiliser la forme normalisée comme preuve d'identité.

Pour une référence sémantique, l'adaptateur diK résout : libellé exact préféré selon la politique de provenance → variante autorisée (dont `no`→`nb`, `mul` uniquement si générique applicable) → `en` en italique dans un affichage non anglais → absence explicite. Le résultat conserve identité complète, révision, langue demandée, langue effective, mode, type de valeur, provenance, statut et droits. La présence d'un alias ou d'une description ne vaut pas libellé préférentiel. L'anglais de repli n'est jamais stocké comme traduction locale. Une ressource non compilée, un accès refusé, une indisponibilité E/S et une véritable lacune ne sont pas synonymes. Les valeurs structurées (dates, mesures, coordonnées, références, identifiants, `novalue`/`somevalue`) ont leur propre rendu; on ne leur invente pas des mots. Le repli lexical ne s'applique pas aux phrases ou documents entiers : une réalisation absente bloque sa publication ou apparaît explicitement indisponible.

Les textes attestés, curatés, reconstruits, candidats et générés restent distincts; liens exacts de même sens réutilisables sans revue répétitive, homographes non assimilés. Les clés de cache et manifests épinglent identité, révisions, langue, politique, périmètre et version du dictionnaire. En mode public ou hors ligne, utiliser une projection autorisée, minimale, immuable; aucun accès direct à une base privée et aucune publication implicite. Les identifiants d'erreur, les décisions de sécurité et les calculs sont indépendants de leur formulation humaine.

## Interface logique de résolution (exemple conceptuel, pas nouveau schéma wire)

Une demande associe une référence typée namespacée, révision, langue, politique éditoriale et périmètre. Un résultat lexical porte `requested_language`, `effective_language`, `mode`, `label`, `source_ref`, `source_revision`, `status`, `rights`, identité et révision du dictionnaire. Les noms de champs ci-dessus sont conceptuels : les adaptateurs les mappent sur les contrats propriétaires adoptés. `mode=english_fallback` commande l'italique, `mode=unavailable` signale l'indisponibilité; aucun test sur la graphie. Un résultat structuré transporte la valeur typée et son unité. Le client ne modifie pas le graphe ni les permissions. Une recherche textuelle renvoie des candidats typés; la sélection par ID lève les ambiguïtés.

## Parcours de bout en bout

1. Un Kristal contient un concept et une relation vers une autre identité, avec sources et révision; Kit/Framework valident le graphe, Manager inventorie les besoins lexicaux. La résolution diK ne change aucun KQ/KP/KA/KS.
2. Konstellation charge une vue autorisée, résout les mêmes IDs en fr/en/fi/etc. et conserve sélection, filtres, relations et navigation lors du changement de langue. Les alias aident à rechercher; un libellé absent utilise le pivot anglais italique, non une traduction fabriquée.
3. Arketype fournit la recette et ses slots sémantiques. SemantiK planifie le contenu puis la langue; diK propose les références lexicales et GF réalise via RuntimeSet qualifié. Les termes Q/P ne remplacent ni paradigmes ni grammaire. Spek assemble les réalisations épinglées et les éléments éditoriaux. Le canal `semantik_architect` exige preuves qualifiées; le canal `AI` préconstruit exige provenance et revue, jamais statut GF qualified; un canal par clé/langue. Aucun appel LLM/GF implicite dans Spek. Les phrases manquantes ne sont pas remplacées par des phrases anglaises.
4. Les publications publiques reçoivent seulement les artefacts et libellés admissibles (langue, révision, droits, hash); Publisher et kristal-public préparent les packs Light à six langues avec C4 et gates existants. Spek et Konstellation peuvent se référencer par article, identité, langue et révision stables, sans contourner autorisations. Le site public ne télécharge jamais le diK privé complet.
5. Les autres applications consomment les références et réalisations au niveau approprié; les outils techniques, diagnostics et sécurité ne chargent pas diK sans besoin métier. Les interfaces sont localisables indépendamment du moteur de données.

## Critères de fin transversaux

- Invariance de l'identité, du graphe, des références, des règles, de l'autorisation et des résultats métier entre langues; fixtures de collisions de namespaces et homographes.
- Tests de repli exact/variante/anglais/absent, `mul`, `no`/`nb`/`nn`, accents et écritures RTL; italique sur toutes les surfaces sémantiques; formatage structuré et `novalue`/`somevalue`.
- Mesurer couverture préférentielle réelle, variante, repli anglais, absence et valeurs structurées séparément; compter langue non matérialisée et indisponibilité séparément; dénominateurs explicites universel/portefeuille/surface; aucune extrapolation en preuve de certification.
- Séparer la disponibilité de libellés, la couverture éditoriale des documents, les capacités grammaticales et la qualification de RuntimeSets. Tests de parité du sens, non simple comparaison de chaînes.
- Tests de cache/révision, droits, non fuite, export minimal, offline, installation, audit et reprise. Aucune promesse de 100 % mondial à partir du portefeuille. Le profil 80 demeure configurable, pas une liste ratifiée.
- Conformité par contrat propriétaire, adoption explicite et tests d'intégration inter-dépôts avant release. Ne pas confondre documentation cible et état observé; les changements de code sont suivis dans le registre séparé.
