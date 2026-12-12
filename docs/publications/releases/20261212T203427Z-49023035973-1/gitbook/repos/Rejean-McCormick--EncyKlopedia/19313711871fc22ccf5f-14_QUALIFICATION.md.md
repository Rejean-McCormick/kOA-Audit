<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/14_QUALIFICATION.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: e21a36199ba1781f0a70af686d4a880d58467891b099ebb439bbd8cde0f2ec0c -->

# 14 — Qualification de la nouvelle génération

## 14.1 Méthode

Tester les invariants du domaine sur fixtures synthétiques, les adaptateurs sur extraits réels, puis la tranche verticale sur l'environnement Windows de production. Les mesures de performance sont réalisées sur un registre V9 indépendant à une taille représentative. Le pilote Éducation sert à éprouver le modèle ; il ne certifie pas les autres branches. Les résultats de tests doivent citer la version, la fixture, l'attendu, l'observé et les limites. Un scénario non exécuté reste À QUALIFIER.

La matrice [acceptance.csv](qualification/acceptance.csv) est la liste de vérification cible. 

## 14.2 Gates non négociables

- Registre neuf initialisé explicitement, isolation des générations et absence de données documentaires à l’origine.
- Catalogue de 88 branches et 4 500 concepts à l'époque de référence, intégrité des relations, tous les concepts accessibles.
- Amorçage vérifié sans génération de biographies ni d'assertions documentaires.
- Identités, preuves, facettes et occurrences distinctes ; collision exacte additive, contradictions préservées, rejets explicites.
- Deux modes persistants et réaffectation sûre ; retours hors ordre et panne sans perte ni changement de branche non demandé.
- Transport borné et sûr, autorité privée, validation cohérente SDK/serveur, reçus idempotents.
- Réservation page globale et reprise transactionnelle ; aucun état orphelin après coupure.
- Interface quotidienne simple et état réel ; SmartAudit utilisable sans écriture métier.

## 14.3 Protocole pilote Éducation

1. Confirmer la fondation V9 neuve (catalogue natif, humains amorcés, aucun acquis documentaire). Préparer le stock depuis les 56 concepts Éducation, en exploitant les routes humaines et non humaines.
2. Comparer stock découvert, admissible, protégé et réservations ; fournir les causes d'exclusion. Utiliser une fixture où les candidats sont répartis entre concepts de toute la perspective ; vérifier que le moteur ne réduit pas la recherche à un sous-ensemble implicite.
3. Exécuter un SEL réel et un ENR réel, dans le contrat natif qualifié. Examiner les assertions, preuves, typage, contributions, facettes et couverture. Comparer des extraits aux sources, sans juger seulement la densité.
4. Tester la réimportation du ZIP, la présence d'un fait invalide, un retour de mauvaise génération, deux missions convoitant la même page, et une interruption entre reçu et remplissage. Vérifier les états et les fichiers préservés.
5. Tester le basculement du mode concentré au mode dédié et inversement, sans annuler les SENT. Recharger la Station et vérifier la persistance. Exécuter l'audit et observer les métriques.
6. Ouvrir la campagne à dix branches, plusieurs vagues de retours hors ordre. Valider que les postes gardent leur branche et que le dépôt groupé ne requiert pas de manipulations additionnelles. Un poste peut rester libre avec raison justifiée.

## 14.4 Performance et expérience utilisateur

Définir une baseline mesurée : temps de génération des packs, import par 1 000 assertions, durée des lots, temps de recherche d'identité, requêtes de facettes et audit, occupation disque. Comparer sur matériel et corpus comparables ; ne pas annoncer un gain avant mesure. Inclure des cas de fort volume, de source géante, de panne index et de dépôt massif. Le critère d'usage est un cycle normal où chaque conversation reçoit un ZIP et rend un ZIP, puis un dépôt groupé renouvelle automatiquement les postes. Ne pas rendre obligatoires les scripts PS7 d'audit au quotidien.

La qualité d'acquisition est contrôlée par revue d'échantillons diversifiés et contre-analyse indépendante : erreurs de référent, assertions non étayées, portée, nombre, unités, relation, pertinence des facettes et liens humains. Les métriques sont descriptives. La qualification technique ne certifie pas la vérité scientifique ni n'autorise la publication.

## 14.5 Recette fonctionnelle

La matrice [acceptance.csv](qualification/acceptance.csv) couvre les scénarios Q01–Q76. Chaque capacité est vérifiée par le service natif et, lorsqu'elle est visible, par un parcours UI ou CLI. Les résultats attendus ne sont pas des résultats obtenus. Les seuils de performance sont établis sur mesures reproductibles. La livraison est refusée si un invariant de la constitution ou un scénario critique du lot reste non qualifié.
