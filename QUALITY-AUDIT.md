# kOA-Audit — supplementary quality campaign

## Scope and authority

This module supplements the existing eight-tool campaign and its AI exporter. All thirteen axes get evidence states per repository. It does not replace the original tools, infer certification, close anomalies, grade the system, or publish to Graph. It binds its result to the SHA-256 of the exact completed campaign and its observations. The same campaign must still be present when exporting.

The first pass uses only the captured files and manifests. It does not run application code, install packages, call the network or modify repositories. Captures are not atomic and omit excluded files. A later scan of modified source requires a new ordinary campaign (not reuse an older capture).

## Run

From kOA-Audit:

```powershell
.\RUN-FULL-AUDIT.ps1 -Campaign "$env:LOCALAPPDATA\kOA-Audit-Extended\campaign-20261222-152538-19672" -Baseline "$env:LOCALAPPDATA\kOA-Audit-Extended\campaign-20261222-125928-6864"
```

Optional, after reviewing your own code and fixture isolation:

```powershell
.\RUN-FULL-AUDIT.ps1 -Campaign $Campaign -Baseline $Baseline -ExecuteApproved -EnableKnownCases
```

The latter enables the six candidate Python unittest coverage cases and three Graph scenarios, presents commands, and asks for RUN-APPROVED before execution. Kristal full-history coverage and example JS test commands remain disabled. The Python coverage adapter uses the already installed audit-tool Python/coverage. Missing dependencies, blocked tests, unavailable Tk, missing Git metadata, and missing captured files can block execution. No historical tests are silently deselected. Coverage counts reflect the executed copy, not the entire live application; source-only totals are a test-path heuristic.

For custom cases edit the private policy at %LOCALAPPDATA%\kOA-Audit-Extended\quality-policy.json and use -ExecuteApproved without -EnableKnownCases. All enabled cases are operator-controlled code execution. The private copy and cleaned environment are not an OS sandbox: code may access hard-coded absolute paths, network, native libraries or other processes. Use a disposable isolated Windows VM for untrusted code, real fault injection or any potentially destructive operation. No OS network configuration is changed by this pack. Do not run commands with production credentials. The limited Python socket guard blocks non-loopback socket connect/connect_ex and DNS for ordinary Python sockets; it cannot establish that the entire ecosystem operates offline or intercept native/subprocess bypasses.

## Evidence matrix

| Axis | New mechanism | Still needs acceptance criteria or evidence |
|---|---|---|
| Security | Residual groups, existing tool states, approved security scenarios and evidence imports | Threat model, access-control tests, residual qualification, scope and authorization |
| Dependencies | Manifest declarations, requirements simple parser, existing SBOM and scanner status | Resolved inventories for currently empty/blocked scopes |
| Complexity/modularity | AST function measurements, static Python and literal-JS import edges, strongly connected components | Contracts, dynamic imports, intent and semantic complexity |
| Redundancy | Exact source hashes within and across repositories, normalized Python AST clone candidates | Purposeful duplication vs waste |
| Maintainability | Existing Ruff/native, sizes, branches, document and test indicators | Actual change effort, code review and technical debt |
| Knowledge | Documentation inventory, local link checks, docstrings and directory correspondence | Correctness, freshness, transfer of knowledge |
| Coverage | Existing test evidence, optional Python branch/line coverage, LCOV/Cobertura/JUnit imports | Tests against production-like workflows, JS coverage and missed branches |
| Architecture/intents | Dependency graph, declared boundary policy, required artifacts, cross-repo contract hashes | C0 ownership/intent, contracts and real end-to-end scenarios |
| Resilience | Python network-fault guard scenario runner, imports | OS-level offline, component failures, restart and recovery in disposable environment |
| Performance | Repeated command wall-clock benchmarks and optional explicit thresholds | Workload profiles, p95/p99, throughput/concurrency, baseline targets |
| Data integrity | JSON/TOML/XML syntax, SQLite standalone quick_check/FK checks, declared JSON invariants | Business rules, migrations, sample vs real data, concurrent writes, WAL |
| Anomaly closure | Existing registry and residual groups, review metadata | Humans qualify each finding, prove fixes and recurrence handling |
| Operability | Byte-for-byte restoration of captured files, smoke/restore scenarios | Real backup, application recovery, deployment rollback and monitoring |

A capture-copy restoration is a real hash verification of the captured files, **not** a backup restoration or application recovery. Missing or excluded files are not tested. Documentation links may reference excluded generated pages; clone groups are only candidates. Python and JS static imports cannot resolve every alias, dynamic import or runtime dependency. No tests are automatically added to application repositories.

## Operator policy

The installer creates private templates only if absent; repository copies are examples. Declare authoritative rules explicitly. For example, add to a repository entry:

```json
{
  "required_paths": ["README.md", "contracts/owner.json"],
  "forbidden_imports": [{"id":"owner-boundary","from_prefix":"ui","to_prefix":"storage/private"}],
  "json_invariants": [{
    "id":"unique-records", "file":"fixtures/records.json", "array_pointer":"/items",
    "required_fields":["id","owner_id"], "unique_fields":["id"], "min_rows":1,
    "references":[{"field":"owner_id","target_file":"fixtures/owners.json","target_pointer":"/items","target_field":"id"}]
  }]
}
```

Those paths are illustrative, not assertions about kOA. Cross-repository contracts support `required_paths` or `equal_sha256` with `members` containing objects with `repo` and `path`. For example, compare the exact same schema in two repositories only when architecture requires byte identity. Empty policies are not passing controls.

An execution case contains repo, id, axis, enabled, mode, executable (python/node), args array, timeout_seconds, expected_exit, optional cwd. Modes: coverage, test, benchmark, python_network_fault, restore, smoke. For coverage, args start with -m and specify a real test runner; source selects the module(s). min_tests rejects zero or unestablished test counts. For benchmark specify repeats (1–10), max_median_ms if an accepted threshold exists; without it result is MEASURED_NO_THRESHOLD. Timings include command startup, and stdout digests can be compared when truly deterministic. In the absence of a known test contract, a successful exit is not proof of a functional requirement.

To establish complete resilience/operability, write a real fixture-driven script for each scenario with assertions and nonzero exit on mismatch. Approve it as a test/restore/smoke case. Examples: recover corrupted copy from backup; verify all invariants after restart; offline workflow under a real VM network disconnect; degraded optional module without cascade; replay anomalies; verify restoration time and data-loss limits. Do not point any test at production. Import independent evidence when the scenario needs a real OS, hardware, browser or isolated environment.

## Imports

Add entries to `evidence_imports` in the private policy with id, repo, axis, kind, file (local path), revision and tool. Supported kinds: lcov, cobertura, junit, metrics-v1. The last uses:
```json
{"format":"koa.audit.scenario-metrics.v1","metrics":[{"id":"restore-time","unit":"ms","value":1200,"maximum":3000}]}
```
The example numbers are illustrative, never measured claims. Imports preserve counts, paths and source hashes; revision, configuration and authenticity are operator-declared. For JS coverage provide real LCOV or Cobertura from the project's chosen test runner. For browser/load/security/fault scenarios provide JUnit or declared metric evidence after controlled execution.

## Human review

In quality-review.json add `reviews` objects with id, repo (or ecosystem), axis, status (PASS/FAIL/BLOCKED/UNKNOWN/NOT_APPLICABLE), rationale and evidence reference. PASS/FAIL/N/A needs a nonempty rationale and evidence. The AI ZIP contains hashes of rationale/references; private free text remains local. Review state is not independently verified and never closes an anomaly in the original register. Classify actual Gitleaks/Trivy/etc. findings in the existing register.

## Result

One private ZIP in Downloads contains original campaign projections, optional before/after comparison, decisions, test evidence, and quality/quality.json, quality/summary.md plus per-repository reports. All members are hashed and checked. Raw case console logs and raw coverage are retained under quality run private-logs, not included. The source code, raw scanner messages, credentials and free text are not exported. Private relative paths, names, metric data and test identities may still require review. No publication or Git remote writes.

The standalone manifest exposes unknown, partial, blocked and operator-declared evidence. An AI should not produce a universal quality score unless the evaluation scope, criteria, and required proofs have been defined and qualified.
