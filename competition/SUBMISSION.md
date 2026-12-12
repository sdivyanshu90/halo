# DataSuture

Team lead @sdivyanshu90. Branch `datasuture-ft-mistral`. Track `ft-mistral`. Model `mistralai/Ministral-3-14B-Instruct-2512-BF16`.

A feed starts revising charges. A working SQL report can now count the same charge twice. DataSuture writes a replacement query or asks which business rule is missing. A fixed comparison with the deployed report on two public probes determines whether a change is necessary. The probes contain no target output.

## Evaluation

Our selected model and base Ministral received identical schemas, original queries and contracts. Each generated a response without examples and another with three fixed examples. Use a zero-shot clarification if present and the three-shot answer otherwise. We save both. Decoding was greedy with BF16, SDPA, batch 16 and up to 1,024 new tokens per answer.

For a complete contract the action must match and the proposed SQL must reproduce a Python reference on six unseen SQLite databases. For an incomplete contract the model must name the missing field. Scoring accepts common formatting differences and never repairs a model query.

Across 48 panels on six fresh case seeds the base passed **103/288** and the adapter **287/288**. Correct repairs changed from 81 to 191 of 192, unchanged reports from 22 to 48 of 48 and clarifications from 0 to 48 of 48. Entire panels changed from 0 to 47 of 48. The adapter proposed 0 unwanted repairs. The [results](../artifacts/migrations/release/scores.json) include both single-prompt settings. A separate 72-case replication gave 16 → 72. General checks gave 61/64 and 60/64.

## Reproduction

Halo 1.3.0 on one RTX PRO 6000 trained rank-16 LoRA for 576 steps with seed 73 and batch four over 2,304 generated conversations. Our earlier audit cases informed model selection. The release cases use other domains and wording. The clean evaluation reproduced all eleven files.

```bash
python -m datasuture.migration_run --train-groups 384 --steps 576 --rate 0.000085 --mixed --propose --varied --enriched --split release --groups 8 --examples --guarded --limit 1024 --out "$(mktemp -d)" --adapter sdivyanshu90/datasuture-ministral-14b --revision b0d77e9ca0c979d68f665310e7872f1a2af68e74
python -m datasuture.migration_run --train-groups 384 --steps 576 --rate 0.000085 --mixed --propose --varied --enriched --split dev --groups 4 --retention --out "$(mktemp -d)"
python -m datasuture.migration_audit artifacts/migrations/release --split release --groups 8 --mixed --propose
```

This is a controlled accounting task with five rules. The ledgers test behaviors without proving general equivalence. Generated SQL needs review before use.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/datasuture-mistral) · [Weights](https://huggingface.co/sdivyanshu90/datasuture-ministral-14b/tree/b0d77e9ca0c979d68f665310e7872f1a2af68e74) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/datasuture-mistral-data/tree/6d636f669a033c0792eb81703b089920ab2da24b) · [Public post](https://x.com/divsha22/status/2129510367516844510) · [Run data](../artifacts/migrations/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
