# VisualDelta

Team lead @sdivyanshu90. Branch `visualdelta-muse`. Track `ft-meta`. Model `meta-models/Muse-Glimmer-30B`.

A process owner wants to know whether a required review can be skipped. A correct yes or no can hide a misread arrow. We require a route that avoids the gate, or a set that contains the start, excludes the destination and has no outgoing edge after the gate is removed. The checker uses the source graph only after prediction.

Halo 1.3.1 trained rank-16 LoRA in the vision and language attention layers. The pool contains 768 single connectors. The 744 steps used seed 73, batch size one and learning rate 0.0001. The six evaluation cohorts contain 48 edits, each with two drawings. Thirty-six edits reverse the decision. Twelve preserve it.

On one H200, the base and adapter produced 36/96 and 94/96 valid proofs. Both drawings passed in 8/48 and 47/48 pairs. Decision accuracy was 60/96 and 95/96. Both models use the same blank-band check before graph search. Removing it yields 35/96 and 89/96 valid proofs. Nearest-neighbor retrieval gives 61/96. Blank inputs give 8/96 for each model. A further 48 dark diagrams with three new seeds gave 20 and 43 valid proofs.

The [screenshot reader](../projects/posttraining/evidence/screens/run.json) recovered all 1,680 crops from the original images. Endpoint geometry scored 38/96 and a width rule fitted on training images scored 66/96. On 96 Graphviz exports of 12 new workflows, raw base and tuned models scored 93/96 and 96/96. Endpoint geometry and the base with a blank check were also perfect. Use the simpler reader for these straight, color-coded maps.

## Reproduce

```bash
python projects/posttraining/experiment.py muse --suite flow --steps 744 --train-worlds 768 --worlds 8 --split paired --out "$(mktemp -d)" --adapter sdivyanshu90/visualdelta-muse-adapter --adapter-revision 90e65e079d001e3756c8a4541742e9bcdfaa46dc
python projects/posttraining/experiment.py muse --suite flow --steps 744 --train-worlds 768 --worlds 8 --split dev --out "$(mktemp -d)"
python projects/posttraining/flow_report.py projects/posttraining/evidence/muse/flow/connectors.json
python projects/posttraining/map_score.py projects/posttraining/evidence/screens
```

## Limits and platforms

The same reversed arrow spoiled two proofs on a dark drawing pair. Synthetic two-row diagrams have supplied node centers. Real process maps may require text recognition, node detection or unfamiliar symbols. The small general check went from 55/64 to 57/64 with a one-question decline in math.

Hugging Face Jobs supplied H200 GPUs. Hugging Face hosts the public materials. This project uses White Circle Halo, Meta Muse Glimmer, Transformers, PEFT, Pillow and NumPy. The [original two-lane comparison](../projects/posttraining/evidence/muse/v2/run.json) remains available.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/visualdelta-muse-halo) · [Weights](https://huggingface.co/sdivyanshu90/visualdelta-muse-adapter/tree/90e65e079d001e3756c8a4541742e9bcdfaa46dc) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/visualdelta-muse-cases/tree/cfd47c5dbef1ab3ea3e150d665c07425912bf29c) · [Public post](https://x.com/divsha22/status/2130864378962690086) · [Run record](../projects/posttraining/evidence/muse/flow/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
