<!-- Frozen source: https://github.com/Rejean-McCormick/Ekole/blob/b5f247b46676963c49bf67d03dcff003840a641e/docs/PERSONNAGES_ALIGNMENT.md | commit: b5f247b46676963c49bf67d03dcff003840a641e | SHA-256: 3b347b8f8f7cd2a8d1b10e5f89b8b0b33ec16e462af8e5e33e3597a053d85d8c -->

# Personnages — alignement du 28 octobre 2026

**Compatibilité du moteur.** Le pilote décrit ci-dessous correspond à l’alignement d’octobre. Le [chargeur du moteur](../personnages.py) reconnaît les formats `ekole.personnages/1` à `/4`. Le [catalogue du pack Québec](https://github.com/Rejean-McCormick/Ekole-Quebec/blob/main/personnages/catalogue.json) et le pack effectivement installé déterminent le format et les ressources disponibles. Voir [le guide du catalogue](https://github.com/Rejean-McCormick/Ekole-Quebec/blob/main/personnages/README.md).

Cette couche est indépendante des images de cours, de leurs prompts, de leur importation et de leur publication. `visuals.py`, l’éditeur d’images et leurs API ne changent pas.

## Répartition

- Le paquet de contenu déclare un chemin facultatif `personnages` dans `pack.json`.
- Le catalogue définit les compagnons, leurs variantes et les médias des rôles. Le moteur ne contient pas leurs noms ni leurs fichiers.
- Kontexte conserve le sens et les identifiants des rôles. La référence `visual_id` est toujours `role-<id>`.
- Kompose reste inchangé : la projection fournit déjà `role_id`. Ekole résout `role-<role_id>` dans son catalogue.
- Le découpeur produit les fichiers prévus, sans publier ni modifier le catalogue.

## Exécution

Le pilote des compagnons conserve ses restrictions : `/eleve/`, paquet `primaire-qc`, serveur local et activation par `?page=parcours&pilote_compagnon=1`. Le choix reste dans `sessionStorage`. Les identifiants de personnages remplacent les identifiants d’univers; les anciens choix `quotidien`, `ferme`, `cosmos` se résolvent respectivement vers Mila, fermier, extraterrestre. Explorateur reste un rôle distinct.

Les images de rôles apparaissent dans les boutons et le panneau du rôle des missions. Une image absente laisse une initiale et le libellé; une erreur de décodage rétablit ce repli. Les variantes scolaires se résolvent avec l’année affichée. Lors d’une réponse, une pose disponible peut remplacer la variante debout; sinon celle-ci est conservée.

Un paquet sans catalogue reste fonctionnel et obtient un catalogue public vide. La couche personnages ne donne aucun droit, ne distribue aucune mission et n’évalue aucun élève.

## API séparée

- `GET /api/personnages/catalogue.json` : catalogue public sans chemins source, avec URL uniquement pour les fichiers prêts et présents.
- `GET /api/personnages/image/<visual_id>` : PNG déclaré, présent et marqué `pret`; sinon 404.

Les chemins doivent rester sous le dossier du catalogue; liens symboliques et traversées sont refusés. Les médias restent sur le même serveur. Les contrôles serveur portent sur taille et en-tête PNG; le navigateur assure le décodage et conserve le repli en cas d’échec. Les images sont relues à la requête; les changements du catalogue nécessitent un redémarrage du lanceur.

## Vérifications

Depuis le dossier `ekole` :

```sh
python -m unittest discover -s tests -p test_launcher.py
python -m unittest discover -s tests -p test_personnages.py
PYTHONPATH=. python -m unittest discover -s tests -p test_tandem_projection.py
node tests/test_personnages_ui.cjs
```

Le test inter-dépôts suppose `Kontexte` et `ekole-quebec` voisins. Le test pastoral existant exige un dépôt `ecole-pastorale`, absent du snapshot fourni; il n’est pas modifié.
