# Rejean-McCormick/kOA-Digital-Ecosystem

- Profil genere : 2026-12-18T02:08:01.817586+00:00
- SHA-256 du rapport original : `e01f7f6e9e2099cba1fb65219448dcd38eb191b82c425deac38decddf449e894`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **385** files in the active engineering surface
- **69** active source files
- **40** production source files
- **29** test source files
- **302** active documentation files
- **2,565** production nonblank physical source lines
- **1,544** test nonblank physical source lines
- **10** schema-related files
- **131** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,570 |
| PowerShell | 539 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `scripts` | 39 | 39 | 0 | 2,399 |
| `tests` | 29 | 29 | 0 | 1,544 |
| `tools` | 3 | 1 | 0 | 166 |
| `docs` | 292 | 0 | 292 | 0 |
| `(root)` | 18 | 0 | 9 | 0 |
| `integrations` | 2 | 0 | 1 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **275**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **44.2**
- Maximum CCN: **97**
- Functions with CCN > 15: **40**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **131** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/2-Technical-Reference/90-reference/adr/adr-0001-truth-boundary.md`, `docs/2-Technical-Reference/90-reference/adr/adr-0002-determinism-policy.md`, `docs/2-Technical-Reference/90-reference/adr/adr-0003-konnaxion-activation-rollback.md` (+12 more)
- **CI configuration** — configured/detected via `.github/workflows/c0-coordination.yml`
- **Machine-readable schemas** — configured/detected via `docs/2-Technical-Reference/30-artifacts/schemas/build-record.schema.json`, `docs/2-Technical-Reference/30-artifacts/schemas/konnaxion-state.schema.json`, `docs/2-Technical-Reference/30-artifacts/schemas/mandate-bundle.schema.json` (+4 more)

## Analysis Scope

- Active surface: **385** files
- Excluded `local-ignore`: **11** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:08:01.616012+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
