# ArrowFlow for Qwen3 4B

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-hf`

The Qwen/Qwen3-4B-Instruct-2507 preparation row rose from **3,661.5 to 6,372.9 input rows/s** on 16 pinned CPUs (1.7405×). Median launch-to-exit time fell from 42.05 to 30.60 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

How much time goes into filtering documents we already encoded? Qwen’s filter took 4.34 seconds on its own. Checking Arrow offsets and the first mask entry brought that median down to 0.42 seconds.

## Implementation

Within eligible native HF text maps, encode up to 32 independent documents together without computing character offsets. Preserve the existing EOS, rejection and truncation rules. Build int32 ID and int8 mask lists over shared Arrow offsets. A raw row is all live or a rejection sentinel, so the first mask entry suffices after checking length. Custom tokenizers and incompatible schemas keep the scalar path.

On fork, pass the scoped read-only callable by inheritance instead of repeatedly copying an encoder into its own workers. Spawn and forkserver retain serialization. The original map identity determines the fingerprint. There is no prepared-output reuse between launches.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 90,590,358 packed tokens across 22,199 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The Qwen2Tokenizer screen also matched 1,716 scalar results.

The same team patch serves seven model tracks. Each has a separate official measurement. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. The implementation commit `27a6b5108cc16ba5af37e15336c674c4ff9bb7ff` is a parent of this submission.

## Partner evidence

Seven earlier Modal H100 calls tested stock controls and batching on 16 CPUs. Their comparison geometric mean was 1.190×. Our current implementation ran separately on Hugging Face Jobs. Firecrawl Local collected 12 Python manual pages. On the resulting 3,041 rows, split packing preserved all 285,029 IDs while a 256-token cap dropped 144,731. The supplementary ratios cover different workloads and do not enter the official score.

## Reproduce

Use the Halo image from [run.json](../artifacts/arrowflow/run.json). The first command runs on stock or the submission. The second compares both from this branch with the base commit available locally. The third verifies the saved evidence offline.

```bash
python scripts/benchmarks/reference/compare.py measure qwen3-4b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run qwen3-4b-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 4
python projects/arrowflow/check_run.py
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
