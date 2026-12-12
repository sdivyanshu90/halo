"""Recompute the one-point rate ratio and verify all ten launches plus both standalone replays."""

import hashlib
import json
import math
import os
import statistics
import sys
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def require(test, message):
    if not test:
        raise ValueError(message)


def kit_entry(path):
    """The kit also records missing parent __init__ files and the targets of symlinks."""
    if path.is_symlink():
        return hashlib.sha256(b"symlink\0" + os.readlink(path).encode()).hexdigest()
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def check(folder):
    result = json.loads((folder / "result.json").read_text())
    metadata = json.loads((folder / "metadata.json").read_text())
    require(result["verdict"]["pass"] and result["points_complete"], "incomplete comparison")
    require(
        not (result["kit_modified"] or result["head_changed_during_run"] or result["head"]["modified"]), "dirty tree"
    )
    require(
        result["head_commit"] == metadata["candidate"] and result["base_commit"] == metadata["base"], "wrong commit"
    )
    require(result["row"] == metadata["row"] and result["repeats"] == 4, "row or repeat count")
    for name, expected in metadata["files"].items():
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name)
    for name, digests in result["kit"].items():
        require(digests["head"] == digests["base"] == kit_entry(ROOT / name), name)
    (point,) = result["points"]
    require(all(c["pass"] for c in point["checks"].values()), "failed check")
    inputs = point["checks"]["inputs"]["base"]
    totals = set()
    rates = {}
    with tarfile.open(folder / "evidence.tar.gz") as archive:
        require(json.load(archive.extractfile("bench/result.json")) == result, "archived result changed")
        for arm in ("base", "head"):
            observed = []
            for trial in range(5):
                key = f"{arm}-{trial}" if trial else "warm-up-" + arm
                row = json.load(archive.extractfile(f"bench/sample/{key}/recording.json"))
                require(row["input_rows"] == 100000 and row["workers"] == len(row["cpus_pinned"]) == 16, key)
                require(
                    row["sample"]["file_sha256"] == inputs["sample_sha256"] == result["data_sha256"]["file_sha256"],
                    key,
                )
                require(row["tokenizer_sha256"] == inputs["tokenizer_sha256"], key)
                require(row["digest_columns"] == ["input_ids", "seq_lengths"] and row["batch_digests"]["0"], key)
                # Same rank-ordered encoding as the digest_sha256 used by the reference kit.
                blocks = sorted(row["batch_digests"].items(), key=lambda pair: int(pair[0]))
                fingerprint = hashlib.sha256(json.dumps(blocks, separators=(",", ":")).encode()).hexdigest()
                totals.add((row["content_sha256"], fingerprint, row["output_rows"], row["output_tokens"]))
                require(abs(row["total_s"] - row["input_rows"] / row["input_rows_per_second"]) < 0.001, key)
                if trial:
                    observed.append(row["input_rows_per_second"])
            rates[arm] = statistics.median(observed)
            require(observed == point[arm + "_repeats"] and rates[arm] == point[arm + "_rate"], arm)
    require(len(totals) == 1, "preparation outputs differ")
    content, fingerprint, count, tokens = totals.pop()
    ratio = rates["head"] / rates["base"]
    gain = 1.0 if point["within_noise"] else ratio
    require(math.isclose(gain, result["verdict"]["gain"]), "gain")
    replay = json.loads((folder / "measure.json").read_text())
    for side in ("stock", "candidate"):
        launch = replay[side]
        run = launch["measurement"]
        require(not launch["returncode"] and run["row"] == result["row"], side)
        require(run["batch_digests_sha256"] == fingerprint and run["data_sha256"] == result["data_sha256"], side)
        require(all(run[k] == v for k, v in inputs.items()), side)
        require(run["kit"] == {k: v["head"] for k, v in result["kit"].items()}, side)
    return {
        "row": result["row"],
        "rows_per_second": rates,
        "gain": gain,
        "output_rows": count,
        "output_tokens": tokens,
        "content_sha256": content,
        "batch_digests_sha256": fingerprint,
    }


if __name__ == "__main__":
    evidence = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "artifacts/arrowflow"
    sys.stdout.write(json.dumps(check(evidence), indent=2) + "\n")
