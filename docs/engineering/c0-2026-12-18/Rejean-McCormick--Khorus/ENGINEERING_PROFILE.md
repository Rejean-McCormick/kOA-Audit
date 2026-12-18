# Rejean-McCormick/Khorus

- Profil genere : 2026-12-18T13:08:15.003205+00:00
- SHA-256 du rapport original : `909ee8787b3e6744b7c24bc8dcab24b777cf91f06422d530c24f47679045e9a9`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **215** files in the active engineering surface
- **102** active source files
- **80** production source files
- **22** test source files
- **99** active documentation files
- **3,545** production nonblank physical source lines
- **486** test nonblank physical source lines
- **1** schema-related files

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 2,183 |
| JavaScript | 1,049 |
| Python | 590 |
| CSS | 185 |
| HTML | 24 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 38 | 38 | 0 | 2,110 |
| `public` | 19 | 14 | 2 | 760 |
| `tools` | 29 | 28 | 0 | 651 |
| `tests` | 21 | 21 | 0 | 437 |
| `docs` | 89 | 1 | 89 | 73 |
| `(root)` | 17 | 0 | 8 | 0 |
| `fixtures` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,183**
- Median cyclomatic complexity (CCN): **1**
- 95th percentile CCN: **20.9**
- Maximum CCN: **847**
- Functions with CCN > 15: **89**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- No publishable static test-declaration total detected.
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/001-local-first.md`, `docs/adr/002-audio-clock.md`, `docs/adr/003-scoring.md` (+3 more)
- **Static typing** — configured/detected via `tsconfig.json`

## Analysis Scope

- Active surface: **215** files
- Excluded `dependency-lock`: **1** files
- Excluded `generated-file`: **2** files
- Excluded `local-ignore`: **17** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T13:08:14.773693+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
