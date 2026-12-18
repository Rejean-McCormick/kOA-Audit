# Rejean-McCormick/Konnaxion

- Profil genere : 2026-12-18T02:09:08.617794+00:00
- SHA-256 du rapport original : `7e3e3ada2f1cea44e0a5f01a8782de32a98cb9308d10c15979d4c3bafe9f9539`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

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
- Pruned dependency/cache/generated directories: **84**

## Measurement Notes

- Generated: `2026-12-18T02:08:45.029644+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
