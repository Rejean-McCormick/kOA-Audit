# LocalSnapshot/LevelUpDiag_EncyK

- Profil genere : 2026-12-18T14:46:26.130139+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `ce0161854cf2d25571692c8b015204e5e5c56cfecb2bb49a20f483b8a3837580`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **83** files in the active engineering surface
- **49** active source files
- **40** production source files
- **9** test source files
- **20** active documentation files
- **2,310** production nonblank physical source lines
- **625** test nonblank physical source lines
- **2** schema-related files
- **62** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 43 | 43 | 3,067 | 0 |
| test | 9 | 9 | 625 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 79 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 19 | 19 | 458 | 0 |
| content | 5 | 5 | 1,747 | 0 |
| configuration | 6 | 4 | 120 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 34 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,692** nonblank text lines
- Unique application + test candidates (within this project): **3,692** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,660 | 3,660 |
| PowerShell | 21 | 21 |
| Batch | 11 | 11 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,914 |
| PowerShell | 21 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `levels` | 26 | 26 | 0 | 1,453 |
| `levelupdiag_core` | 12 | 12 | 0 | 826 |
| `tests` | 9 | 9 | 0 | 625 |
| `(root)` | 23 | 2 | 10 | 31 |
| `docs` | 7 | 0 | 7 | 0 |
| `verification` | 3 | 0 | 3 | 0 |
| `schemas` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **240**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **31.1**
- Maximum CCN: **188**
- Functions with CCN > 15: **55**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **62** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/self-test.yml`
- **Machine-readable schemas** — configured/detected via `schemas/campaign-summary.schema.json`, `schemas/report.schema.json`

## Analysis Scope

- Active surface: **83** files
- Excluded `diagnostic-evidence`: **34** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:46:26.074866+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
