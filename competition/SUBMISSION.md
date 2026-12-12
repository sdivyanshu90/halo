# ArrowFlow for GPT-OSS 20B

[Interactive results](https://huggingface.co/spaces/sdivyanshu90/arrowflow-gpt-oss-halo) · [Benchmark evidence](../artifacts/arrowflow) · Branch `arrowflow-opt-gpt-oss`

The openai/gpt-oss-20b preparation row rose from **3,826.6 to 6,014.0 input rows/s** on 16 pinned CPUs (1.5716×). Median launch-to-exit time fell from 42.20 to 32.55 seconds. This measures offline preparation. Training throughput and model quality are outside the test.

GPT-OSS uses a tokenizer with EOS ID 200,002. We checked that even a one-token cap preserves Halo’s terminator rule. In the reference run each arm produced 21,652 packed rows.

## Implementation

Within eligible native HF text maps, encode up to 32 independent documents together without computing character offsets. Preserve the existing EOS, rejection and truncation rules. Build int32 ID and int8 mask lists over shared Arrow offsets. A raw row is all live or a rejection sentinel, so the first mask entry suffices after checking length. Custom tokenizers and incompatible schemas keep the scalar path.

On fork, pass the scoped read-only callable by inheritance instead of repeatedly copying an encoder into its own workers. Spawn and forkserver retain serialization. The original map identity determines the fingerprint. There is no prepared-output reuse between launches.

## Evidence

One stock and one candidate warm-up preceded four interleaved measured launches per side. The pinned 100,000-row FineWeb-Edu sample yielded 88,351,955 packed tokens across 21,652 rows. All ten launches matched in content and batch digests. Two independent standalone runs matched those batch digests. The TokenizersBackend screen also matched 1,548 scalar results.

The same team patch serves seven model tracks. Each has a separate official measurement. We reuse Halo’s coordination and packing, HF Datasets and Tokenizers, NumPy and Arrow. The implementation commit `27a6b5108cc16ba5af37e15336c674c4ff9bb7ff` is a parent of this submission.

## Reproduce

Use the Halo image from [run.json](../artifacts/arrowflow/run.json). The first command runs on stock or the submission. The second compares both from this branch with the base commit available locally. The third verifies the saved evidence offline.

```bash
python scripts/benchmarks/reference/compare.py measure gpt-oss-20b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run gpt-oss-20b-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 4
python projects/arrowflow/check_run.py
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
