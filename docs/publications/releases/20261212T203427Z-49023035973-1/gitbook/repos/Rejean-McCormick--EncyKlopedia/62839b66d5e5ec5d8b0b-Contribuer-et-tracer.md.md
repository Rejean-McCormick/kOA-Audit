<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Contribuer-et-tracer | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: 0cae704c0cdd3022f107c006482317660162aa6b10799d762f142b65470c72e9 -->

# Contribuer et documenter une évolution

## Référence de développement

Utiliser le pack cumulatif V9, la documentation finale 2.0 et la matrice `TODO_V9.csv`. Consulter `docs/v9/00_INDEX.md`, `DOCUMENTATION_V9_INTEGRALE.md` et les contrats exacts avant de modifier le code. Ne pas assimiler un ancien exemple V32 ou V8 à une interface V9.

Une contribution précise la version, le périmètre, le module propriétaire, le problème, les fichiers modifiés et les preuves de vérification. Les résultats synthétiques, observations terrain, exécutions partenaires et objectifs sont distingués. Les exigences partielles ne sont pas clôturées sans preuve du scénario correspondant.

Préserver l'identité du patrimoine, les sources immuables, les réservations, les reçus, la séparation des autorités et les acquis antérieurs. Éviter les contrôles redondants qui freinent l'empreinte documentaire. Toute modification de schéma ou de contrat nécessite une décision explicite et une recette adéquate.

## Éditer et synchroniser le wiki

Le wiki GitHub est un dépôt Git distinct du code (`REPOSITORY.wiki.git`). Les noms de pages sont stables ; les fichiers `Home.md`, `_Sidebar.md` et `_Footer.md` structurent la navigation. Le script `GitSink.bat` fourni dans l'archive originale est conservé sans modification. Il indexe **tous** les changements du dépôt où il est exécuté, puis commit et push : vérifier le dépôt distant et examiner les changements avant de le lancer.

```powershell
git remote -v
git status --short
git diff --stat
git diff
```

Le ZIP de wiki n'est ni un patch de code ni un retour de mission. Ne pas publier de données privées ou de secrets. Une modification du wiki ne déclenche pas la production, la migration ni l'admission canonique.

[[References-du-depot]] · [[Tests-et-CI]]
