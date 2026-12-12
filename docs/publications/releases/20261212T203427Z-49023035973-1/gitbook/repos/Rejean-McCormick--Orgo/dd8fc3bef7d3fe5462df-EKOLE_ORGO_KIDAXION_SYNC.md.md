<!-- Frozen source: https://github.com/Rejean-McCormick/Orgo/blob/a4169b57f81d33e44595a82a14f55029be5d9138/docs/Technical-Reference/EKOLE_ORGO_KIDAXION_SYNC.md | commit: a4169b57f81d33e44595a82a14f55029be5d9138 | SHA-256: d830e41950a0a31c4561d3a487a704916d2d2f46b33458aa4a6345f5876e15b6 -->

# Coordination scolaire Ékole × Orgo — 2026-11-11

**Contrat de responsabilité, pas une activation de production.** Les scénarios `kontexte.mission/1` proviennent de Kontexte. Orgo possède exclusivement Case, Task, Signal, changements de statut et idempotence. Le rôle narratif (`fermier`, `sorciere`...) ne confère ni droit IAM, ni permission de World, ni identité d'élève. L'enseignant doit approuver les attributions. Une Task `COMPLETED` n'est pas un événement de maîtrise Ékole.

Le générateur Kontexte `scenario_fixture()` est une **fixture synthétique d'amorçage à une seule Task de révision**. L'injecteur existant `tools/scenario-injector/` sait valider `orgo.scenario.v1` mais ne doit jamais importer directement `kontexte.mission/1`; `--apply` est un acte explicite indépendant. Aucun correctif de ce lot ne crée une route d'admission scolaire.

**Validation du lot** : le vérificateur local `Ekole/ekole/tools/verifier_ecosysteme_tandem.py` contrôle 17 fixtures Orgo de préparation sans envoyer de requête. Les préconditions de WorldRelease, enseignant, classe et acteur restent à qualifier côté serveur avant toute exécution réelle.
