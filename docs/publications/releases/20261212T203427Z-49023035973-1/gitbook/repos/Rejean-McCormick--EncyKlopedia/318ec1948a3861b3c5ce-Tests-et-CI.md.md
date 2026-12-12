<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Tests-et-CI | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: 24f461f2655e700a948d34fa983abb1a04521ce09ec4b6a7cc21097091bba529 -->

# Tests et qualification V9

## Bilan DEV.7 rapporté

128 scénarios automatisés : **127 réussis, aucun échec, un non exécuté** en raison de la politique locale de Chromium. La syntaxe JavaScript a été contrôlée lors de la livraison. Les essais Windows, navigateur et corpus réels ne sont pas déduits de ces résultats.

| Domaine exercé localement selon le bilan | Exemple |
|---|---|
| Ordonnancement | Dix postes concentrés/dédiés, retours hors ordre |
| Contrats et preuves | Limites de packs, citations, objets-entités, révisions |
| Résilience | Crash avant/après commit et durant préparation |
| Réemploi | Facette justifiée et idempotente |
| Human Mesh | Curseur durable et libellés multilingues |
| Retours DEV.7 | Reprise du lot, scellement explicite, doublon entre lots |
| SmartAudit | Cohérence de portée, dénominateurs et confidentialité |

## Charge synthétique DEV.7 rapportée

| Mesure | Résultat |
|---|---:|
| Assertions initiales | 400 000 |
| Nouveaux faits acceptés | 10 000 (10 ZIP) |
| Assertions finales | 410 000 |
| Preuves et occurrences finales | 410 000 chacune |
| Importation des dix retours | 2,687 s |
| SmartAudit concurrent | 4,920 s |
| Faits invalides / anomalies / réservations résiduelles | 0 / 0 / 0 |
| Requêtes critiques utilisant leurs index | 4 / 4 |

Ces mesures Linux sont synthétiques. Le patrimoine initial est généré directement et les dix retours passent par le moteur de la Station. Elles ne mesurent ni le temps ChatGPT ni les performances de textes réels sous Windows.

## Reproductibilité

Dans la distribution de référence vérifiée :

```powershell
py -3 -m unittest discover -s tests -v
py -3 -m compileall -q ENCYK_V9.py encyk_v9 tools tests
```

Pour la charge, consulter le script `tools/benchmark_combined.py` et les précautions dans la documentation livrée. Les traces de preuve sont `QUALIFICATION.txt`, `TODO_V9.csv`, `BENCHMARK_COMBINE_DEV7.json`, `COUVERTURE_IMPLEMENTATION.md`.

La présence d'un test ou d'un workflow CI ne prouve pas son succès sur GitHub. Ce wiki reprend le bilan précédent, sans nouvelle exécution. La matrice distingue validation locale, qualification partielle et environnement réel.

[[Qualification-terrain]] · [[Limites-et-feuille-de-route]]
