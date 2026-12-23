# kOA — correctif Actualisation publique

## Installation (overlay, pas un projet complet)

1. Fermer le launcher. Sauvegarder le projet existant.
2. Extraire ce ZIP à la racine du dossier `kOA-Digital-Ecosystem-GitHub-Audit`, en conservant les sous-dossiers et en acceptant de remplacer les fichiers concernés. Ne pas extraire dans `docs/` ou dans un dépôt audité.
3. Dans PowerShell, vérifier `git --version`, `gh --version` puis `gh auth status`. Si GitHub CLI est absent : `winget install --id GitHub.cli -e`, rouvrir PowerShell puis `gh auth login`. Git doit aussi être authentifié pour pousser sur le dépôt d'audit. Le compte doit avoir les droits Git et Actions nécessaires.
4. Lancer `kOA_GitHub_Audit_Launcher.pyw`. Dans Outils avancés → Audit local, vérifier la racine (`C:\mycode` si applicable), la profondeur, Dépôts max = 0 et le dossier des rapports (sous `reports/`).
5. Cliquer **Scanner, actualiser et publier** et confirmer. Le même bouton existe sous Sources et publication.
6. Vérifier le workflow sur https://github.com/Rejean-McCormick/kOA-Audit/actions ; approuver si demandé. Après succès, actualiser https://rejean-mccormick.github.io/kOA-Graph/observations.html avec Ctrl+F5.

## Périmètre

Le correctif réutilise le scanner, l'agrégateur, le synchroniseur et le workflow existants. Seul le fichier public `docs/data/dashboard.json` est envoyé par la nouvelle commande. L'ancien bouton de publication reste inchangé. Aucun code des dépôts audités ni rapport brut n'est envoyé ; aucun statut de sécurité n'est transformé artificiellement en OK. Le mode `republish` conserve les documents datés. Aucune planification de publication ou suppression d'approbation.

Le fichier `docs/assets/logo.svg` manque dans le ZIP de départ alors que l'ancien synchroniseur le demande si l'atlas est disponible. La nouvelle commande contourne cette dépendance en envoyant uniquement les agrégats ; elle ne répare pas l'ancien bouton.

Si une étape échoue, les étapes suivantes ne sont pas lancées. Un push déjà réussi ne sera pas annulé. Un dispatch déjà accepté ne sera pas annulé par le launcher. Si le déploiement n'est pas confirmé, vérifier Actions avant de relancer. Le workflow OBSERVE du lundi reste indépendant et ne rafraîchit pas automatiquement les copies locales.

## Vérification hors ligne

```powershell
python -m unittest discover -s tests -p "test_dashboard_refresh.py" -v
python -m unittest discover -s tests -p "test_dashboard_sync.py" -v
python -m unittest discover -s tests -p "test_launcher*.py" -v
```

20 tests ciblés réussis dans l'environnement de préparation Linux. Aucun accès au PC Windows ni déploiement GitHub réel effectué.
