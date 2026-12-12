<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/18_STATION_PARCOURS_CONTRATS.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 3a04e2818f5498556c286c7a7a69e4674b0a4e85ea9df320b92bc09b9c58e9c8 -->

# 18 — Station native : parcours, états et interfaces de service

## 18.1 Architecture d'interaction

Quatre espaces structurent la Station. Chaque intention possède une route de navigation stable ; les vues secondaires sont contextuelles, pas des versions concurrentes de la même action.

| Espace | Destination interne | Fonctions et accès |
|---|---|---|
| Produire | Centre de production (défaut) | 10 postes, état actif, corpus, Copier+ZIP, dépôt multi, progression ; erreurs orientées vers Qualité |
| Produire | Configurer | concentré/dédié, mémoire indépendante, preset UNESCO, échange de postes, pause globale/locale, transition et aperçu |
| Produire | Découverte | stock, raisons de poste libre, lancer un lot sans mission, pause de découverte ; réglages techniques dans panneau avancé |
| Explorer | 88 perspectives | synthèse, recherche, tri, détail concept, candidats, sources, assertions, export de portée |
| Explorer | Human Mesh | recherche globale, personnes, rôles, contributions, événements, temps/espace ; détails sourcés et référence externe |
| Explorer | Sources et référentiels | révision immuable, preuves, facettes et vues fédérées, provenance et export privé |
| Qualité | Pertinence / NOISE | lot multibranche, stock, calibration, apprentissage SEL, aperçu et activation |
| Qualité | Missions / Exceptions | densité, contre-analyse, refus, réparation ciblée, complément, réexamen HOLD |
| Qualité | Maturité / Démo | six axes, lacunes, comparatif, historique, import audit, revue et dossier démo |
| Administration | SmartAudit / Santé | export unique, scans rapides/profonds, plan d'incidents et diagnostic intra-V9 |
| Administration | Bibliothèque / Référentiels | état de compilation, versions et chemin des index, autorité des îlots externes |
| Administration | Exploitation | prévol, sauvegarde V9, état du writer, journaux, config, fermeture ordonnée |

Une consultation Explorer ne change ni l'affectation du poste ni le scope de la découverte. Les actions depuis une fiche de branche portent explicitement son ID ; afficher le contexte de production à côté, sans bouton de chargement global requis. L'opérateur peut exporter une branche inactive. La sélection temporaire dans une vue est un filtre de lecture, non une configuration d'ordonnanceur. Après actualisation, conserver navigation et filtres ; état opérationnel provient du serveur.

## 18.2 Cycle normal, variantes et exceptions

1. Bibliothèque commune : à la création d'une conversation, un bouton Copier le contexte. Le téléchargement indépendant reste accessible. Compilation réservée au changement explicite de version/empreinte ; afficher l'ancienne bibliothèque qualifiée tant que la nouvelle n'est pas prête.
2. Activer le mode souhaité. Présenter les dix postes avec branche affectée, mission courante, SEL/ENR, taille (candidats ou articles et mots), état et raison. Le preset initial UNESCO garde l’ordre du chapitre 07 ; les deux configurations restent indépendantes.
3. Copier+ZIP : produire un prompt exact, ZIP identifié, clipboard Windows fichier+texte si possible ; fallback visible et téléchargement direct. L'état « transmis » signifie acte local confirmé, non preuve de réception ChatGPT. Un clic répété ne crée pas de mission. Les prompts et ZIP peuvent être consultés sans modifier le statut.
4. Déposer les retours : en groupe, ou un seul ; possibilité d'export groupé des SEL pour un usage externe, sans transformer les missions originales en une seule. Un ZIP groupé est un transport de ZIP, pas un contrat fusionné ; manifest avec IDs et hashes, pas de changement de SENT par simple export.
5. Accuser réception par fichier, reconnaître par contenu, pas par numéro de poste ou nom de fichier. Après dépôt, conserver un identifiant de lot et le nombre de fichiers attendus/reçus/refusés ; si scellé incomplet, le signaler. Reprendre une session interrompue avec l'état persistant du lot, pas la mémoire de l'onglet.
6. Le writer traite les retours, puis renouvelle automatiquement selon le mode actif. Les erreurs ne bloquent pas tous les postes. Le libellé « Tous les retours traités » n'est vrai que si tous les fichiers déclarés sont terminaux ; « prêt à poursuivre » peut être vrai pour d'autres missions ouvertes. Afficher séparément import, préparation et disponibilité.

Pause conserve les missions et permet leur import. Suspension d'une perspective arrête la création de nouvelles missions dans son périmètre ; possibilité explicite de libérer les postes en parquant des missions V9 (sans libérer leurs réservations globales). La réactivation rattache les missions compatibles aux postes configurés ; en cas de place insuffisante, elles restent visibles et importables dans un panneau Missions conservées. Une annulation est différente d'une suspension : confirmation et motif, remise en stock selon état antérieur, journal durable ; SENT protégées contre toute annulation automatique. Une annulation manuelle SENT est exceptionnelle, avec avertissement que le retour tardif sera isolé ; pas de transfert de provenance vers une nouvelle mission.

Une campagne peut être mise en pause ou déclarée suffisante pour un objectif explicite, réversiblement. Aucune branche n’est déclarée scientifiquement terminée. Passer à une autre perspective modifie explicitement la configuration. Afficher les travaux restants avant suspension ; les HOLD ne bloquent pas la pause.

## 18.3 Fiche Human Mesh et référence externe

Séparer catalogue humain de référence (index externe) et Mesh actif (identités vérifiées, liens et assertions). Afficher deux comptages si disponibles. Pagination par clé stable, recherche label/alias avec langue et filtre, QID exact. Fiche : identité interne, références et vérification, contributions et relations orientées sourcées, facettes, temps/lieu qualifiés, sources et statut. Ne pas synthétiser d’assertion inverse. Homonymie, fusion incertaine et classification douteuse restent à examiner.

Le bouton « Voir / exporter la notice Wikidata originale » récupère la notice complète uniquement si le lecteur local d'index/dump est qualifié. Déclarer époque, taille, hash et source ; si index rapide absent/incompatible, état indisponible, jamais une fausse notice complète dérivée du compact. Le compact suffit à certaines recherches, pas à reproduire le JSON brut. La fiche de Mesh n'attend pas le chargement de la notice complète. La récupération est bornée en mémoire et temps, en lecture seule ; pas de recopie massive du dump dans le registre V9. Liens externes distincts des assertions et de la preuve documentaire.

## 18.4 Services, HTTP et CLI

Les services natifs versionnés sont partagés par HTTP local et CLI. Les lectures sont pures, sauf collecte technique explicitement documentée ; un GET ne compile ni ne change un pack. Les POST longs rendent un identifiant d’opération et un statut initial, avec progression consultable. Erreurs : `code`, `message`, `scope`, `retryable`, `operation_id`, aide actionnable. Les actions synchrones sont rapides. Toute écriture utilise la couche transactionnelle ; aucun SQL direct depuis JS. Lecture cohérente, commandes bornées et idempotentes lorsque pertinent. Les IDs opération, mission, lot, source et génération ne sont pas interchangeables.

Conserver serveur loopback uniquement, token de session, validation origine/host, limites des corps et des ZIP, contrôle méthode et type MIME, protection chemin et noms de fichiers, anti-XSS dans les champs de corpus. Le token ne figure jamais dans SmartAudit ni dans un ZIP de mission. Les exports CSV protègent les cellules de formules. L'interface ne construit pas une commande shell à partir d'un texte de source. Tester fermeture propre lorsque file et writer sont inactifs ; si incident, message explicite et moyen de consulter les reçus. Les clients CLI ont les mêmes garde-fous que le navigateur (mode et verrou d'écriture inclus).
