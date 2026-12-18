# Rejean-McCormick/Inkuisite

- Profil genere : 2026-12-18T02:07:10.144880+00:00
- SHA-256 du rapport original : `ea9177b25ee4122da896d6094678c5ac7b28b1d604a10f9272f75f672da16671`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **279** files in the active engineering surface
- **30** active source files
- **27** production source files
- **3** test source files
- **20** active documentation files
- **1,327** production nonblank physical source lines
- **319** test nonblank physical source lines
- **10** schema-related files
- **46** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,322 |
| CSS | 177 |
| JavaScript | 110 |
| HTML | 34 |
| PowerShell | 3 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `inkui` | 24 | 22 | 0 | 1,153 |
| `tests` | 3 | 3 | 0 | 319 |
| `tools` | 4 | 4 | 0 | 171 |
| `scripts` | 1 | 1 | 0 | 3 |
| `content` | 203 | 0 | 0 | 0 |
| `docs` | 14 | 0 | 14 | 0 |
| `(root)` | 11 | 0 | 4 | 0 |
| `examples` | 9 | 0 | 2 | 0 |
| `schemas` | 9 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **167**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **25.4**
- Maximum CCN: **60**
- Functions with CCN > 15: **14**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **46** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/tests.yml`
- **Machine-readable schemas** — configured/detected via `schemas/attempt.schema.json`, `schemas/bank.schema.json`, `schemas/blueprint.schema.json` (+6 more)

## Analysis Scope

- Active surface: **279** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T02:07:10.034904+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
