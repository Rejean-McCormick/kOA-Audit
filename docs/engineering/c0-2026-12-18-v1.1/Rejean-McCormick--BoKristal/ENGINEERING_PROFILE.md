# Rejean-McCormick/BoKristal

- Profil genere : 2026-12-18T14:36:04.266100+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `c2d6d6fa5e83537c14f3c85e1f6ebcbd50e1300b5fd0b440f0d029dc5b35eece`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **79** files in the active engineering surface
- **10** active source files
- **7** production source files
- **3** test source files
- **55** active documentation files
- **372** production nonblank physical source lines
- **87** test nonblank physical source lines
- **5** schema-related files
- **8** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 7 | 7 | 372 | 0 |
| test | 3 | 3 | 87 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 55 | 55 | 1,254 | 0 |
| content | 5 | 5 | 68 | 0 |
| configuration | 8 | 6 | 128 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 4 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **459** nonblank text lines
- Unique application + test candidates (within this project): **459** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 392 | 392 |
| HTML | 57 | 57 |
| Shell | 10 | 10 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 392 |
| HTML | 57 |
| Shell | 10 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `bokristal` | 6 | 6 | 0 | 362 |
| `tests` | 3 | 3 | 0 | 87 |
| `tools` | 1 | 1 | 0 | 10 |
| `docs` | 40 | 0 | 40 | 0 |
| `(root)` | 10 | 0 | 6 | 0 |
| `schemas` | 4 | 0 | 0 | 0 |
| `apps` | 3 | 0 | 3 | 0 |
| `deployment` | 2 | 0 | 0 | 0 |
| `examples` | 2 | 0 | 0 | 0 |
| `hardware` | 2 | 0 | 1 | 0 |
| `templates` | 2 | 0 | 2 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `infra` | 1 | 0 | 1 | 0 |
| `samples` | 1 | 0 | 1 | 0 |
| `sdk` | 1 | 0 | 1 | 0 |

## Complexity

- Functions analyzed by Lizard: **33**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **25.6**
- Maximum CCN: **87**
- Functions with CCN > 15: **4**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **8** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/adr/0001-product-not-standard.md`, `docs/adr/0002-offline-and-open.md`, `docs/adr/0003-hybrid-hardware.md` (+2 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `deployment/Dockerfile`
- **Machine-readable schemas** — configured/detected via `schemas/demo-editorial-input.schema.json`, `schemas/demo-manifest.schema.json`, `schemas/demo-query-response.schema.json` (+1 more)

## Analysis Scope

- Active surface: **79** files
- Excluded `local-ignore`: **4** files
- Pruned dependency/cache/generated directories: **1**

## Measurement Notes

- Generated: `2026-12-18T14:36:04.170659+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
