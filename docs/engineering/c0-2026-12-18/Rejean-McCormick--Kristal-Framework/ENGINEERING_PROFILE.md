# Rejean-McCormick/Kristal-Framework

- Profil genere : 2026-12-18T02:09:43.645340+00:00
- SHA-256 du rapport original : `1102f1667e27984bb6fa0af5bc9b43247b7760d572a90512b4a6c797d23efa78`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **655** files in the active engineering surface
- **82** active source files
- **64** production source files
- **18** test source files
- **313** active documentation files
- **8,670** production nonblank physical source lines
- **1,520** test nonblank physical source lines
- **3** migration-related files
- **77** schema-related files
- **100** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 6,704 |
| JavaScript | 3,099 |
| HTML | 387 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 55 | 42 | 6 | 7,062 |
| `reference` | 44 | 36 | 4 | 3,038 |
| `tests` | 4 | 4 | 0 | 90 |
| `spec` | 241 | 0 | 201 | 0 |
| `examples` | 64 | 0 | 1 | 0 |
| `tck` | 62 | 0 | 9 | 0 |
| `schemas` | 52 | 0 | 4 | 0 |
| `docs` | 49 | 0 | 49 | 0 |
| `profiles` | 24 | 0 | 3 | 0 |
| `history` | 23 | 0 | 23 | 0 |
| `(root)` | 14 | 0 | 7 | 0 |
| `contracts` | 12 | 0 | 0 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `.github` | 3 | 0 | 1 | 0 |
| `migration` | 3 | 0 | 3 | 0 |

## Complexity

- Functions analyzed by Lizard: **912**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **32.45**
- Maximum CCN: **331**
- Functions with CCN > 15: **99**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **100** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/release-qualification.yml`
- **Machine-readable schemas** — configured/detected via `profiles/github/schemas/kristal-github-binding.schema.json`, `profiles/github/schemas/kristal-github-collection-index.schema.json`, `profiles/github/schemas/kristal-github-read-surface.schema.json` (+27 more)

## Analysis Scope

- Active surface: **655** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:09:43.454802+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
