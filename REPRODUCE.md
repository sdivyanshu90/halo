# Reproduce ArrowFlow

The primary workload is `qwen3-4b-data-processing-cpu16`. It fetches tokenizer files and a pinned text sample. It does not require model weights. The full comparison must run on one node with at least 16 usable CPUs. Use the participant checkout in the official Halo image, with an empty persistent scratch directory and sufficient disk for both arms. Verify the working directory and import path first.

```bash
git rev-parse HEAD
python -c 'import halo; print(halo.__file__)'
python scripts/benchmarks/reference/compare.py show qwen3-4b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run qwen3-4b-data-processing-cpu16 \
  --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 3 \
  --root /scratch/arrowflow-qwen --out /scratch/arrowflow-report
python scripts/benchmarks/reference/compare.py report /scratch/arrowflow-report
```

For the organizer’s one-command reproduction on a single checkout, run `python scripts/benchmarks/reference/compare.py measure qwen3-4b-data-processing-cpu16` with `REF_ROOT` pointing to scratch. The driver checks the input sample and tokenizer, pins the workers and emits a digest of the ordered output. See the manifest for hardware and cold-run time. The checkout used for measurement must be on the Python import path inside the image; the image also ships a copy of Halo.

## Assets

- [Qwen3-4B-Instruct-2507 tokenizer](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554), Apache-2.0.
- [GPT-OSS transfer tokenizer](https://huggingface.co/openai/gpt-oss-20b/tree/6cee5e81ee83917806bbde320786a8fb61efebee). The supporting comparison uses only tokenizer assets from this revision.
- [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/tree/87f09149ef4734204d70ed1d046ddc9ca3f2b8f9), ODC-By 1.0, subject also to Common Crawl terms. The row uses the first 100,000 documents of `sample/10BT/000_00000.parquet`, subset `sample-10BT`, split `train`.
- [Halo participant base](https://github.com/whitecircle/halo/tree/b33183caa566f75af85d7d9d71b53f28ac91bd47). Its reference kit, row registry, configs and data builder are unchanged. See Halo’s LICENSE and supplemental terms.
- Hugging Face Transformers, Tokenizers and Datasets, Apache Arrow and TRL provide the existing encoding, storage, dataset mapping and packing runtime. The immutable result records the versions used for each measurement.

## Correctness

Inside the image run:

```bash
ruff check halo/data/pipeline/text_rows.py halo/data/preprocessed/tokenization.py tests/cpu/data/test_raw_text_batches.py
python -m pytest -m cpu tests/cpu/data/test_raw_text_batches.py tests/cpu/data/test_rejection_sentinels.py
python -m pytest -m cpu tests/cpu/conventions
```

The differential tests exercise Unicode, empty and rejected documents, EOS/truncation boundaries, variable lengths and worker splits. The integration test compares the row features, token IDs, masks, packed sequence lengths and tensors emitted by the training collator against the scalar map. The official row separately compares every ordered digest block and checks equivalent work and whole-launch timing. The profiling scripts are supplementary and run outside all scored comparisons.

## Experimental variants

The production modules in the release match `6ae81330`, the checkout measured in the clean Qwen reproduction and the GPT-OSS transfer job. The release adds test coverage and publication material. Verify the production paths with `git diff 6ae81330 HEAD -- halo/data`. The reference result names the measured commit and the kit independently hashes the reference files on both sides.

To repeat the transfer check, substitute `gpt-oss-20b-data-processing-cpu16` in the full comparison command and choose fresh output and scratch paths. For a mechanism ablation, start at `6ae81330` and apply `artifacts/qwen-mask-only/ablation.patch` in a separate checkout. Commit that change before running the reference driver. The fully fused variant is available at `06b54d81`. Its additional literal-oracle test is at `00abe422`.

Run `python paper/generate.py` and compile `paper/main.tex` to reproduce the figures and preprint. The test suite artifacts distinguish dependencies absent from an image cache from executed tests.
