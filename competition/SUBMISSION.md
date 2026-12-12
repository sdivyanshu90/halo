# SpecWitness

Team lead @sdivyanshu90. Public branch `work`. Primary track `ft-hf`. Partner tracks OpenRouter and Nebius Token Factory. Model ID `Qwen/Qwen3-4B-Instruct-2507`.

SpecWitness trains Qwen3-4B-Instruct-2507 with Halo to predict revised requirements at three public boundary probes. A deterministic step supplies arithmetic facts. A separate evaluator runs each proposed witness against the candidate program and a reference implementation.

On one RTX 6000 PRO, the base detected 154/576 held-out regressions. The step-216 adapter detected 480/576. False accusations fell from 107/288 to 38/288. Inference seeds 73, 193 and 911 repeated the same 288 tasks. The held-out tasks span 24 synthetic groups with bounded inputs. A literal-replacement comparator detected 120/192 regressions and falsely accused 48/96 controls.

## Reproduce

```bash
bash specwitness/configs/reproduce-challenge.sh sdivyanshu90/specwitness-halo
```

The manifest pins a standalone copy of this runner for the original Halo checkout. The independent replay took 425 seconds including setup.

## Platforms used

OpenRouter served 90 independent reviews from Gemma 3 27B and GPT-OSS 20B. Nebius Token Factory served 45 blind corrections from Qwen3 30B A3B. The rule kept an assertion only when both reviewers accepted it. It selected 20 corrections and raised exact assertions from 24/45 to 33/45. Always applying the correction gave 34/45. This error-enriched sample measures selective repair. We generated all corrections for comparison.

[Audit and replay](../artifacts/partner-audit) · [Writeup](https://huggingface.co/spaces/sdivyanshu90/specwitness-halo) · [Weights](https://huggingface.co/sdivyanshu90/specwitness-halo) · [Data](https://huggingface.co/datasets/sdivyanshu90/specwitness-halo-data)

White Circle Halo, Qwen, Transformers and PEFT supplied the training stack. Codex assisted with implementation and verification.

[Run record](../artifacts/anonymous-replay/run.json)

## Development comparison

Compare a fixed-budget change probe on disjoint business rules. The measurements above describe the published starting point.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
