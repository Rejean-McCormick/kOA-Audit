<!-- Frozen source: https://github.com/Rejean-McCormick/Kompose/blob/651bb95fd68d84a16fcfbf63dbfcf3bb9de01d2a/docs/08-contrats-et-evenements.md | commit: 651bb95fd68d84a16fcfbf63dbfcf3bb9de01d2a | SHA-256: 4d2ad0c1bc4b4ffc26fd6a71602f445065ef65aca5c86d05c27f635c6043de7a -->

# 08 — Contrats d'intégration, API et événements

Le **contrat proposé** est dans `contracts/openapi.yaml` et `contracts/events.md`. Il sert de frontière entre les futurs services; ce dépôt n'expose aucun serveur. **Ces routes ne sont pas des endpoints Orgo** et n’accordent aucune autorité opérationnelle à KOMPOSE. Dans Tandem, Orgo est le propriétaire des opérations réelles, selon l’[ADR 0008](adr/0008-tandem-orgo-operational-authority.md).

## Périmètres de sécurité (cible)

| Famille | Qui | Exemples |
|---|---|---|
| lecture publique contrôlée | élève de la séance | catalogue des rôles, missions autorisées |
| opération de séance | élève authentifié | inscription, choix de rôle, demande d'accès, consultation |
| opérations privées | enseignant de cette séance | adaptations, contraintes, publication, remplacement de gardien |
| publication éditoriale | responsable autorisé | soumission, approbation, version de Kristal |
| transport interne | services de KOMPOSE | événements de domaine et lecture projection |

## Idempotence & versions

- Toute commande à effet (choix, octroi d'accès, attribution) reçoit un `idempotency_key` et une version de séance/ressource, avec gestion des accès concurrents.
- Les événements ont `event_id`, `schema_version`, `occurred_at`, `session_id`, `aggregate_id`, `payload` minimal.
- Le contenu documentaire est identifié par `(kristal_id, version)`; ne jamais servir « dernière version » de manière implicite à une séance déjà démarrée.
- Les éventuelles données de relation/adaptation ne figurent ni dans les events publics ni dans les logs applicatifs non protégés.

## Erreurs communes

`401` non authentifié, `403` sans droit, `404` introuvable **ou masqué** pour un autre élève, `409` état incompatible/collision, `422` entrée non conforme, `423` contenu verrouillé ou non publié, `429` limite de débit. Les messages ne doivent pas révéler les contraintes cachées.

## Absorption des contrats

Lorsqu'un module reprend une fonctionnalité, il devient **propriétaire** de son agrégat, garde les identifiants et événements convenus, et publie une traduction si son modèle interne diffère. Voir [12](12-integration-future.md).
