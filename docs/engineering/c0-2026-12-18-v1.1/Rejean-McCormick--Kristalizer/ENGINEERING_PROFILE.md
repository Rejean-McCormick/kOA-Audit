# Rejean-McCormick/Kristalizer

- Profil genere : 2026-12-18T14:46:18.480189+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `93051c3523ce27ffa1b2715ca54831d890ded605a43ae1314eddcfcde6d79f5b`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **80** files in the active engineering surface
- **33** active source files
- **19** production source files
- **14** test source files
- **26** active documentation files
- **2,111** production nonblank physical source lines
- **715** test nonblank physical source lines
- **75** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 23 | 23 | 2,837 | 0 |
| test | 14 | 14 | 715 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 297 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 25 | 25 | 427 | 0 |
| content | 11 | 11 | 2,058 | 0 |
| configuration | 4 | 2 | 33 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 56,407 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,552** nonblank text lines
- Unique application + test candidates (within this project): **3,552** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,516 | 3,516 |
| Batch | 36 | 36 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,826 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `kristalizer` | 13 | 13 | 0 | 1,728 |
| `tests` | 14 | 14 | 0 | 715 |
| `tools` | 5 | 5 | 0 | 378 |
| `(root)` | 28 | 1 | 15 | 5 |
| `docs` | 9 | 0 | 9 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `LOT-K22-Kristalizer` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `examples` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **224**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **45**
- Maximum CCN: **321**
- Functions with CCN > 15: **44**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **75** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`

## Analysis Scope

- Active surface: **80** files
- Excluded `local-ignore`: **56,407** files
- Pruned dependency/cache/generated directories: **443**

## Measurement Notes

- Generated: `2026-12-18T14:46:10.616703+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
