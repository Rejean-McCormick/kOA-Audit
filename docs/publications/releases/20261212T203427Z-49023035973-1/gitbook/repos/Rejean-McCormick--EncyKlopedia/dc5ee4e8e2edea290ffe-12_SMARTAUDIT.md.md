<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/12_SMARTAUDIT.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: c0532761048c3295a21b7bbdd790c32a96812c66eb69b47a422e842b49bc354f -->

# 12 — SmartAudit, observabilité et optimisation

## 12.1 Une sortie unique

Depuis Administration, « Exporter SmartAudit » construit un ZIP horodaté en lecture seule, sans annuler les missions, activer des règles ou réparer le registre. Il regroupe rapports globaux, perspectives, santé, production, NOISE et maturité. L'audit dispose d'un instant de référence cohérent pour SQL ; les fichiers/configurations/index externes sont observés séparément et horodatés. La différence d'instant doit être déclarée.

| Fichier proposé | Contenu |
|---|---|
| manifest.json | Génération, schéma, version, instant, périmètre, empreintes, état complet/partiel |
| summary.md | Synthèse actionnable, anomalies et limites |
| registry.json | Intégrité, FK, réservations, incohérences de reçus et fichiers |
| production.json | Modes/affectations, missions par état, file, raisons des postes libres, versions |
| branches.csv | 88 perspectives, concepts, stock admissible et global, assertions distinctes, sources |
| concepts.csv | Couverture, routes, stock disponible, état de découverte |
| semantic.json | Types d'objets, prédicats, preuves, occurrences, recouvrement et conflits signalés |
| human_mesh.json | Identités vérifiées/non confirmées, relations sourcées, rôles, facettes, précision temps/espace |
| noise.json | Règles actives, simulations, protections, motifs SEL, époques |
| performance.json | Durées et volumes par opération, requêtes lentes échantillonnées, mémoire/disque disponibles si mesurés |
| environment.json | Versions, dépendances, état des référentiels et sauvegardes ; chemins sensibles minimisés |

Exporter des agrégats, pas la totalité des sources, bases ou identités personnelles. Un mode détaillé explicite peut inclure des échantillons redigés et bornés si utiles. Ne pas transmettre de jeton de Station, credentials, dump ou corpus brut sans nécessité. Un rapport partiel indique les sections indisponibles et leurs erreurs. Les contrôles coûteux (par exemple integrity_check complet) sont identifiés, bornés ou déclenchés explicitement, sans sacrifier la sécurité.

## 12.2 Mesures utiles et dénominateurs

| Indicateur | Définition / garde-fou |
|---|---|
| Assertions uniques | COUNT distinct ID global ; ne pas sommer naïvement les facettes |
| Preuves nouvelles | Nouveaux liens citation/source/assertion ; distinguer occurrences |
| Rendement par corpus | Assertions distinctes nouvelles / 1 000 mots effectivement offerts ; N/D si zéro |
| Rendement humain | Nouvelles assertions / actions de transmission et dépôt observées ; N/D si non mesurées |
| Couverture concepts | Concepts avec preuve ou assertion pertinente / concepts du catalogue ; indiquer la définition |
| Couverture documentaire | Déclarations par source séparées des sections citées ; jamais score de vérité |
| Recouvrement interbranches | Intersection et union d'IDs d'assertions par facette ; distinguer nombre de multi-facettes |
| Typage | Distribution des objets text/number/date/boolean/entity ; pas de seuil obligatoire |
| Human Mesh | Personnes distinctes vérifiées, personnes avec relation sourcée, relations et rôles ; références externes à part |
| Temps/espace | Part des relations qui portent une qualification étayée et précision ; sans inventer de valeur |
| NOISE | Routes filtrées, candidats réellement exclus, alternatives protégées, conflits et inconnus |
| Disponibilité | Postes occupés / affectés ; raisons des postes libres ; ne pas confondre avec exhaustivité |
| Latence | Durée import par fichier, durée lot, délai de remplissage, p50/p95 si échantillon suffisant |
| Réserves/erreurs | Retours et faits invalides séparés ; motifs, état de reprise, taux avec dénominateur |

La métrique de qualité ne doit pas remplacer la compréhension des sources. Un fort taux d'objets texte peut signaler une occasion de typer davantage, mais certains faits exigent du texte. Un fort nombre de prédicats peut révéler une finesse ou une dispersion : échantillonner avant de conclure. La couverture déclarée ne prouve pas la totalité du savoir extrait. Aucun de ces indicateurs ne réduit automatiquement le corpus ENR ou les concepts accessibles.

## 12.3 Boucle d'optimisation

Observer → isoler la cause → formuler une hypothèse mesurable → modifier un seul mécanisme important → tester → comparer avec le même corpus et les mêmes définitions. Les relevés V9 commencent à l'initialisation réelle ; horodater chaque collecte, ne pas fabriquer de valeurs antérieures. Les recommandations d'audit sont consultatives. Toute action de correction reste explicite et validée au niveau de l'opération.

Cas de référence Éducation : une branche avait 684 candidats disponibles, tous exclus par le profil de six concepts. Le rapport doit montrer le stock local total, le stock admissible, les causes d'exclusion et l'état de la découverte. Le nouveau modèle ne doit pas pouvoir reproduire ce blocage caché. Une panne d'index doit être distinguée d'une absence réelle de stock.

## 12.4 Portées et rapport unifié

Le chapitre [20](20_SMARTAUDIT_ET_EXPORTS.md) ajoute les rapports spécialisés, historique réel, exceptions, découverte et références. Un seul bouton exporte par défaut tout le diagnostic utile, les corpus étant exclus par défaut. La règle de lecture sans mutation métier n'interdit pas au service santé de déclencher un verrou de protection en cas de corruption effectivement détectée ; le verrou est journalisé séparément, aucune réparation automatique.
