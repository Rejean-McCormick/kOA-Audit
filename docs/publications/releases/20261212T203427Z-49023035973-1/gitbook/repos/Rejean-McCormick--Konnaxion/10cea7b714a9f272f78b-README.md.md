<!-- Frozen source: https://github.com/Rejean-McCormick/Konnaxion/blob/9a06efa4d85332604a41e69646da74e82a3bfda0/docs/README.md | commit: 9a06efa4d85332604a41e69646da74e82a3bfda0 | SHA-256: 0407a28ddc99883b88cdb36a95b9264553d402b0d7333cff92163a1f1f33273f -->

# Konnaxion — Documentation

## Scope

Konnaxion is an **ecosystem system** of the kOA Digital Ecosystem and a **platform** in its own product scope. It owns its civic/public domain state and its application surfaces. It is not the kOA Digital Ecosystem itself, and it does not absorb the authority of Orgo, Kristal, SemantiK Architect or kOA-Linux when integrated with them.

Within Konnaxion, the word **module** is only a convenient product/UI term. Architecture documents use the more precise terms **domain**, **application**, **service**, **component**, **gateway** and **external ecosystem system**.

The canonical visible brand spelling is **ethiKos**. Technical identifiers such as `ethikos`, `EthikosTopic`, package names and route segments keep their code spelling.

## Documentation authority

The canonical reading order below defines current authority. A document outside this order may still be useful as history, rationale, prototype material or a design exploration, but it does **not** override the canonical specifications or current qualification evidence.

Documents that call themselves “canonical”, “definitive” or “single source of truth” from an older documentation generation are superseded when they conflict with this index.

In particular, `Technical-Reference/EkoH Smart Vote/ekoh-smart-vote-definitive-module-documentation-set-v1-0.md` is retained as **historical / non-canonical** material. Its Kubernetes/Helm/Argo CD/Airflow/Dredd/k6/coverage-gate descriptions must not be read as current implementation or CI claims.

## Maintenance and evidence recency (2026-10-27)

- The [qualification ledger](Technical-Reference/QUALIFICATION_STATUS.md) retains diagnostic outcomes from **2026-09-15**. Later **2026-10-18** Tandem OIDC/IK hardening is documented separately in [`Technical-Reference/TANDEM_TOUR_KONNAXION_2026-10-18.md`](Technical-Reference/TANDEM_TOUR_KONNAXION_2026-10-18.md) and must not turn old WARN/FAIL into PASS without rerunning checks.
- The [DocV14 duplicate-content audit](Technical-Reference/DocV14/DUPLICATE_CONTENT_AUDIT.md) identifies byte-identical historical file copies, including encoded-name variants. No deletion/renaming has been done. The current reading order still decides authority; that inventory is for safe cleanup only.

## Managed capsule deployment boundary — 2026-12-02

The sibling `Konnaxion_Capsule_Manager` owns capsule build/sign/import, generated Compose and canonical runtime credentials, guarded update/start, logical backup and recovery. Konnaxion owns application models, migration files and application behavior; Worlds retains its separate engine ownership. For managed instances, use the Manager's DOC-08, DOC-09, DOC-14 and `docs/QUALIFICATION_2026-12-02.md` in that sibling checkout. Do not hand-edit generated dotenv/Compose, rotate PostgreSQL credentials through normal migrations, use development Compose against managed volumes, or treat a prepared capsule as active. Local application development commands do not qualify the managed runtime.

See the [dated qualification ledger](Technical-Reference/QUALIFICATION_STATUS.md); earlier integration evidence remains historical.

## Canonical reading order

1. `Technical-Reference/QUALIFICATION_STATUS.md`
2. `Technical-Reference/ALIGNMENT_STATUS_2026-10-02.md`
3. `Technical-Reference/INTERACTION_KERNEL_INTEGRATION.md`
4. `Technical-Reference/DocV14/Konnaxion v14 - Full-Stack Technical Specification.md`
5. `Technical-Reference/GLOSSARY.md`
6. `Technical-Reference/BOUNDARIES_AND_OWNERSHIP.md`
7. `Technical-Reference/UNIVERSES_WORLDS_INTEGRATION.md`
8. `Technical-Reference/CONTRACTS.txt`
9. `Technical-Reference/EkoH Smart Vote/EkoH and Smart Vote - Technical Specification.md`
10. `Technical-Reference/CODE_ALIGNMENT_NOTES.md`
11. `Technical-Reference/NAVIGATION_AND_SHELL_CONTRACT.md`
12. `Technical-Reference/DocV14/Konnaxion v14 - Site Navigation Map.md`
13. `Technical-Reference/KRISTAL_V7_INTEGRATION.md` for the current additive Kristal/Kristall boundary
14. `Konnaxion_User_Workflows.md`

## Status and evidence rule

Architecture and product-scope text does not by itself prove implementation or qualification.

Current status claims must point to executable evidence and use explicit labels such as **Implemented**, **Qualified**, **Preview**, **Deferred**, **Historical**, or the diagnostic verdicts **PASS/WARN/FAIL/SKIP**.

Konnaxion does not currently publish a single global engineering-maturity percentage. See `Technical-Reference/QUALIFICATION_STATUS.md` for the dated LevelUpDiag and SecurityDiag evidence and the known open qualification items.

## Architectural invariants

- One authoritative owner per state.
- Universe/World engine semantics have one external canonical owner: `Konnaxion_Worlds`; Konnaxion only hosts adapters/navigation.
- No direct write across ownership boundaries.
- Source facts and derived readings are distinct.
- A reading never retroactively becomes a source fact.
- EkoH context does not become a civic vote.
- Smart Vote does not silently replace a public baseline.
- External systems integrate through explicit contracts, not shared internal tables.
- Interaction Kernel (IK) is the ecosystem interoperability protocol; it is not a central owner, shared database, transaction coordinator or artifact store.
- Konnaxion commits Konnaxion-owned operational state locally before any cross-system publication; no distributed transaction with Orgo, Da’at or Kristal is required.
- A Kristal artifact is a derived epistemic representation of selected source state, not a replacement for Konnaxion's operational database.
- Konnaxion stores references/receipts to external artifacts where needed; it does not make a mutable Runtime Pack or Kristal projection authoritative for civic state.
- Presentation does not transfer authority.
- A Konnaxion deployment inside kOA-Linux remains Konnaxion-owned at the domain level.

## Core Konnaxion rule

> **Single Truth, Multiple Readings.**

A stable source event or civic state may be interpreted through one or more explicitly declared readings. The reading identifies the method and context used to derive it; it does not mutate the source.

In this Konnaxion phrase, **Truth** means the uniquely owned source/civic state inside a Konnaxion domain. It is not a Kristal epistemic status, a universal truth authority, or a claim that Konnaxion owns knowledge outside its domain.

## Vérification des dépôts satellites

- [Contrats, versions et limites de qualification (27 octobre 2026)](Integration-Verification-2026-10-27.md)
