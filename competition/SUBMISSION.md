# VisualDelta

Team lead @sdivyanshu90. Track `ft-meta`. Public branch `visualdelta-muse`. Model ID `meta-models/Muse-Glimmer-30B`.

A workflow can keep its approval box while gaining a path around it. VisualDelta sees two diagrams and locates both gaps in the requested one. If the gaps occupy the same lane, the other lane bypasses approval. Code converts the predicted gap locations into that decision. Every layout appears with all four placements, so neither a single pixel nor total ink predicts the route.

Halo 1.3.1 trained rank-16 LoRA on Muse Glimmer 30B for 600 steps using 320 questions and seed 73. In a separate H200 run, three test cohorts gave 108/192 correct decisions for the base and 191/192 for the adapter. Exact gap placement rose from 57/192 to 190/192. The adapter got both views right in 95/96 pairs. Blank images reduced accuracy to 96/192. After a swap, all 192 gap predictions matched the new view.

## Reproduce

```bash
python projects/posttraining/experiment.py muse --suite v2 --split test --steps 600 --train-worlds 160 --worlds 32 --out "$(mktemp -d)" --adapter sdivyanshu90/visualdelta-muse-adapter --adapter-revision 535dad268dc8262e75bc08405e9448483aec7a35
```

Hugging Face Jobs supplied H200 compute. This work uses Meta Muse Glimmer, White Circle Halo, Transformers, PEFT and Pillow. The diagrams follow a fixed topology. A line-continuity check solves this grammar. [Predictions and controls](../projects/posttraining/evidence/muse/v2)

[Writeup](https://huggingface.co/spaces/sdivyanshu90/visualdelta-muse-halo) · [Adapter](https://huggingface.co/sdivyanshu90/visualdelta-muse-adapter/tree/535dad268dc8262e75bc08405e9448483aec7a35) · [Data](https://huggingface.co/datasets/sdivyanshu90/visualdelta-muse-cases/tree/0608ff9e07b244f8659ae65272d4527f78eaa214) · [X post](https://x.com/divsha22/status/2130864378962690086)

[Run record](../projects/posttraining/evidence/muse/v2/run.json)

## Development comparison

Trace directed process maps and verify every predicted path or closed cut. The measurements above describe the published starting point.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
