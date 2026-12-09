# Submission

<!-- One page at most. This file says in words what submission.yaml says in fields, so keep the two in step:
update this file in the same commit as the manifest, and state no number here that the manifest does not hold. -->

## Track

- Track: `ft-hf`
- Model: `Qwen/Qwen3-4B-Instruct-2507`
- Category (optimization tracks): <!-- data-processing | tokenization | sft-step-time | async-rl | weight-sync | other -->
- Reference row (optimization tracks): <!-- the row ID, the same value as extra.reference_row in submission.yaml -->
- Best-use tracks: OpenRouter and Nebius Token Factory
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

## Platforms used

On 45 assertions from 24 held-out task groups, two OpenRouter reviewers and a Nebius repair model raised exact assertions from 24 to 33. Applying the Nebius model on every case yielded 34. Both reviewers had to accept to keep an assertion. Otherwise the rule routed it to the independently generated correction. All 45 corrections were generated for comparison. Replay selected 20 of them, correcting nine original errors with zero exact assertions lost. OpenRouter served Gemma 3 27B and GPT-OSS 20B as independent reviewers (90 requests, $0.001899389 total reported). Nebius Token Factory served Qwen3 30B A3B for blind corrections (45 requests, 4,810 input and 426 output tokens). Each service received only the written rules and inputs. Reviewers also saw the proposed assertion. This follow-up selected up to one exact and one incorrect assertion per group from the frozen seed-73 step-216 ledger. The sample deliberately overrepresents errors. It measures assertion repair, a different outcome from the original regression-detection benchmark. [Recorded predictions and executable check](https://github.com/sdivyanshu90/halo/tree/work/artifacts/partner-audit)

## Limits

The benchmark uses bounded executable inputs. A simple literal-replacement comparator solved the legacy development tasks, while it detected 120/192 regressions and falsely accused 48/96 controls on the held-out set. The adapter still falsely flags some correct implementations.

## Acknowledgment

<!-- Filled once per participant, after reading the Competition Terms and the README of this branch. -->

- Rules read and accepted by: @sdivyanshu90, 2026-12-05
