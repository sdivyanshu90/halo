# LoopTutor

Team lead @sdivyanshu90. Track `ft-inkling`. Public branch `looptutor-inkling`. Model ID `thinkingmachines/Inkling-2-Mini`.

When an input changes, a cap can keep its dependent values fixed. LoopTutor trains Thinking Machines Inkling 2 Mini to select the smallest correct patch. Each group has a no-change control and the same edit under two caps. All questions offer the same four types of answer.

Halo 1.3.1 trained rank-8 LoRA for 270 steps on 360 examples with seed 73. One H200 compared the base, the original adapter and the revision across three new cohorts. They got 80/288, 218/288 and 275/288 questions right. On propagated edits the scores were 49/96, 40/96 and 87/96. The revision answered all three questions correctly in 83/96 groups.

## Reproduce

```bash
python projects/posttraining/experiment.py inkling --suite v2 --split test --steps 270 --train-worlds 120 --worlds 32 --out "$(mktemp -d)" --adapter sdivyanshu90/looptutor-inkling-adapter --adapter-revision 290992b0cd2aba5a4ee1847cf1f8c556b218f604
```

Hugging Face Jobs supplied H200 compute. We used White Circle Halo, Inkling 2 Mini, Transformers and PEFT. The tasks use a fixed three-node computation and four choices. Larger graphs and free-form patches remain untested. [Predictions and controls](../projects/posttraining/evidence/inkling/v2)

[Writeup](https://huggingface.co/spaces/sdivyanshu90/looptutor-inkling-halo) · [Adapter](https://huggingface.co/sdivyanshu90/looptutor-inkling-adapter/tree/290992b0cd2aba5a4ee1847cf1f8c556b218f604) · [Data](https://huggingface.co/datasets/sdivyanshu90/looptutor-inkling-cases/tree/0859fae891ed50fea2830336a96cfb0e0717aba4) · [X post](https://x.com/divsha22/status/2130864044961833332)

[Run record](../projects/posttraining/evidence/inkling/v2/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
