# Local simulation and evidence replay

The case uses two invented observations of the time needed for a procedure. The expected values are 40 and 25 minutes. The comparison checks data handling and repeatability. It uses no institutional records, PMO questionnaire, scoring weights or field observations.

The [workflow](../../.github/workflows/synthetic-validation.yml) checks out public revisions and installs dependencies. The application tests use local fixtures. The service runs through FastAPI TestClient and in-memory SQLite. Only the synthetic forms, service results, coverage totals and timings are retained as run artifacts.

## Reproduce the case

Use separate clean Git checkouts of KeyFlow and Katalyse at the revisions in `verify_forms.py`. Use Python 3.11, Node 24 and an isolated environment. The KeyFlow checkout must preserve LF bytes. Run these commands from the root of kOA-Audit with sibling repositories.

```sh
python -m pip install -r scripts/pmo/forms-requirements.txt
mkdir -p ../simulation-output
python -B -m coverage run --branch --include='*/katalyse/studios/exchange.py,*/katalyse/integrations/ik.py' scripts/pmo/verify_forms.py --keyflow ../KeyFlow --katalyse ../Katalyse > ../simulation-output/forms.json
python -B -m coverage report
python -B scripts/pmo/verify_service.py --keyflow ../KeyFlow --katalyse ../Katalyse > ../simulation-output/service.json
python -B scripts/pmo/verify_results.py ../simulation-output
python -B scripts/pmo/verify_tradeoff.py --keyflow ../KeyFlow --katalyse ../Katalyse > ../simulation-output/tradeoff.json
python -B scripts/pmo/measure.py ../Katalyse ../simulation-output/forms.json
```

The measurement uses 10 warm-up calls and 30 batches of 100 calculations. It verifies every output after timing. The measurement excludes HTTP, persistence and the worker queue. Coverage is limited to `studios/exchange.py` and `integrations/ik.py` during the direct simulation. The backend tests run in a separate process.

The separate trade-off case uses 20 fictional cases in each phase. KeyFlow and its Katalyse copy validate every row and reject six invalid form variants. The replay rejects missing or duplicated cases. Katalyse computes mean time and percentages of cases with an error or rework. A case can count in both rates. The fictional procedure goes from 40 to 25 minutes, 5% to 20% errors and 10% to 30% rework. The scenario requires at least one indicator to improve and all three to avoid deterioration. An unchanged procedure and a faster procedure with stable quality exercise both outcomes. The script supplies this rule and Katalyse checks the findings directly and in an isolated worker.

## Access, governance and contracts

- Run the Konfid and Orgo jobs on disposable copies using the commands in the workflow. The Konfid test fixture recreates its database. Use a newly created SQLite database reserved for the tests. The synthetic view enforces a fixed cohort and blocks exports. It does not establish statistical anonymity or implementation by a real portal.
- The separate PostgreSQL job uses a fresh PostgreSQL 18 service on a temporary port. Run its workflow commands from the pinned Konfid checkout with an empty disposable database named `konfid_test`. The script checks the migration round trip and all 73 tests, including the single audit chain with 12 simultaneous writers and distinct claims by two outbox workers. Only the aggregate JSON is uploaded. The local JUnit report stays on the runner.
- For the selected governance checks, use a separate Python 3.14 environment with `governance-requirements.txt`. Run `python -B scripts/pmo/governance.py Daat ../Daat` and repeat with Konnaxion and Kompiler. The script uses Git archives of the revisions it lists and a Python socket guard. Subprocesses and native programs are outside that guard.
- Run `python -B scripts/pmo/contract_check.py ..` with the C0, Interaction Kernel and Daat checkouts named as in the script. The comparison reads Git blobs and reports each changed reference. A contract or catalog mismatch fails the run. A changed documentary reference stays visible for review.
- Add `--review` with full C0 history to verify the original bytes of the four changed references against their registry digests. The two C0 interface rows and two IK decision lines only change “Da’at” to “Daat”. The contract and authority maps clarify Daat's external role, add candidate application boundaries and document OrKestra's design scope. The historical pins remain intact. The comparison records the before and after digests for each file.

The [public evidence page](https://rejean-mccormick.github.io/kOA-Audit/simulations.html) links the runs and explains the scope of each result.
