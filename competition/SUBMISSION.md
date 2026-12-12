# Rewind

Team lead @sdivyanshu90. Track `ft-nemotron`. Public branch `rewind-ft-nemotron`. Model ID `nvidia/OpenReasoning-Nemotron-1.5B`.

A price correction may take effect before the buyer knows about it. Rewind asks NVIDIA OpenReasoning-Nemotron-1.5B whether each notice applies on the target date and had appeared by the cutoff. The model sees ISO dates and signed day differences. Code ranks the admitted notices by publication time and abstains when none qualify.

Halo 1.3.0 trained a rank-8 LoRA on 768 distinct prompts for 288 steps with seed 73. Training and evaluation share no prompts or signed offset triples. On one RTX PRO 6000 the base and adapter used identical NF4 settings across three test cohorts. Exact selection rose from 120/384 to 383/384. The base answered both queries correctly in 0/192 histories and the adapter in 191/192. Ignoring publication gave 336/384. The adapter missed a notice on its closing date in group 19015.

## Reproduce

Run from the Halo checkout to score both arms on the same questions.

```bash
python projects/rewind/reproduce.py eval --out "$(mktemp -d)" --adapter-revision 7bd283b0414f6d8c853289d2a188957889da9059
```

The manifest also gives a standalone command for an unmodified checkout. [Per-query results](../projects/rewind/evidence/v2) include both controls. A deterministic calendar rule solves the synthetic cases exactly. The original normalized pilot reused test prompts and has separate evidence.

Hugging Face Jobs ran training and evaluation. This work builds on White Circle Halo, the NVIDIA Qwen2.5 derivative, Transformers, PEFT and bitsandbytes.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/rewind-nemotron-halo) · [Adapter](https://huggingface.co/sdivyanshu90/rewind-openreasoning-nemotron-1.5b/tree/7bd283b0414f6d8c853289d2a188957889da9059) · [Data](https://huggingface.co/datasets/sdivyanshu90/rewind-temporal-notices/tree/063c577271877080d6574f0e33bf4a4d9efd0983) · [X post](https://x.com/divsha22/status/2130863524893360511)

[Run record](../projects/rewind/evidence/v2/run.json)

## Development comparison

Train Lightning to distinguish publication, validity and draft dates. The measurements above describe the published starting point.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
