# LocalSnapshot/UCKK_SecurityDiag

- Profil genere : 2026-12-18T02:12:20.100961+00:00
- SHA-256 du rapport original : `31fef4fbbc969dc070036eacf25f5ba00c9124f984ef395827792b339b5d76a8`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **61** files in the active engineering surface
- **35** active source files
- **31** production source files
- **4** test source files
- **13** active documentation files
- **2,204** production nonblank physical source lines
- **70** test nonblank physical source lines
- **2** schema-related files
- **9** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,262 |
| PowerShell | 7 |
| Shell | 5 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 13 | 13 | 0 | 1,469 |
| `securitydiag_core` | 15 | 15 | 0 | 713 |
| `tests` | 4 | 4 | 0 | 70 |
| `(root)` | 17 | 3 | 5 | 22 |
| `docs` | 7 | 0 | 7 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `templates` | 2 | 0 | 1 | 0 |
| `attestations` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **121**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **87**
- Maximum CCN: **132**
- Functions with CCN > 15: **35**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **9** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **61** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T02:12:20.061485+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
