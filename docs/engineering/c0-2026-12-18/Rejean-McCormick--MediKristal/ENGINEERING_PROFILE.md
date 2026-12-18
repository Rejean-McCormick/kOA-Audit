# Rejean-McCormick/MediKristal

- Profil genere : 2026-11-23T13:50:02.950062+00:00
- SHA-256 du rapport original : `495a97927d9608dfbd3164a850ee029a9f9b4b568c41609416d6ae32808f619c`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **129** files in the active engineering surface
- **49** active source files
- **34** production source files
- **15** test source files
- **47** active documentation files
- **4,737** production nonblank physical source lines
- **1,437** test nonblank physical source lines
- **2** schema-related files
- **73** probable HTTP route declarations *(medium-confidence framework scan)*
- **73** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,098 |
| JavaScript | 628 |
| HTML | 370 |
| CSS | 78 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `backend` | 30 | 22 | 0 | 3,396 |
| `tests` | 15 | 15 | 0 | 1,437 |
| `tools` | 7 | 7 | 0 | 731 |
| `frontend` | 3 | 3 | 0 | 538 |
| `scripts` | 2 | 2 | 0 | 72 |
| `docs` | 38 | 0 | 38 | 0 |
| `(root)` | 14 | 0 | 7 | 0 |
| `examples` | 14 | 0 | 1 | 0 |
| `contracts` | 4 | 0 | 1 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `deploy` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **479**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **18**
- Maximum CCN: **506**
- Functions with CCN > 15: **32**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **73** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `backend/pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `backend/Dockerfile`, `deploy/docker-compose.yml`

## Analysis Scope

- Active surface: **129** files
- Excluded `diagnostic-evidence`: **37** files
- Excluded `local-ignore`: **2** files
- Excluded `private-local`: **2** files
- Pruned dependency/cache/generated directories: **9**

## Measurement Notes

- Generated: `2026-11-23T13:50:02.842170+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
