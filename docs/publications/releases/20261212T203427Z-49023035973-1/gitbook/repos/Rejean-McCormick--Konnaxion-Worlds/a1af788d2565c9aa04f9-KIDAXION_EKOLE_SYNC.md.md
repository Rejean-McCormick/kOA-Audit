<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion-Worlds/blob/116f46aab6101a47aa03fa40034ea0df36ec99b7/docs/KIDAXION_EKOLE_SYNC.md | commit: 116f46aab6101a47aa03fa40034ea0df36ec99b7 | SHA-256: b6fff2b5f7bc86f100bb0f1e11a8bfd81ef9ccfaff42ac09ff945995a9b5b520 -->

# Kidaxion : séparation des Worlds Konnaxion et Orgo — 2026-11-11

Konnaxion_Worlds conserve ses propres identifiants, permissions et frontières d'audience. Un World Orgo scolaire ne crée pas automatiquement un World Konnaxion ni les droits d'envoyer des messages. La correspondance entre classe, séance, identité et audience doit passer par un adaptateur **autorisé et explicite**. Les indices ne sont visibles qu'après la libération effective orchestrée par Orgo.

Cette note ne déclare **aucune intégration déployée**. En l'absence de contexte authentifié côté serveur, refuser tout message, fragment, invitation ou accès à un enfant. Ne pas admettre des droits à partir d'un simple `scenario_ref`, `world_key` ou `role_code`.
