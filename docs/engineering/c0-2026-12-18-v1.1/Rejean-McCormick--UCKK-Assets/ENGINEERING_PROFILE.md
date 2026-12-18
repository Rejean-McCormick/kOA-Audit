# Rejean-McCormick/UCKK-Assets

- Profil genere : 2026-12-18T14:47:35.035048+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `3bc9a7a9fb4c5f0c59cad562e6d6c719ae1239455032503a60beb6f8019356d1`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **166** files in the active engineering surface
- **6** active source files
- **6** production source files
- **0** test source files
- **57** active documentation files
- **5,865** production nonblank physical source lines
- **0** test nonblank physical source lines
- **1** schema-related files

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 7 | 7 | 5,868 | 0 |
| test | 0 | 0 | 0 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 71 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 55 | 55 | 33,716 | 0 |
| content | 0 | 0 | 0 | 0 |
| configuration | 4 | 2 | 52 | 0 |
| asset | 92 | 0 | 0 | 0 |
| other | 7 | 0 | 0 | 0 |
| excluded | 20 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **5,868** nonblank text lines
- Unique application + test candidates (within this project): **5,868** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,655 | 3,655 |
| HTML | 2,210 | 2,210 |
| Batch | 3 | 3 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,655 |
| HTML | 2,210 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `Auto_Format` | 7 | 3 | 2 | 3,655 |
| `Branding_visuel` | 85 | 3 | 2 | 2,210 |
| `UCKK_Canon_v4` | 31 | 0 | 31 | 0 |
| `Cours` | 30 | 0 | 14 | 0 |
| `(root)` | 7 | 0 | 3 | 0 |
| `docs` | 4 | 0 | 4 | 0 |
| `Integrations` | 2 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **214**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **13**
- Maximum CCN: **509**
- Functions with CCN > 15: **8**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- No baseline engineering-control configuration detected.

## Analysis Scope

- Active surface: **166** files
- Excluded `local-ignore`: **11** files
- Excluded `snapshot-noise`: **9** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:47:34.925209+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
