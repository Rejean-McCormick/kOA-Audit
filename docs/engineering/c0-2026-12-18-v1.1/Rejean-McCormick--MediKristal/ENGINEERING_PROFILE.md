# Rejean-McCormick/MediKristal

- Profil genere : 2026-12-18T14:46:42.268786+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `8f7edd83bdace052000d82fc244246caf077b4eb007ad0fc057f8152e8b4311a`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **181** files in the active engineering surface
- **76** active source files
- **57** production source files
- **19** test source files
- **62** active documentation files
- **8,047** production nonblank physical source lines
- **1,860** test nonblank physical source lines
- **4** schema-related files
- **77** probable HTTP route declarations *(medium-confidence framework scan)*
- **91** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 60 | 60 | 8,096 | 0 |
| test | 19 | 19 | 1,860 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 137 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 61 | 61 | 2,179 | 0 |
| content | 20 | 20 | 3,789 | 0 |
| configuration | 17 | 13 | 24,231 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 3 | 0 | 0 | 0 |
| excluded | 79 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **9,956** nonblank text lines
- Unique application + test candidates (within this project): **8,660** nonblank text lines
- Exact duplicate candidate lines removed: **1,296**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 7,253 | 7,253 |
| JavaScript | 1,900 | 950 |
| HTML | 496 | 248 |
| CSS | 196 | 98 |
| PowerShell | 62 | 62 |
| Batch | 49 | 49 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 7,253 |
| JavaScript | 1,900 |
| HTML | 496 |
| CSS | 196 |
| PowerShell | 62 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `backend` | 46 | 36 | 0 | 5,261 |
| `tests` | 19 | 19 | 0 | 1,860 |
| `frontend` | 10 | 9 | 0 | 1,296 |
| `tools` | 7 | 7 | 0 | 737 |
| `scripts` | 4 | 4 | 0 | 691 |
| `(root)` | 20 | 1 | 7 | 62 |
| `docs` | 53 | 0 | 53 | 0 |
| `examples` | 14 | 0 | 1 | 0 |
| `contracts` | 6 | 0 | 1 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `deploy` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **657**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22**
- Maximum CCN: **506**
- Functions with CCN > 15: **48**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **91** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `backend/pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `backend/Dockerfile`, `deploy/docker-compose.yml`

## Analysis Scope

- Active surface: **181** files
- Excluded `diagnostic-evidence`: **37** files
- Excluded `local-ignore`: **40** files
- Excluded `private-local`: **2** files
- Pruned dependency/cache/generated directories: **9**

## Measurement Notes

- Generated: `2026-12-18T14:46:42.116893+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
