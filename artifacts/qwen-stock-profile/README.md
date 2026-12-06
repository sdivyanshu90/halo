# Qwen stock profile, 2026-12-06

One fresh stock CPU XL launch measured 100,000 input rows, 22,199 packed rows and 90,590,358 output tokens. The pinned base, tokenizer digest, input file digest and CPU set match the earlier A/A. End-to-end bake and readback took 65.569 s versus A/A medians of 43.280 and 43.471 s. This single cold launch establishes a stage breakdown for this run only.

| Stage | Elapsed s | Share of total |
| --- | ---: | ---: |
| Load | 4.987 | 7.6% |
| Tokenization map | 50.449 | 76.9% |
| Rejected-row filter | 7.664 | 11.7% |
| Packing | 1.732 | 2.6% |
| Write/readback tail | 0.710 | 1.1% |
| Between recorded operations | 0.027 | 0.0% |

The stock source already passes Arrow slices to the packer. Even eliminating all packing time on this launch could save only 2.6% elapsed. Eliminating the entire filter stage would save at most 11.7%, or 1.132× throughput, before accounting for the required row-validity checks. The A/A kit reported a 13.72% throughput noise margin on the earlier job. Both limits assume other stages are unaffected.

## Worker evidence

On a separate production bake of the first 8,192 rows, 16 tokenization workers made 8,192 native encode_batch calls. Each input document was sent separately. This workload also triggered 32 mixed-structure scans in the Datasets Arrow writer. The worker profiles establish the call path and count. The profiler timed Python calls with process_time and substantially perturbed short calls.

A local control using the exact Datasets 5.0.1 scan on two synthetic 512-by-900 integer-list columns took a median 0.056 s uninstrumented and 3.052 s instrumented across three runs each on Python 3.12.15. Hence the large inclusive time in the worker profile cannot be interpreted as removable wall time. The native encode call includes required tokenizer computation; the cost of calling it separately for each row still requires an uninstrumented ablation.

## Decision

Test one mechanism first: batch valid raw-text documents into bounded tokenizer calls and reconstruct each row in its original order. Compare singleton and batched calls with identical tokenizer threading and input exposure. Hold the writer schema, filters and packing fixed so any gain is attributable. Exercise rejected rows, EOS, truncation, overflow, batch boundaries and error behavior before a timed candidate run. Require exact content and metadata, and measure whole-launch time as well as the bake. Defer packing changes and cross-family claims.

The profiler ran on one 8,192-row prefix and adds significant overhead. No candidate, A/B comparison, memory regression test or GPU training result exists. Job running time was 175 seconds. The account balance decreased by USD 0.066668 between the previous job’s post-run check and this check. A per-job invoice was unavailable.

Worker frame lists, recipe and bake log are in workers.tar.gz. Full row recordings and the launch log are in full/ and their original archive is full.tar.gz. Research runner code and the timer control are in research/profiling/. The official ordered-content SHA-256 is f96a80787a9fa0b95ae2d88fb1ee81558235df3e703c5043fb928f9cd61f4211.
