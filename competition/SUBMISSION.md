# Submission

<!-- One page at most. This file says in words what submission.yaml says in fields, so keep the two in step:
update this file in the same commit as the manifest, and state no number here that the manifest does not hold. -->

## Track

- Track: `ft-hf`
- Model: `Qwen/Qwen3-4B-Instruct-2507`
- Category (optimization tracks): <!-- data-processing | tokenization | sft-step-time | async-rl | weight-sync | other -->
- Reference row (optimization tracks): <!-- the row ID, the same value as extra.reference_row in submission.yaml -->
- Best-use tracks: <!-- modal, baseten, nebius, openrouter, firecrawl, lovable, white-circle, or none -->
- Team lead: @sdivyanshu90
- Branch of the public fork that holds the final code: `work`

## What changed and why

SpecWitness trains Qwen with Halo to predict the expected behavior of a revised requirement on three inputs. A public prepass proposes boundary inputs and supplies arithmetic facts. An independent evaluator checks each proposed witness against the candidate program and a separate reference implementation.

## Result

In development across three seeds, the base model detected 128/288 regressions and falsely accused 108/144 controls. The selected step-216 adapter detected 269/288 and falsely accused 11/144. Across three seeds on the separate held-out benchmark, detection rose from 154/576 (26.7%) to 480/576 (83.3%). False accusations fell from 107/288 (37.2%) to 38/288 (13.2%).

## How to reproduce

```bash
bash specwitness/configs/reproduce-challenge.sh sdivyanshu90/specwitness-halo
```

The matched benchmark ran on one RTX 6000 PRO. The GPU evaluation took 5.7 minutes. Clean replay also regenerates the benchmark and scores the saved predictions locally.

## What it builds on

<!-- Anyone else's published work you reused, with links, or "nothing". The same entries as builds_on. -->

## Limits

The benchmark uses bounded executable inputs. A simple literal-replacement comparator solved the legacy development tasks, while it detected 120/192 regressions and falsely accused 48/96 controls on the held-out set. The adapter still falsely flags some correct implementations.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @sdivyanshu90, 2026-12-05
