# Rejean-McCormick/UCKK-Ops-Console

- Profil genere : 2026-12-18T14:47:36.290408+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `3d96f9b4380bca45259abb9d6b7815598944655257db98611e2bc66b4efbd686`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **61** files in the active engineering surface
- **9** active source files
- **8** production source files
- **1** test source files
- **25** active documentation files
- **5,277** production nonblank physical source lines
- **53** test nonblank physical source lines
- **6** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 29 | 29 | 24,085 | 0 |
| test | 2 | 2 | 854 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 63 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 24 | 23 | 13,617 | 1 |
| content | 0 | 0 | 0 | 0 |
| configuration | 4 | 2 | 230 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 188 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **24,939** nonblank text lines
- Unique application + test candidates (within this project): **24,939** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| PowerShell | 23,935 | 23,935 |
| Python | 939 | 939 |
| Batch | 65 | 65 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| PowerShell | 5,173 |
| Python | 157 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `app` | 4 | 4 | 0 | 4,553 |
| `(root)` | 11 | 2 | 4 | 424 |
| `tools` | 2 | 2 | 0 | 300 |
| `tests` | 1 | 1 | 0 | 53 |
| `docs` | 19 | 0 | 19 | 0 |
| `lib` | 10 | 0 | 0 | 0 |
| `modules` | 10 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |
| `legacy` | 1 | 0 | 1 | 0 |
| `recovery` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **14**
- Median cyclomatic complexity (CCN): **1.5**
- 95th percentile CCN: **38.55**
- Maximum CCN: **47**
- Functions with CCN > 15: **2**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **6** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **61** files
- Excluded `diagnostic-evidence`: **84** files
- Excluded `local-ignore`: **102** files
- Excluded `snapshot-noise`: **2** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:47:36.155915+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
