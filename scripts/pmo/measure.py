"""Time the real Katalyse capability calculation on the two synthetic observations."""
from hashlib import sha256
import json
import os
from pathlib import Path
import platform
from statistics import median
import sys
from time import perf_counter_ns

from verify_forms import checkout


def measure(root, result):
    checkout("Katalyse", root, os.environ)
    os.environ.update(KATALYSE_DATABASE_URL="sqlite:///:memory:", KATALYSE_ALLOW_PUBLIC_SEARCH="0")
    sys.path.insert(0, str(root / "backend"))
    from katalyse.jobs import run_tool
    from katalyse.security import digest

    observations = [
        {"dimension": "operate", "phase": row["phase"],
         "finding": f"{row['minutes']} minutes", "evidence": ["sha256:" + digest(row)],
         "uncertainty": "Scénario fictif, une observation par phase"}
        for row in result["responses"]
    ]
    payload = {"observations": observations}
    reference = result["evidence"]
    if digest(payload) != reference["input_sha256"]:
        raise ValueError("Unexpected input")
    expected = reference["observation_sha256"]
    def calculate():
        return run_tool("exchange.capability", payload)
    for _ in range(10):
        calculate()
    samples = []
    for _ in range(30):
        start = perf_counter_ns()
        batch = [calculate() for _ in range(100)]
        elapsed = perf_counter_ns() - start
        if any(digest(item) != expected for item in batch):
            raise ValueError("Output drift")
        samples.append(round(elapsed / 1_000_000, 3))
    return {"scope": "local-in-process", "python": platform.python_version(),
            "system": platform.system(), "warmup": 10, "batch_size": 100,
            "batch_ms": samples, "median_ms": median(samples), "max_ms": max(samples),
            "output_sha256": expected, "source_sha256": sha256(Path(__file__).read_bytes()).hexdigest()}


if __name__ == "__main__":
    print(json.dumps(measure(Path(sys.argv[1]).resolve(), json.loads(Path(sys.argv[2]).read_bytes())),
                     sort_keys=True, indent=2))
