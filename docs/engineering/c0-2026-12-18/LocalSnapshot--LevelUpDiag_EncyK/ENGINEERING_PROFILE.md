# LocalSnapshot/LevelUpDiag_EncyK

- Profil genere : 2026-11-23T13:49:52.391405+00:00
- SHA-256 du rapport original : `1e8e28c30d6bf0d61e4aed5b210d9a77f98dcf8749cb416b68e1ff92a9dde3ef`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **73** files in the active engineering surface
- **43** active source files
- **37** production source files
- **6** test source files
- **11** active documentation files
- **1,716** production nonblank physical source lines
- **461** test nonblank physical source lines
- **2** schema-related files
- **35** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,165 |
| PowerShell | 12 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 23 | 23 | 0 | 914 |
| `levelupdiag_core` | 12 | 12 | 0 | 780 |
| `tests` | 6 | 6 | 0 | 461 |
| `(root)` | 18 | 2 | 7 | 22 |
| `verification` | 9 | 0 | 2 | 0 |
| `docs` | 2 | 0 | 2 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **169**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **25**
- Maximum CCN: **82**
- Functions with CCN > 15: **41**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **35** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/self-test.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **73** files
- Excluded `local-ignore`: **1** files

## Measurement Notes

- Generated: `2026-11-23T13:49:52.363257+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
