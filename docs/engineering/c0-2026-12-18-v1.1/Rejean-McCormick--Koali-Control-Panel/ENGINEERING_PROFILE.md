# Rejean-McCormick/Koali-Control-Panel

- Profil genere : 2026-12-18T14:41:34.741748+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b9894f870410a34e362b0ae9463f6988a86fb981e1650a4521ecc3ecc85e3958`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **72** files in the active engineering surface
- **28** active source files
- **21** production source files
- **7** test source files
- **29** active documentation files
- **7,275** production nonblank physical source lines
- **3,266** test nonblank physical source lines
- **180** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 27 | 27 | 7,372 | 0 |
| test | 7 | 7 | 3,266 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 71 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 28 | 28 | 1,645 | 0 |
| content | 4 | 4 | 494 | 0 |
| configuration | 4 | 1 | 36 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 9 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **10,638** nonblank text lines
- Unique application + test candidates (within this project): **9,441** nonblank text lines
- Exact duplicate candidate lines removed: **1,197**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 10,581 | 9,384 |
| Batch | 42 | 42 |
| PowerShell | 15 | 15 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 10,526 |
| PowerShell | 15 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `koali_control` | 18 | 18 | 0 | 6,420 |
| `tests` | 6 | 6 | 0 | 2,069 |
| `.tandem_tour8` | 4 | 3 | 0 | 2,037 |
| `(root)` | 25 | 1 | 11 | 15 |
| `docs` | 18 | 0 | 18 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **683**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **17.9**
- Maximum CCN: **301**
- Functions with CCN > 15: **40**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **180** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **72** files
- Excluded `archive-copy`: **4** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **3** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:41:34.602520+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
