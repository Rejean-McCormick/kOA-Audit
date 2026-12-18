# Rejean-McCormick/Kor

- Profil genere : 2026-12-18T14:43:32.099027+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `b205dbfc276dfc6a629e4534775db9761427c076a97346608b9646b11f1f3395`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **350** files in the active engineering surface
- **63** active source files
- **50** production source files
- **13** test source files
- **134** active documentation files
- **5,999** production nonblank physical source lines
- **759** test nonblank physical source lines
- **60** schema-related files
- **39** probable HTTP route declarations *(medium-confidence framework scan)*
- **60** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 55 | 55 | 6,609 | 0 |
| test | 13 | 13 | 759 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 602 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 132 | 132 | 13,967 | 0 |
| content | 52 | 52 | 5,905 | 0 |
| configuration | 80 | 70 | 9,310 | 4 |
| asset | 0 | 0 | 0 | 0 |
| other | 16 | 0 | 0 | 0 |
| excluded | 100 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **7,368** nonblank text lines
- Unique application + test candidates (within this project): **7,171** nonblank text lines
- Exact duplicate candidate lines removed: **197**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Kotlin | 3,879 | 3,879 |
| Python | 3,353 | 3,156 |
| Batch | 136 | 136 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Kotlin | 3,965 |
| Python | 2,793 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `android` | 50 | 23 | 0 | 3,965 |
| `src` | 22 | 16 | 5 | 1,236 |
| `tests` | 24 | 8 | 0 | 539 |
| `tools` | 9 | 4 | 1 | 460 |
| `scripts` | 10 | 10 | 0 | 291 |
| `deployments` | 10 | 2 | 1 | 267 |
| `docs` | 68 | 0 | 68 | 0 |
| `profiles` | 59 | 0 | 1 | 0 |
| `(root)` | 30 | 0 | 13 | 0 |
| `adr` | 22 | 0 | 22 | 0 |
| `evidence` | 17 | 0 | 12 | 0 |
| `schemas` | 13 | 0 | 0 | 0 |
| `protocol` | 10 | 0 | 10 | 0 |
| `brand` | 2 | 0 | 1 | 0 |
| `openapi` | 2 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **519**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **19**
- Maximum CCN: **203**
- Functions with CCN > 15: **37**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **60** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `adr/0001-mobile-layer-not-second-work-engine.md`, `adr/0002-native-android-play.md`, `adr/0003-server-side-semantik.md` (+19 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `Dockerfile`
- **Machine-readable schemas** — configured/detected via `schemas/kor-delivery-receipt.schema.json`, `schemas/korio-email-artifact.schema.json`, `schemas/korio.schema.json` (+10 more)

## Analysis Scope

- Active surface: **350** files
- Excluded `local-ignore`: **1** files
- Excluded `private-local`: **2** files
- Excluded `snapshot-noise`: **97** files
- Pruned dependency/cache/generated directories: **37**

## Measurement Notes

- Generated: `2026-12-18T14:43:31.731645+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
