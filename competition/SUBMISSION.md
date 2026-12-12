# Faster packed text preparation for gpt-oss-20b

**Track** `opt-gpt-oss` · **Category** `data-processing` · **Team lead** @sdivyanshu90

The public branch is **arrowflow-opt-gpt-oss**. The reference row is `gpt-oss-20b-data-processing-cpu16` for `openai/gpt-oss-20b`.

The candidate batches independent raw documents for native tokenization and checks the first attention-mask value of each nonempty raw-text row in bounded Arrow slices before packing. It preserves document order, token IDs, and the stock rejection policy.

On the official CPU row with 16 pinned CPUs on one H100 host, throughput rose from 3,935.3 to 4,472.5 rows/s. The reference kit reported a 13.65% gain. The stock-versus-stock control scored 1.000. Both arms passed the kit checks. [Official reports and provenance](https://github.com/sdivyanshu90/halo/tree/arrowflow-opt-gpt-oss/artifacts/transfer-gpt-oss-h100)

```sh
python scripts/benchmarks/reference/compare.py measure gpt-oss-20b-data-processing-cpu16
```

This branch uses the same implementation as the [ArrowFlow Hugging Face entry](https://github.com/sdivyanshu90/halo/tree/arrowflow-opt-hf). We measured the family tokenizer on its own reference row. Third-party components include White Circle Halo, Hugging Face Datasets, Transformers and Tokenizers, Apache Arrow, FineWeb-Edu and the partner tokenizer.

The [raw text tests](../tests/cpu/data/test_raw_text_batches.py) check token IDs and end markers. They also change a token while keeping the token count fixed and verify that the ordered digest changes.

## Platforms used

Modal provided one H100 host, 16 requested CPU cores and 64 GiB memory. Each comparison used one discarded warm-up and three measured launches per side. The workload runs on the CPUs. [Public writeup](https://huggingface.co/spaces/sdivyanshu90/arrowflow-gpt-oss-halo).

## Limitations

This result covers the fixed CPU data-processing workload and tokenizer on this host. Training-step speed and trained model quality were outside this benchmark.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
