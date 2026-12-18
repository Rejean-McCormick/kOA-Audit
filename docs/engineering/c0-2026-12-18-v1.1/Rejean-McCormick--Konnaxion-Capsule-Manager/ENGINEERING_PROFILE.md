# Rejean-McCormick/Konnaxion-Capsule-Manager

- Profil genere : 2026-12-18T14:42:18.652815+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `ae6d02d504e433d24e9fe3f219f9318a080ec016f7ddc2286955e706503b1a32`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **803** files in the active engineering surface
- **410** active source files
- **322** production source files
- **88** test source files
- **90** active documentation files
- **110,411** production nonblank physical source lines
- **17,033** test nonblank physical source lines
- **112** schema-related files
- **127** probable HTTP route declarations *(medium-confidence framework scan)*
- **893** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 333 | 333 | 107,927 | 0 |
| test | 89 | 89 | 17,032 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 9 | 9 | 660 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 7 | 7 | 4,315 | 0 |
| documentation | 90 | 90 | 26,815 | 0 |
| content | 149 | 149 | 21,445 | 0 |
| configuration | 120 | 117 | 19,077 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 5 | 0 | 0 | 0 |
| excluded | 37 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **124,959** nonblank text lines
- Unique application + test candidates (within this project): **124,463** nonblank text lines
- Exact duplicate candidate lines removed: **496**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 122,242 | 121,746 |
| PowerShell | 1,354 | 1,354 |
| Batch | 821 | 821 |
| JavaScript | 542 | 542 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 125,261 |
| PowerShell | 1,500 |
| JavaScript | 683 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 466 | 180 | 33 | 38,098 |
| `kx_manager` | 81 | 80 | 0 | 31,923 |
| `kx_agent` | 46 | 46 | 0 | 26,715 |
| `tests` | 79 | 79 | 0 | 15,992 |
| `kx_builder` | 10 | 10 | 0 | 8,468 |
| `kx_shared` | 7 | 7 | 0 | 2,928 |
| `kx_cli` | 7 | 7 | 0 | 2,700 |
| `(root)` | 54 | 1 | 19 | 620 |
| `docs` | 38 | 0 | 38 | 0 |
| `profiles` | 6 | 0 | 0 | 0 |
| `.github` | 3 | 0 | 0 | 0 |
| `policies` | 3 | 0 | 0 | 0 |
| `templates` | 3 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **6,530**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **29**
- Maximum CCN: **1,084**
- Functions with CCN > 15: **567**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **893** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `pyproject.toml`, `tools/kristal-operations/retained-tools/Kristal/Kristal-Manager/pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`, `.github/workflows/full-tests.yml`
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `tools/kristal-operations/retained-tools/Kristal/Kristal-Framework/schemas/v9/README.md`, `tools/kristal-operations/retained-tools/Kristal/Kristal-Framework/schemas/v9/kristal-activation.schema.json`, `tools/kristal-operations/retained-tools/Kristal/Kristal-Framework/schemas/v9/kristal-derivation.schema.json` (+27 more)
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **803** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **33** files
- Excluded `private-local`: **2** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **24**

## Measurement Notes

- Generated: `2026-12-18T14:42:18.036091+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
