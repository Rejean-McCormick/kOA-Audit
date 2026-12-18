# Rejean-McCormick/Kristal-Integration-Pack

- Profil genere : 2026-12-18T14:43:40.212114+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4f8ace86eff210dcb0e0557e1d9c772f3faec2538899777747c264c54db1e7c4`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **126** files in the active engineering surface
- **57** active source files
- **29** production source files
- **28** test source files
- **48** active documentation files
- **3,021** production nonblank physical source lines
- **1,531** test nonblank physical source lines
- **3** schema-related files
- **146** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 30 | 30 | 3,581 | 0 |
| test | 28 | 28 | 1,531 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 121 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 46 | 46 | 1,132 | 0 |
| content | 13 | 13 | 870 | 0 |
| configuration | 6 | 4 | 58 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 1 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **5,112** nonblank text lines
- Unique application + test candidates (within this project): **5,112** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,880 | 3,880 |
| JavaScript | 1,140 | 1,140 |
| Svelte | 82 | 82 |
| PowerShell | 10 | 10 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,320 |
| JavaScript | 1,140 |
| Svelte | 82 |
| PowerShell | 10 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 26 | 25 | 0 | 2,758 |
| `tests` | 28 | 28 | 0 | 1,531 |
| `overlay` | 3 | 3 | 0 | 253 |
| `config` | 2 | 1 | 1 | 10 |
| `docs` | 39 | 0 | 39 | 0 |
| `(root)` | 10 | 0 | 5 | 0 |
| `examples` | 8 | 0 | 1 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `contracts` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **779**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **29**
- Maximum CCN: **168**
- Functions with CCN > 15: **76**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **146** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **126** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:43:40.088083+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
