# Arrow mask checks speed up the packed Qwen raw-text bake

**Track** `opt-hf` · **Category** `data-processing` · **Team lead** @sdivyanshu90

The public branch is **arrowflow-opt-hf**. The reference row is `qwen3-4b-data-processing-cpu16` for `Qwen/Qwen3-4B-Instruct-2507`. The partner tracks are Modal and Firecrawl.

Halo groups independent raw documents for native tokenization, preserves the scalar EOS and truncation policy, and checks rejection using bounded slices of the raw-text attention mask. The filter reads the first mask value of each nonempty row before packing.

Median throughput increased from **3,695.9 to 4,539.3 rows/s**. All ordered digest and whole-launch checks passed. The [official report](../artifacts/qwen-final/result.json) records every repeat.

```bash
python scripts/benchmarks/reference/compare.py measure qwen3-4b-data-processing-cpu16
```

Allow 2 minutes from cold scratch on the measured RTX 6000 PRO host. The workload uses its CPUs. Measured offline CPU raw-text preparation with native HF tokenizers. Training steps, conversational rendering, model quality and multi-node workloads are outside this evaluation.

This work builds on White Circle Halo, Hugging Face Datasets, Transformers and Tokenizers, Apache Arrow, TRL, Qwen3-4B-Instruct-2507, FineWeb-Edu and the OpenAI GPT-OSS tokenizer used for the supporting comparison. [Public writeup](https://huggingface.co/spaces/sdivyanshu90/arrowflow-halo) · [Research preprint (PDF)](https://huggingface.co/spaces/sdivyanshu90/arrowflow-halo/blob/main/preprint.pdf) · [Benchmark artifacts](../artifacts)

## Platforms used

The independent [Modal replay](../artifacts/modal-replay) on one H100 host measured 1.12646x on 16 CPUs with a 1.000 stock control. Firecrawl Local 0.1.1 collected 12 pinned Python documentation pages with cloud fallback off. The two implementations produced identical token sequences for all 3,041 rows in both modes. The [supplemental timing ratios](../artifacts/firecrawl-replay/result.json) were 1.169x with truncation and 0.980x without it. The untruncated run was slower.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
