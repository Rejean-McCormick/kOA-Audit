# kOA-Audit — extended offline audit

Existing kOA audit commands and kOA-Diag bridge are not replaced. New module runs with Python 3.10+ standard library, no target execution, no package installation, no network. Results are private evidence; choose an output folder outside the audited repository.

```powershell
py -3 -m koa_audit.extended_audit status
py -3 -m koa_audit.extended_audit scan "C:\mycode\kOA_Digital_Ecosystem\kOA-Graph" --out "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-static.json"
py -3 -m koa_audit.extended_audit import semgrep "C:\private\semgrep.json" --out "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-semgrep.json"
py -3 -m koa_audit.extended_audit combine "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-static.json" "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-semgrep.json" --out "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-consolidated.json"
py -3 -m unittest discover -s tests -p test_extended_audit.py
```

The optional external tools are **not installed or executed automatically**. Generate their machine-readable evidence in a controlled environment after reviewing installation, version, rules, license, scope and network settings. Import formats: Semgrep JSON, Trivy JSON, SARIF (e.g. CodeQL or other SARIF-producing scanner), dependency-cruiser JSON, Sonar issue API JSON, and Cobertura XML coverage. Keep tool version, configuration hash, target commit, run logs, scope and prerequisites with those reports; imported format is not proof of completeness. For SARIF the imported locations may include sensitive paths: private output only. Sonar API export can be paginated, so imported count is not whole-project coverage.

Native scan records exact SHA-256 source duplicates (not behavioral redundancy), preliminary Python absolute imports/cycles, syntax problems, branch/length markers (not cyclomatic complexity), source file/test-name counts, documentation markers, excluded directories, limits and source hashes. Relative imports, other language semantic graphs, dependencies/vulnerability resolution, runtime side effects, coverage, data integrity, performance and fault tolerance require appropriate further evidence. Findings are review signals, not certifications. No automatic correction or publication.

Render a simple readable private Markdown report from the consolidated JSON:

```powershell
py -3 -m koa_audit.extended_audit report "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-consolidated.json" --out "$env:LOCALAPPDATA\kOA-Audit-Extended\graph-summary.md"
```
