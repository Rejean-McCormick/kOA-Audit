# Bridge privé : Diagnostic du kOA Digital Ecosystem → GitHub Audit

**Version 0.22.0 — ingestion passive, aucun test relancé.**

## Décision architecturale

Les deux moteurs restent séparés : **Diagnostic du kOA Digital Ecosystem** vérifie les relations inter-repos, API, événements, contrats et parcours E2E ; **GitHub Audit** observe la conformité, les sources et la gouvernance. L'audit n'importe que des **métadonnées normalisées de campagne** du premier outil ; il ne crée ni preuve de sécurité, ni qualification de production, ni validation globale E2E.

## Importer une campagne

Dans l'application Windows : `Outils avancés → Diagnostic écosystème → Importer ZIP / summary.json` (ou `Importer dossier de campagne`). Le ZIP `latest.zip`, qui contient `latest/summary.json` et `latest/levels/Nxx/result.json`, est accepté.

Depuis la racine du dépôt, avec Python 3.11+ :

```powershell
py -3 -m koa_audit ecosystem-diag-import --input "C:\chemin\latest.zip"
py -3 -m koa_audit ecosystem-diag-status
```

Les imports sont stockés par défaut dans `%LOCALAPPDATA%\kOA-GitHub-Audit\ecosystem-diag\records\`. L'option `--out` est possible pour un JSON privé hors de `docs/`. Un `run_id` déjà importé avec une empreinte différente est refusé. Des imports répétés identiques n'écrasent pas les fichiers existants.

## Données retenues

- Schéma et famille source strictement vérifiés : `levelupdiag.campaign-summary.v2` et `Diagnostic du kOA Digital Ecosystem`.
- `run_id`, dates UTC, verdict déclaré, niveaux et leurs verdicts.
- Compteurs limités : dépôts présents/déclarés/tronqués ; relations ; routes et appels API ; corrélations de traces ; parcours E2E déclarés/étayés.
- Hash SHA-256 du résumé et des résultats de niveaux ; validation de cohérence de chaque résultat de niveau fourni (15/15 pour la campagne historique du 20 novembre 2026 ; le nombre dépend de la sélection).
- Limites explicites : aucune signature indépendante, aucune correspondance garantie avec un HEAD Git, inventaires de portées distinctes (49 dépôts Audit, 53 identifiants déclarés côté kOA-Diag, 55 dépôts observés dans sa campagne historique), certification E2E **non établie**.

Les chemins absolus, endpoints, identifiants de corrélation, payloads de traces, descriptions libres de constats et secrets ne sont **pas conservés**. L'archive source n'est pas copiée dans l'audit. Le SHA-256 assure l'identification du contenu importé, **pas** la preuve d'authenticité de son auteur.

## Frontières de confiance

- La provenance et le périmètre restent distincts de l'autorité d'inventaire (`kOA-Digital-Ecosystem`).
- Le registre audit historique par dépôt (`import-legacy`) est distinct de l'import inter-repos ; pas de rattachement automatique de la v5 à un dépôt de l'inventaire.
- L’inventaire Audit contient **49** dépôts ; la liste de références de kOA-Diag contient **53** identifiants (49 communs et quatre supplémentaires : Karacter, Kolor, Kristalizer, diK). La campagne kOA-Diag du **20 novembre 2026** a observé **55** dépôts locaux. Ce sont trois périmètres distincts, pas trois bilans de certification. Les décisions d’inclusion relèvent du registre source C0 : aucun ajout/suppression automatique, et aucune modification de diK.
- Les résultats importés ne changent aucun des cinq jalons de qualification, ni les profils, ni les tests internes.
- **GitHub Pages exclu** : aucune donnée du bridge ne doit être injectée dans `docs/data`, les exports publics ou une synchronisation GitHub.

## Limites de la première intégration

La première intégration est un **registre local de campagnes**. Elle n'atteste pas encore chaque frontière individuellement : le snapshot `latest.zip` ne contient pas le fichier détaillé de relations `snapshot.json`. L'étape suivante, après révision du diagnostic kOA, sera d'introduire un contrat d'export de preuves de frontière versionné, avec identifiants officiels et liens vers les preuves privées.

## Harmonisation sans double exécution — vérifiée le 24 novembre 2026

La frontière de responsabilités est la suivante :

| Fonction | Propriétaire |
|---|---|
| Références d’architecture et états consolidés des lots 1–8 | C0 (registre source) |
| Détection passive des frontières, API, événements, relations, parcours E2E et construction d'un export minimal | kOA-Diag |
| Ingestion des métadonnées d’une campagne datée et vérification indépendante des sources / présentations d'audit | GitHub Audit |
| Décision métier, tests natifs, publication ou certification | Dépôts propriétaires et instances d'autorité explicites, jamais un import automatique |

- Le connecteur **ne relance pas** le diagnostic ; une observation est importée depuis un ZIP déterministe construit par `koa_ecosystem_diag.audit_export`.
- La campagne historique `20261120T154115Z-11b659c7` (`suite_version` **5.6.0**, verdict **PARTIAL**) a été importée depuis le snapshot de code kOA-Diag **5.7.0**, avec 15 résultats cohérents sur 15 ; la compatibilité du transport est établie pour cette copie, non pour l'installation Windows actuelle.
- `kOA-D-E-GitHub-Audit` et `kOA-Digital-Ecosystem-GitHub-Audit` sont des noms de découverte reconnus par le code kOA-Diag ; utiliser `--audit-root` si plusieurs clones existent. En cas d’absence ou d’ambiguïté, l’import doit être signalé séparément du verdict de campagne.
- Le **MATCH=74 / MISSING=0 / DRIFT=0** confirmé sous Windows pour les huit lots est une preuve C0 indépendante. Il n’est pas produit, revalidé ou remplacé par le présent connecteur.
- Les données du connecteur restent dans le stockage utilisateur privé. Il est interdit de les intégrer à `docs/data`, à GitHub Pages ou à une livraison de publication ; ni les identifiants diK ni les détails des preuves privées ne doivent être publiés par cet alignement documentaire.

**Cette harmonisation est documentaire seulement** : aucun moteur, inventaire source, manifeste historique, test E2E ou contrôle de publication n’est modifié.
