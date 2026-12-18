# Rejean-McCormick/diK

- Profil genere : 2026-12-18T14:36:10.472288+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4e18adb549e1c5deb45efab1eecced68f881ddf15cabb43227ad736dfe25f22a`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **476** files in the active engineering surface
- **154** active source files
- **92** production source files
- **62** test source files
- **238** active documentation files
- **14,292** production nonblank physical source lines
- **5,753** test nonblank physical source lines
- **29** schema-related files
- **453** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 94 | 94 | 14,368 | 0 |
| test | 62 | 62 | 5,753 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 3 | 3 | 102 | 0 |
| documentation | 210 | 210 | 11,624 | 0 |
| content | 68 | 68 | 31,472 | 0 |
| configuration | 33 | 31 | 3,018 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 6 | 0 | 0 | 0 |
| excluded | 581 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **20,121** nonblank text lines
- Unique application + test candidates (within this project): **20,121** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 20,097 | 20,097 |
| Batch | 24 | 24 |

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

- Generated: `2026-12-18T14:36:10.121247+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
