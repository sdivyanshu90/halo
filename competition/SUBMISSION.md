# ArrowFlow for Gemma 4 26B A4B

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-gemma-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-gemma`

The google/gemma-4-26B-A4B-it preparation row rose from **3,329.4 to 8,128.5 input rows/s** on 16 pinned CPUs (2.4414×). Median launch-to-exit time fell from 46.55 to 28.85 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

Gemma’s map step alone cost 20.33 seconds. The new path brought that down to 6.24. Here the map alone saved more time than the entire stock filter took.

## Implementation

Inside one batch of up to 1,024 documents, split at isolated spaces only for supported byte-pair grammars. Keep spaces on the right. Arrow dictionary encoding groups identical input fragments. The native tokenizer processes the keys and a gather restores order. Each batch starts fresh. Unsupported grammars or too few repeats use whole documents. Testing for repetition can slow unique text.

Apply Halo’s EOS, rejection and truncation rules per document. Token and mask lists share offsets. The length and first mask entry determine validity for raw text. Forked workers inherit the scoped read-only encoder. Spawn and forkserver retain serialization. Custom hooks and incompatible schemas keep the scalar path.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 90,458,604 packed tokens across 22,159 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The GemmaTokenizer screen also matched 4,500 scalar results.

The [prior batch implementation](https://github.com/sdivyanshu90/halo/blob/b11f17431fdc78b68f60f86b755982ccb193dfd4/artifacts/arrowflow/result.json) measured 1.862× separately. A [single-CPU study](../artifacts/arrowflow/piece_study.json) isolates dictionary selection. The same team patch serves seven tracks with separate measurements. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. Commit `9503652dd8c6902db6f282b9e8003f995ea325f5` is a parent of this submission.

## Reproduce

Use the Halo image from [run.json](../artifacts/arrowflow/run.json). The first command runs on stock or the submission. The second compares both from this branch with the base commit available locally. The third verifies the saved evidence offline.

```bash
python scripts/benchmarks/reference/compare.py measure gemma4-26b-a4b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run gemma4-26b-a4b-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 4
python projects/arrowflow/check_run.py
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
