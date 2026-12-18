# Rejean-McCormick/Kristal-Authoring-Kit

- Profil genere : 2026-12-18T02:09:40.588134+00:00
- SHA-256 du rapport original : `61ec3ca17ea59b10c11316bc9e316367ab26192fbb2d2e1058d4d537ea49ca66`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **326** files in the active engineering surface
- **39** active source files
- **22** production source files
- **17** test source files
- **154** active documentation files
- **14,933** production nonblank physical source lines
- **1,854** test nonblank physical source lines
- **21** schema-related files
- **124** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 16,787 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `examples` | 176 | 5 | 76 | 9,823 |
| `tools` | 11 | 11 | 0 | 4,681 |
| `tests` | 17 | 17 | 0 | 1,854 |
| `scripts` | 6 | 6 | 0 | 429 |
| `docs` | 57 | 0 | 57 | 0 |
| `schemas` | 21 | 0 | 1 | 0 |
| `(root)` | 20 | 0 | 14 | 0 |
| `templates` | 9 | 0 | 4 | 0 |
| `integrations` | 6 | 0 | 2 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `contracts` | 1 | 0 | 0 | 0 |
| `validation` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **615**
- Median cyclomatic complexity (CCN): **4**
- 95th percentile CCN: **27**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **84**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **124** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Machine-readable schemas** — configured/detected via `schemas/README.md`, `schemas/ai-coverage.schema.json`, `schemas/ai-index.schema.json` (+18 more)

## Analysis Scope

- Active surface: **326** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:09:40.419856+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
