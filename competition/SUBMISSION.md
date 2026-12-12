# LoopTutor

Team lead @sdivyanshu90. Branch `looptutor-inkling`. Track `ft-inkling`. Model `thinkingmachines/Inkling-2-Mini`.

An inventory sheet caps allocated stock. If demand increases, pending stock can change even while the allocation stays put. The model reads five formulas and a stored state. We query each cell for a new digit or X to leave it alone. We apply all six responses with no corrections. Any wrong, extra or missing write fails the sheet.

## Measurement

The comparison excludes 1,137 numeric states from training, development and two diagnostics. It draws 96 new groups of three sheets, half with unseen formula orders. A group combines a no-op, a tight cap and a higher cap. Held-out seeds produce 384 distinct states. Training and evaluation have separate variable names.

The base matched 76/288 minimal patches and the adapter matched 272/288. Complete groups rose from 0/96 to 82/96. The adapter passed 140/144 sheets with standard formula order and 132/144 with new orders. Rewriting every field on a change would produce correct final values everywhere but match only 110/288 minimal patches.

## Reproduce

Halo 1.3.1 trained rank-16 LoRA on one H200 using seed 73, 3,888 training questions, batch size two, learning rate 0.00018 and 1,944 steps. The first command evaluates the public checkpoint. The second trains a new one. The third independently checks saved predictions on CPU.

```bash
python projects/posttraining/experiment.py inkling --suite slots --steps 1944 --train-worlds 216 --mixed-order --split disjoint --worlds 16 --out "$(mktemp -d)" --adapter sdivyanshu90/looptutor-inkling-adapter --adapter-revision c2ffbcd6676e3850778f887b03a76c60873ca557
python projects/posttraining/experiment.py inkling --suite slots --steps 1944 --train-worlds 216 --mixed-order --split dev --worlds 8 --retention --out "$(mktemp -d)"
python projects/posttraining/slot_report.py projects/posttraining/evidence/inkling/inventory/test.json
```

## Limits and platforms

This is a synthetic six-field graph with single-digit values. The formula interpreter scores 288/288 and remains the right tool when a structured graph is available. A small general screen dropped from 57/64 to 56/64. The [earlier three-field selection task](../projects/posttraining/evidence/inkling/v2/run.json) is separate.

Hugging Face Jobs provided H200 GPUs and the Hub hosts all materials. We used White Circle Halo, Thinking Machines Inkling 2 Mini, Transformers and PEFT.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/looptutor-inkling-halo) · [Weights](https://huggingface.co/sdivyanshu90/looptutor-inkling-adapter/tree/c2ffbcd6676e3850778f887b03a76c60873ca557) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/looptutor-inkling-cases/tree/61f49cdf6c287c9cb210acb4172b2bc235cf343e) · [Public post](https://x.com/divsha22/status/2130864044961833332) · [Run record](../projects/posttraining/evidence/inkling/inventory/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
