# Rejean-McCormick/KeyFlow-Diag

- Profil genere : 2026-12-18T13:08:12.822141+00:00
- SHA-256 du rapport original : `ba32d29a25b4d73f2bf898f4e97775181611a75e461fed6ddf43b973c9292e02`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **38** files in the active engineering surface
- **24** active source files
- **23** production source files
- **1** test source files
- **5** active documentation files
- **1,011** production nonblank physical source lines
- **41** test nonblank physical source lines
- **2** schema-related files
- **6** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,052 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 12 | 12 | 0 | 744 |
| `levels` | 10 | 10 | 0 | 257 |
| `tests` | 1 | 1 | 0 | 41 |
| `(root)` | 9 | 1 | 1 | 10 |
| `docs` | 4 | 0 | 4 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **81**
- Median cyclomatic complexity (CCN): **6**
- 95th percentile CCN: **23**
- Maximum CCN: **72**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **6** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **38** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T13:08:12.773916+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
