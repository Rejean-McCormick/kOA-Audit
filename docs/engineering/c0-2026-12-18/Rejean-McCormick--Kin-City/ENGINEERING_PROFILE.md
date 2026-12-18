# Rejean-McCormick/Kin-City

- Profil genere : 2026-12-18T13:08:18.283604+00:00
- SHA-256 du rapport original : `76e598f4daa05b04499126c099ec6a77820b37e5b07b6f84e36d2f1a32fa1a6f`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **841** files in the active engineering surface
- **82** active source files
- **53** production source files
- **29** test source files
- **266** active documentation files
- **3,609** production nonblank physical source lines
- **2,012** test nonblank physical source lines
- **13** schema-related files
- **267** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 5,541 |
| HTML | 80 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 44 | 39 | 1 | 2,806 |
| `tests` | 22 | 21 | 0 | 1,297 |
| `contrib` | 98 | 17 | 36 | 1,289 |
| `assets` | 155 | 2 | 8 | 115 |
| `reference_KC34` | 19 | 2 | 13 | 65 |
| `docs` | 190 | 1 | 190 | 49 |
| `src` | 222 | 0 | 0 | 0 |
| `(root)` | 22 | 0 | 15 | 0 |
| `catalog` | 21 | 0 | 1 | 0 |
| `schemas` | 12 | 0 | 0 | 0 |
| `config` | 10 | 0 | 0 | 0 |
| `inputs` | 8 | 0 | 0 | 0 |
| `installer` | 5 | 0 | 0 | 0 |
| `releases` | 5 | 0 | 1 | 0 |
| `.github` | 4 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **496**
- Median cyclomatic complexity (CCN): **2.5**
- 95th percentile CCN: **29**
- Maximum CCN: **146**
- Functions with CCN > 15: **56**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **267** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/06-gouvernance/adr/001-clients-et-autonomie.md`, `docs/06-gouvernance/adr/002-generation-deterministe.md`, `docs/06-gouvernance/adr/003-portes-frontieres.md` (+21 more)
- **CI configuration** — configured/detected via `.github/workflows/b09-contract-lock.yml`, `.github/workflows/code-checks.yml`, `.github/workflows/docs-validation.yml`
- **Machine-readable schemas** — configured/detected via `schemas/assets.schema.json`, `schemas/buildings.schema.json`, `schemas/capabilities.schema.json` (+9 more)

## Analysis Scope

- Active surface: **841** files
- Excluded `local-ignore`: **13** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T13:08:18.088476+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
