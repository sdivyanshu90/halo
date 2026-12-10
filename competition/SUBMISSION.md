# VisualDelta

Team lead: @sdivyanshu90. Track: ft-meta. Model: meta-models/Muse-Glimmer-30B.

Inspect two versions of a workflow and identify the bypass status in each image. A bypass permits a path from Start to End around a named gate. Two queries present the same pair of rendered images and ask about the first and second diagrams, respectively. Answering both determines whether the gate changed. Direction, location, gate names and bypass routing vary.

On an NVIDIA H200, correct answers increased from 57/96 to 96/96. The independent checkpoint reload reproduced every single prediction. The image generator uses three nodes and one possible bypass. The task measures paired binary classification within this visual grammar. Independently drawn diagrams and larger graphs remain untested.

[Public writeup](https://huggingface.co/spaces/sdivyanshu90/visualdelta-muse-halo) · [Public model](https://huggingface.co/sdivyanshu90/visualdelta-muse-adapter/tree/1d81dc87102ae843dbca24af6b235013eb84dcb2) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/visualdelta-muse-cases)

## Reproduce

```bash
python projects/posttraining/experiment.py muse --out "$(mktemp -d)" --steps 300 --adapter sdivyanshu90/visualdelta-muse-adapter --adapter-revision 1d81dc87102ae843dbca24af6b235013eb84dcb2
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
