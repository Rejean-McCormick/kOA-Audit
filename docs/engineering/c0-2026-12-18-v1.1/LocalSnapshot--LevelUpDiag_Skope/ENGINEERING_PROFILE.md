# LocalSnapshot/LevelUpDiag_Skope

- Profil genere : 2026-12-18T14:46:30.419616+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `633dd65b448ef98f8aa0eeb9f2e67003c882c8910ce65938924102b0bfb81e8b`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **37** files in the active engineering surface
- **23** active source files
- **22** production source files
- **1** test source files
- **7** active documentation files
- **1,033** production nonblank physical source lines
- **43** test nonblank physical source lines
- **2** schema-related files
- **5** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 24 | 24 | 1,171 | 0 |
| test | 1 | 1 | 43 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 7 | 7 | 134 | 0 |
| content | 2 | 2 | 207 | 0 |
| configuration | 3 | 2 | 83 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **1,214** nonblank text lines
- Unique application + test candidates (within this project): **1,214** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,205 | 1,205 |
| Batch | 9 | 9 |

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

- Generated: `2026-12-18T14:46:30.389849+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
