<!-- Frozen source: https://github.com/Rejean-McCormick/Kristal-Manager/blob/23e624cc29da20c3645859eba48f5a56af12da19/docs/07-exploitation/operations-quotidiennes.md | commit: 23e624cc29da20c3645859eba48f5a56af12da19 | SHA-256: 8c84ee52da8ac9cef77c037c37335ca41ac28782c652d799186e515d98de3c70 -->

# Exploitation : routines de contrôle

## Séquence normale

1. Sélectionner le dossier local, inventorier.
2. Lire le résumé : nombre de workspaces, problèmes de structure, découvertes périmées, diagnostics actuels/anciens/absents.
3. Examiner les anomalies prioritaires avec le détail du moteur et les sources citées.
4. Choisir les diagnostics **applicables**; déclencher explicitement; attendre le résumé consolidé.
5. Exporter les preuves et décisions de classification à revoir.
6. Pour corriger les sources, passer par un **outil d'auteur/Kit distinct** avec sauvegarde et plan; refaire Discovery, scan puis Diag.

## Éviter le piège du « tout vert »

Une série de 127 `READY` et 0 erreurs de lecteur valide le scan structural, pas le sens des assertions. De même, 127 diagnostics `PASS V9` (hypothétique) ne qualifieraient pas le contenu v11. Communiquer précisément ce que chaque résultat couvre.

## Reprise d'un batch

Dans la livraison actuelle, chaque résultat est enregistré pendant le parcours et un bilan est écrit à la fin. Si le processus s'interrompt, les observations déjà commises sont retrouvables; **la reprise automatique sélective est une capacité cible**, non un comportement assuré. Pour la prochaine version, capturer `run_id`, tasks, checkpoints et décisions de retry.

## Vérifications mensuelles proposées

Intégrité SQLite; taille des catalogues; nombre de `STALE`; dépendance KristalDiag et version des contrats; revue des anciennes propositions UNESCO/ARK; présence de secrets dans les rapports exportés; santé des sauvegardes et qualité des tests Windows.
