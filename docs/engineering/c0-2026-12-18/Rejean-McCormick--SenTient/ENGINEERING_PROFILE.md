# Rejean-McCormick/SenTient

- Profil genere : 2026-12-18T02:11:58.163279+00:00
- SHA-256 du rapport original : `07e9c372793509ae6eba5fe07bdf420c09d1c74c2bccd9405c24c9ce61493e8e`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **559** files in the active engineering surface
- **259** active source files
- **244** production source files
- **15** test source files
- **39** active documentation files
- **43,787** production nonblank physical source lines
- **533** test nonblank physical source lines
- **26** schema-related files
- **33** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 32,922 |
| Python | 3,745 |
| CSS | 3,425 |
| HTML | 2,859 |
| Java | 1,165 |
| PowerShell | 154 |
| SQL | 48 |
| Shell | 2 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `webapp` | 397 | 192 | 5 | 38,588 |
| `opentapioca` | 82 | 41 | 9 | 2,773 |
| `modules` | 7 | 6 | 0 | 884 |
| `src` | 8 | 6 | 1 | 815 |
| `(root)` | 20 | 8 | 3 | 750 |
| `extensions` | 3 | 3 | 0 | 281 |
| `evaluation` | 1 | 1 | 0 | 142 |
| `config` | 7 | 1 | 0 | 48 |
| `tests` | 1 | 1 | 0 | 39 |
| `Docs` | 18 | 0 | 18 | 0 |
| `server` | 4 | 0 | 0 | 0 |
| `solr` | 4 | 0 | 1 | 0 |
| `datasets` | 3 | 0 | 1 | 0 |
| `schemas` | 3 | 0 | 0 | 0 |
| `data` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **2,419**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **16**
- Maximum CCN: **1,326**
- Functions with CCN > 15: **122**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **33** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Containerization** — configured/detected via `Dockerfile.falcon`, `docker-compose.yml`, `opentapioca/Dockerfile`
- **Linting** — configured/detected via `webapp/extensions/database/.eslintrc.json`
- **Machine-readable schemas** — configured/detected via `schemas/api/reconciliation_protocol.json`, `schemas/data/feedback_correction.json`, `schemas/data/smart_cell.json`

## Analysis Scope

- Active surface: **559** files
- Excluded `generated-file`: **2** files
- Excluded `local-ignore`: **24** files
- Excluded `snapshot-noise`: **15** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T02:11:58.079435+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
