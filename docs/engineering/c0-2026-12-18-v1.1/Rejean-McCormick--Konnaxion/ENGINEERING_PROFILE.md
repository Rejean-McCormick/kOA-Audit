# Rejean-McCormick/Konnaxion

- Profil genere : 2026-12-18T14:43:06.228603+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `449df41c9f24b656ea7262f6d56f80850c7aaf76025df99cb6faabe4c0d33f0c`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,477** files in the active engineering surface
- **1,083** active source files
- **991** production source files
- **92** test source files
- **227** active documentation files
- **140,816** production nonblank physical source lines
- **10,686** test nonblank physical source lines
- **63** migration-related files
- **9** schema-related files
- **82** probable HTTP route declarations *(medium-confidence framework scan)*
- **418** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 958 | 958 | 123,038 | 0 |
| test | 93 | 93 | 10,690 | 0 |
| review | 3 | 3 | 87 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 72 | 72 | 42,095 | 0 |
| documentation | 220 | 220 | 54,034 | 0 |
| content | 48 | 48 | 257,496 | 0 |
| configuration | 26 | 12 | 1,372 | 0 |
| asset | 2 | 0 | 0 | 0 |
| other | 55 | 0 | 0 | 0 |
| excluded | 1,363 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **133,728** nonblank text lines
- Unique application + test candidates (within this project): **133,728** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| TypeScript | 84,720 | 84,720 |
| Python | 42,590 | 42,590 |
| JavaScript | 2,466 | 2,466 |
| PowerShell | 1,322 | 1,322 |
| CSS | 1,033 | 1,033 |
| HTML | 1,032 | 1,032 |
| Batch | 429 | 429 |
| Shell | 73 | 73 |
| SQL | 63 | 63 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 105,379 |
| Python | 40,134 |
| JavaScript | 2,466 |
| PowerShell | 1,322 |
| CSS | 1,033 |
| HTML | 1,032 |
| Shell | 73 |
| SQL | 63 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `frontend` | 620 | 584 | 10 | 89,253 |
| `backend` | 494 | 425 | 18 | 38,497 |
| `.koali-update-backups` | 72 | 50 | 0 | 20,778 |
| `scripts` | 10 | 8 | 0 | 1,153 |
| `koali` | 4 | 4 | 0 | 631 |
| `(root)` | 52 | 6 | 15 | 464 |
| `tools` | 5 | 4 | 0 | 380 |
| `cinematic` | 11 | 2 | 0 | 346 |
| `docs` | 183 | 0 | 183 | 0 |
| `PlantUML` | 19 | 0 | 0 | 0 |
| `.github` | 4 | 0 | 1 | 0 |
| `Structurizr` | 3 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **8,012**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **20**
- Maximum CCN: **702**
- Functions with CCN > 15: **522**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **418** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `backend/pyproject.toml`
- **Browser/E2E testing** — configured/detected via `frontend/playwright-smokeREADME.txt`, `frontend/playwright.config.ts`, `frontend/playwright.ct.config.ts` (+4 more)
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/full-qualification.yml`
- **Containerization** — configured/detected via `backend/compose/local/django/Dockerfile`, `backend/compose/local/docs/Dockerfile`, `backend/compose/production/django/Dockerfile` (+4 more)
- **Linting** — configured/detected via `backend/pyproject.toml`, `frontend/eslint.config.mjs`
- **Pre-commit hooks** — configured/detected via `backend/.pre-commit-config.yaml`
- **Static typing** — configured/detected via `backend/pyproject.toml`, `frontend/tsconfig.json`

## Analysis Scope

- Active surface: **1,477** files
- Excluded `archive-copy`: **373** files
- Excluded `diagnostic-evidence`: **531** files
- Excluded `generated-file`: **1** files
- Excluded `local-ignore`: **80** files
- Excluded `private-local`: **16** files
- Excluded `snapshot-noise`: **360** files
- Excluded `source-dump`: **2** files
- Pruned dependency/cache/generated directories: **89**

## Measurement Notes

- Generated: `2026-12-18T14:42:38.801251+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
