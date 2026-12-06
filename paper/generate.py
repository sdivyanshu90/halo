"""Build the paper's throughput figure and repeat table from the archived official JSON."""
import json
import statistics
import tarfile
from pathlib import Path

import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
cases = [
    ("Stock A/A", "qwen-stock-aa"),
    ("Batched calls", "qwen-batched"),
    ("Batched + mask", "qwen-batched-mask"),
    ("Fused columns", "qwen-fused"),
    ("Mask reproduction", "qwen-final"),
    ("Fused reproduction", "qwen-fused-final"),
    ("Mask only", "qwen-mask-only"),
    ("GPT-OSS, fused", "transfer-fused"),
    ("GPT-OSS, mask", "transfer"),
]
datasets = [(label, json.loads(p.read_text())) for label, folder in cases
            if (p := root.parent / "artifacts" / folder / "result.json").is_file()]
fig, ax = plt.subplots(figsize=(6.4, 0.6 * len(datasets) + 1.2))
table = [r"\begin{tabular}{lrrr}", r"\toprule", r"Workload & Stock rows/s & Candidate rows/s & Kit ratio \\", r"\midrule"]
for y, (label, record) in enumerate(datasets):
    point = record["points"][0]
    for side, offset, color, marker in (("base", -0.13, "#256895", "o"), ("head", 0.13, "#a04728", "s")):
        rates = point[f"{side}_repeats"]
        ax.scatter(rates, [y + offset] * len(rates), color=color, marker=marker,
                   label=("Stock" if side == "base" else "Candidate") if y == 0 else None, s=26)
    table.append(f"{label} & {point['base_rate']:,.1f} & {point['head_rate']:,.1f} & {point['speedup']:.3f}" + r" \\")
ax.set_yticks(range(len(datasets)), [label for label, _ in datasets])
ax.invert_yaxis()
ax.set_xlabel("Input documents per second")
ax.grid(axis="x", alpha=0.2)
ax.set_axisbelow(True)
ax.spines[["top", "right"]].set_visible(False)
ax.legend(ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.25), frameon=False)
fig.tight_layout()
fig.savefig(root / "figures" / "throughput.pdf", bbox_inches="tight")
table.extend([r"\bottomrule", r"\end{tabular}"])
(root / "tables" / "throughput.tex").write_text("\n".join(table) + "\n")

# Stage medians and memory observations come from independent launches.
with tarfile.open(root.parent / "artifacts/qwen-final/evidence.tar.gz") as evidence:
    stages = [
        ("Load", "load"),
        ("Tokenize", "map operation (tokenizing train)"),
        ("Filter", "filter operation (filtering train)"),
        ("Pack", "packing the train split"),
        ("Write", "write"),
    ]
    fig, ax = plt.subplots(figsize=(6, 2.5))
    for side, offset, color, label in (("base", -0.18, "#256895", "Stock"), ("head", 0.18, "#a04728", "Selected")):
        launches = [json.load(evidence.extractfile(f"bench/sample/{side}-{i}/recording.json")) for i in (1, 2, 3)]
        times = [statistics.median(j["stage_seconds"][key] for j in launches) for _, key in stages]
        ax.bar([i + offset for i in range(len(stages))], times, width=0.34, label=label, color=color)
    ax.set_xticks(range(len(stages)), [label for label, _ in stages])
    ax.set_ylabel("Median seconds")
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(root / "figures/stages.pdf")

with tarfile.open(root.parent / "artifacts/memory/evidence.tar.gz") as evidence:
    fig, ax = plt.subplots(figsize=(6.1, 2.7))
    for side, color, label in (("base", "#256895", "Stock"), ("head", "#a04728", "Selected")):
        samples = json.load(evidence.extractfile(f"{side}/memory.json"))
        ax.plot([s["seconds"] for s in samples], [s["pss_bytes"] / 2**30 for s in samples], label=label, color=color)
    ax.legend(frameon=False)
    ax.set_xlabel("Seconds since reproduction command started")
    ax.set_ylabel("Process-tree PSS (GiB)")
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(root / "figures/memory.pdf")
