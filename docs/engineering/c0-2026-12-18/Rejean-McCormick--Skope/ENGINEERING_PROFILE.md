# Rejean-McCormick/Skope

- Profil genere : 2026-12-18T02:12:00.688165+00:00
- SHA-256 du rapport original : `d48e1ae3e38209bc9ee733de88f50b7f26870871219742b8434defbd53e8d706`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **515** files in the active engineering surface
- **133** active source files
- **96** production source files
- **37** test source files
- **218** active documentation files
- **10,180** production nonblank physical source lines
- **2,881** test nonblank physical source lines
- **3** migration-related files
- **3** schema-related files
- **177** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 10,817 |
| JavaScript | 1,451 |
| CSS | 275 |
| PowerShell | 259 |
| HTML | 259 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `skope` | 44 | 44 | 0 | 6,258 |
| `encyk` | 375 | 56 | 183 | 4,216 |
| `tests` | 32 | 32 | 0 | 2,475 |
| `tools` | 1 | 1 | 0 | 112 |
| `(root)` | 29 | 0 | 19 | 0 |
| `docs` | 12 | 0 | 12 | 0 |
| `scopes` | 8 | 0 | 2 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `config` | 3 | 0 | 0 | 0 |
| `fixtures` | 3 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `contracts` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,103**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **33**
- Maximum CCN: **319**
- Functions with CCN > 15: **133**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **177** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **515** files
- Excluded `local-ignore`: **3** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T02:12:00.541161+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
