"""Verify the pinned Konfid suite on a disposable local PostgreSQL database."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit
from xml.etree import ElementTree

from sqlalchemy import create_engine, text


REVISION = "c7de603fd9a0e4436b9ee3eb02e77079d2ccc21b"
HEAD = "b8146d382c19"
CONCURRENCY = {
    "test_postgres_concurrent_audit_writers_preserve_single_chain",
    "test_postgres_outbox_workers_claim_distinct_rows",
}


def verify_results(report):
    cases = ElementTree.parse(report).findall(".//testcase")
    if len(cases) != 73 or any(case.find(tag) is not None for case in cases
                               for tag in ("skipped", "failure", "error")):
        raise RuntimeError("Expected 73 passing tests without skips")
    concurrent = {case.get("name") for case in cases
                  if case.get("classname") == "tests.test_postgres_concurrency"}
    if concurrent != CONCURRENCY:
        raise RuntimeError("Missing PostgreSQL concurrency checks")
    return len(cases)


def main(output):
    url = os.environ["KONFID_DATABASE_URL"]
    target = urlsplit(url)
    if (target.scheme != "postgresql+psycopg" or target.hostname != "127.0.0.1"
            or target.path != "/konfid_test" or not target.port or target.query
            or os.environ.get("KONFID_ENV") != "test" or Path(".env").exists()):
        raise RuntimeError("A disposable local PostgreSQL test database is required")
    if subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() != REVISION:
        raise RuntimeError("Unexpected Konfid revision")
    engine = create_engine(url)
    with engine.connect() as connection:
        if connection.scalar(text("SELECT count(*) FROM pg_tables WHERE schemaname = 'public'")):
            raise RuntimeError("Expected a new empty database")
        version = connection.scalar(text("SHOW server_version"))
    if not version.startswith("18."):
        raise RuntimeError("Expected PostgreSQL 18")
    for command, revision in (("upgrade", "head"), ("downgrade", "base"), ("upgrade", "head")):
        subprocess.run([sys.executable, "-B", "-m", "alembic", command, revision], check=True)
    with engine.connect() as connection:
        if connection.scalar(text("SELECT version_num FROM alembic_version")) != HEAD:
            raise RuntimeError("Unexpected Alembic revision")
    engine.dispose()
    report = output / "postgres-tests.xml"
    subprocess.run([sys.executable, "-B", "-m", "pytest", "-rs", "tests",
                    "--junitxml", str(report)], check=True)
    proof = {
        "revision": REVISION, "server_version": version, "schema_head": HEAD,
        "migration_round_trip": "passed", "passed": verify_results(report),
        "failed": 0, "skipped": 0, "concurrency": sorted(CONCURRENCY),
        "scope_sha256": hashlib.sha256(Path("tests/test_pmo_scope.py").read_bytes()).hexdigest(),
    }
    (output / "postgres.json").write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
