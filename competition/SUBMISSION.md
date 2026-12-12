# ArrowFlow for Qwen3 4B

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-hf`

The Qwen/Qwen3-4B-Instruct-2507 preparation row rose from **3,551.4 to 8,773.6 input rows/s** on 16 pinned CPUs (2.4704×). Median launch-to-exit time fell from 43.15 to 26.45 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

How much time goes into filtering documents we already encoded? Qwen’s filter took 4.46 seconds on its own. Checking Arrow offsets and the first mask entry brought that median down to 0.41 seconds.

## Implementation

Inside one batch of up to 1,024 documents, split at isolated spaces only for supported byte-pair grammars. Keep spaces on the right. Arrow dictionary encoding groups identical input fragments. The native tokenizer processes the keys and a gather restores order. Each batch starts fresh. Unsupported grammars or too few repeats use whole documents. Testing for repetition can slow unique text.

Apply Halo’s EOS, rejection and truncation rules per document. Token and mask lists share offsets. The length and first mask entry determine validity for raw text. Forked workers inherit the scoped read-only encoder. Spawn and forkserver retain serialization. Custom hooks and incompatible schemas keep the scalar path.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 90,590,358 packed tokens across 22,199 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The Qwen2Tokenizer screen also matched 4,524 scalar results.

The [prior batch implementation](https://github.com/sdivyanshu90/halo/blob/2fc31106709441b889e9c5376c4d785db9292322/artifacts/arrowflow/result.json) measured 1.741× separately. A [single-CPU study](../artifacts/arrowflow/piece_study.json) isolates dictionary selection. The same team patch serves seven tracks with separate measurements. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. Commit `9503652dd8c6902db6f282b9e8003f995ea325f5` is a parent of this submission.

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
