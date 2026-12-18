# Rejean-McCormick/Koali-Control-Panel

- Profil genere : 2026-12-18T02:08:06.489421+00:00
- SHA-256 du rapport original : `78b030908dec9783341ac11cef727f05eff51b7906cd6cce8a9e25f368277e0c`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **72** files in the active engineering surface
- **28** active source files
- **21** production source files
- **7** test source files
- **29** active documentation files
- **7,275** production nonblank physical source lines
- **3,266** test nonblank physical source lines
- **180** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 10,526 |
| PowerShell | 15 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `koali_control` | 18 | 18 | 0 | 6,420 |
| `tests` | 6 | 6 | 0 | 2,069 |
| `.tandem_tour8` | 4 | 3 | 0 | 2,037 |
| `(root)` | 25 | 1 | 11 | 15 |
| `docs` | 18 | 0 | 18 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **683**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **17.9**
- Maximum CCN: **301**
- Functions with CCN > 15: **40**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **180** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`

## Analysis Scope

- Active surface: **72** files
- Excluded `archive-copy`: **4** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **3** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:08:06.371609+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
