# EffectLedger

Team lead @sdivyanshu90. Branch `effectledger-ft-gemma`. Primary `ft-gemma`. Partner `white-circle`. Model `google/gemma-4-E4B-it`.

A purchase times out. Check status first if possible. Otherwise, retry with the same key only when the merchant suppresses duplicates and the key remains valid. Escalate in every other case. Exactly at expiry is too late.

White Circle reviewed three possible decisions on each of 27 simulated incidents. We grouped the 81 votes by lookup availability, duplicate protection and validity. The winning choices labeled 2,304 generated incidents. A separate rule evaluated the test answers. Halo 1.3.0 trained rank-16 LoRA with seed 73, batch size four, learning rate 0.00008 and 576 supervised steps.

## Measurement

One RTX PRO 6000 ran both models. Each chose among three actions at the first token that distinguished them. Accuracy rose from 416/576 to 572/576. Across 48 panels varying all three conditions, complete panels rose from 0 to 46. Allowing Markdown fences in independently generated JSON gave 420/576 and 572/576. Removing the client's explicit expiry flag caused 28 risky retries after tuning. The adapter scored 431/432 with new wording, including one risky retry, and 424/432 on support tickets.

## Reproduce

```bash
python -m projects.track_pilots.lease_experiment --gemma4 e4b --steps 576 --train-groups 192 --contrast --expanded --rate 0.00008 --controls --split test --groups 16 --out "$(mktemp -d)" --adapter sdivyanshu90/effectledger-gemma4-e4b --revision 9a3944938bf4e8554ca0ecec3b23a222cf4bf8c0
python -m projects.track_pilots.lease_experiment --gemma4 e4b --steps 576 --train-groups 192 --contrast --expanded --rate 0.00008 --controls --split dev --groups 6 --out "$(mktemp -d)"
python -m projects.track_pilots.lease_report projects/track_pilots/evidence/expiry/test
```

## Platforms used

Hugging Face Jobs ran both models and two offline Halo GRPO controls. Grading by approval rate gave 176/288 correct development actions and grading only the winning action gave 180/288. The supervised adapter got 284/288 after more training. This comparison cannot isolate the training algorithm. Earlier work with Gemma 3, Modal and OpenRouter is [archived](../projects/track_pilots/evidence/whitecircle-repair).

All purchases are simulated. A rule solves the task with structured inputs. Never rely on an earlier clock reading at dispatch.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo) · [Weights](https://huggingface.co/sdivyanshu90/effectledger-gemma4-e4b/tree/9a3944938bf4e8554ca0ecec3b23a222cf4bf8c0) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/effectledger-recovery-data/tree/d6cc3cfff83d009a41c538fd3e4334dc7c01b814) · [Public post](https://x.com/divsha22/status/2130844436636823816) · [Votes](../projects/track_pilots/lease_votes.json) · [Run record](../projects/track_pilots/evidence/expiry/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
