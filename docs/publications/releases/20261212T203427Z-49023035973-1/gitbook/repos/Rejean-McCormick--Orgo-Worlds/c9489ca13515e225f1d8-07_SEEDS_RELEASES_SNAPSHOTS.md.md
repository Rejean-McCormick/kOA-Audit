<!-- Frozen source: https://github.com/Rejean-McCormick/Orgo-Worlds/blob/9a7f43ff26a36162ac450d0163758e9cd49004fa/docs/Technical-Reference/Worlds/07_SEEDS_RELEASES_SNAPSHOTS.md | commit: 9a7f43ff26a36162ac450d0163758e9cd49004fa | SHA-256: f1fae3c7853d02682d2e1a983d79cf9c3983028de8b48542129df209f7906191 -->

# Seeds and releases

Phases 1–5 livrent : World, release, promotion et backfill `main`. Une release contient actuellement `label`, `config`, `content_hash`, parent et statut. Sa configuration n'est jamais modifiée par une route d'update.

Les snapshots complets et seed packs de contenu sont volontairement hors Phases 1–5; ils appartiennent à la phase suivante. Cette limite n'affecte pas l'isolation runtime ni le pinning des workers.
