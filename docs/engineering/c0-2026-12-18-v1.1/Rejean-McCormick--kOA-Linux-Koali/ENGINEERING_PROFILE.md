# Rejean-McCormick/kOA-Linux-Koali

- Profil genere : 2026-12-18T14:41:27.956757+00:00
- Moteur : RepoSurveyor 1.1.0
- SHA-256 du rapport original : `0f5e415362dddc964be973cacf5e1f77919a2ed1fca6c6416c6a30d9ca69ab83`
- Qualification : non etablie par ce rapport.

---

# Engineering Profile

> Generated deterministically by RepoSurveyor from the current local project files. 
> This is a scale/engineering-surface characterization, not a quality score or release-readiness claim.

## Engineering Footprint

Historical gross active-surface measure; may include documentation HTML, shared code and backup copies not recognized by legacy scope rules.

- **1,672** files in the active engineering surface
- **744** active source files
- **524** production source files
- **220** test source files
- **585** active documentation files
- **111,068** production nonblank physical source lines
- **33,167** test nonblank physical source lines
- **17** migration-related files
- **86** schema-related files
- **1,300** statically detected test declarations *(not executed-test count)*

## Classified engineering footprint (v1)

> Source candidates, not an assertion of authorship. Only exact normalized-text duplicates are removed.

| Category | Files | Measured files | Nonblank text lines | Unmeasured text files |
|---|---:|---:|---:|---:|
| application | 493 | 493 | 102,202 | 0 |
| test | 220 | 220 | 33,167 | 0 |
| review | 31 | 31 | 7,990 | 0 |
| third_party | 0 | 0 | 0 | 0 |
| generated | 1 | 1 | 1,661 | 0 |
| archive | 5 | 5 | 1,014 | 0 |
| documentation | 415 | 415 | 176,475 | 0 |
| content | 100 | 100 | 19,875 | 0 |
| configuration | 355 | 352 | 110,128 | 0 |
| asset | 9 | 0 | 0 | 0 |
| other | 43 | 0 | 0 | 0 |
| excluded | 331 | 0 | 0 | 0 |

- Application + test candidates (before deduplication): **135,369** nonblank text lines
- Unique application + test candidates (within this project): **135,359** nonblank text lines
- Exact duplicate candidate lines removed: **10**
- Candidate files with unavailable measurements: **0**
- Review, documentation, content, third-party hints, generated outputs and archives are not included in the candidate total.
- Excluded/pruned trees are not read; blank totals for them are not evidence of zero content.
- Code in ambiguous locations or templates requires owner review, and matching files across multiple repositories require portfolio aggregation.
- Legacy language, complexity, route and test signals below retain their historical gross scope.

### Candidate languages (strict scope)

| Language | Candidate lines | Unique candidate lines |
|---|---:|---:|
| Python | 122,421 | 122,411 |
| Rust | 12,165 | 12,165 |
| SQL | 547 | 547 |
| PowerShell | 130 | 130 |
| Shell | 78 | 78 |
| Batch | 28 | 28 |

## Language Footprint

| Language | Nonblank physical source lines |
|---|---:|
| Python | 131,315 |
| Rust | 12,165 |
| SQL | 547 |
| PowerShell | 130 |
| Shell | 78 |

Method: RepoSurveyor extension classification + nonblank physical line count. Comments are included in this fallback measure.

## Structural Surface

| Area | Files | Source files | Docs | Nonblank source lines |
|---|---:|---:|---:|---:|
| `components` | 373 | 327 | 21 | 59,381 |
| `integrations` | 257 | 127 | 11 | 20,145 |
| `host` | 105 | 36 | 3 | 10,188 |
| `operations` | 41 | 39 | 1 | 9,981 |
| `assembly` | 40 | 38 | 1 | 8,836 |
| `interfaces` | 28 | 12 | 1 | 8,583 |
| `tests` | 89 | 83 | 1 | 8,112 |
| `docs` | 524 | 28 | 524 | 7,717 |
| `tools` | 34 | 33 | 1 | 6,215 |
| `ci` | 20 | 12 | 2 | 2,445 |
| `release` | 21 | 5 | 2 | 2,200 |
| `dev` | 17 | 3 | 1 | 273 |
| `.tandem_tour8` | 3 | 1 | 1 | 159 |
| `packaging` | 38 | 0 | 1 | 0 |
| `profiles` | 32 | 0 | 2 | 0 |

## Complexity

- Functions analyzed by Lizard: **7,685**
- Median cyclomatic complexity (CCN): **2**
- 95th percentile CCN: **28**
- Maximum CCN: **429**
- Functions with CCN > 15: **742**
- Method: Lizard XML function measure / CCN column

## Verification Surface

- Static test declarations: **1,300** — static language-aware declaration scan; not collected/executed/passed tests
- No supported existing coverage report detected.

## Detected Engineering Controls

- **Automated tests** — configured/detected via `assembly/pyproject.toml`, `components/audit-broker/pyproject.toml`, `components/governance-policy-runtime/pyproject.toml` (+11 more)
- **CI configuration** — configured/detected via `.github/workflows/components.yml`, `.github/workflows/contracts.yml`, `.github/workflows/documentation.yml` (+5 more)
- **Containerization** — configured/detected via `dev/containers/compose.yaml`, `dev/local-services/compose.yaml`
- **Linting** — configured/detected via `assembly/pyproject.toml`, `components/audit-broker/pyproject.toml`, `components/governance-policy-runtime/pyproject.toml` (+8 more)
- **Machine-readable schemas** — configured/detected via `docs/schemas/ai-context-package.schema.json`, `docs/schemas/ai-navigation.contract.schema.json`, `docs/schemas/architecture-patterns.contract.schema.json` (+17 more)
- **Pre-commit hooks** — configured/detected via `.pre-commit-config.yaml`
- **Static typing** — configured/detected via `components/audit-broker/pyproject.toml`, `components/publication-gateway/pyproject.toml`, `integrations/semantik-architect/adapter/pyproject.toml` (+2 more)

## Analysis Scope

- Active surface: **1,672** files
- Excluded `dependency-lock`: **2** files
- Excluded `diagnostic-evidence`: **287** files
- Excluded `local-ignore`: **2** files
- Excluded `snapshot-noise`: **40** files
- Pruned dependency/cache/generated directories: **96**

## Measurement Notes

- Generated: `2026-12-18T14:41:27.350275+00:00`
- RepoSurveyor survey schema: `1.0`
- RepoSurveyor engine: `1.1.0`
- Source model: current local filesystem; Git state/history is intentionally irrelevant.
- Legacy scope excludes recognized archives, diagnostics, dependency caches, generated output, lockfiles and private local configuration; recognition is not exhaustive.
- Tool/configuration presence is evidence of configured engineering infrastructure, not evidence that its latest run passed.
- Static test declarations are not the same as collected, executed or passing tests.
- Existing coverage reports are not treated as freshly measured coverage.
- RepoSurveyor never converts these measurements into a synthetic quality, maturity or architecture score.
