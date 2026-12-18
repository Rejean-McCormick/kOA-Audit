# Rejean-McCormick/initkoa-docs

- Profil genere : 2026-12-18T14:47:39.894656+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b598c314ea4435512f3b0db1d7d8281187087002f6bb0235f6e364e2b9ed2cbf`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **70** files in the active engineering surface
- **4** active source files
- **3** production source files
- **1** test source files
- **63** active documentation files
- **652** production nonblank physical source lines
- **30** test nonblank physical source lines
- **3** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 2 | 2 | 646 | 0 |
| test | 1 | 1 | 30 | 0 |
| review | 1 | 1 | 6 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 19 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 55 | 55 | 1,317 | 0 |
| content | 5 | 5 | 1,716 | 0 |
| configuration | 4 | 2 | 56 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 203 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **676** nonblank text lines
- Unique application + test candidates (within this project): **676** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 676 | 676 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 676 |
| CSS | 6 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `scripts` | 2 | 2 | 0 | 646 |
| `tests` | 1 | 1 | 0 | 30 |
| `docs` | 59 | 1 | 59 | 6 |
| `(root)` | 7 | 0 | 4 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **49**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **17.2**
- Maximum CCN: **160**
- Functions with CCN > 15: **3**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **3** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **70** files
- Excluded `local-ignore`: **203** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T14:47:39.548063+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
