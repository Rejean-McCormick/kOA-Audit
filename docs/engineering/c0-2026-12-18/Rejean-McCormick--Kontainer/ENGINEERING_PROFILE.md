# Rejean-McCormick/Kontainer

- Profil genere : 2026-12-18T02:09:33.806878+00:00
- SHA-256 du rapport original : `5975c1673e7790d08adf7da7ab0d1482fd7b62937e4f07224b2c2f0ccde857b0`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **70** files in the active engineering surface
- **21** active source files
- **15** production source files
- **6** test source files
- **35** active documentation files
- **1,716** production nonblank physical source lines
- **603** test nonblank physical source lines
- **2** schema-related files
- **40** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,319 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 13 | 13 | 0 | 1,663 |
| `tests` | 6 | 6 | 0 | 603 |
| `tools` | 2 | 2 | 0 | 53 |
| `docs` | 23 | 0 | 23 | 0 |
| `(root)` | 17 | 0 | 10 | 0 |
| `examples` | 4 | 0 | 1 | 0 |
| `contracts` | 3 | 0 | 1 | 0 |
| `.github` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **151**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **29**
- Maximum CCN: **144**
- Functions with CCN > 15: **22**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **40** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Linting** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **70** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **2**

## Measurement Notes

- Generated: `2026-12-18T02:09:33.719746+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
