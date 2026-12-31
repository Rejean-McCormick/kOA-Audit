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
REFERENCE_BASELINES = {
    "contract-map.md": "4c26203ac85bb04ed0d0a108af7dce5ddd84d44f",
    "interfaces.json": "18c97b826e751017353ee422d504e5aa970ab544",
    "adr-0010-interaction-kernel-boundary.md": "b34e8c73743397ff5b13a2187d75cdcef99e6655",
    "authority-map.md": "6bc937706a2fd865bc7b1d1a273208c04e19db50",
}


def blob(root, repo, path, revision=None):
    if repo not in REVISIONS or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_./-]*", path):
        raise ValueError("Unexpected repository or path")
    if any(part in ("", ".", "..") for part in path.split("/")):
        raise ValueError("Invalid path component")
    return subprocess.check_output(
        ["git", "-C", str(root / repo), "cat-file", "blob", f"{revision or REVISIONS[repo]}:{path}"],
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


def review_reference(root, repo, item, raw):
    path = item["path"]
    name = Path(path).name
    baseline = REFERENCE_BASELINES[name]
    previous = blob(root, repo, path, baseline)
    if sha256(previous).hexdigest() != item["sha256"]:
        raise ValueError("Historical reference differs from the registry")
    renamed = previous.decode("utf8").replace("Da’at", "Daat").encode("utf8")
    if name in ("interfaces.json", "adr-0010-interaction-kernel-boundary.md"):
        if raw != renamed:
            raise ValueError("Unexpected change beyond the Daat spelling")
        category = "spelling_only"
    else:
        category = "scope_and_candidate_boundaries"
        for term in (b"No Daat connection is currently active", b"OrKestra", b"KorDiag"):
            if term not in raw:
                raise ValueError("Expected documentary scope missing")
    return {"baseline": baseline, "baseline_sha256": item["sha256"],
            "current_sha256": sha256(raw).hexdigest(), "category": category}


def inspect(root, review=False):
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
            change = {"kind": kind, "repo": repo, "path": path}
            if review and kind == "reference":
                change.update(review_reference(root, repo, item, raw))
            changed.append(change)
    if review and {Path(row["path"]).name for row in changed} != set(REFERENCE_BASELINES):
        raise ValueError("Unexpected set of historical references")
    return {
        "registry_sha256": sha256(content).hexdigest(),
        "revisions": REVISIONS,
        "entries": len(registry["contracts"]),
        "checked": counts,
        "matched": matches,
        "changed": changed,
    }


if __name__ == "__main__":
    result = inspect(Path(sys.argv[1]).resolve(), review="--review" in sys.argv[2:])
    print(json.dumps(result, indent=2, sort_keys=True))
    if any(row["kind"] != "reference" for row in result["changed"]):
        raise SystemExit(1)
