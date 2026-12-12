# Faster packed text preparation for NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16

**Track** `opt-nemotron` · **Category** `data-processing` · **Team lead** @sdivyanshu90

The public branch is **arrowflow-opt-nemotron**. The reference row is `nemotron-3.5-lightning-data-processing-cpu16` for `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.

The candidate batches independent raw documents for native tokenization and checks the first attention-mask value of each nonempty raw-text row in bounded Arrow slices before packing. It preserves document order, token IDs, and the stock rejection policy.

On the official CPU row with 16 pinned CPUs on one H100 host, throughput rose from 4,614.9 to 5,588.2 rows/s. The reference kit reported a 21.09% gain. The stock-versus-stock control scored 1.000. Both arms passed the kit checks. [Official reports and provenance](https://github.com/sdivyanshu90/halo/tree/arrowflow-opt-nemotron/artifacts/transfer-nemotron-h100)

```sh
python scripts/benchmarks/reference/compare.py measure nemotron-3.5-lightning-data-processing-cpu16
```

This branch uses the same implementation as the [ArrowFlow Hugging Face entry](https://github.com/sdivyanshu90/halo/tree/arrowflow-opt-hf). We measured the family tokenizer on its own reference row. Third-party components include White Circle Halo, Hugging Face Datasets, Transformers and Tokenizers, Apache Arrow, FineWeb-Edu and the partner tokenizer.

The [raw text tests](../tests/cpu/data/test_raw_text_batches.py) check token IDs and end markers. They also change a token while keeping the token count fixed and verify that the ordered digest changes.

## Platforms used

Modal provided one H100 host, 16 requested CPU cores and 64 GiB memory. Each comparison used one discarded warm-up and three measured launches per side. The workload runs on the CPUs. [Public writeup](https://huggingface.co/spaces/sdivyanshu90/arrowflow-nemotron-halo).

## Limitations

This result covers the fixed CPU data-processing workload and tokenizer on this host. Training-step speed and trained model quality were outside this benchmark.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
