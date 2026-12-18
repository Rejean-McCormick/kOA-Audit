# Rejean-McCormick/Ekole-Quebec

- Profil genere : 2026-12-18T14:36:48.150302+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `9b0caa30c8c98919ae048e46f517ab07d57e300e55fb1bb667af82f9917b9a0b`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **9,386** files in the active engineering surface
- **243** active source files
- **241** production source files
- **2** test source files
- **5,610** active documentation files
- **8,172** production nonblank physical source lines
- **111** test nonblank physical source lines
- **1** schema-related files
- **10** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 245 | 245 | 6,883 | 0 |
| test | 2 | 2 | 111 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 11 | 11 | 2,092 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 5,596 | 5,596 | 115,138 | 0 |
| content | 2,238 | 2,238 | 361,368 | 0 |
| configuration | 221 | 2 | 55 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1,073 | 0 | 0 | 0 |
| excluded | 1,177 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **6,994** nonblank text lines
- Unique application + test candidates (within this project): **4,402** nonblank text lines
- Exact duplicate candidate lines removed: **2,592**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 6,867 | 4,275 |
| PHP | 74 | 74 |
| Batch | 38 | 38 |
| Shell | 15 | 15 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,194 |
| PHP | 74 |
| Shell | 15 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristals` | 8,440 | 205 | 5,326 | 4,560 |
| `outils` | 31 | 18 | 6 | 3,331 |
| `activites` | 264 | 12 | 144 | 144 |
| `tools` | 2 | 2 | 0 | 92 |
| `moodle` | 4 | 1 | 1 | 74 |
| `tests` | 1 | 1 | 0 | 55 |
| `(root)` | 18 | 3 | 5 | 15 |
| `cadres-source` | 27 | 1 | 16 | 12 |
| `historique` | 204 | 0 | 1 | 0 |
| `cours` | 202 | 0 | 0 | 0 |
| `references` | 53 | 0 | 38 | 0 |
| `docs` | 48 | 0 | 48 | 0 |
| `organisation` | 44 | 0 | 20 | 0 |
| `modules` | 15 | 0 | 4 | 0 |
| `cours-references` | 10 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **273**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **25**
- Maximum CCN: **731**
- Functions with CCN > 15: **45**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **10** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **9,386** files
- Excluded `local-ignore`: **1,177** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:36:42.673205+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
