# Rejean-McCormick/Katalyse

- Profil genere : 2026-12-18T14:48:20.633166+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `0a935a0017000343ed749e3f4c12726647d6a882282a17fa2b0ff44035faa9da`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **215** files in the active engineering surface
- **71** active source files
- **65** production source files
- **6** test source files
- **91** active documentation files
- **3,099** production nonblank physical source lines
- **243** test nonblank physical source lines
- **22** schema-related files
- **38** probable HTTP route declarations *(medium-confidence framework scan)*
- **18** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 67 | 67 | 3,675 | 0 |
| test | 6 | 6 | 243 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 0 | 0 | 0 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 77 | 77 | 2,080 | 0 |
| content | 16 | 16 | 47,888 | 0 |
| configuration | 47 | 44 | 2,662 | 0 |
| asset | 1 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 3 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **3,918** nonblank text lines
- Unique application + test candidates (within this project): **3,918** nonblank text lines
- Exact duplicate candidate lines removed: **0**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,640 | 2,640 |
| JavaScript | 799 | 799 |
| CSS | 362 | 362 |
| HTML | 47 | 47 |
| TypeScript | 33 | 33 |
| Batch | 16 | 16 |
| Shell | 12 | 12 |
| PowerShell | 9 | 9 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 2,080 |
| JavaScript | 799 |
| CSS | 362 |
| HTML | 47 |
| TypeScript | 33 |
| Shell | 12 |
| PowerShell | 9 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `backend` | 40 | 35 | 4 | 1,532 |
| `frontend` | 27 | 22 | 1 | 1,132 |
| `scripts` | 7 | 7 | 0 | 310 |
| `tests` | 7 | 6 | 0 | 243 |
| `(root)` | 13 | 1 | 4 | 125 |
| `docs` | 82 | 0 | 82 | 0 |
| `contracts` | 36 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |
| `corpora` | 1 | 0 | 0 | 0 |
| `toolchains` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **734**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **22**
- Maximum CCN: **187**
- Functions with CCN > 15: **48**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **18** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/README.md`
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Containerization** — configured/detected via `Dockerfile`, `compose.yaml`
- **Machine-readable schemas** — configured/detected via `contracts/upstream/interaction-kernel/contracts/schemas/artifact-ref.schema.json`, `contracts/upstream/interaction-kernel/contracts/schemas/envelope.schema.json`, `contracts/upstream/interaction-kernel/contracts/schemas/export-manifest.schema.json` (+3 more)
- **Static typing** — configured/detected via `frontend/react/tsconfig.json`

## Analysis Scope

- Active surface: **215** files
- Excluded `local-ignore`: **2** files
- Excluded `private-local`: **1** files
- Pruned dependency/cache/generated directories: **5**

## Measurement Notes

- Generated: `2026-12-18T14:48:19.933309+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
