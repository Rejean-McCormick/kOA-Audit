# Rejean-McCormick/KristalDiag

- Profil genere : 2026-12-18T02:10:07.016991+00:00
- SHA-256 du rapport original : `71af6e75b7398edc286fc90f19cbf5a081ffa4f510ce77d1e98f2a22bb8a5326`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **199** files in the active engineering surface
- **56** active source files
- **44** production source files
- **12** test source files
- **31** active documentation files
- **275** production nonblank physical source lines
- **565** test nonblank physical source lines
- **43** schema-related files
- **51** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 840 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tests` | 12 | 12 | 0 | 565 |
| `scripts` | 7 | 7 | 0 | 176 |
| `levels` | 35 | 35 | 0 | 61 |
| `(root)` | 13 | 2 | 5 | 38 |
| `tck` | 48 | 0 | 1 | 0 |
| `contracts` | 38 | 0 | 1 | 0 |
| `docs` | 23 | 0 | 23 | 0 |
| `examples` | 14 | 0 | 0 | 0 |
| `schemas` | 6 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **122**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **11**
- Maximum CCN: **35**
- Functions with CCN > 15: **4**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **51** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/framework-release-audit.yml`
- **Machine-readable schemas** — configured/detected via `schemas/conformance-verdict.schema.json`, `schemas/driver.schema.json`, `schemas/implementation.schema.json` (+3 more)

## Analysis Scope

- Active surface: **199** files
- Excluded `local-ignore`: **176** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T02:10:06.822162+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
