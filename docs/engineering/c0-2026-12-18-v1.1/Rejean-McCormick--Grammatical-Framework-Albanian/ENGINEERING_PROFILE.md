# Rejean-McCormick/Grammatical-Framework-Albanian

- Profil genere : 2026-12-18T14:40:01.046759+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b03d4c847d457dd28965b6f4650b5b0c4eb0d3490f4823e4a7f3b555c8580514`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,138** files in the active engineering surface
- **33** active source files
- **32** production source files
- **1** test source files
- **600** active documentation files
- **5,950** production nonblank physical source lines
- **154** test nonblank physical source lines
- **3** schema-related files
- **14** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 342 | 342 | 84,638 | 0 |
| test | 1 | 1 | 154 | 0 |
| review | 152 | 152 | 42,550 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 14 | 14 | 10,964 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 516 | 516 | 27,705 | 0 |
| content | 67 | 67 | 43,150 | 0 |
| configuration | 9 | 7 | 599 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 37 | 0 | 0 | 0 |
| excluded | 488 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **84,792** nonblank text lines
- Unique application + test candidates (within this project): **84,604** nonblank text lines
- Exact duplicate candidate lines removed: **188**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Grammatical Framework | 79,421 | 79,233 |
| Python | 5,320 | 5,320 |
| PowerShell | 43 | 43 |
| Shell | 8 | 8 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,731 |
| PowerShell | 365 |
| Shell | 8 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 22 | 20 | 2 | 4,342 |
| `validation` | 484 | 11 | 44 | 1,189 |
| `(root)` | 6 | 1 | 2 | 475 |
| `AlbanianSQI` | 62 | 1 | 0 | 98 |
| `docs` | 552 | 0 | 552 | 0 |
| `resources` | 10 | 0 | 0 | 0 |
| `.github` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **243**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **40.4**
- Maximum CCN: **516**
- Functions with CCN > 15: **39**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **14** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **1,138** files
- Excluded `local-ignore`: **142** files
- Excluded `snapshot-noise`: **346** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:40:00.758164+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
