# LocalSnapshot/LevelUpDiag-Kristal-Navigation

- Profil genere : 2026-12-18T14:46:21.454513+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b9554d756b6516092d3872d76675e4fb8d4d861a7aca4107c0b6b7cbf765ce1a`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **61** files in the active engineering surface
- **35** active source files
- **28** production source files
- **7** test source files
- **14** active documentation files
- **1,710** production nonblank physical source lines
- **338** test nonblank physical source lines
- **2** schema-related files
- **30** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 30 | 30 | 1,823 | 0 |
| test | 7 | 7 | 338 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 12 | 12 | 418 | 0 |
| content | 7 | 7 | 1,845 | 0 |
| configuration | 4 | 3 | 89 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 81 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,161** nonblank text lines
- Unique application + test candidates (within this project): **2,161** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,142 | 2,142 |
| Batch | 11 | 11 |
| Shell | 8 | 8 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,040 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levelupdiag_core` | 12 | 12 | 0 | 761 |
| `levels` | 12 | 12 | 0 | 633 |
| `maintenance` | 8 | 3 | 2 | 347 |
| `tests` | 5 | 5 | 0 | 251 |
| `scripts` | 1 | 1 | 0 | 38 |
| `(root)` | 11 | 2 | 2 | 18 |
| `docs` | 10 | 0 | 10 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **143**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **35.4**
- Maximum CCN: **97**
- Functions with CCN > 15: **28**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **30** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **61** files
- Excluded `diagnostic-evidence`: **78** files
- Excluded `local-ignore`: **3** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:46:21.368977+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
