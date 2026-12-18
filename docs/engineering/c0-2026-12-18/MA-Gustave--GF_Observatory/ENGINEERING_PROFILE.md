# MA-Gustave/GF_Observatory

- Profil genere : 2026-12-18T02:05:23.150953+00:00
- SHA-256 du rapport original : `757fdcd733d9b0c9f4a28f6501fcd8aabe4d7fe88b817385ca0c0296b6fef7cb`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **101** files in the active engineering surface
- **27** active source files
- **20** production source files
- **7** test source files
- **65** active documentation files
- **1,087** production nonblank physical source lines
- **378** test nonblank physical source lines
- **3** schema-related files
- **51** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,416 |
| JavaScript | 23 |
| HTML | 16 |
| PowerShell | 9 |
| CSS | 1 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 17 | 17 | 0 | 1,005 |
| `tests` | 7 | 7 | 0 | 378 |
| `tools` | 2 | 2 | 0 | 73 |
| `(root)` | 13 | 1 | 4 | 9 |
| `docs` | 61 | 0 | 61 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **156**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22.25**
- Maximum CCN: **69**
- Functions with CCN > 15: **15**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **51** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-0001-READ-ONLY-CONSUMER.md`, `docs/decisions/ADR-0002-INDEPENDENT-PRODUCT.md`, `docs/decisions/ADR-0003-LOCAL-SQLITE-STORE.md` (+7 more)
- **CI configuration** — configured/detected via `.github/workflows/tests.yml`

## Analysis Scope

- Active surface: **101** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:05:23.064066+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
