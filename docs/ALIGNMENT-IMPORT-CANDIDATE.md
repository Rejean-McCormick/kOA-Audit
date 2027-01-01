# Import privé de l'alignement — candidat A6

Extension additive indépendante, ne modifie ni CLI principale, ni dashboard, ni importer LevelUpDiag, ni jalons. À adopter après revue C0/Audit.

Après export Audit depuis kOA-Diag, dans le dépôt Audit :

```powershell
py -3 -m koa_audit.alignment_import import --input "C:\chemin\projection.json"
py -3 -m koa_audit.alignment_import status
```

Format `koa.alignment.audit-candidate.v1` : liste blanche stricte de compteurs et digests, `PARTIAL`, `NOT_EVALUATED`, `PRIVATE`. Les noms de dépôts, chemins, secrets, versions, contrats et textes libres ne sont pas acceptés. Pas de réseau, pas d'écriture dans les dépôts audités ni dans GitHub Pages. Stockage : `%LOCALAPPDATA%\kOA-GitHub-Audit\alignment-candidates\records`. Import explicite, idempotent, même run avec contenu différent refusé. Le fichier source n'est pas copié; le record est normalisé. L'import n'authentifie pas les données. Le stockage utilise un lien physique atomique (NTFS recommandé, refus si non supporté). Aucun changement de numéro de version. Tests Windows à effectuer.
