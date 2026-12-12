<!-- Frozen source: https://github.com/Rejean-McCormick/Orgo-Worlds/blob/9a7f43ff26a36162ac450d0163758e9cd49004fa/README_TANDEM_EDU_P2_WORLDS.md | commit: 9a7f43ff26a36162ac450d0163758e9cd49004fa | SHA-256: e56cd525a341639967b9a69e33340de0b68c6ec87048c08ad523ecce685de8c3 -->

# WORLDS — Tandem Education P2

Extraire cette archive **à la racine** de `worlds` (au même niveau que `apps/api/src/orgo/modules/worlds/worlds.service.ts`). L'extraction n'applique pas le correctif.

1. `TANDEM_EDU_P2_WORLDS` : `PREVIEW_TANDEM_EDU_P2_WORLDS.cmd`
2. `INSTALL_TANDEM_EDU_P2_WORLDS.cmd`
3. `VERIFY_TANDEM_EDU_P2_WORLDS.cmd`

Rollback facultatif: `ROLLBACK_TANDEM_EDU_P2_WORLDS.cmd`.

Le P2 implémente seulement une **revue synthétique hors ligne**. Les certificats d'identité, ACL réelles de classe, WorldRelease et admissions Orgo ne sont pas raccordés à cette étape. Ne pas utiliser ces fixtures comme jetons ni comme permissions d'enfant.

Le gestionnaire refuse toute divergence SHA-256 des sources sélectionnées et des fichiers d'ancrage avant écriture, sauvegarde l'état antérieur hors dépôt et vérifie les tests sur une copie temporaire.
