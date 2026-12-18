# Rejean-McCormick/Karacter

- Profil genere : 2026-12-18T02:07:26.010675+00:00
- SHA-256 du rapport original : `f2fda7e5bbd6e546bc6901e64c766299092b56e55eb8f3dc710399bbc360b349`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **229** files in the active engineering surface
- **36** active source files
- **26** production source files
- **10** test source files
- **183** active documentation files
- **8,883** production nonblank physical source lines
- **370** test nonblank physical source lines
- **21** schema-related files

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| JavaScript | 8,768 |
| CSS | 281 |
| Python | 144 |
| HTML | 60 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 20 | 20 | 0 | 8,013 |
| `legacy_v5` | 27 | 5 | 21 | 864 |
| `tests` | 10 | 10 | 0 | 370 |
| `(root)` | 9 | 1 | 4 | 6 |
| `docs` | 119 | 0 | 119 | 0 |
| `fiches` | 39 | 0 | 39 | 0 |
| `data` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `assets` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **358**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **15.15**
- Maximum CCN: **182**
- Functions with CCN > 15: **18**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-001_POLARITY_SEMANTICS.md`, `docs/decisions/ADR-002_EXPLAINABLE_SIMULATIONS.md`, `docs/decisions/ADR-003_LOCAL_FIRST_AND_FORMATS.md` (+1 more)
- **CI configuration** — configured/detected via `.github/workflows/test.yml`
- **Machine-readable schemas** — configured/detected via `docs/schemas/README.md`, `docs/schemas/backup.schema.json`, `docs/schemas/character.schema.json` (+18 more)

## Analysis Scope

- Active surface: **229** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:07:25.915683+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
