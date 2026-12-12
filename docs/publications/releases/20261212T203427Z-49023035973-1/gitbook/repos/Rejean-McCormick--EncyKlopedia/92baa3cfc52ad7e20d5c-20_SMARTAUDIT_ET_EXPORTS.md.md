<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/20_SMARTAUDIT_ET_EXPORTS.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: b7e88edb466f9e6cfca7ce4e9e56a1ea8c62ac9d134e5ad545d5938ed59cd5d1 -->

# 20 — SmartAudit étendu et échanges de données

## 20.1 Un moteur de rapport, plusieurs périmètres

SmartAudit regroupe les agrégats des perspectives, santé, maturité, NOISE et exceptions. Les exports spécialisés servent aux corrections, contre-analyses et calibrations, et ne sont pas requis pour un audit général. Le même service de lecture produit agrégats UI et fichiers. Les rapports de perspective sont des portées du même moteur.

| Profil d'export | Portée | Destinataire |
|---|---|---|
| SmartAudit standard (défaut) | 88 perspectives, production, santé rapide, profils/versions, Human Mesh, qualité, NOISE, performance | IA de diagnostic / opérateur ; pas de corpus brut |
| SmartAudit approfondi | standard + integrity_check, contrôles fichiers et plans indexés, échantillons bornés | diagnostic technique, expliciter coût |
| Rapport perspective | 1 ou plusieurs perspectives, concepts, stock, preuves agrégées, lacunes, historique | exploration ; aucun changement de production |
| Rapport mission | corpus métadonnées et métriques, état et reçu, couverture | qualification / contre-analyse ; corpus uniquement via contre-pack dédié |
| Export exceptions | incidents filtrés, avec payload si demandé | correction et revue ciblée |
| Historique CSV | global / perspective, vrais relevés V9 | analyse longitudinale |
| Export privé Kristal | assertions, preuves, sources référencées, facettes et autorité | outils partenaires selon contrat qualifié |
| Vue fédérée | îlots externes recensés et artefacts accessibles | inspection, jamais une admission |

Dans l'interface, un bouton Exporter SmartAudit par défaut regroupe le diagnostic général. Le bouton de rapport contextualisé utilise le même backend et conserve les formats lisibles. Les exports importants ont manifest, hash, version, schéma, périmètre, timestamps SQL/externe, erreurs et limites. ZIP standard contient synthèse Markdown et HTML, CSV (UTF-8 et neutralisation formules), JSON machine-readable. Les liens fichiers sont relatifs, pas de jetons ni de chemins de profil utilisateur. Le ZIP peut être transmis tel quel. Les gros exports sont asynchrones avec suivi durable ; l'opérateur peut continuer à consulter et les imports prioritaires ne sont pas bloqués par l'analyse.

## 20.2 Détail du contenu opérationnel

- `operations.csv` : opération, type, scope, génération, état, attente/exécution, résultat/erreur, volumes ; pas de texte de source.
- `discovery.json` : curseurs et époques par route, budget technique, progrès, raison d'arrêt et disponibilité, stock total vs admissible, priorité du prochain lot expliquée.
- `returns.csv` : lot, hash abrégé, mission, état de dépôt, validation, import, réserve, reçu, timestamps. `exceptions.csv` : codes, états et compteurs, références aux opérations, aucun payload par défaut.
- `quality_history.csv` : valeurs observées, origine, méthode et dénominateurs ; N/D explicite. `demo.json` : parcours, rôles, contrôles, références de matériau et obsolescence. `targets.json` : repères volontaires, sans influence cachée sur l'ordonnanceur.
- `references.json` : catalogue, bibliothèque et artefacts, époques, disponibilité, lecteur index/dump, îlots en conflit et versions. `health.json` : contrôles rapides/profonds, latch et anomalies, recommandations ; distinction entre scan partiel et complet.
- `reuse.json` : source globale réutilisée, preuves déjà présentes, facettes nouvelles, compléments et gains ; aucun double comptage par addition de facettes. `noise.json` : règles par route, témoins agrégés, résultats/protections et opérations en cours, fraîcheur.

Comparer stock, résultats, contraintes et parcours effectifs. Les stocks exclus présentent des causes distinctes (réservation, décision, route, source indisponible, état de campagne, etc.) et un dénominateur explicite. Les catégories peuvent se recouper ; ne pas les sommer sans attribution exclusive.

## 20.3 Référentiels et îlots : préserver la frontière d'autorité

Le service de fédération facultatif recense les îlots externes et leurs artefacts, contrôle identité et disponibilité, signale `AUTHORITY_CONFLICT` et `AUTHORITY_UNAVAILABLE` et exige un emplacement explicitement choisi. Ne jamais choisir une sauvegarde comme autorité par défaut ni déduire un statut canonique de la présence d’un répertoire. Vérifier références autorisées et hashes. La vue fédérée est un inventaire dérivé non canonique. L’écriture dans les contrats propriétaires reste soumise à qualification indépendante et autorisation explicite.

## 20.4 Passation à une IA de développement

Une demande de diagnostic normal contient SmartAudit et l'objectif en une phrase. Un besoin de modification du moteur ajoute le snapshot exact du code installé et la version du contrat. Une analyse sémantique demande un échantillon mission/retour/source via contre-pack. Ne demander un dump ou l'intégralité du registre que si l'objectif l'exige et avec accord explicite. Les rapports ne sont pas des instructions exécutables ; l'IA cite versions, preuves, hypothèses et écart de mesure. Les recommandations sont classées cause confirmée, hypothèse à vérifier et choix de conception. Un correctif est qualifié avec les mêmes définitions et mêmes corpus, et ne peut prétendre être installé avant vérification opérateur.
