# ArrowFlow Qwen pilot, registered 2026-12-06

The question is whether an avoidable conversion between Python token lists and columnar storage consumes enough elapsed time in a stock packed raw-text bake to warrant a patch. Start with the existing participant base b33183caa566f75af85d7d9d71b53f28ac91bd47 on opt-hf. A source-level allocation alone is insufficient evidence.

## Workload and comparison

Run the stock Qwen data-processing row on one isolated node with at least 16 available CPUs using the Halo image, mounted participant checkout and persistent scratch. Verify the import path, image digest, clean Git state, node, affinity and dependency versions. The row fixes 16 workers, the HF tokenizer, EOS insertion, best-fit-decreasing packing at 4096, and the first 100000 rows of its pinned FineWeb-Edu sample. Use all stock seeds and points. The registry pins both the tokenizer and the input text digest. Wall time includes tokenizer and input load through artifact readback. The primary rate counts input rows per second.

First compare identical Halo code, three cold launches per side, under the official driver. Store every launch and the report, including failed checks. Use independent output and scratch paths for diagnostics. In the image, from the participant checkout, with REF_ROOT set to persistent scratch:

```bash
python scripts/benchmarks/reference/compare.py show qwen3-4b-data-processing-cpu16
python scripts/benchmarks/reference/compare.py run qwen3-4b-data-processing-cpu16 --base b33183caa566f75af85d7d9d71b53f28ac91bd47 --repeats 3
```

Inspect each launch's stage times, elapsed time, CPU seconds, output counts and digests. On a separate diagnostic launch, sample the parent and workers and collect peak memory and I/O. Estimate the removable wall-time fraction p from nonoverlapping critical-path spans, excluding tokenizer computation, required storage and other irreducible work. Do not count summed worker CPU seconds as elapsed seconds. If removing the entire measured cost cannot save 10% of elapsed time, retire this candidate. The ideal speed ratio is 1/(1-p).

## Correctness and expansion

Before modifying a confirmed hot path, freeze independent fixtures for Unicode, empty and invalid fields, exact-length and overlength rows, rejection policy, identical-length packing ties and worker/chunk boundaries. Compare ordered token IDs, masks, packed sequence lengths, all stored columns and dtypes, metadata and collated batch contents. Include a deliberate one-token corruption as a negative control. Use a separate conversational fixture for any shared changes; the official raw-text row cannot establish chat equivalence.

If the profile supports one mechanism, compare baseline, candidate and mechanism-disabled runs. Report absolute times, per-launch rates, medians and the kit's noise assessment. With three observations per side report the observed spread and avoid a precise population interval. Require all checks, savings beyond A/A noise, at least 10% elapsed-time reduction and no material memory regression before a second tokenizer. Freeze candidate and independent workload before that validation. Record deviations here before viewing confirmatory runs.

Budget proposal is one CPU-only A/A job and one diagnostic launch, with at least 20% of any authorized allocation reserved for verification. Individual credits, runner and spend ceiling await confirmation. The local host and Docker each expose six CPUs. The stock guard rejects fewer than 16. No measured baseline, cost estimate from billing, or eligible result is available.

## Candidate comparison amendment, 2026-12-06

Registered during the two development jobs, before either produced a result. The user authorized USD 3 across this round, including the clean rerun. The batch-only candidate groups up to 32 documents per call. A second candidate additionally evaluates rejection on the raw-text producer's binary mask in bounded Arrow slices. That producer emits either an all-ones mask with one bit per token or the single-zero rejection sentinel; an empty mask is invalid. Every row is checked. The profile measured row-at-a-time encoding and column materialization in separate stages. The batch-only job is the mechanism ablation. Both arms of every job use the kit's worker count.

Select using end-to-end development ratios and integrity checks. Freeze the selected source before a clean matched rerun on a machine with a competition-listed GPU, keeping the CPU workload on its 16 pinned CPUs. Evaluate one additional tokenizer if the development pilot clears the threshold. Retain inconclusive results and disclose different hosts. Model weights and decoding play no part in this benchmark.

## Selection record

After the batched-mask pilot cleared the development gate, a second implementation fused validation into token output construction. It underwent the same Qwen comparison, a fresh RTX-host reproduction and the same GPT-OSS tokenizer transfer check. Both transfer tests kept the published FineWeb-Edu input unchanged. They assess tokenizer portability on one corpus. The mask-only control isolates the filter by restoring scalar encoding with the same worker allocation.

On CPU XL, fully fused output rose from 1,700.9 to 1,967.8 documents/s, inside the kit's 19.7% noise band. Its RTX result was stronger, but only the batched-mask implementation cleared the registered development and reproduction gates. We selected it before reviewing the transfer or mask-only results. No other family is entered on this branch.
