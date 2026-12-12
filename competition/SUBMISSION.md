# EffectLedger

Team lead @sdivyanshu90. Public branch `effectledger-ft-gemma`. Primary track `ft-gemma`. Partner track `white-circle`. Model ID `google/gemma-3-270m-it`.

After a purchase times out, should a client check status, retry with the same key or escalate? Halo trained a Gemma 3 270M adapter on 96 synthetic demonstrations. Across 36 held-out cases and seeds 73, 193 and 911, exact JSON actions rose from 0/108 to 92/108 on a Modal H100. The adapter chose 54/54 lookups, 14/18 retries and 24/36 escalations correctly. The signed-out RTX PRO 6000 replay scored 0/108 and 90/108.

## Reproduce

Run in Halo 1.3.0. The loader verifies nine files against the original Google revision before use.

```bash
python -m projects.track_pilots.reproduce_recovery eval "$(mktemp -d)/base"
python -m projects.track_pilots.reproduce_recovery eval "$(mktemp -d)/adapter" --adapter sdivyanshu90/effectledger-gemma-270m
```

## Platforms used

White Circle graded 23 distinct actions plus two controls in the first reward study. The resulting GRPO update scored 38/108, compared with 70/108 using the rule reward. The supervised model remains the primary entry.

A separate recovery system used 81 White Circle trajectory grades and wording from OpenRouter. A Modal H100 reproduced 930/944 correct recommendations with 14 incorrect retries. A dispatcher with extra service metadata reached 944/944. A deterministic rule solves the supervised task. These synthetic results do not establish deployment safety.

This work uses White Circle Halo, Google Gemma, the daniel-dona/gemma-3-270m-it snapshot, Transformers and PEFT. Hugging Face hosts the [writeup](https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo), [model](https://huggingface.co/sdivyanshu90/effectledger-gemma-270m) and [data](https://huggingface.co/datasets/sdivyanshu90/effectledger-recovery-data). [Evidence](../projects/track_pilots/evidence)

[Run record](../projects/track_pilots/evidence/anonymous-replay/summary.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
