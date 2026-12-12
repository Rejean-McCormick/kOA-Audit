<!-- Frozen source: https://github.com/Rejean-McCormick/Konstellation-Light/blob/c4a9faaef2e68312d1458a2652121e21005d7ca6/docs/ai/AI_CONTEXT.md | commit: c4a9faaef2e68312d1458a2652121e21005d7ca6 | SHA-256: e2999470179ef3c48a90813b6d196f4a2f47a5696aedf28d9517d63417147a70 -->

<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

<!-- kOA Doc Server · Docs IA · lot 02 · rédaction dérivée d’une capture, à valider par le propriétaire -->
# Navigation IA — Konstellation-Light

> **Architecture cible — décision du 28 novembre 2026.** Light consomme la projection publique ML6 de diK, avec pivot anglais en italique ; les workflows historiques restent valides tant que le contrat cible n’est pas adopté. Voir [la nouvelle référence](../ARCHITECTURE_CIBLE_DIK_ML6.md). Le texte historique ci-dessous décrit son contexte d’origine ; il ne doit pas être interprété comme la cible finale. Les contrats effectivement adoptés restent applicables jusqu’à leur révision explicite.


**Rôle observé :** Lecteur statique et hors ligne de surfaces de collections v10 épinglées avec intégrité des octets.

**Autorité :** Light lit des artefacts admis; la décision de publier et les gates C4 restent chez leurs propriétaires.

**Provenance :** `SmartDump_20261120_221507.zip` → `Konstellation-Light_Code_snapshot.zip` (20 novembre 2026). Cette capture ne prouve ni la présence actuelle du dossier Windows, ni un déploiement, ni une qualification.

## Objet et état de cette fiche

La description ci-dessous est rattachée au `README.md` du snapshot; vérifier le code actif sur le poste. Cette fiche est un **guide de navigation**, non une spécification normative ni une validation de maturité.

## Processus conseillé

1. **Identifier la source et le profil.** Lire les limites du build, vérifier assets, collection pin et manifestes avant de produire ou partager le site.
2. **Contrôler l’autorité.** Light lit des artefacts admis; la décision de publier et les gates C4 restent chez leurs propriétaires.
3. **Préparer un environnement de test.** Utiliser les fichiers réels de la révision étudiée et des données fictives ou autorisées.
4. **Vérifier sans promouvoir.** Documenter commandes, périmètre, résultat, chemins et empreintes; ne jamais transformer une observation locale en preuve historique validée.
5. **Revue propriétaire.** Une publication, activation, import ou effet externe nécessite l’accord du propriétaire et les gates correspondants.

## Garde-fous particuliers

- Le snapshot décrit des limites d'actifs et de gate C4; ne pas considérer un build existant comme une validation nouvelle.
- N’inclure aucun secret, donnée personnelle, sauvegarde privée ou sortie de diagnostic non autorisée dans les exports Doc Server.
- Préserver l’intégrité des sources et des états historiques; éviter toute réécriture automatique des références.

## Sources d’orientation vérifiables dans le snapshot

1. [`README.md`](../../README.md) — source propriétaire présente dans le snapshot.
2. [`docs/ARCHITECTURE.md`](../../docs/ARCHITECTURE.md) — source propriétaire présente dans le snapshot.
3. [`docs/ALIGNEMENT_DISCOVERY_3_3.md`](../../docs/ALIGNEMENT_DISCOVERY_3_3.md) — source propriétaire présente dans le snapshot.
4. [`docs/ALIGNEMENT_KONSTELLATION_2026-10-26.md`](../../docs/ALIGNEMENT_KONSTELLATION_2026-10-26.md) — source propriétaire présente dans le snapshot.
5. [`docs/AUTOMATISATION_NAVIGATION_126.md`](../../docs/AUTOMATISATION_NAVIGATION_126.md) — source propriétaire présente dans le snapshot.
6. [`docs/BETA_PUBLIQUE_126_20261120.md`](../../docs/BETA_PUBLIQUE_126_20261120.md) — source propriétaire présente dans le snapshot.
7. [`docs/C4_PUBLICATION_INTAKE.md`](../../docs/C4_PUBLICATION_INTAKE.md) — source propriétaire présente dans le snapshot.
8. [`docs/DEPLOIEMENT.md`](../../docs/DEPLOIEMENT.md) — source propriétaire présente dans le snapshot.

## Compatibilité Framework

S’il y a une dépendance Kristal, lire la révision du Framework et le profil **effectivement adoptés** par ce dépôt. Les nouvelles conventions v11 (identités sémantiques, dictionnaires séparés, provenance) servent de référence lorsque compatibles; **ne pas bloquer** la navigation IA ni imposer la migration de données historiques pour cette seule raison.
