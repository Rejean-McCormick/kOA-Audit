# Rejean-McCormick/UCKK

- Profil genere : 2026-12-18T02:12:16.065698+00:00
- SHA-256 du rapport original : `1115e4025d20c21029e1ed0727931afb33b3473c22f9504416f78b66b85c87e7`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **1,099** files in the active engineering surface
- **787** active source files
- **737** production source files
- **50** test source files
- **91** active documentation files
- **303,486** production nonblank physical source lines
- **23,026** test nonblank physical source lines
- **4** schema-related files

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| PHP | 283,171 |
| JavaScript | 20,141 |
| SCSS | 8,568 |
| CSS | 6,674 |
| PowerShell | 3,789 |
| Python | 3,562 |
| Shell | 602 |
| HTML | 5 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `mod` | 394 | 323 | 31 | 163,057 |
| `local` | 322 | 230 | 1 | 88,564 |
| `admin` | 91 | 79 | 0 | 30,531 |
| `theme` | 65 | 43 | 0 | 14,654 |
| `course` | 28 | 22 | 0 | 8,839 |
| `tools` | 22 | 17 | 1 | 7,748 |
| `ai` | 20 | 19 | 0 | 4,488 |
| `blocks` | 24 | 19 | 0 | 4,163 |
| `report` | 30 | 26 | 0 | 3,406 |
| `uckk-tools` | 7 | 7 | 0 | 602 |
| `(root)` | 5 | 1 | 3 | 455 |
| `docs` | 54 | 1 | 54 | 5 |
| `academic_registry_json` | 14 | 0 | 0 | 0 |
| `uckk-presets` | 13 | 0 | 0 | 0 |
| `data` | 7 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **11,695**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **16**
- Maximum CCN: **344**
- Functions with CCN > 15: **596**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/static-sanity.yml`

## Analysis Scope

- Active surface: **1,099** files
- Excluded `diagnostic-evidence`: **44** files
- Excluded `local-ignore`: **9** files
- Excluded `snapshot-noise`: **9** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:12:15.817966+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
