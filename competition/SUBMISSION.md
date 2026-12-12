# ArrowFlow for Muse Glimmer 30B

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-meta-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-meta`

The meta-models/Muse-Glimmer-30B preparation row rose from **3,936.0 to 6,027.9 input rows/s** on 16 pinned CPUs (1.5315×). Median launch-to-exit time fell from 41.40 to 32.50 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

Muse Glimmer packed 88,599,483 tokens into 21,713 examples. One changed token boundary could shift later batches. We checked both the input IDs and the document lengths across all ten launches.

## Implementation

Within eligible native HF text maps, encode up to 32 independent documents together without computing character offsets. Preserve the existing EOS, rejection and truncation rules. Build int32 ID and int8 mask lists over shared Arrow offsets. A raw row is all live or a rejection sentinel, so the first mask entry suffices after checking length. Custom tokenizers and incompatible schemas keep the scalar path.

On fork, pass the scoped read-only callable by inheritance instead of repeatedly copying an encoder into its own workers. Spawn and forkserver retain serialization. The original map identity determines the fingerprint. There is no prepared-output reuse between launches.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 88,599,483 packed tokens across 21,713 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The TokenizersBackend screen also matched 1,716 scalar results.

The same team patch serves seven model tracks. Each has a separate official measurement. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. The implementation commit `27a6b5108cc16ba5af37e15336c674c4ff9bb7ff` is a parent of this submission.

## Reproduce

Use the Halo image from [run.json](../artifacts/arrowflow/run.json). The first command runs on stock or the submission. The second compares both from this branch with the base commit available locally. The third verifies the saved evidence offline.

```bash
python scripts/benchmarks/reference/compare.py measure muse-glimmer-30b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run muse-glimmer-30b-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 4
python projects/arrowflow/check_run.py
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
