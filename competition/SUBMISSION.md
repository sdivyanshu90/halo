# ArrowFlow for Muse Glimmer 30B

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-meta-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-meta`

The meta-models/Muse-Glimmer-30B preparation row rose from **3,946.0 to 8,200.1 input rows/s** on 16 pinned CPUs (2.0781×). Median launch-to-exit time fell from 41.00 to 28.10 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

Muse Glimmer packed 88,599,483 tokens into 21,713 examples. One changed token boundary could shift later batches. We checked both the input IDs and the document lengths across all ten launches.

## Implementation

Inside one batch of up to 1,024 documents, split at isolated spaces only for supported byte-pair grammars. Keep spaces on the right. Arrow dictionary encoding groups identical input fragments. The native tokenizer processes the keys and a gather restores order. Each batch starts fresh. Unsupported grammars or too few repeats use whole documents. Testing for repetition can slow unique text.

Apply Halo’s EOS, rejection and truncation rules per document. Token and mask lists share offsets. The length and first mask entry determine validity for raw text. Forked workers inherit the scoped read-only encoder. Spawn and forkserver retain serialization. Custom hooks and incompatible schemas keep the scalar path.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 88,599,483 packed tokens across 21,713 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The TokenizersBackend screen also matched 28,788 scalar results.

The [prior batch implementation](https://github.com/sdivyanshu90/halo/blob/e64d4a6915a046ce1095ae61dd3c4c6b0b18b0b0/artifacts/arrowflow/result.json) measured 1.531× separately. A [single-CPU study](../artifacts/arrowflow/piece_study.json) isolates dictionary selection. The same team patch serves seven tracks with separate measurements. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. Commit `9503652dd8c6902db6f282b9e8003f995ea325f5` is a parent of this submission.

## Reproduce

Use the Halo image from [run.json](../artifacts/arrowflow/run.json). The first command runs on stock or the submission. The second compares both from this branch with the base commit available locally. The third verifies the saved evidence offline.

```bash
python scripts/benchmarks/reference/compare.py measure muse-glimmer-30b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run muse-glimmer-30b-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 4
python projects/arrowflow/check_run.py
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
