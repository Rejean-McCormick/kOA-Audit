# Rejean-McCormick/Daat

- Profil genere : 2026-12-18T14:36:06.288107+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `77649d8b1dbcce481f9df5f7cee1db825b80fc0acf1e4ba8d886eb0836ff99e9`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **280** files in the active engineering surface
- **80** active source files
- **57** production source files
- **23** test source files
- **147** active documentation files
- **5,605** production nonblank physical source lines
- **1,933** test nonblank physical source lines
- **24** schema-related files
- **224** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 60 | 60 | 5,882 | 0 |
| test | 23 | 23 | 1,933 | 0 |
| review | 2 | 2 | 111 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 343 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 134 | 134 | 6,321 | 0 |
| content | 21 | 21 | 10,449 | 0 |
| configuration | 36 | 34 | 3,303 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 4 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **7,815** nonblank text lines
- Unique application + test candidates (within this project): **7,815** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 7,793 | 7,793 |
| Batch | 13 | 13 |
| Shell | 9 | 9 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 7,529 |
| Shell | 9 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 71 | 50 | 5 | 5,375 |
| `tests` | 23 | 23 | 0 | 1,933 |
| `tools` | 5 | 4 | 0 | 110 |
| `docs` | 91 | 1 | 91 | 62 |
| `examples` | 7 | 1 | 1 | 49 |
| `(root)` | 25 | 1 | 16 | 9 |
| `wiki` | 34 | 0 | 34 | 0 |
| `contracts` | 13 | 0 | 0 | 0 |
| `mappings` | 10 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **624**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **35.7**
- Maximum CCN: **157**
- Functions with CCN > 15: **92**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **224** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-0001-DAAT-PURPOSE.md`, `docs/decisions/ADR-0002-ALIGNMENT-MEASUREMENT.md`, `docs/decisions/ADR-0003-IK-PROFILE-GOVERNANCE.md` (+2 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/test.yml`
- **Machine-readable schemas** — configured/detected via `docs/pont-information/schemas/context-bundle.example.schema.json`, `docs/pont-information/schemas/source-job.local.schema.json`

## Analysis Scope

- Active surface: **280** files
- Excluded `local-ignore`: **4** files
- Pruned dependency/cache/generated directories: **6**

## Measurement Notes

- Generated: `2026-12-18T14:36:06.130231+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
