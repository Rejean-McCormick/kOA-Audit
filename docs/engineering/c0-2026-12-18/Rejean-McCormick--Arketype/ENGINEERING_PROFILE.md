# Rejean-McCormick/Arketype

- Profil genere : 2026-12-18T02:04:20.896157+00:00
- SHA-256 du rapport original : `8a1b5a2c7c70ce41c192d17bea775e562cb45847c9568c83457978e1b742ffe5`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **868** files in the active engineering surface
- **53** active source files
- **38** production source files
- **15** test source files
- **410** active documentation files
- **48,474** production nonblank physical source lines
- **1,051** test nonblank physical source lines
- **7** schema-related files
- **118** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 49,127 |
| HTML | 398 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `modeles` | 651 | 19 | 325 | 40,128 |
| `outils` | 24 | 3 | 9 | 5,599 |
| `(root)` | 26 | 10 | 9 | 1,960 |
| `tests` | 15 | 15 | 0 | 1,051 |
| `catalogue` | 8 | 4 | 0 | 663 |
| `contracts` | 15 | 1 | 3 | 83 |
| `tools` | 1 | 1 | 0 | 41 |
| `docs` | 33 | 0 | 33 | 0 |
| `wiki` | 32 | 0 | 31 | 0 |
| `assemblages` | 27 | 0 | 0 | 0 |
| `archetypes` | 19 | 0 | 0 | 0 |
| `inventaires` | 6 | 0 | 0 | 0 |
| `schemas` | 4 | 0 | 0 | 0 |
| `examples` | 3 | 0 | 0 | 0 |
| `assets` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **508**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **35.65**
- Maximum CCN: **1,004**
- Functions with CCN > 15: **66**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **118** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`
- **Machine-readable schemas** — configured/detected via `schemas/archetype.schema.json`, `schemas/arketype.scope-guidance.schema.json`, `schemas/assembly-recipe.schema.json` (+1 more)

## Analysis Scope

- Active surface: **868** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **24**

## Measurement Notes

- Generated: `2026-12-18T02:04:20.671015+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
