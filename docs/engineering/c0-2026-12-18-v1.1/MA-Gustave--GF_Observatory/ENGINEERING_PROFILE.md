# MA-Gustave/GF_Observatory

- Profil genere : 2026-12-18T14:37:02.602514+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `7a948c9339c8d859abe5a3f5be7fc901e9df2ea3a5154a8dd9ab7aa1cb2175a4`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **101** files in the active engineering surface
- **27** active source files
- **20** production source files
- **7** test source files
- **65** active documentation files
- **1,087** production nonblank physical source lines
- **378** test nonblank physical source lines
- **3** schema-related files
- **51** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 24 | 24 | 1,684 | 0 |
| test | 7 | 7 | 378 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 65 | 65 | 2,464 | 0 |
| content | 1 | 1 | 479 | 0 |
| configuration | 4 | 3 | 44 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 0 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,062** nonblank text lines
- Unique application + test candidates (within this project): **2,062** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,991 | 1,991 |
| JavaScript | 23 | 23 |
| Batch | 22 | 22 |
| HTML | 16 | 16 |
| PowerShell | 9 | 9 |
| CSS | 1 | 1 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,416 |
| JavaScript | 23 |
| HTML | 16 |
| PowerShell | 9 |
| CSS | 1 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 17 | 17 | 0 | 1,005 |
| `tests` | 7 | 7 | 0 | 378 |
| `tools` | 2 | 2 | 0 | 73 |
| `(root)` | 13 | 1 | 4 | 9 |
| `docs` | 61 | 0 | 61 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **156**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22.25**
- Maximum CCN: **69**
- Functions with CCN > 15: **15**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **51** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-0001-READ-ONLY-CONSUMER.md`, `docs/decisions/ADR-0002-INDEPENDENT-PRODUCT.md`, `docs/decisions/ADR-0003-LOCAL-SQLITE-STORE.md` (+7 more)
- **CI configuration** — configured/detected via `.github/workflows/tests.yml`

## Analysis Scope

- Active surface: **101** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:37:02.486246+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
