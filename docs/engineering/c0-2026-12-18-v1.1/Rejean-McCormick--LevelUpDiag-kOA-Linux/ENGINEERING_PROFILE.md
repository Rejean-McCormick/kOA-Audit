# Rejean-McCormick/LevelUpDiag-kOA-Linux

- Profil genere : 2026-12-18T14:46:19.937330+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b8b0af8dc86451c57f2a82ef6111ce9539f65ea935b60a77b34bed48ac41f2e6`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **84** files in the active engineering surface
- **50** active source files
- **36** production source files
- **14** test source files
- **19** active documentation files
- **2,824** production nonblank physical source lines
- **843** test nonblank physical source lines
- **2** schema-related files
- **66** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 40 | 40 | 3,178 | 0 |
| test | 14 | 14 | 843 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 89 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 18 | 18 | 462 | 0 |
| content | 3 | 3 | 1,073 | 0 |
| configuration | 7 | 4 | 150 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **4,021** nonblank text lines
- Unique application + test candidates (within this project): **4,016** nonblank text lines
- Exact duplicate candidate lines removed: **5**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,997 | 3,997 |
| Batch | 18 | 13 |
| Shell | 6 | 6 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,661 |
| Shell | 6 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 20 | 20 | 0 | 1,809 |
| `levelupdiag_core` | 13 | 13 | 0 | 967 |
| `tests` | 14 | 14 | 0 | 843 |
| `scripts` | 1 | 1 | 0 | 32 |
| `(root)` | 18 | 2 | 4 | 16 |
| `docs` | 15 | 0 | 15 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **248**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **44**
- Maximum CCN: **229**
- Functions with CCN > 15: **35**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **66** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **84** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T14:46:19.791830+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
