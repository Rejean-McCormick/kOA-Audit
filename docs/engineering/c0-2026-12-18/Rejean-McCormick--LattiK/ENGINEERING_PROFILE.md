# Rejean-McCormick/LattiK

- Profil genere : 2026-12-18T13:08:27.866906+00:00
- SHA-256 du rapport original : `a764c5fcf4d737e1641fc8744de43c46730302cfb1a5690c8764f4547eecb48c`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **61** files in the active engineering surface
- **9** active source files
- **7** production source files
- **2** test source files
- **34** active documentation files
- **559** production nonblank physical source lines
- **83** test nonblank physical source lines
- **5** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 476 |
| Shell | 94 |
| PowerShell | 72 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `engines` | 3 | 3 | 0 | 266 |
| `tools` | 2 | 2 | 0 | 184 |
| `infrastructure` | 11 | 2 | 0 | 109 |
| `tests` | 2 | 2 | 0 | 83 |
| `wiki` | 16 | 0 | 16 | 0 |
| `docs` | 14 | 0 | 14 | 0 |
| `(root)` | 7 | 0 | 4 | 0 |
| `examples` | 4 | 0 | 0 | 0 |
| `proposals` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **37**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **31.2**
- Maximum CCN: **52**
- Functions with CCN > 15: **4**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **5** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/0001-boundaries.md`
- **Containerization** — configured/detected via `infrastructure/hadoop/Dockerfile`, `infrastructure/hadoop/compose.yaml`

## Analysis Scope

- Active surface: **61** files
- Excluded `local-ignore`: **1** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T13:08:27.795369+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
