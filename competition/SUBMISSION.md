# CounterProof

Team lead @sdivyanshu90. Track `ft-gpt-oss`. Public branch `counterproof-gpt-oss`. Model ID `openai/gpt-oss-20b`.

A quantity discount can make an invoice total fall. Does that drop violate a written bound? Each group crosses two executions with two complementary rules. Every execution and every clause occurs with both decisions. GPT-OSS selects a comparison operator, then the verifier applies it to the observed drop and limit.

Halo 1.3.1 trained rank-8 LoRA on 576 examples for 720 steps with seed 73. On one H200 across three cohorts, correct decisions rose from 219/432 to 406/432. Correct operators rose from 110/432 to 372/432. Complete groups rose from 1/108 to 84/108. Floor and ceiling wording accounted for 25 of the 26 errors.

The main task uses 12 new clause templates with familiar phrases. Performance fell to 225/432 on a separate wording test. A follow-up used a fixed format with opposite actions. Both models scored 297/576 on full sentences. Extracting the action in code and asking the model for the numeric condition gave 278/576 for the base and 562/576 for the adapter.

## Reproduce

```bash
python projects/posttraining/experiment.py gpt --suite v2 --split test --steps 720 --train-worlds 144 --worlds 36 --out "$(mktemp -d)" --adapter sdivyanshu90/counterproof-gpt-oss-adapter --adapter-revision dd6f924c8e9bd3e57dc483d9ab454acd7cfc3afc
```

[Predictions and controls](../projects/posttraining/evidence/gpt/v2) can also be checked offline with `python projects/posttraining/audit_invoices.py`. Hugging Face Jobs supplied H200 compute. This work uses OpenAI GPT-OSS, White Circle Halo, Transformers and PEFT. The invoice traces are synthetic. Open-ended violations and general contracts remain outside the test.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/counterproof-gpt-oss-halo) · [Adapter](https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter/tree/dd6f924c8e9bd3e57dc483d9ab454acd7cfc3afc) · [Data](https://huggingface.co/datasets/sdivyanshu90/counterproof-gpt-oss-cases/tree/0197ccae69bdd7938c69f7f1803ca6198c607fc3) · [X post](https://x.com/divsha22/status/2130863153622003757)

[Run record](../projects/posttraining/evidence/gpt/v2/run.json)

## Development comparison

Test invoice routing under matched action reversals and boundary changes. The measurements above describe the published starting point.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
