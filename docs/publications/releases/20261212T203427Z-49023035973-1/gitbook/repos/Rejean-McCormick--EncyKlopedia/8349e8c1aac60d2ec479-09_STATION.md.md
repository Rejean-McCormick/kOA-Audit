<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/09_STATION.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 683817edb7bd699da4f35eafa419a9513492786d96e8aa92f66273d54abd93e8 -->

# 09 — Station V9 : interface du travail réel

## 9.1 Intention dominante

L'opérateur veut alimenter dix conversations en parallèle, recevoir leurs empreintes, importer en groupe et poursuivre l'acquisition sans reconstruire la configuration. L'interface rend ce cycle évident dès l'ouverture. L’interface applique une organisation par intentions, une seule destination par opération, un état réel et une complexité progressive. Le nombre d'onglets n'est pas un objectif ; les quatre espaces ci-dessous correspondent à quatre intentions distinctes.

| Espace | Travail principal | Secondaire / avancé |
|---|---|---|
| Produire | Mode, dix postes, copier + ZIP, dépôt groupé, résultats | Choix de branches, pause, transition, complément explicite |
| Explorer | Recherche globale, personnes, contributions, concepts, sources, facettes | Chronologie, géographie, voisinages, vues de branche |
| Qualité | NOISE, couverture et richesse, contre-analyse | Revue des assertions, contradictions et maturation |
| Administration | SmartAudit, santé, versions et référentiels | Paramètres, journaux techniques, sauvegardes V9 |

Les six jauges peuvent rester des indicateurs documentaires explicables dans Qualité, pas un tableau de vérité ni une condition de remplissage. La bibliothèque est accessible dans Produire à l'initialisation d'une conversation, et administrée dans Référentiels. Ne pas multiplier les boutons concurrents de compilation ou d'importation.

## 9.2 Vue de production

```text
EncyKlopedia V9 | Registre : V9… | État : actif / pause / incident
[Produire] [Explorer] [Qualité] [Administration]
Mode : Concentré [branche]    ou    Distribué [affectations]
[Activer] [Pause]   [Configurer les postes]   [Contexte commun]
Poste | Branche | Mission | Corpus | État | Action
01    | ...     | ...     | ...    | ...  | Copier + ZIP
...
10    | ...     | ...     | ...    | ...  | Copier + ZIP
Déposer les retours ZIP (plusieurs fichiers)
Reçus / importés / avec réserves / erreurs / à traiter
Dernière opération : résultat et suite logique
```

Les données de chaque ligne proviennent du moteur ; ne pas afficher un poste comme disponible sur la seule base d'un calcul local du navigateur. Le mode actif et la configuration éditée sont clairement distingués. Une action de mode affiche les missions à déplacer, conserver ou éventuellement annuler. Une transition ne nécessite pas de déplacer manuellement des fichiers. Le poste vide affiche l'affectation et la raison ; l'utilisateur peut consulter le diagnostic de branche sans changer de mode. Le dépôt accepte plusieurs ZIP, les identifie par manifeste, affiche un résultat pour chacun. Le remplissage reprend après traitement ; la progression de préparation reste lisible. Une action « Copier + ZIP » transmet au presse-papiers le prompt et, lorsque la plateforme le permet, le fichier ; sinon le ZIP téléchargé est joignable manuellement. Ne pas promettre une automatisation des conversations non disponible.

## 9.3 Explorer et Qualité

Une fiche de personne montre identité de référence, état de vérification, contributions documentaires privées, rôles, chronologie et sources. Une fiche de concept affiche assertions distinctes et liens vers personnes et œuvres lorsque présents. Chaque relation ouvre sa provenance ; un chemin de navigation n'est pas une relation causale. Les vues géographiques/chronologiques rendent visibles les incertitudes et ne créent pas de précision fictive. Les filtres de facette ne changent jamais le graphe sous-jacent.

Qualité présente stock réel, pertinence, couverture déclarée/observée, diversité, typage, conflits et candidats au rapprochement. Une action de simulation NOISE montre effets et protections avant activation. Une anomalie n'efface pas les assertions. La revue de maturation ne doit pas monopoliser le parcours quotidien de production. L'écran signale les limites de mesure ; une jauge sans donnée vaut N/D, pas 0 % de vérité.

## 9.4 Capacités et parcours détaillés

La carte de navigation et les actions opérateur sont définies dans [18 — Parcours et services](18_STATION_PARCOURS_CONTRATS.md). Le système doit exposer la découverte manuelle et autonome, la bibliothèque, le suivi persistant des retours, les rapports, le NOISE, les compléments, les refus et corrections ciblées, la maturité, l'évaluation externe, la démonstration, l'exploration Mesh et la consultation des notices externes, les sauvegardes et le diagnostic. Une seule destination par intention.
