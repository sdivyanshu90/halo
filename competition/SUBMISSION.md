# LoopTutor

Team lead: @sdivyanshu90. Track: ft-inkling. Model: thinkingmachines/Inkling-2-Mini.

Choose the minimal set of changed values after editing the source of a capped dependency graph. The exact patch includes the edited source when it changes and all downstream values that changed. The 48 histories each have one control and one edit. Node names, unit prices, and cap values vary. The presented choices include plausible superfluous and missing updates.

On an NVIDIA H200, correct answers increased from 43/96 to 92/96. The independent checkpoint reload reproduced every single prediction. This is four-way selection on synthetic three-node graphs. It does not measure free-form patch generation or larger dependency graphs.

[Public writeup](https://huggingface.co/spaces/sdivyanshu90/looptutor-inkling-halo) · [Public model](https://huggingface.co/sdivyanshu90/looptutor-inkling-adapter/tree/7d98ed31b2198b8884669efde83a792360e574d5) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/looptutor-inkling-cases)

## Reproduce

```bash
python projects/posttraining/experiment.py inkling --out "$(mktemp -d)" --steps 80 --adapter sdivyanshu90/looptutor-inkling-adapter --adapter-revision 7d98ed31b2198b8884669efde83a792360e574d5
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
