# LocalSnapshot/LevelUpDiag_Skope

- Profil genere : 2026-12-18T02:11:27.988990+00:00
- SHA-256 du rapport original : `04c77a18cf95e8dd021285b682c160886e788ae78a5f9dea5e78afe9755e008d`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **37** files in the active engineering surface
- **23** active source files
- **22** production source files
- **1** test source files
- **7** active documentation files
- **1,033** production nonblank physical source lines
- **43** test nonblank physical source lines
- **2** schema-related files
- **5** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,076 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 11 | 11 | 0 | 745 |
| `levels` | 10 | 10 | 0 | 278 |
| `tests` | 1 | 1 | 0 | 43 |
| `(root)` | 9 | 1 | 3 | 10 |
| `docs` | 4 | 0 | 4 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **87**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **27.1**
- Maximum CCN: **73**
- Functions with CCN > 15: **14**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **5** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **37** files

## Measurement Notes

- Generated: `2026-12-18T02:11:27.955196+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
