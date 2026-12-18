# LocalSnapshot/EncyK-Publication-Orchestrator

- Profil genere : 2026-12-18T14:36:58.656725+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `bb292c3ccdef4281f01fede6220e006a18a2991c57b538377370e475c033807b`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **81** files in the active engineering surface
- **27** active source files
- **16** production source files
- **11** test source files
- **46** active documentation files
- **1,539** production nonblank physical source lines
- **489** test nonblank physical source lines
- **40** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 19 | 19 | 1,566 | 0 |
| test | 11 | 11 | 489 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 42 | 42 | 1,060 | 0 |
| content | 4 | 4 | 85 | 0 |
| configuration | 4 | 3 | 54 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 0 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **2,055** nonblank text lines
- Unique application + test candidates (within this project): **2,055** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 1,952 | 1,952 |
| PowerShell | 76 | 76 |
| Batch | 27 | 27 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 1,952 |
| PowerShell | 76 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 12 | 12 | 0 | 1,323 |
| `tests` | 11 | 11 | 0 | 489 |
| `scripts` | 4 | 4 | 0 | 216 |
| `docs` | 41 | 0 | 41 | 0 |
| `(root)` | 10 | 0 | 4 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |
| `examples` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **149**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **36.8**
- Maximum CCN: **140**
- Functions with CCN > 15: **17**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **40** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/ADR/0001_COORDINATION_LOCALE.md`, `docs/ADR/0002_PUBLICATION_FAIL_CLOSED.md`, `docs/ADR/0003_DEUX_LECTEURS.md`
- **CI configuration** — configured/detected via `.github/workflows/test.yml`

## Analysis Scope

- Active surface: **81** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:36:58.622415+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
