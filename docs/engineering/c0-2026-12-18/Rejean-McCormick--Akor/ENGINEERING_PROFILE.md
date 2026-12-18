# Rejean-McCormick/Akor

- Profil genere : 2026-12-18T02:04:18.390275+00:00
- SHA-256 du rapport original : `0cb64a01a6f560e0b3f2a6128bfdbf7f8f5d47c5a0ba1b8aed87da89f71a22d9`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **124** files in the active engineering surface
- **30** active source files
- **23** production source files
- **7** test source files
- **57** active documentation files
- **1,707** production nonblank physical source lines
- **528** test nonblank physical source lines
- **69** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,103 |
| CSS | 125 |
| HTML | 7 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 26 | 14 | 4 | 1,303 |
| `src` | 8 | 8 | 0 | 566 |
| `tests` | 4 | 4 | 0 | 336 |
| `(root)` | 42 | 3 | 12 | 23 |
| `examples` | 3 | 1 | 1 | 7 |
| `docs` | 40 | 0 | 40 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **180**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **34.5**
- Maximum CCN: **79**
- Functions with CCN > 15: **19**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **69** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/test.yml`

## Analysis Scope

- Active surface: **124** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T02:04:18.309404+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
