# Rejean-McCormick/Akor

- Profil genere : 2026-12-18T14:35:55.812432+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `aa3ec0e1895e79daa7a61cb64795128ee33fd02675d2d2c4642ffa9934f392dc`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **124** files in the active engineering surface
- **30** active source files
- **23** production source files
- **7** test source files
- **57** active documentation files
- **1,707** production nonblank physical source lines
- **528** test nonblank physical source lines
- **69** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 46 | 46 | 2,015 | 0 |
| test | 7 | 7 | 528 | 0 |
| review | 1 | 1 | 7 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 125 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 56 | 56 | 1,410 | 0 |
| content | 9 | 9 | 435 | 0 |
| configuration | 4 | 2 | 39 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,543** nonblank text lines
- Unique application + test candidates (within this project): **2,290** nonblank text lines
- Exact duplicate candidate lines removed: **253**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,103 | 1,884 |
| Batch | 315 | 281 |
| CSS | 125 | 125 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,103 |
| CSS | 125 |
| HTML | 7 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 26 | 14 | 4 | 1,303 |
| `src` | 8 | 8 | 0 | 566 |
| `tests` | 4 | 4 | 0 | 336 |
| `(root)` | 42 | 3 | 12 | 23 |
| `examples` | 3 | 1 | 1 | 7 |
| `docs` | 40 | 0 | 40 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **180**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **34.5**
- Maximum CCN: **79**
- Functions with CCN > 15: **19**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **69** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/test.yml`

## Analysis Scope

- Active surface: **124** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T14:35:55.699158+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
