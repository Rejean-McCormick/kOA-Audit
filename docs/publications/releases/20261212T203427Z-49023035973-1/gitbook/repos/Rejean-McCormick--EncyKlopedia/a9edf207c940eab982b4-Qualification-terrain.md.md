<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Qualification-terrain | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: bdedf713b49dbf6d85e0938ab47e31d5a77df3ec14eb2d590e3f61b74bbb1af5 -->

# Qualification sur les ressources réelles

La recette terrain V9 DEV.7 permet de sortir des seules validations synthétiques, sans modifier le registre de production. Le script `QUALIFIER_TERRAIN.ps1` vérifie la livraison et lance `tools/qualify_environment.py` dans une génération séparée.

## Prévol standard

Le parcours vérifie les quatre ressources documentaires et des plans d'accès, amorce une identité humaine vérifiée, effectue deux fenêtres bornées de découverte Éducation, échantillonne les révisions XML, compile la bibliothèque et tente une lecture Wikidata intégrale. Aucun fait, mission ou réservation ne doit être créé dans le registre de qualification. Le dossier de qualification est conservé séparément.

Depuis le dossier extrait et vérifié :

```powershell
& .\QUALIFIER_TERRAIN.ps1
```

Avec les options explicitement choisies :

```powershell
& .\QUALIFIER_TERRAIN.ps1 -Browser -Load -Clipboard
```

| Option | Conditions et portée |
|---|---|
| `-Config` | Fichier de configuration spécifique si les chemins diffèrent |
| `-Browser` | Playwright déjà disponible ; Chromium, Chrome ou Edge compatible ; scénario synthétique isolé |
| `-Load` | Benchmark synthétique 400 000 + 10 000 assertions ; plusieurs Gio temporaires libres |
| `-Clipboard` | Test natif Win32 sur fichier factice ; remplace le presse-papiers actuel |

Aucune dépendance n'est installée automatiquement. Une politique administrateur n'est pas contournée. Le test Win32 ne prouve pas le collage réel dans ChatGPT.

## Rapport et suite

Le ZIP `ENCYK_V9_TERRAIN_*.zip` contient un rapport terrain, un SmartAudit ciblé et un manifeste. Un ZIP produit n'implique pas que tous les contrôles soient OK : lire les statuts individuels (ERROR, PARTIAL, UNAVAILABLE, NOT_EXECUTED, etc.). Les contenus de diagnostic sont privés.

Après le prévol, qualifier un SEL/ENR Éducation authentique, puis plusieurs vagues de dix conversations distribuées, avec retours désordonnés, affectations stables et vérification des preuves. La qualification matérielle et les intégrations partenaires demeurent distinctes. Voir [[Limites-et-feuille-de-route]].
