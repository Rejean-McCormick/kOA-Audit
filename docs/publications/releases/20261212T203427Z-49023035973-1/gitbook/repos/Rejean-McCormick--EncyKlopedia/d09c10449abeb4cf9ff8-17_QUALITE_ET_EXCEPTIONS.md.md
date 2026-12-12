<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/17_QUALITE_ET_EXCEPTIONS.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: 13a5b9b118cba84fe8f223156d6e2f6a6d6f9a6380bfb1d708e20a6eb3ef9bf7 -->

# 17 — Qualité : refus, contre-analyse, maturité et démonstration

## 17.1 Journal d'exceptions opérationnel

Le service d’exceptions fournit journal paginé, filtres par perspective/mission/catégorie, recherche, triage, export ZIP et demande de correction ciblée sur sources vérifiées.

Dans Qualité > Exceptions, une ligne correspond à un incident documenté et non à un jugement sur la personne ou le modèle. Stocker `issue_id`, génération, opération, mission, retour hash, ordinal, source/révision, code stable, description lisible, décision du validateur, instant et état de résolution. Le payload invalide est conservé comme donnée bornée, jamais exécutée. Pagination, recherche et filtres serveur ; export ZIP de sélection avec manifest, synthèse et détails ; données brutes uniquement lorsque nécessaire. États : OPEN, REVIEWED, REPAIR_REQUESTED, RESOLVED, DEFERRED, NON_REPAIRABLE. Réparer n'efface pas l'incident ni le reçu d'origine.

| Catégorie | Traitement proposé |
|---|---|
| Enveloppe/hash/génération invalide | Quarantaine du retour, aucun fait importé ; demander le retour correct |
| Citation unique mais localisateur mécanique incorrect | Correction déterministe et journalisée si vérification textuelle exacte ; pas de réécriture sémantique |
| Citation absente ou ambiguë | Demande de réparation si corpus d'origine disponible ; aucune invention de citation |
| Identité/prédicat/objet hors contrat | Refus de l'item et explication ; réparer sans élargir la portée autorisée |
| Source indisponible, erreur I/O | État technique distinct, retry borné après résolution ; aucune fausse absence de fait |
| Contradiction entre propositions valides | Revue sémantique distincte ; conserver les deux preuves, ne pas les traiter comme refus d'import |

### Contrat de correction native

`repairPack` produit un ZIP de correction contenant la liste exacte des issues, l'identifiant de demande, le hash du pack original, la liste de sources vérifiées, les textes concernés et le SDK compatible. `repairImport` exige génération, demande et issue exactes, retour original et hash d'enveloppe ; seuls les items demandés sont admissibles. Le validator réutilise les règles de preuve de la mission d'origine et la portée source. Une correction hors issue, une correction répétée différente ou un texte modifié est isolé ; le même retour redonne le même reçu. Transaction : insertion additive des assertions/preuves/occurrences valides, lien de résolution avec issue et reçu, aucune annulation ou réouverture d'ancienne mission. Une nouvelle source implique une nouvelle mission, pas une réparation. Un item non corrigé reste ouvert. Aucun quota d'issues à traiter au quotidien : batch optionnel, exceptions séparées des dix postes. Cette capacité doit être qualifiée avant activation.

## 17.2 Contre-analyse indépendante

Dans Qualité > Missions, audit indépendant paginé : corpus immuable et assertions avec provenance, couverture déclarée, sections citées, signaux sans citation, chiffres et identités. Le contre-pack est destiné à une conversation indépendante. Son rapport ne devient pas un retour ENR et ne valide pas automatiquement un fait. Il peut produire issues de revue, suggestions de complément, statistiques et exemples traçables. La densité et les sections sans citation sont des signaux, non des quotas ni des preuves de lacune. Vérifier le hash du corpus avant comparaison.

## 17.3 Six axes : sens, méthode et dénominateurs

Les six jauges distinguent mesures automatiques et évaluations externes. Les proxys documentaires décrivent des lacunes et du travail restant, jamais une vérité scientifique ni une politique d’admissibilité.

| Axe V9 | Mesure documentaire par défaut | Évaluation distincte |
|---|---|---|
| Couverture | concepts avec assertions sourcées et facette pertinente / catalogue | domaines réellement couverts et lacunes |
| Profondeur | stock SELECT exploité / SELECT ; distribution des dimensions et gains de complément | mécanismes, portée, limites, contextualisation |
| Fiabilité | conformité technique et provenance vérifiée ; taux de refus à part | qualité des sources et adéquation probante |
| Diversité | concepts avec >=2 sources distinctes ; indépendance non déduite | diversité de méthodes et perspectives |
| Cohérence | collisions exactes, contradictions signalées, dispersion de prédicats | analyse des relations et contradictions |
| Validation/traçabilité | assertions avec preuves résolubles ; statut de revue séparé | revue humaine et admission autorisée séparées |

L'écran affiche numerator/denominator, méthode, version, instant, provenance, couverture de la mesure, statut proxy/évalué et N/D si non mesurable. Ne jamais présenter 100 % technique comme 100 % vérité. Un score importé ne remplace pas silencieusement un proxy ; les deux restent distinguables. Comparer les 88 perspectives, filtrer concepts manquants, afficher « reste à construire » (candidats, SELECT, PARTIAL, HOLD, sources bloquées, réservations, preuves). Trier par cause et opportunité, sans générer de priorité cachée de production. Les objectifs sont des repères facultatifs ; pas d'arrêt par défaut. Une action d'arrêt explicite peut être proposée lorsque l'opérateur décide qu'une phase est suffisante, sans fermer le savoir.

## 17.4 Audits externes, historique et dossier de démonstration

L’échange d’audits natifs accepte ZIP rapport et JSON évaluation : format versionné, génération, périmètre, hash des matériaux évalués, méthode, scores facultatifs, note, évaluateur et limites. Vérifier schéma, tailles et corpus, dédupliquer par hash, marquer OBSOLETE si matériau différent. Aucune fusion des scores avec les acquisitions. Les relevés réels commencent à l’initialisation, avec cadence configurable (par défaut un relevé léger quotidien par type), calcul à la demande et export CSV/JSON/HTML via SmartAudit.

Séparer rôle de démonstration (non planifiée, vitrine, secondaire, structurée) et contrôle démo (parcours, preuves, transparence, technique), revue déclarée et référence du matériau. Définir la démo autour de personnes, contributions et concepts ; choisir parcours et perspectives ; vérifier les quatre critères, note et identité du réviseur autorisé. Le dossier référence les versions examinées. Un changement significatif du corpus invalide le statut prêt ; un changement sans rapport ne l’invalide pas. Démo prête n’est ni admission canonique ni publication. Production indépendante.
