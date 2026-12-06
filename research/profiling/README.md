# Stock Qwen diagnostic

The full launch uses the official measure command at the participant base. It retains the resolved config, launch log, complete recording, data hashes and stage wall times. The second launch profiles the production CLI on the first 8,192 input rows, using the same tokenizer, worker count and packing settings. It uses a separate output and cache. The worker profiler records exclusive and inclusive process CPU seconds; its overhead and the smaller workload preclude using those times as full-row performance measurements. Inclusive times can overlap across frames.

To reproduce inside a fresh Halo hopper-1.3.0 image, copy profile_workers.py to /tmp/af-workers.py and execute run.sh with Bash. The script fetches the pinned checkout and asserts the import path. Each archive is exported on stdout immediately after its launch. To recover and verify either bundle, run:

```bash
python3 research/profiling/unpack.py job.log artifacts/qwen-stock-profile full
python3 research/profiling/unpack.py job.log artifacts/qwen-stock-profile workers
```

The archive includes worker frame summaries, configuration, logs and JSON records. Dataset and model files stay on the runner.

`sample_memory.py` records a supplementary process-tree RSS/PSS series during an ordinary single-checkout `compare.py measure`. It takes a label and an absolute checkout path, reads the row ID from `AF_ROW`, and writes its observations beside the unmodified kit records. The separate diagnostic used a stock worktree followed by the selected worktree in the same image. To repeat on a fresh runner, create `/tmp/af-proof`, set `AF_ROW=qwen3-4b-data-processing-cpu16`, then invoke the script once with `base /path/to/stock` and once with `head /path/to/selected`. The sampler reads the processes sequentially and pauses one second between scans. Memory totals are snapshots across processes and sampling alters timing.
