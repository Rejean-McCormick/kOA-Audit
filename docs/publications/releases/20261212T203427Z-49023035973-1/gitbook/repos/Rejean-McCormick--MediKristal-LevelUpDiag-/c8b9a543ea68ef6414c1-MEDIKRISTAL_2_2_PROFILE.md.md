<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal-LevelUpDiag-/blob/9feccea9c686f399c5e2669df474432ee47c2271/docs/MEDIKRISTAL_2_2_PROFILE.md | commit: 9feccea9c686f399c5e2669df474432ee47c2271 | SHA-256: c6dd10bc329555271b9ea6b508b51a9f8d6d70f38808ab470a140a9ac5b733a9 -->

# MediKristal 2.2 engineering profile

LevelUpDiag-MediKristal 1.2.0 defaults to the MediKristal 2.2 application package. The existing v1 OpenAPI contract remains at 0.2.0. These versions are checked independently. The v1 operation count remains 80. The delivered 2.2 profile expects 87 application tests, 107 v1 schema definitions, 12 examples, 33 numbered chapters and 32 requirements. A change to one of these expectations requires evidence for the corresponding target revision.

## MK35 · Unified episode

The independent diagnostic creates a temporary SQLite database, starts the target FastAPI application in TestClient and uses fictitious data under a local test identity. It checks:

- the normal intake entry point, the legacy workshop link, the 20-family and 146-motif catalogue, and the separate v2 contracts;
- deduplication and a stable episode identity across intake and three adaptive answers;
- exam authorization, durable worker receipt, task completion and the separately admitted laboratory result;
- identical order and result replay, reassessment to a second exam, decision signature and reopening after correction;
- authorization, privacy headers, schema validation and revision replay of the private dossier.

The campaign invokes the target worker in the isolated local process. A result of `PASS` covers this exercise. A missing installed Python dependency is `BLOCKED`, a timed-out subprocess is `INFRA_ERROR` and an incomplete or contradicted behavioral result is `FAIL`. The release campaign retains its existing wheel, coverage and evidence checks with their existing requirements.

MK35 does not test production PostgreSQL concurrency, a real Orgo or lab, browser interactions, native Kristal interoperability or clinical qualification. Run and retain those proofs separately against the intended environment. The canonical test validator and coverage measurement also override inherited database and blob paths with disposable local paths.

## Older targets

For an older snapshot, set the corresponding values in `levelupdiag.config.local.json`. Example for the historical 0.2.0 baseline:

```json
{
  "medikristal": {
    "expected_version": "0.2.0",
    "expected_v1_contract_version": "0.2.0",
    "expected_tests": 73,
    "require_unified_episode": false
  }
}
```

MK35 is then explicitly out of scope. The documented qualification scope follows the configured target profile. See [configuration](CONFIG_REFERENCE.md).
