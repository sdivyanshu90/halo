# DataSuture

Team lead @sdivyanshu90. Public branch `datasuture-ft-mistral`. Track `ft-mistral`. Model ID `mistralai/Ministral-3-14B-Instruct-2512-BF16`.

After a data migration, a SQL query can still run while returning the wrong total. DataSuture learns when to repair a query, leave it intact or ask for a missing business rule. An execution oracle verified the 630-row curriculum. Halo trained a LoRA on Mistral Ministral 3 14B Instruct.

On one RTX 6000 PRO, strict action accuracy rose from 0/30 to 22/30 across ten synthetic transfer cases repeated with seeds 73, 193 and 911. When the scorer tolerated formatting differences, both models repaired 10/18 broken queries. The gain came mainly from clean and clarification decisions and output formatting.

## Reproduce

Generate predictions and score both models in the Halo 1.3.0 Blackwell image.

```bash
python -c 'from huggingface_hub import snapshot_download as d; import subprocess,sys,os; p=d("sdivyanshu90/datasuture-mistral-data",repo_type="dataset",token=False,revision="4c7b0313c01f3341c56e0673d2edeff1e391bbec",allow_patterns=["runner/**","evidence/**","evaluation/transfer.jsonl"]); [subprocess.run([sys.executable,p+"/runner/run.py","live"],env={**os.environ,"MODEL":arm},check=True) for arm in ["base","sdivyanshu90/datasuture-ministral-14b"]]'
```

Hugging Face Jobs supplied compute. The Hub hosts the [writeup](https://huggingface.co/spaces/sdivyanshu90/datasuture-mistral), [adapter](https://huggingface.co/sdivyanshu90/datasuture-ministral-14b) and [data](https://huggingface.co/datasets/sdivyanshu90/datasuture-mistral-data). We used the Mistral checkpoint, the Halo Ministral recipe, DuckDB and SQLGlot. The [evaluation report](../datasuture/docs/MINISTRAL_RESULTS.md) describes the synthetic schemas and limitations.

[Run record](../datasuture/evidence/live-replay.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
