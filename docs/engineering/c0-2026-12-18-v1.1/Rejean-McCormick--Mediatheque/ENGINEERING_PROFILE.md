# Rejean-McCormick/Mediatheque

- Profil genere : 2026-12-18T14:46:39.868572+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b497424b6030f5361ece8e4dfe436750b46c589cb3f462d8e5689eb0dbcd9645`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **482** files in the active engineering surface
- **350** active source files
- **286** production source files
- **64** test source files
- **87** active documentation files
- **138,890** production nonblank physical source lines
- **20,135** test nonblank physical source lines
- **16** schema-related files
- **285** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 230 | 230 | 111,245 | 0 |
| test | 63 | 63 | 19,417 | 0 |
| review | 71 | 71 | 32,927 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 843 | 0 |
| archive | 4 | 4 | 3,049 | 0 |
| documentation | 83 | 83 | 32,879 | 0 |
| content | 6 | 6 | 1,337 | 0 |
| configuration | 14 | 12 | 1,135 | 0 |
| asset | 2 | 0 | 0 | 0 |
| other | 7 | 0 | 0 | 0 |
| excluded | 3 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **130,662** nonblank text lines
- Unique application + test candidates (within this project): **130,279** nonblank text lines
- Exact duplicate candidate lines removed: **383**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| PHP | 74,261 | 74,261 |
| Python | 32,471 | 32,471 |
| PowerShell | 13,293 | 13,293 |
| JavaScript | 7,699 | 7,699 |
| CSS | 1,826 | 1,826 |
| SQL | 1,080 | 697 |
| Batch | 32 | 32 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| PHP | 103,954 |
| Python | 32,471 |
| PowerShell | 11,995 |
| JavaScript | 7,699 |
| CSS | 1,826 |
| SQL | 1,080 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `integrations` | 241 | 182 | 38 | 113,479 |
| `06_GUI` | 102 | 88 | 6 | 24,783 |
| `tests` | 56 | 50 | 1 | 10,990 |
| `05_TOOLS` | 23 | 22 | 0 | 8,781 |
| `schemas` | 7 | 7 | 0 | 697 |
| `(root)` | 15 | 1 | 6 | 295 |
| `docs` | 35 | 0 | 35 | 0 |
| `contracts` | 3 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **5,908**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22**
- Maximum CCN: **281**
- Functions with CCN > 15: **383**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **285** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `schemas/sqlite/001_initial_schema.sql`, `schemas/sqlite/002_indexes.sql`, `schemas/sqlite/003_triggers.sql` (+4 more)
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **482** files
- Excluded `local-ignore`: **2** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **9**

## Measurement Notes

- Generated: `2026-12-18T14:46:38.995298+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
