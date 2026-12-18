# Rejean-McCormick/Konstellation-Light

- Profil genere : 2026-12-18T14:43:18.436582+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `7202e7079dfd7b66a2a2331f6b7e45c8bea9104a49686a0a0665b98c6d7e5584`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **459** files in the active engineering surface
- **134** active source files
- **78** production source files
- **56** test source files
- **50** active documentation files
- **16,062** production nonblank physical source lines
- **3,239** test nonblank physical source lines
- **1** schema-related files
- **37** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 89 | 89 | 16,246 | 0 |
| test | 56 | 56 | 3,239 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 4 | 4 | 132 | 0 |
| documentation | 46 | 46 | 1,469 | 0 |
| content | 232 | 231 | 1,394,167 | 1 |
| configuration | 14 | 11 | 1,112 | 0 |
| asset | 3 | 0 | 0 | 0 |
| other | 15 | 0 | 0 | 0 |
| excluded | 3 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **19,485** nonblank text lines
- Unique application + test candidates (within this project): **18,869** nonblank text lines
- Exact duplicate candidate lines removed: **616**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 15,155 | 14,738 |
| Python | 2,990 | 2,990 |
| CSS | 1,050 | 851 |
| HTML | 158 | 158 |
| PowerShell | 69 | 69 |
| Batch | 63 | 63 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 15,155 |
| Python | 2,869 |
| CSS | 1,050 |
| HTML | 158 |
| PowerShell | 69 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `light` | 158 | 28 | 0 | 10,061 |
| `tests` | 52 | 52 | 0 | 3,106 |
| `scripts` | 22 | 22 | 0 | 1,995 |
| `tools` | 5 | 5 | 0 | 1,076 |
| `shared` | 6 | 6 | 0 | 831 |
| `payload` | 2 | 2 | 0 | 743 |
| `(root)` | 28 | 6 | 5 | 741 |
| `public-ku9-beta` | 108 | 7 | 1 | 334 |
| `server` | 4 | 4 | 0 | 321 |
| `verification` | 4 | 2 | 0 | 93 |
| `docs` | 42 | 0 | 42 | 0 |
| `lots` | 10 | 0 | 0 | 0 |
| `.github` | 9 | 0 | 0 | 0 |
| `examples` | 2 | 0 | 0 | 0 |
| `integrations` | 2 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,215**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **20.3**
- Maximum CCN: **1,054**
- Functions with CCN > 15: **150**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **37** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/konstellation-light-126-auto-audit.yml`, `.github/workflows/konstellation-light-126-candidat-pages.yml`, `.github/workflows/konstellation-light-126-preview.yml` (+6 more)

## Analysis Scope

- Active surface: **459** files
- Excluded `local-ignore`: **3** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:43:18.192090+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
