# Rejean-McCormick/Kamel

- Profil genere : 2026-12-18T14:40:26.530023+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `a770f932f086bf77e2872e6f6a7dfe4f49a5884288f2011ce7ba3eabc475113f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **731** files in the active engineering surface
- **211** active source files
- **182** production source files
- **29** test source files
- **51** active documentation files
- **115,663** production nonblank physical source lines
- **8,445** test nonblank physical source lines
- **36** schema-related files
- **212** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 199 | 199 | 135,503 | 0 |
| test | 29 | 29 | 8,445 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 408 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 49 | 49 | 69,783 | 0 |
| content | 306 | 306 | 26,776 | 0 |
| configuration | 57 | 54 | 47,135 | 0 |
| asset | 80 | 0 | 0 | 0 |
| other | 10 | 0 | 0 | 0 |
| excluded | 6,127 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **143,948** nonblank text lines
- Unique application + test candidates (within this project): **143,948** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| JavaScript | 97,148 | 97,148 |
| Python | 29,165 | 29,165 |
| HTML | 9,050 | 9,050 |
| CSS | 8,343 | 8,343 |
| Batch | 242 | 242 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 97,556 |
| Python | 9,159 |
| HTML | 9,050 |
| CSS | 8,343 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `scripts` | 115 | 115 | 0 | 88,982 |
| `tools` | 74 | 57 | 1 | 21,895 |
| `assets` | 109 | 18 | 0 | 10,437 |
| `templates` | 21 | 21 | 0 | 2,794 |
| `data` | 295 | 0 | 0 | 0 |
| `docs` | 46 | 0 | 46 | 0 |
| `schemas` | 34 | 0 | 0 | 0 |
| `config` | 19 | 0 | 0 | 0 |
| `(root)` | 18 | 0 | 4 | 0 |

## Complexity

- Functions analyzed by Lizard: **4,070**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **17**
- Maximum CCN: **651**
- Functions with CCN > 15: **219**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **212** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Browser/E2E testing** — configured/detected via `tools/diagnostics/playwright/kamel_playwright_demo.pyw`
- **Machine-readable schemas** — configured/detected via `schemas/academic-card.schema.json`, `schemas/assembly-request.schema.json`, `schemas/assembly-resolution.schema.json` (+27 more)

## Analysis Scope

- Active surface: **731** files
- Excluded `archive-copy`: **14** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **6,112** files
- Pruned dependency/cache/generated directories: **14**

## Measurement Notes

- Generated: `2026-12-18T14:40:25.669471+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
