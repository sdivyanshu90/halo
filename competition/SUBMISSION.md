# Rewind temporal evidence selection

Team lead: @sdivyanshu90. Track: ft-nemotron. Model: nvidia/OpenReasoning-Nemotron-1.5B.

Given a target date and a knowledge cutoff, identify the latest usable notice or abstain. Halo SFT trained a rank-8 LoRA on 512 synthetic date-relation examples. The same preprocessing and deterministic ranking were applied to both arms.

One RTX PRO 6000 reproduced the frozen local predictions. Across three disjoint cohorts of 64 two-query histories each, the base selected the correct notice on 192/384 and the adapter on 384/384. Both queries were correct in 0/192 and 192/192 histories, respectively. The normalized relation vocabulary is finite; the deterministic calendar rule also solves all cases. Direct-answer SFT regressed on development data. Full details are in the [public writeup](https://huggingface.co/spaces/sdivyanshu90/rewind-nemotron-halo).

## Reproduce

Use the shipped Halo image. From the checkout root run the following command.

```bash
python projects/rewind/reproduce.py eval --out "$(mktemp -d)" --adapter-revision cf49dcf937bb42519b3cf0855619c29eca08b920
```

[Weights](https://huggingface.co/sdivyanshu90/rewind-openreasoning-nemotron-1.5b) · [Synthetic data](https://huggingface.co/datasets/sdivyanshu90/rewind-temporal-notices) · [GPU replay](https://huggingface.co/jobs/sdivyanshu90/6b1a0bf627757469b9713346).

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
