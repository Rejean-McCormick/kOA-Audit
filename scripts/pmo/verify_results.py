"""Validate the published synthetic evidence before accepting a replay."""
import json
from pathlib import Path
import sys


def read(directory, name):
    return json.loads((directory / name).read_bytes())


def check(directory):
    form = read(directory, "forms.json")
    service = read(directory, "service.json")
    if form["revisions"] != service["revisions"]:
        raise ValueError("Different source revisions")
    if form["counts"] != {
        "form_checks": 19, "katalyse_backend": 48, "katalyse_forms": 103,
        "katalyse_navigation": 10, "keyflow": 16, "observation_checks": 22,
    } or service["count"] != len(service["checks"]) or service["count"] != 14:
        raise ValueError("Incomplete test run")
    evidence = form["evidence"]
    if (evidence["input_sha256"] != service["input_sha256"]
            or evidence["observation_sha256"] != service["output_sha256"]
            or evidence["reference_rmse"] != 0
            or len(evidence["missing_dimensions"]) != 9
            or evidence["ik_files"] != 35):
        raise ValueError("Observation does not match the reference")
    print("177 owner tests, 41 form and observation checks, 14 service checks")
    print("Direct and service outputs match:", evidence["observation_sha256"])
    if (directory / "coverage.json").exists():
        coverage = read(directory, "coverage.json")
        if (coverage["covered_lines"], coverage["num_statements"],
                coverage["covered_branches"], coverage["num_branches"]) != (33, 33, 12, 12):
            raise ValueError("Incomplete coverage of the two selected modules")


if __name__ == "__main__":
    check(Path(sys.argv[1]))
