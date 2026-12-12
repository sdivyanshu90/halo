# SpecWitness

Team lead: @sdivyanshu90. Public branch `work`. Track `ft-hf`. Model `Qwen/Qwen3-4B-Instruct-2507`. Also entered for Nebius Token Factory and OpenRouter.

A correct change on one reading of a business rule can be a bug on another. We hold the candidate code fixed, vary two clauses independently, and ask Qwen to name the expected outcomes on three public requests. A restricted interpreter runs the candidate. A separate evaluator checks every report and enumerates 108 valid inputs to identify the broken programs.

## Results

Each of 216 panels has four policies, one matching the program. Correct code must receive no reports. Broken code needs at least one true report and no false ones. Malformed answers fail. On nine fresh case seeds, clean verdicts rose from 296 to 851 out of 864 and false accusations fell from 163 to four out of 216. The adapter got all three expectations right in 847 cases. It handled every policy in 206 panels, up from six. On four additional handoff notices it scored 246/288, up from 62.

We chose the recipe without comparison hints after the first 864-case study. The reported confirmation uses new seeds. Both arms still receive arithmetic totals. Our three probes missed 72 of 288 deleted exceptions. An extra singleton request caught all 72. A sentence lookup matched that gain. Neither caught reversed comparisons. On [three more seeds](../artifacts/contracts/coverage/reserved/scores.json), checking both sides in three orders caught 276/288 reversals and 275/288 one-sided defects. False alarms on the original programs stayed at 3/72.

## Reproduce

From the repository root in the official Halo 1.3.0 Blackwell image, on one RTX PRO 6000.

```bash
python -m specwitness.dispatch --steps 576 --train-groups 576 --rate 0.00010 --varied --split confirm --groups 24 --out "$(mktemp -d)" --adapter sdivyanshu90/specwitness-halo --revision 619dbdbfbcf807bdbdb533349c9502f4dd3bd1ed
python -m specwitness.panel_check artifacts/contracts/confirm
python -m specwitness.coverage_check artifacts/contracts/coverage/reserved --reserved
python -m specwitness.check_review
```

Halo trained rank-16 LoRA for 576 steps on 2,304 policies. The manifest includes training and standalone evaluation commands. [Predictions and run record](../artifacts/contracts/run.json) · [Controls](../artifacts/contracts/controls.json) · [Partner comparisons](../artifacts/contracts/review.json)

## Platforms used

Hugging Face Jobs supplied training and evaluation. For an earlier adapter, Nebius Token Factory returned 45 blind Qwen3 30B A3B corrections and OpenRouter supplied 90 GPT-OSS 20B and Gemma 3 27B reviews. Requiring both reviews to keep an assertion raised exact predictions from 24/45 to 33/45. The error-enriched sample cannot estimate production accuracy. The writeup includes usage, routing alternatives and all saved decisions.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/specwitness-halo) · [Weights](https://huggingface.co/sdivyanshu90/specwitness-halo/tree/619dbdbfbcf807bdbdb533349c9502f4dd3bd1ed) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/specwitness-halo-data/tree/6d4ca0dc8ca249558c77a31f46e32d4bedcb6837) · [Public post](https://x.com/divsha22/status/2129466174228611461)

White Circle Halo, Qwen, Transformers and PEFT supplied the stack. Codex helped implement and test it.

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
