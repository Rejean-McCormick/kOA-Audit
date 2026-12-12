<!-- Frozen source: https://github.com/Rejean-McCormick/MediKristal-LevelUpDiag-/blob/9feccea9c686f399c5e2669df474432ee47c2271/docs/CONFIG_REFERENCE.md | commit: 9feccea9c686f399c5e2669df474432ee47c2271 | SHA-256: d2ce17ee0d1ead82656a1763968ff35d7e2da7f8b5f88c62b22d1af2b9564098 -->

# Configuration reference

`levelupdiag.config.json` is the committed MediKristal profile. `levelupdiag.config.local.json` may override it recursively.

Core execution keys keep their LevelUpDiag meaning: parallelism, timeouts, output limits, target mutation/network policy, scanning bounds, validators, security patterns and redaction.

Validator declarations may additionally contain an `env` object. Environment entries are merged into the child process environment; this profile uses it to set `PYTHONDONTWRITEBYTECODE=1` for pytest.

The `medikristal` object pins the target profile:

- `expected_project_name` / `expected_version`;
- expected operation/schema/example/chapter/requirement/test counts;
- minimum re-measured global coverage;
- allowed states for external capabilities that must not fabricate availability.

These values are release-profile expectations, not universal LevelUpDiag constants. Update them only with an intentional MediKristal contract/version change.

## 2.2 target pinning

`expected_version` identifies the application package. `expected_v1_contract_version` identifies the preserved v1 OpenAPI contract and defaults to the package version if unset. `require_unified_episode` enables the 2.2 asset, layout and MK35 checks. The [2.2 profile](MEDIKRISTAL_2_2_PROFILE.md) describes the campaign behavior and the explicit legacy override.
