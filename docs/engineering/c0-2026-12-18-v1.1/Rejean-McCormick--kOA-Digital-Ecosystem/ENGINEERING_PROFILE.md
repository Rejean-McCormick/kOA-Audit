# Rejean-McCormick/kOA-Digital-Ecosystem

- Profil genere : 2026-12-18T14:41:58.656932+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `82ed5731c6b2e7a2d8288d7f10e360eaa693bdc96c0d61e1e9e8b06fdc8e63f6`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **387** files in the active engineering surface
- **70** active source files
- **40** production source files
- **30** test source files
- **303** active documentation files
- **2,570** production nonblank physical source lines
- **1,609** test nonblank physical source lines
- **10** schema-related files
- **133** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 44 | 44 | 2,606 | 0 |
| test | 30 | 30 | 1,609 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 2 | 2 | 496 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 255 | 255 | 12,368 | 0 |
| content | 42 | 42 | 12,629 | 0 |
| configuration | 12 | 10 | 2,075 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 2 | 0 | 0 | 0 |
| excluded | 11 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **4,215** nonblank text lines
- Unique application + test candidates (within this project): **4,215** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 3,640 | 3,640 |
| PowerShell | 539 | 539 |
| Batch | 36 | 36 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 3,640 |
| PowerShell | 539 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `scripts` | 39 | 39 | 0 | 2,404 |
| `tests` | 30 | 30 | 0 | 1,609 |
| `tools` | 3 | 1 | 0 | 166 |
| `docs` | 293 | 0 | 293 | 0 |
| `(root)` | 18 | 0 | 9 | 0 |
| `integrations` | 2 | 0 | 1 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `config` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **279**
- Median cyclomatic complexity (CCN): **3**
- 95th percentile CCN: **43.4**
- Maximum CCN: **97**
- Functions with CCN > 15: **41**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **133** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/2-Technical-Reference/90-reference/adr/adr-0001-truth-boundary.md`, `docs/2-Technical-Reference/90-reference/adr/adr-0002-determinism-policy.md`, `docs/2-Technical-Reference/90-reference/adr/adr-0003-konnaxion-activation-rollback.md` (+12 more)
- **CI configuration** — configured/detected via `.github/workflows/c0-coordination.yml`
- **Machine-readable schemas** — configured/detected via `docs/2-Technical-Reference/30-artifacts/schemas/build-record.schema.json`, `docs/2-Technical-Reference/30-artifacts/schemas/konnaxion-state.schema.json`, `docs/2-Technical-Reference/30-artifacts/schemas/mandate-bundle.schema.json` (+4 more)

## Analysis Scope

- Active surface: **387** files
- Excluded `local-ignore`: **11** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:41:58.437394+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
