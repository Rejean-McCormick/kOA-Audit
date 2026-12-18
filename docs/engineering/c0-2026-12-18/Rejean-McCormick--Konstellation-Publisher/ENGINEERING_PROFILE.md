# Rejean-McCormick/Konstellation-Publisher

- Profil genere : 2026-12-18T02:09:32.973797+00:00
- SHA-256 du rapport original : `e029ae84a72bd3e6222f9ec055078de4b569503bc194915ce9a0b748c0548e89`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **44** files in the active engineering surface
- **11** active source files
- **5** production source files
- **6** test source files
- **22** active documentation files
- **651** production nonblank physical source lines
- **522** test nonblank physical source lines
- **33** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,173 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `(root)` | 16 | 5 | 5 | 651 |
| `tests` | 6 | 6 | 0 | 522 |
| `docs` | 16 | 0 | 16 | 0 |
| `integrations` | 4 | 0 | 1 | 0 |
| `templates` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **84**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **21.7**
- Maximum CCN: **70**
- Functions with CCN > 15: **11**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **33** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Containerization** — configured/detected via `templates/Dockerfile`, `templates/docker-compose.yml`

## Analysis Scope

- Active surface: **44** files
- Excluded `diagnostic-evidence`: **11** files
- Excluded `local-ignore`: **11** files
- Pruned dependency/cache/generated directories: **3**

## Measurement Notes

- Generated: `2026-12-18T02:09:32.886200+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
