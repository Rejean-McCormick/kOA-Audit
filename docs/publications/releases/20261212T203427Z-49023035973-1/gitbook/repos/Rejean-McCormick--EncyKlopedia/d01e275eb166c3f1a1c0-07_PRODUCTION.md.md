<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/07_PRODUCTION.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 304e8120cba47a18b5b6bc1556930d21e2828a8cb9fb500a4594839872843695 -->

# 07 — Production bimodale et ordonnanceur

## 7.1 Deux politiques de répartition, un registre

La production concentrée mutualise les dix postes sur une branche choisie ; la production distribuée dédie un poste à une perspective, sans rotation arbitraire. Les connaissances sont indépendantes du mode. Les deux configurations sont mémorisées indépendamment ; consulter une autre branche dans Explorer ne modifie jamais la production. Au démarrage, la configuration est visible, mais la production démarre en pause jusqu'à activation explicite.

| Poste | Préréglage UNESCO | ID |
|---:|---|---|
| 01 | Sciences naturelles | unesco.mt2.75 |
| 02 | Langues | unesco.mt3.35 |
| 03 | Afrique | unesco.mt7.05 |
| 04 | Agriculture | unesco.mt6.35 |
| 05 | Psychologie | unesco.mt4.10 |
| 06 | Technologie de l'information (logiciels) | unesco.mt5.40 |
| 07 | Sciences de l'éducation et milieu éducatif | unesco.mt1.05 |
| 08 | Arts | unesco.mt3.45 |
| 09 | Droits de l'homme | unesco.mt6.10 |
| 10 | Sciences de l'espace | unesco.mt2.30 |

Le préréglage n'est pas une limitation aux dix branches ; les 88 restent sélectionnables. En dédié, un poste sans branche reste libre. Sélectionner une branche déjà affectée propose ou effectue un échange explicite de postes, sans duplication silencieuse. La branche mémorisée d'un poste ne change pas parce qu'une autre branche possède plus de candidats. Une source peut néanmoins enrichir plusieurs facettes indépendamment de la branche de mission.

## 7.2 Machine d'états cible

| État mission | Signification | Actions admissibles |
|---|---|---|
| PREPARING | Construction locale non encore exportable | Achever, reprendre ou abandonner sans réservation orpheline |
| READY | Manifeste durable, ZIP disponible ou réexportable | Transmettre, annuler explicitement, importer un retour authentifié par son manifeste |
| SENT | Transmission marquée ; traitement humain/IA extérieur | Importer, réexporter, conserver en transition |
| IMPORTING | Retour identifié, traitement local en cours | Reprise après interruption selon reçu, aucun autre écrivain concurrent |
| IMPORTED | Transaction et reçu terminés, réservations libérées | Rejeu idempotent, consultation |
| IMPORTED_WITH_RESERVES | Assertions valides importées, anomalies conservées | Consultation, complément explicite |
| CANCELLED | Annulation explicite avant traitement, réservations libérées | Retour tardif conservé hors import automatique |
| ERROR_RETRYABLE | Échec technique sans succès transactionnel | Réessai borné ou correction, réserver tant que mission valide |

Les états de poste (libre, occupé, transition) sont distincts des états de mission et de couverture. `SENT` est une information de transmission, pas une preuve que ChatGPT exécute encore la mission. Le journal de file doit montrer reçu, validation et résultat, non un progrès fictif.

## 7.3 Algorithme de préparation

1. Lire mode et affectations persistants, génération, état de pause et réservations dans une vue cohérente.
2. Pour chaque poste admissible libre, résoudre sa branche cible. Ne pas chercher ailleurs en dédié. Vérifier l'absence de travail incompatible ou déjà ouvert selon la politique de la branche.
3. Prioriser les sources SELECTED utiles ; à défaut construire une mission SEL à partir de routes admissibles. Si le stock manque, lancer une découverte bornée, puis réévaluer. Un lot court doit rester expliqué.
4. Réserver globalement les pages (origine et page, révision fixée) au sein d'une transaction, revérifier que les sources sont toujours disponibles et que le mode n'a pas changé. Le même document ne peut être en SEL/ENR concurrent sur deux postes. Stocker manifeste et état durable ; publier ZIP atomiquement, ou conserver une mission réexportable.
5. Rendre le poste visible uniquement avec sa mission réelle. À la fin d'un dépôt, traiter d'abord tous les retours déjà reçus avant de remplir les postes ; préparer les suivants selon le mode, puis publier une synthèse de la vague.

Les réservations globales ne signifient pas que la source ne pourra jamais être revisitée : un complément explicite ou une nouvelle révision est possible, une fois la réservation concurrente libérée et selon la politique de couverture. Éviter la boucle « aucun candidat → découverte → aucun candidat » ; sauvegarder la raison et un état de reprise. La découverte ne doit pas bloquer le traitement des imports en attente derrière des dizaines de tâches.

## 7.4 Basculement et pause

La transition normale préserve les missions ouvertes. En passage vers dédié, déplacer les missions compatibles vers leur poste cible dans une transaction, sans régénérer leur manifeste ni modifier leur source ; s'il existe un conflit d'occupation, laisser une transition visible et finir la mission. En mode concentré, toute mission d'une autre branche déjà transmise reste importable, mais aucun renouvellement hors branche. Le changement de poste n'est pas une modification de mission.

Une option explicite peut annuler seulement les READY incompatibles jamais transmises, avec aperçu du nombre et libération transactionnelle. Ne pas annuler les SENT par défaut. Un retour tardif est identifié par génération et mission, jamais par le numéro de poste. La pause interdit le nouveau remplissage, pas l'import. Après arrêt normal, l'état actif revient en pause, les missions et leurs réservations restent présentes. Un poste libre doit afficher sa raison ; il n'est pas réaffecté pour embellir un compteur 10/10.

## 7.8 Conservation et contrôle de campagne

Voir le chapitre [18](18_STATION_PARCOURS_CONTRATS.md) : pause de remplissage, pause de découverte et suspension locale distinctes. Une mission parquée V9 reste importable et réserve toujours ses pages ; annulation READY explicite et SENT seulement en opération exceptionnelle volontaire. Les objectifs d'une phase sont indicatifs et ne changent jamais le mode de production par effet secondaire.
