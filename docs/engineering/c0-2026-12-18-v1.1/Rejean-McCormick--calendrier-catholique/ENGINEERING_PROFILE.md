# Rejean-McCormick/calendrier-catholique

- Profil genere : 2026-12-18T14:47:43.795978+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `be4d2782f8fca7adc8b29d4ad8d07278b61c06300458d90e2fd3c796c2ee5b29`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **60** files in the active engineering surface
- **5** active source files
- **2** production source files
- **3** test source files
- **20** active documentation files
- **3,633** production nonblank physical source lines
- **112** test nonblank physical source lines

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 4 | 4 | 4,276 | 0 |
| test | 3 | 3 | 112 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 20 | 20 | 180 | 0 |
| content | 26 | 26 | 161,480 | 0 |
| configuration | 1 | 0 | 0 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 6 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **4,388** nonblank text lines
- Unique application + test candidates (within this project): **4,388** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 4,305 | 4,305 |
| Batch | 83 | 83 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,745 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 11 | 2 | 4 | 3,633 |
| `tests` | 3 | 3 | 0 | 112 |
| `canon` | 14 | 0 | 0 | 0 |
| `docs` | 10 | 0 | 10 | 0 |
| `(root)` | 9 | 0 | 3 | 0 |
| `ai` | 7 | 0 | 3 | 0 |
| `derived` | 2 | 0 | 0 | 0 |
| `state` | 2 | 0 | 0 | 0 |
| `runtime` | 1 | 0 | 0 | 0 |
| `sources` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **158**
- Median cyclomatic complexity (CCN): **6**
- 95th percentile CCN: **38**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **28**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **60** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:47:43.719322+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
