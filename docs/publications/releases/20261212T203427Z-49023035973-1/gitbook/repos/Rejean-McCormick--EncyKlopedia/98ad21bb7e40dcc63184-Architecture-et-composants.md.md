<!-- Frozen source: https://github.com/Rejean-McCormick/EncyKlopedia/wiki/Architecture-et-composants | commit: 1c8280c6fd3b6e3f1eddbe08e92eeeae009f2447 | SHA-256: c00cc9c1965d6e8cfe6092043feca860b63b3adffde0d700d146b40dca3f6d1b -->

# Architecture et composants V9

```mermaid
graph TD
  U[UNESCO : 88 perspectives] --> D[Découverte indexée]
  W[Wikidata compact] --> H[Human Mesh]
  H --> D
  I[Index Wikipédia] --> D
  D --> S[SEL]
  S --> E[ENR]
  X[Source originale et révision] --> E
  E --> R[Registre privé commun]
  R --> H
  R --> F[Facettes UNESCO]
  R --> A[SmartAudit et revues]
  R --> P[Projections privées]
```

La Station orchestre dix postes, la découverte, les packs et les retours. Le patrimoine est stocké dans un registre SQLite local indépendant ; les corpus et index externes sont consultés en lecture seule. Les preuves et les occurrences sont distinguées des assertions. Le Human Mesh alimente la découverte et s'enrichit au fur et à mesure des acquisitions.

## Carte du code de référence DEV.7

| Fichier dans la distribution | Responsabilité documentée |
|---|---|
| `ENCYK_V9.py` | CLI et lancement de la Station |
| `encyk_v9/engine.py`, `store.py` | Cycle de production, registre, réservations, imports |
| `encyk_v9/references.py`, `mesh.py`, `reader/` | Index, expansion humaine, accès Wikidata intégral |
| `encyk_v9/sdk.py`, `validation.py`, `codec.py` | Contrats, contrôle des retours, sérialisation et ZIP |
| `encyk_v9/server.py`, `services.py`, `station.html` | Interface locale, API et file d'opérations |
| `encyk_v9/noise.py`, `quality.py`, `reuse.py` | Filtrage, signaux de revue, réemploi justifié |
| `encyk_v9/library.py`, `clipboard.py` | Bibliothèque et transfert de missions |
| `encyk_v9/admin.py`, `audit_metrics.py`, `health.py` | Diagnostic, mesures et protection des écritures |
| `encyk_v9/projections.py` | Projections privées et frontière partenaire |
| `references/`, `tests/`, `tools/` | Catalogue, références, recettes et outils |

Cette carte décrit la distribution de référence annoncée, pas la présence de ces fichiers dans le dépôt distant GitHub. Le code réellement extrait prime pour les signatures et comportements exacts.

## Frontières

UNESCO classe ; Wikidata identifie et suggère des relations ; Wikipédia fournit le document révisé ; EncyK conserve les acquisitions privées ; les partenaires Kristal disposent de leurs propres contrats et autorités. Une projection dérivée ne constitue pas une admission.

[[Registre-et-provenance]] · [[Sources-et-index]] · [[Station-V9-et-campagnes]]
