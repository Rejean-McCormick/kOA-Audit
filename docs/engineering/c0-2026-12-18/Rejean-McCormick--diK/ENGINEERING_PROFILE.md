# Rejean-McCormick/diK

- Profil genere : 2026-12-18T02:04:47.047691+00:00
- SHA-256 du rapport original : `187363928b74f623ff8dfa76e24b3d5dd6becca658f0962be8c6ec275dbf64b2`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

- **476** files in the active engineering surface
- **154** active source files
- **92** production source files
- **62** test source files
- **238** active documentation files
- **14,292** production nonblank physical source lines
- **5,753** test nonblank physical source lines
- **29** schema-related files
- **453** statically detected test declarations *(not executed-test count)*

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 20,045 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 93 | 67 | 5 | 12,895 |
| `tests` | 60 | 60 | 0 | 5,556 |
| `scripts` | 19 | 18 | 0 | 1,113 |
| `spec` | 69 | 2 | 45 | 197 |
| `tools` | 3 | 3 | 0 | 142 |
| `integrations` | 11 | 3 | 3 | 114 |
| `benchmarks` | 1 | 1 | 0 | 28 |
| `docs` | 173 | 0 | 173 | 0 |
| `examples` | 28 | 0 | 4 | 0 |
| `(root)` | 18 | 0 | 8 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **1,267**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **46**
- Maximum CCN: **242**
- Functions with CCN > 15: **203**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **453** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-DIK-ALIGNEMENT-CANONIQUE-R2.md`, `docs/decisions/ADR-DIK-ARCH-20261128-socle-wikidata.md`, `docs/decisions/ADR-DIK-ARCH-20261129-80-langues-resilience.md` (+27 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/tests.yml`
- **Machine-readable schemas** — configured/detected via `src/dik/_framework/schemas/v11/kristal-curated-dictionary.schema.json`, `src/dik/_framework/schemas/v11/kristal-dictionary-catalog.schema.json`, `src/dik/_framework/schemas/v11/kristal-dik-conversion-plan.schema.json` (+8 more)

## Analysis Scope

- Active surface: **476** files
- Excluded `diagnostic-evidence`: **578** files
- Excluded `local-ignore`: **3** files
- Pruned dependency/cache/generated directories: **8**

## Measurement Notes

- Generated: `2026-12-18T02:04:46.732234+00:00`
- RepoSurveyor survey schema: `1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Archive copies, diagnostics, dependency caches, generated output, lockfiles and private local configuration are excluded from the active engineering surface.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
