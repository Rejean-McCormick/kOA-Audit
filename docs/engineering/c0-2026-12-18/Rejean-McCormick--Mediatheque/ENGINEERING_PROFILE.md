# Rejean-McCormick/Mediatheque

- Profil genere : 2026-12-18T02:11:34.366648+00:00
- SHA-256 du rapport original : `17fe5c25ffdc8d283538c0e7aa9370e0252b65feaa9ba05b59c3d3f69477cae8`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **482** files in the active engineering surface
- **350** active source files
- **286** production source files
- **64** test source files
- **87** active documentation files
- **138,890** production nonblank physical source lines
- **20,135** test nonblank physical source lines
- **16** schema-related files
- **285** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| PHP | 103,954 |
| Python | 32,471 |
| PowerShell | 11,995 |
| JavaScript | 7,699 |
| CSS | 1,826 |
| SQL | 1,080 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `integrations` | 241 | 182 | 38 | 113,479 |
| `06_GUI` | 102 | 88 | 6 | 24,783 |
| `tests` | 56 | 50 | 1 | 10,990 |
| `05_TOOLS` | 23 | 22 | 0 | 8,781 |
| `schemas` | 7 | 7 | 0 | 697 |
| `(root)` | 15 | 1 | 6 | 295 |
| `docs` | 35 | 0 | 35 | 0 |
| `contracts` | 3 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **5,908**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22**
- Maximum CCN: **281**
- Functions with CCN > 15: **383**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **285** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `schemas/sqlite/001_initial_schema.sql`, `schemas/sqlite/002_indexes.sql`, `schemas/sqlite/003_triggers.sql` (+4 more)
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **482** files
- Excluded `local-ignore`: **2** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **9**

## Measurement Notes

- Generated: `2026-12-18T02:11:33.683621+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
