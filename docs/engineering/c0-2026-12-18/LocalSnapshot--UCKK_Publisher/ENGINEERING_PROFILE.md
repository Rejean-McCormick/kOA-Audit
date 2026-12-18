# LocalSnapshot/UCKK_Publisher

- Profil genere : 2026-12-18T02:12:19.065847+00:00
- SHA-256 du rapport original : `1afa72c7a30952eae2860564bf8577aaed1707e365178a0b84f0c66b18e27df7`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **31** files in the active engineering surface
- **5** active source files
- **5** production source files
- **0** test source files
- **10** active documentation files
- **1,791** production nonblank physical source lines
- **0** test nonblank physical source lines

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,740 |
| Shell | 26 |
| PHP | 25 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `(root)` | 13 | 1 | 4 | 885 |
| `backup_before_0.2.2_20261005-210504` | 4 | 2 | 0 | 867 |
| `server` | 4 | 1 | 1 | 26 |
| `templates` | 5 | 1 | 0 | 13 |
| `docs` | 5 | 0 | 5 | 0 |

## Complexity

- Functions analyzed by Lizard: **55**
- Median cyclomatic complexity (CCN): **5**
- 95th percentile CCN: **40.4**
- Maximum CCN: **199**
- Functions with CCN > 15: **6**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Containerization** — configured/detected via `backup_before_0.2.2_20261005-210504/Dockerfile.php`, `templates/Dockerfile.php`, `templates/docker-compose.yml`

## Analysis Scope

- Active surface: **31** files
- Excluded `diagnostic-evidence`: **14** files
- Excluded `local-ignore`: **39** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T02:12:19.031774+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
