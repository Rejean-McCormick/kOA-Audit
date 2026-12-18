# Rejean-McCormick/Orgo-Worlds

- Profil genere : 2026-12-18T14:46:55.568366+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `2e08c877de8b54617e8f2e98887d61a65a1e50c5217a6fc460bf70bea0f5776c`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **316** files in the active engineering surface
- **54** active source files
- **40** production source files
- **14** test source files
- **69** active documentation files
- **3,720** production nonblank physical source lines
- **479** test nonblank physical source lines
- **10** probable HTTP route declarations *(medium-confidence framework scan)*
- **7** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 63 | 63 | 5,147 | 0 |
| test | 15 | 15 | 486 | 0 |
| review | 0 | 0 | 0 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 75 | 0 |
| archive | 3 | 3 | 142 | 0 |
| documentation | 67 | 67 | 3,551 | 0 |
| content | 154 | 154 | 80,501 | 0 |
| configuration | 12 | 9 | 204 | 0 |
| asset | 0 | 0 | 0 | 0 |
| other | 1 | 0 | 0 | 0 |
| excluded | 16 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **5,633** nonblank text lines
- Unique application + test candidates (within this project): **4,850** nonblank text lines
- Exact duplicate candidate lines removed: **783**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 2,690 | 2,690 |
| TypeScript | 1,593 | 1,178 |
| JavaScript | 1,073 | 705 |
| Batch | 223 | 223 |
| PowerShell | 54 | 54 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| TypeScript | 1,593 |
| Python | 1,401 |
| JavaScript | 1,151 |
| PowerShell | 54 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `tools` | 33 | 21 | 5 | 1,746 |
| `apps` | 13 | 11 | 0 | 1,174 |
| `world-packs` | 150 | 1 | 21 | 566 |
| `scripts` | 15 | 13 | 0 | 560 |
| `.koali-update-backups` | 3 | 1 | 0 | 78 |
| `(root)` | 42 | 2 | 8 | 42 |
| `packages` | 16 | 5 | 2 | 33 |
| `docs` | 32 | 0 | 32 | 0 |
| `fakeplant` | 9 | 0 | 1 | 0 |
| `runtime` | 2 | 0 | 0 | 0 |
| `.github` | 1 | 0 | 0 | 0 |

## Complexity

- Functions analyzed by Lizard: **382**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **19.95**
- Maximum CCN: **217**
- Functions with CCN > 15: **29**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **7** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **CI configuration** — configured/detected via `.github/workflows/ci.yml`
- **Static typing** — configured/detected via `apps/api/tsconfig.json`, `apps/web/tsconfig.json`, `packages/ui/tsconfig.json`

## Analysis Scope

- Active surface: **316** files
- Excluded `dependency-lock`: **1** files
- Excluded `local-ignore`: **8** files
- Excluded `private-local`: **6** files
- Excluded `snapshot-noise`: **1** files
- Pruned dependency/cache/generated directories: **4**

## Measurement Notes

- Generated: `2026-12-18T14:46:54.589673+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
