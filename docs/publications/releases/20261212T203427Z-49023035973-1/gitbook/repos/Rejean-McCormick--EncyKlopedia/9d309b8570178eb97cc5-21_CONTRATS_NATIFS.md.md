<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/blob/ada36665a9326327241f35a543a15eb6840eda03/docs/v9/21_CONTRATS_NATIFS.md | commit: ada36665a9326327241f35a543a15eb6840eda03 | SHA-256: d22762bedebbc0295f73fc27875e30bed7ac614f55087f631b4cd54365d5e4ef -->

# 21 — Contrats natifs : frontières d'implémentation

Les éléments ci-dessous complètent les chapitres 02, 07, 08, 17–19. Ce sont des spécifications à implémenter et qualifier, pas une API déjà accessible. Les exemples sont fictifs. Un contrat publié est épinglé ; toute rupture de compatibilité V9 exige une nouvelle version.

## 21.1 Identifiants et sérialisation

| Objet | Règle |
|---|---|
| generation_id | UUID attribué une fois à l'initialisation, jamais inféré du chemin |
| node_id | `node:` + identifiant opaque stable ; jamais dérivé du label |
| external_ref | couple namespace/clé externe normalisée selon référentiel, époque distincte |
| page_key | origine + identifiant de page stable |
| source_id | identifiant de révision immuable, unique par origine/page/révision |
| mission_id, operation_id, batch_id | identifiants opaques distincts ; aucune identité déduite du poste |
| claim_id | hash versionné des champs d'identité exacte, vérification du contenu en cas de collision |
| receipt_id | identifiant durable du résultat d'import, lié à mission, hash brut et hash logique |

JSON UTF-8 strict, clés dupliquées refusées, nombres non finis interdits. Spécifier une canonicalisation déterministe partagée entre serveur et SDK avant production (clés ordonnées, format numérique, règles d'échappement et Unicode, encodage UTF-8). Ne pas appliquer de normalisation sémantique implicite. Empreintes SHA-256 sur octets exacts ; hash du manifeste calculé en excluant son propre champ. Offsets de citation en points de code Unicode, départ zéro, intervalle semi-ouvert `[start, start+len(quote))` sur le texte épinglé. Les versions d'algorithme sont persistées. Horodatages opérationnels UTC ISO 8601 ; temps historique avec précision et incertitude explicites, indépendamment du calendrier technique.

## 21.2 Unités transactionnelles

| Action | Préconditions | Commit atomique | Hors transaction |
|---|---|---|---|
| Réserver et préparer | génération, politique, poste, stock et page admissibles | mission, réservation page unique, état de préparation | lecture sources, création ZIP, contrôle et publication immuable |
| Rendre READY | ZIP complet et hash vérifié, réservation toujours détenue | manifeste, référence ZIP, READY | présentation UI et téléchargement |
| Recevoir | retour borné et stocké en staging durable | opération/lot et référence au hash brut | validation CPU et lecture sources |
| Importer ENR/SEL | enveloppe et périmètre valides, mission ouverte, reprise idempotente | assertions/décisions, preuves, facettes, occurrences, couverture, issues, reçu, fin mission et libération | export reçu et renouvellement |
| Annuler | autorisation et état compatible, avertissement SENT | motif, statut terminal, libération réservations et réévaluation stock | conservation des artefacts |
| Appliquer NOISE | simulation fraîche, epoch, version et protections revérifiées | version règle, routes concernées, résultat de l'opération | rapports et métriques |
| Changer mode | configuration valide et writer disponible | politique et affectations, déplacements autorisés, éventuel parcage | planification de nouveaux lots |

Un crash avant commit ne laisse aucune acquisition partielle non comptabilisée. Un crash après commit est résolu à partir du reçu, pas par une deuxième importation. Le staging et les ZIP sont publiés atomiquement, vérifiés et réconciliables ; ne jamais tenir le writer pendant une compression ou une lecture massive. Des artefacts orphelins restent identifiables ; leur nettoyage nécessite une politique de rétention sûre. L'état PREPARING est interne et non transmissible ; une préparation interrompue est reprise ou annulée avec raison, jamais présentée READY.

## 21.3 Surfaces applicatives

Les services suivants sont des noms normatifs d'intentions, non des anciennes routes. L'adaptateur HTTP peut utiliser le préfixe `/api/v9`; CLI et UI appellent le même service. Pagination bornée par curseur stable ; commandes longues retournent `operation_id`, état et lien de suivi ; la lecture de suivi ne déclenche aucune écriture métier.

| Service | Lectures | Commandes |
|---|---|---|
| production | état, postes, modes, mission, artefact, travaux restants | configurer, activer, pause, suspendre, reprendre, annuler, transmettre, complément |
| returns | lot, reçu, refus, progression | déposer, réessayer, demander correction |
| discovery | stocks, raisons, curseurs, routes | découvrir, pause, réexaminer HOLD, réessayer source |
| noise | règles, témoins, simulation, bilans SEL | calibrer/exporter, simuler, activer, désactiver, renouveler READY |
| explorer | recherche, personne, référence complète, relation, timeline, branche, concept, preuve | aucune mutation métier |
| quality | couverture, métriques, exceptions, évaluations, historique, démo | triage, correction, contre-analyse, revue, dossier démo |
| references | catalogue, versions, index, bibliothèque | compiler et qualifier une version |
| administration | santé, configuration, opérations, rapports et sauvegardes | prévol, init explicite, scan approfondi, backup, export, fermer |
| projection | vue privée, îlots et autorités | export qualifié ; pas d'admission implicite |

Toute commande mutante valide le registre, le scope et les préconditions au moment du commit. Erreurs structurées `code`, `message`, `scope`, `retryable`, `operation_id`. Exemples de codes : `GENERATION_MISMATCH`, `MANIFEST_MISMATCH`, `PAGE_RESERVED`, `SOURCE_UNAVAILABLE`, `IDENTITY_OUT_OF_SCOPE`, `QUOTE_AMBIGUOUS`, `RETURN_CONFLICT`, `SIMULATION_STALE`, `WRITE_LOCKED`, `DISK_FULL`. Les erreurs de validation ne sont pas des états de connaissance.

## 21.4 Formats d'échange

| Contrat | Liaison obligatoire | Effet autorisé |
|---|---|---|
| `encyk.v9.pack/1` | génération, mission, kind, manifeste, fichiers, source_scope | aucun ; transport immuable |
| `encyk.v9.return/1` SEL | mission, manifeste, candidate_id/route_id, décision/motif | décisions contextualisées |
| `encyk.v9.return/1` ENR | mission, manifeste, facts, coverage | acquisition privée selon validation individuelle |
| `encyk.v9.repair/1` | demande, issue, reçu original, source et hash | ajout des items corrigés autorisés seulement |
| `encyk.v9.noise-proposal/1` | perspective, version/epoch, règle, témoins | simulation, jamais activation implicite |
| `encyk.v9.review/1` | matériau évalué, hash, méthode, auteur, limites | revue/évaluation indépendante |
| `encyk.v9.batch/1` | inventaire et hashes de ZIP internes | transport groupé sans fusion |
| `encyk.v9.audit/1` | génération, schéma, périmètre, instants, fichiers/hashes | lecture/export |

Les champs discriminants sont validés avant les items. `canonical_admissions=0` et `publication_authorized=false` sont obligatoires pour les retours d'acquisition. Les erreurs d'enveloppe n'ouvrent pas de transaction métier ; un item refusé dans une enveloppe valide produit une issue traçable. Un bilan manquant reste non déclaré, un bilan incompatible avec un refus ne permet pas de déclarer automatiquement la source achevée. Le SDK fournit les mêmes diagnostics que le moteur. Les limites techniques d'octets, nombre de fichiers, ratio ZIP et taille JSON sont versionnées, documentées et testées sur le corpus intensif réel ; aucune limite ne change silencieusement le volume intellectuel.

## 21.5 Recette des frontières

Vérifier identité et version à chaque frontière ; injecter panne avant/après chaque commit ; reproduire la concurrence de réservation ; vérifier la résolution des artefacts au redémarrage. Tester par fixture les citations répétées, dates impossibles, types, facettes inconnues et allowlists par source. Les tests de contrat sont partagés par SDK et serveur. Le contrat de déploiement ne peut être marqué qualifié avant une exécution réelle du parcours Windows et des retours natifs.
