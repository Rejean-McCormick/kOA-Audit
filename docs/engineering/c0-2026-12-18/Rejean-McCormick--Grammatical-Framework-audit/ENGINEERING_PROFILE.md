# Rejean-McCormick/Grammatical-Framework-audit

- Profil genere : 2026-12-18T13:07:44.456975+00:00
- SHA-256 du rapport original : `8982163bc6c4735e199396b9f9edc2a419db56d392cc4c2585c687fefa9556a0`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **45** files in the active engineering surface
- **39** active source files
- **34** production source files
- **5** test source files
- **1** active documentation files
- **6,716** production nonblank physical source lines
- **1,418** test nonblank physical source lines
- **32** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,134 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `app` | 33 | 33 | 0 | 6,562 |
| `tests` | 5 | 5 | 0 | 1,418 |
| `(root)` | 7 | 1 | 1 | 154 |

## Complexity

- Functions analyzed by Lizard: **491**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **21**
- Maximum CCN: **128**
- Functions with CCN > 15: **35**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **32** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`
- **Linting** — configured/detected via `pyproject.toml`
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **45** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T13:07:44.428128+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
