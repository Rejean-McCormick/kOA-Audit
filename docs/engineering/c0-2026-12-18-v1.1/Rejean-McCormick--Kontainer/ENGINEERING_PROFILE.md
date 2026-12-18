# Rejean-McCormick/Kontainer

- Profil genere : 2026-12-18T14:43:26.166022+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `642c0edae73dcc4ec1afc0800cbec5d2fcda9493877c2ad87eada6407ba1f9ba`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **70** files in the active engineering surface
- **21** active source files
- **15** production source files
- **6** test source files
- **35** active documentation files
- **1,716** production nonblank physical source lines
- **603** test nonblank physical source lines
- **2** schema-related files
- **40** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 15 | 15 | 1,716 | 0 |
| test | 6 | 6 | 603 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 140 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 30 | 30 | 779 | 0 |
| content | 7 | 7 | 262 | 0 |
| configuration | 7 | 5 | 322 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 3 | 0 | 0 | 0 |
| excluded | 2 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,319** nonblank text lines
- Unique application + test candidates (within this project): **2,319** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,319 | 2,319 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,319 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 13 | 13 | 0 | 1,663 |
| `tests` | 6 | 6 | 0 | 603 |
| `tools` | 2 | 2 | 0 | 53 |
| `docs` | 23 | 0 | 23 | 0 |
| `(root)` | 17 | 0 | 10 | 0 |
| `examples` | 4 | 0 | 1 | 0 |
| `contracts` | 3 | 0 | 1 | 0 |
| `.github` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **151**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **29**
- Maximum CCN: **144**
- Functions with CCN > 15: **22**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **40** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Linting** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **70** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T14:43:26.069523+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
