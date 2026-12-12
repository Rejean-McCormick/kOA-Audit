<!-- Frozen source: https://github.com/Rejean-McCormick/Skope/blob/96f60b0953cb7e935cd1fe4e1dc4f2b7b6bfa3f9/docs/ai/AI_CONTEXT.md | commit: 96f60b0953cb7e935cd1fe4e1dc4f2b7b6bfa3f9 | SHA-256: 6a2a02f0cecfc8ad8ea29ca2d61119c72438c959a84566c2c361ffd4e8748c6b -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<!-- kOA Doc Server · Docs IA · lot 02 · rédaction dérivée d’une capture, à valider par le propriétaire -->
# Navigation IA — Skope

**Rôle observé :** Recherche locale de candidats, inventaires QID et intake non canonique EncyK.

**Autorité :** Skope prépare des candidats; inventaire, source brute et identité approuvée sont des niveaux distincts.

**Provenance :** `SmartDump_20261120_221507.zip` → `Skope_Code_snapshot.zip` (20 novembre 2026). Cette capture ne prouve ni la présence actuelle du dossier Windows, ni un déploiement, ni une qualification.

## Objet et état de cette fiche

La description ci-dessous est rattachée au `README.md` du snapshot; vérifier le code actif sur le poste. Cette fiche est un **guide de navigation**, non une spécification normative ni une validation de maturité.

## Processus conseillé

1. **Identifier la source et le profil.** Définir le périmètre, vérifier sources préexistantes, explorer le graphe borné puis approuver explicitement l'intake.
2. **Contrôler l’autorité.** Skope prépare des candidats; inventaire, source brute et identité approuvée sont des niveaux distincts.
3. **Préparer un environnement de test.** Utiliser les fichiers réels de la révision étudiée et des données fictives ou autorisées.
4. **Vérifier sans promouvoir.** Documenter commandes, périmètre, résultat, chemins et empreintes; ne jamais transformer une observation locale en preuve historique validée.
5. **Revue propriétaire.** Une publication, activation, import ou effet externe nécessite l’accord du propriétaire et les gates correspondants.

## Garde-fous particuliers

- Release candidate non prouvée pour données D: à grande échelle; aucune publication canonique automatique.
- N’inclure aucun secret, donnée personnelle, sauvegarde privée ou sortie de diagnostic non autorisée dans les exports Doc Server.
- Préserver l’intégrité des sources et des états historiques; éviter toute réécriture automatique des références.

## Sources d’orientation vérifiables dans le snapshot

1. [`README.md`](../../README.md) — source propriétaire présente dans le snapshot.
2. [`docs/README_FR_STANDALONE_ARCHIVE.md`](../../docs/README_FR_STANDALONE_ARCHIVE.md) — source propriétaire présente dans le snapshot.
3. [`docs/README_STANDALONE_014_ARCHIVE.md`](../../docs/README_STANDALONE_014_ARCHIVE.md) — source propriétaire présente dans le snapshot.
4. [`docs/UNIFIED_1_0_OPERATIONS.md`](../../docs/UNIFIED_1_0_OPERATIONS.md) — source propriétaire présente dans le snapshot.
5. [`docs/ALIGNEMENT_LOT1_2026_10_27.md`](../../docs/ALIGNEMENT_LOT1_2026_10_27.md) — source propriétaire présente dans le snapshot.
6. [`docs/MIGRATION_SKOPE_ARKETYPE.md`](../../docs/MIGRATION_SKOPE_ARKETYPE.md) — source propriétaire présente dans le snapshot.
7. [`docs/SCOPE_GEOGRAPHIQUE_AMERIQUE_DU_NORD_0_13_11.md`](../../docs/SCOPE_GEOGRAPHIQUE_AMERIQUE_DU_NORD_0_13_11.md) — source propriétaire présente dans le snapshot.

## Compatibilité Framework

S’il y a une dépendance Kristal, lire la révision du Framework et le profil **effectivement adoptés** par ce dépôt. Les nouvelles conventions v11 (identités sémantiques, dictionnaires séparés, provenance) servent de référence lorsque compatibles; **ne pas bloquer** la navigation IA ni imposer la migration de données historiques pour cette seule raison.
