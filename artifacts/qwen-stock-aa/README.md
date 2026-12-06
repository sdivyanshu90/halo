# Qwen stock A/A benchmark, December 6, 2026

Both arms ran the identical Halo base on one Hugging Face CPU XL job. Each cold launch baked the 100,000-row pinned FineWeb-Edu sample using 16 workers. Two warm-ups were discarded. The table is generated from the official result JSON.

| Arm | Repeat | Rows/s | Bake and readback (s) | Launch to exit (s) |
| --- | ---: | ---: | ---: | ---: |
| base | 1 | 2092.3 | 47.794 | 66.2 |
| base | 2 | 2310.5 | 43.280 | 61.3 |
| base | 3 | 2398.8 | 41.687 | 59.0 |
| head | 1 | 2240.7 | 44.629 | 63.5 |
| head | 2 | 2300.4 | 43.471 | 61.3 |
| head | 3 | 2370.3 | 42.188 | 60.7 |

The raw median rates were 2310.5 and 2300.4 rows/s. Whole-launch medians were 61.3 and 61.3 seconds. The official noise margin was 13.72% and the judged speed ratio was 1.000. Inputs, ordered batch digests, cold launches and whole-launch checks all passed. The digest columns were input_ids and seq_lengths.

The driver took 558.4 s. The provider reports 582 s of running time and one attempt. Account credits decreased by USD 0.16667 between balance checks. This account-level change is consistent with ten billed minutes at USD 1/hour. A per-job invoice was unavailable. The highest observed job memory sample was 13.06 GiB over 25 samples collected partway through the run. This is a lower bound on peak job memory and does not measure process RSS.

The archived result contains per-repeat elapsed time, CPU seconds and throughput. The wrapper exported the aggregate and console log. Per-launch stage spans and detailed worker profiles stayed on ephemeral storage. The addressable fraction and its Amdahl bound remain unknown. No training step or candidate implementation ran.

Decision: proceed to a separate stock profile before editing Halo. Retain each launch recording, configuration and log on durable storage or export them from the runner. Measure tokenize, filter, pack and write/readback spans, then identify the removable portion of any dominant stage. For later A/B evaluation, use the kit’s noise assessment for that run. A 10% time reduction would be an 11.1% throughput gain and could still fall within this pilot’s observed variability.

The submission manifest remains a pilot registration. The result block in the job log describes the stock control only.
