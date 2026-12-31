"""Replay selected public governance fixtures independently. Supply local Git clones."""
import ipaddress
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SNAPSHOTS = {
    "Daat": "b38a2f634f03ef70d4f0a5967d79a34f85d3df2f",
    "Kompiler": "d9bd340b7b7d26248df080a49f04578412af72fd",
    "Konnaxion": "4128fd30473eab1ae002bcb888210539b98324cc",
}

SUITES = {
    "Daat": [
        "tests/test_information_bridge.py",
        "tests/test_contracts.py",
        "tests/test_mapping.py",
        "tests/test_platform_access_registry.py",
        "tests/test_deployment_scope.py",
    ],
    "Kompiler": [
        "tests/unit",
        "tests/conformance",
        "tests/integration/test_hardening.py",
        "tests/integration/test_runtime.py",
        "tests/test_v10_provenance_metadata.py",
    ],
    "Konnaxion": [
        "konnaxion.ekoh.tests.test_" + name
        for name in (
            "source_contracts", "consent_input", "competence_input",
            "experience_input", "discovery_query", "expertise_lens",
        )
    ],
}


def deny_external_network(event, args):
    """Keep local asyncio socket pairs available. This is a Python guard, not a sandbox."""
    if event not in ("socket.connect", "socket.getaddrinfo", "socket.sendto"):
        return
    address = args[0] if event == "socket.getaddrinfo" else args[1][0]
    try:
        if ipaddress.ip_address(address).is_loopback:
            return
    except ValueError:
        pass
    raise RuntimeError("External network is forbidden in this simulation")


def run_suite(repo):
    sys.addaudithook(deny_external_network)
    if repo == "Konnaxion":
        suite = unittest.defaultTestLoader.loadTestsFromNames(SUITES[repo])
        result = unittest.TextTestRunner().run(suite)
        return 0 if result.wasSuccessful() and not result.skipped else 1
    import pytest
    options = ["-o", "addopts=", "-q", "-ra", "--tb=short"]
    if repo == "Kompiler":
        options.extend(["-p", "asyncio"])
    return pytest.main([*options, *SUITES[repo]])


if __name__ == "__main__":
    import argparse
    import os
    import tarfile
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", choices=SNAPSHOTS)
    parser.add_argument("clone", type=Path)
    args = parser.parse_args()
    revision = SNAPSHOTS[args.repo]
    folder = "backend" if args.repo == "Konnaxion" else "."
    paths = ["backend/konnaxion/__init__.py", "backend/konnaxion/ekoh"] if args.repo == "Konnaxion" else []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        archive = root / "snapshot.tar"
        subprocess.run([
            "git", "-C", str(args.clone.resolve()), "-c", "core.autocrlf=false",
            "-c", "core.eol=lf", "archive", "--format=tar", "--output", str(archive),
            revision, *paths,
        ], check=True)
        with tarfile.open(archive) as tar:
            tar.extractall(root, filter="data")
        script = Path(__file__).resolve()
        env = os.environ.copy()
        env["PYTEST_DISABLE_PLUGIN_AUTOLOAD"] = "1"
        dependency_paths = [str(Path(path).resolve()) for path in env.get("PYTHONPATH", "").split(os.pathsep) if path]
        env["PYTHONPATH"] = os.pathsep.join((str(root / folder), str(root / "src"), *dependency_paths))
        print(json.dumps({"repo": args.repo, "commit": revision, "tests": SUITES[args.repo]}), flush=True)
        raise SystemExit(subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c",
             "import runpy,sys;raise SystemExit(runpy.run_path(sys.argv[1])['run_suite'](sys.argv[2]))",
             str(script), args.repo], cwd=root / folder, env=env
        ).returncode)
