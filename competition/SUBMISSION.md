# ArrowFlow for Mistral Small 4

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-mistral-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-mistral`

The mistralai/Mistral-Small-4-119B-2603 preparation row rose from **4,355.4 to 9,274.3 input rows/s** on 16 pinned CPUs (2.1294×). Median launch-to-exit time fell from 38.30 to 26.00 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

After filtering fell to 0.41 seconds, Mistral’s map still cost 6.68. Worker setup and encoding remain the largest opportunity on this reference row.

## Implementation

Inside one batch of up to 1,024 documents, split at isolated spaces only for supported byte-pair grammars. Keep spaces on the right. Arrow dictionary encoding groups identical input fragments. The native tokenizer processes the keys and a gather restores order. Each batch starts fresh. Unsupported grammars or too few repeats use whole documents. Testing for repetition can slow unique text.

Apply Halo’s EOS, rejection and truncation rules per document. Token and mask lists share offsets. The length and first mask entry determine validity for raw text. Forked workers inherit the scoped read-only encoder. Spawn and forkserver retain serialization. Custom hooks and incompatible schemas keep the scalar path.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 91,192,682 packed tokens across 22,345 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The TokenizersBackend screen also matched 16,212 scalar results.

The [prior batch implementation](https://github.com/sdivyanshu90/halo/blob/4de36ed3d44efef3921bde13c9e4ce4d15f58a9f/artifacts/arrowflow/result.json) measured 1.543× separately. A [single-CPU study](../artifacts/arrowflow/piece_study.json) isolates dictionary selection. The same team patch serves seven tracks with separate measurements. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. Commit `9503652dd8c6902db6f282b9e8003f995ea325f5` is a parent of this submission.

## Reproduce

Use the Halo image from [run.json](../artifacts/arrowflow/run.json). The first command runs on stock or the submission. The second compares both from this branch with the base commit available locally. The third verifies the saved evidence offline.

```bash
python scripts/benchmarks/reference/compare.py measure mistral-small-4-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run mistral-small-4-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 4
python projects/arrowflow/check_run.py
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
