# Rejean-McCormick/Kompiler

- Profil genere : 2026-12-18T14:42:02.782266+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `d69db16a496024a459180a584c1e58747ea8b9f7f15a58eec67891f9ea2831a1`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **234** files in the active engineering surface
- **110** active source files
- **75** production source files
- **35** test source files
- **80** active documentation files
- **6,512** production nonblank physical source lines
- **1,905** test nonblank physical source lines
- **7** schema-related files
- **9** probable HTTP route declarations *(medium-confidence framework scan)*
- **100** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 77 | 77 | 7,319 | 0 |
| test | 33 | 33 | 1,883 | 0 |
| review | 2 | 2 | 22 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 452 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 78 | 78 | 3,014 | 0 |
| content | 11 | 11 | 1,958 | 0 |
| configuration | 28 | 25 | 2,726 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 3 | 0 | 0 | 0 |
| excluded | 3 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **9,202** nonblank text lines
- Unique application + test candidates (within this project): **9,202** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 9,161 | 9,161 |
| TypeScript | 33 | 33 |
| Rust | 6 | 6 |
| CSS | 1 | 1 |
| HTML | 1 | 1 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 8,376 |
| TypeScript | 33 |
| Rust | 6 |
| HTML | 1 |
| CSS | 1 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 64 | 63 | 0 | 6,227 |
| `tests` | 37 | 35 | 1 | 1,905 |
| `scripts` | 6 | 6 | 0 | 244 |
| `desktop` | 11 | 6 | 0 | 41 |
| `docs` | 68 | 0 | 68 | 0 |
| `(root)` | 22 | 0 | 10 | 0 |
| `adapters` | 14 | 0 | 0 | 0 |
| `examples` | 5 | 0 | 0 | 0 |
| `schemas` | 4 | 0 | 0 | 0 |
| `.github` | 2 | 0 | 1 | 0 |
| `config` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **569**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **41.8**
- Maximum CCN: **270**
- Functions with CCN > 15: **67**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **100** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/ADR/0001-local-first.md`, `docs/ADR/0002-declarative-query-plans.md`, `docs/ADR/0003-kristal-v6-semantics.md` (+4 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `schemas/kompiler-capabilities.schema.json`, `schemas/kompiler-context-pack.schema.json`, `schemas/kompiler-error.schema.json` (+1 more)
- **Static typing** — configured/detected via `desktop/tsconfig.json`, `pyproject.toml`

## Analysis Scope

- Active surface: **234** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **2** files
- Pruned dependency/cache/generated directories: **16**

## Measurement Notes

- Generated: `2026-12-18T14:42:02.459626+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
