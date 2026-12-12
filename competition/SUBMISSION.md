# Rewind

Team lead @sdivyanshu90. Branch `rewind-ft-nemotron`. Track `ft-nemotron`. Model `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`.

A rate can apply from Monday but appear on Friday. A Wednesday audit should exclude the new notice even if the service happened on Monday. Rewind reads every marked date as a publication, start, end or internal event. An assignment step reconciles competing roles. Both arms use the same calendar rule and may abstain.

Halo 1.3.0 trained rank-16 LoRA on 1,037 available date questions from 96 histories. We used batch size two, 480 optimizer steps, seed 73 and learning rate 0.00018. One RTX PRO 6000 ran the comparison. The test contains three cohorts of 24 histories with six related questions each. Correct selections rose from 343/432 to 427/432. All six were right in 37/72 and 69/72 histories. The adapter correctly abstained on all 144 queries without a public match. It missed one eligible notice and picked the wrong notice four times.

On harder language, correct selection rose from 141/216 to 192/216. Three extra seeds gave 156/216 and 214/216. A character matching baseline scored 231/432 on the main set but tied the adapter on all 432 simpler publication swaps. Queries within a history are dependent.

## Reproduce

```bash
python projects/rewind/lightning.py --steps 480 --train-worlds 96 --split test --worlds 24 --out "$(mktemp -d)" --adapter sdivyanshu90/rewind-lightning-30b --revision d156b730d397aed350472dbac8a16a64f9eed81e
python projects/rewind/lightning.py --steps 480 --train-worlds 96 --split dev --worlds 12 --out "$(mktemp -d)"
python projects/rewind/replay_report.py projects/rewind/evidence/lightning/test.json
```

## Limits and platforms

The data are synthetic English notices with marked ISO dates. The calendar handles inclusive intervals and unique release dates. The model does not parse arbitrary documents or determine the policy. The [earlier 1.5B pilot](../projects/rewind/evidence/v2/run.json) has a different task and adapter.

Hugging Face Jobs provided GPUs and the Hub hosts the artifacts. We used White Circle Halo, NVIDIA Nemotron 3.5 Lightning, Transformers and PEFT.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/rewind-nemotron-halo) · [Weights](https://huggingface.co/sdivyanshu90/rewind-lightning-30b/tree/d156b730d397aed350472dbac8a16a64f9eed81e) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/rewind-temporal-notices/tree/e07440f7361d880bca99fcf3bc96354c54601f07) · [Public post](https://x.com/divsha22/status/2130863524893360511) · [Run record](../projects/rewind/evidence/lightning/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
