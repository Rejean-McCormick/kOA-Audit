# Rejean-McCormick/kOA-UI_Design-Definition

- Profil genere : 2026-12-18T13:08:26.884079+00:00
- SHA-256 du rapport original : `f30851561a1a53d7f93ffc1e60a7b33f6e43b39484545aba75743b898b0db5be`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **214** files in the active engineering surface
- **114** active source files
- **102** production source files
- **12** test source files
- **105** active documentation files
- **4,609** production nonblank physical source lines
- **183** test nonblank physical source lines
- **12** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| HTML | 2,829 |
| JavaScript | 939 |
| CSS | 598 |
| Python | 313 |
| TypeScript | 109 |
| Svelte | 4 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `documentation` | 49 | 38 | 49 | 2,831 |
| `labs` | 77 | 37 | 28 | 1,100 |
| `scripts` | 9 | 9 | 0 | 281 |
| `adapters` | 10 | 8 | 0 | 215 |
| `tests` | 10 | 10 | 0 | 127 |
| `components` | 4 | 4 | 0 | 117 |
| `reference` | 10 | 2 | 2 | 66 |
| `examples` | 3 | 3 | 0 | 40 |
| `showcase` | 3 | 3 | 0 | 15 |
| `docs` | 22 | 0 | 22 | 0 |
| `(root)` | 8 | 0 | 3 | 0 |
| `registry` | 5 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `templates` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **327**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **16.7**
- Maximum CCN: **106**
- Functions with CCN > 15: **21**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **12** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/check.yml`, `.github/workflows/facet-docs-reusable.yml`, `.github/workflows/publish-documentation.yml`

## Analysis Scope

- Active surface: **214** files
- Excluded `local-ignore`: **860** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **101**

## Measurement Notes

- Generated: `2026-12-18T13:08:26.690850+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
