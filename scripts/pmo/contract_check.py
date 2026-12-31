"""Read the pinned C0 inventory and compare its references with Git blobs offline."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys


REVISIONS = {
    "kOA-Digital-Ecosystem": "80e276299b13dc3c14d76f0a76cfb44faedc4119",
    "Interaction-Kernel": "8cecf9a0093ca46545e44b446261518aa53cbf3c",
    "Daat": "b38a2f634f03ef70d4f0a5967d79a34f85d3df2f",
}
REGISTRY = "docs/inventory/contract-registry.v1.json"


def blob(root, repo, path):
    if repo not in REVISIONS or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./-]*", path):
        raise ValueError("Unexpected repository or path")
    if any(part in ("", ".", "..") for part in path.split("/")):
        raise ValueError("Invalid path component")
    return subprocess.check_output(
        ["git", "-C", str(root / repo), "cat-file", "blob", f"{REVISIONS[repo]}:{path}"],
        timeout=20,
    )


def rows(registry):
    for entry in registry["contracts"]:
        for item in entry["files"]:
            yield "contract", item
        for item in entry["copies"]:
            yield "copy", item
    for item in registry["owner_catalogs"]:
        yield "catalog", item
    for item in registry["references"]:
        yield "reference", item


def inspect(root):
    content = blob(root, "kOA-Digital-Ecosystem", REGISTRY)
    registry = json.loads(content)
    if registry["format"] != "koa.contract-registry.v1":
        raise ValueError("Unknown registry format")
    counts = Counter()
    matches = Counter()
    changed = []
    for kind, item in rows(registry):
        owner, repo = item["repo"].split("/")
        if owner != "Rejean-McCormick" or not re.fullmatch(r"[a-f0-9]{64}", item["sha256"]):
            raise ValueError("Invalid reference")
        path = item["path"]
        raw = blob(root, repo, path)
        counts[kind] += 1
        if sha256(raw).hexdigest() == item["sha256"]:
            matches[kind] += 1
        else:
            changed.append({"kind": kind, "repo": repo, "path": path})
    return {
        "registry_sha256": sha256(content).hexdigest(),
        "revisions": REVISIONS,
        "entries": len(registry["contracts"]),
        "checked": counts,
        "matched": matches,
        "changed": changed,
    }


if __name__ == "__main__":
    result = inspect(Path(sys.argv[1]).resolve())
    print(json.dumps(result, indent=2, sort_keys=True))
    if any(row["kind"] != "reference" for row in result["changed"]):
        raise SystemExit(1)
