# CounterProof

Team lead @sdivyanshu90. Branch `counterproof-gpt-oss`. Track `ft-gpt-oss`. Model `openai/gpt-oss-20b`.

A volume rebate can make an invoice cheaper when a buyer adds one unit. We test whether a reader takes the right action when the drop is below, exactly at or above a supplied limit. Each group holds totals fixed and exchanges the two commands in a clause. A model that ignores their order cannot pass all six executions.

GPT-OSS sees the whole clause in each of three questions. It chooses the comparison, the action when true and the action when false. Code computes the totals and applies these predictions. The main run supplies no action markers. Halo 1.3.1 trained rank-32 LoRA with seed 73, learning rate 0.00005, two passes over 2,160 questions, batch size four and 1,080 steps. The runner keeps the pretrained attention sinks active and frozen for both arms. The [earlier operator study](../projects/posttraining/evidence/gpt/v2/run.json) used the default reset policy and is separate.

On one H200 with nine test seeds, correct decisions rose from 371/1,296 to 1181/1,296. Entire groups rose from 1/216 to 177/216. The adapter scored 432/432 on familiar terms, 374/432 on new terms and 375/432 on memos. The literal parser matched all familiar decisions and abstained elsewhere. The adapter still approved 35 cases incorrectly. All errors count.

## Reproduce

```bash
python projects/posttraining/experiment.py gpt --suite routing --steps 1080 --train-worlds 360 --worlds 24 --learning-rate 0.00005 --split audit --out "$(mktemp -d)" --adapter sdivyanshu90/counterproof-gpt-oss-adapter --adapter-revision 64a0736a25f9813f8108c3ff729fdadc162613f0
python projects/posttraining/experiment.py gpt --suite routing --steps 1080 --train-worlds 360 --worlds 24 --learning-rate 0.00005 --split dev --retention --out "$(mktemp -d)"
python projects/posttraining/routing_report.py projects/posttraining/evidence/gpt/routing/audit.json
```

## Limits and platforms

These are generated English clauses with four comparisons, four actions and exactly two branches. The model has no access to payment tools. General checks gave 52/64 for both models. Math fell by one and instruction following rose by one.

Hugging Face Jobs supplied H200 GPUs. The Hub hosts all materials. We used White Circle Halo, OpenAI GPT-OSS, Transformers and PEFT.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/counterproof-gpt-oss-halo) · [Weights](https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter/tree/64a0736a25f9813f8108c3ff729fdadc162613f0) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/counterproof-gpt-oss-cases/tree/345a672abab01476cb2ea0242069238db1df58d1) · [Public post](https://x.com/divsha22/status/2130863153622003757) · [Run record](../projects/posttraining/evidence/gpt/routing/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
