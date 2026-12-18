# MA-Gustave/GF_Wordbench

- Profil genere : 2026-12-18T14:39:56.106832+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `4a461d5000e8be737f338ac6d7447eb40fd3aee69adf5f5eeaaec268240178c4`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **2,015** files in the active engineering surface
- **426** active source files
- **252** production source files
- **174** test source files
- **594** active documentation files
- **127,418** production nonblank physical source lines
- **65,336** test nonblank physical source lines
- **4** migration-related files
- **23** schema-related files
- **2,464** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 877 | 877 | 135,576 | 0 |
| test | 174 | 174 | 65,336 | 0 |
| review | 300 | 300 | 2,700 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 2,039 | 0 |
| archive | 0 | 0 | 0 | 0 |
| documentation | 592 | 592 | 130,398 | 0 |
| content | 35 | 35 | 14,140 | 0 |
| configuration | 28 | 26 | 1,839 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 8 | 0 | 0 | 0 |
| excluded | 80,586 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **200,912** nonblank text lines
- Unique application + test candidates (within this project): **199,202** nonblank text lines
- Exact duplicate candidate lines removed: **1,710**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 195,917 | 195,917 |
| Grammatical Framework | 3,487 | 1,777 |
| PowerShell | 1,018 | 1,018 |
| Batch | 469 | 469 |
| Shell | 21 | 21 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 191,715 |
| PowerShell | 1,018 |
| Shell | 21 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `src` | 230 | 229 | 0 | 121,773 |
| `tests` | 173 | 173 | 0 | 65,299 |
| `scripts` | 6 | 6 | 0 | 2,587 |
| `tools` | 29 | 12 | 2 | 2,077 |
| `(root)` | 44 | 6 | 18 | 1,018 |
| `pilots` | 1,346 | 0 | 400 | 0 |
| `docs` | 153 | 0 | 153 | 0 |
| `templates` | 23 | 0 | 21 | 0 |
| `.github` | 4 | 0 | 0 | 0 |
| `validation` | 4 | 0 | 0 | 0 |
| `profiles` | 2 | 0 | 0 | 0 |
| `evidence` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **9,897**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **15**
- Maximum CCN: **408**
- Functions with CCN > 15: **481**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **2,464** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Architecture decisions** — configured/detected via `docs/decisions/ADR-0001-SINGLE-ACTIVE-LANGUAGE.md`, `docs/decisions/ADR-0002-GF-AS-EXECUTION-ENGINE.md`, `docs/decisions/ADR-0003-SEPARATE-SCAN-AND-COMPILE.md` (+13 more)
- **Automated tests** — configured/detected via `pyproject.toml`
- **CI configuration** — configured/detected via `.github/workflows/quality.yml`, `.github/workflows/real_gf.yml`, `.github/workflows/release.yml` (+1 more)
- **Linting** — configured/detected via `pyproject.toml`
- **Machine-readable schemas** — configured/detected via `src/gf_wordbench/reporting/schemas/__init__.py`, `src/gf_wordbench/reporting/schemas/compatibility.py`, `src/gf_wordbench/reporting/schemas/manifest_v1.py` (+11 more)
- **Static typing** — configured/detected via `pyproject.toml`

## Analysis Scope

- Active surface: **2,015** files
- Excluded `local-ignore`: **80,586** files
- Pruned dependency/cache/generated directories: **216**

## Measurement Notes

- Generated: `2026-12-18T14:39:51.443539+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
