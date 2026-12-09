# EffectLedger: recovering an uncertain purchase with Gemma

Primary track `ft-gemma`. Partner track `white-circle`. Team lead @sdivyanshu90. Public branch `effectledger-ft-gemma`.

A 270M-parameter Gemma model chooses whether to check status, retry a deduplicated purchase, or escalate after a timeout. We trained 368,640 query and value LoRA parameters with Halo on 96 procedurally labeled examples.

The held-out set has 36 cases across six purchase groups, each with six contract variants. On one H100, the base produced 0/108 exact actions across three seeds. The reloaded adapter produced 92/108 (85.19%). Accepting any response with the correct action as its only action keyword gave 29/108 for the base and 92/108 for the adapter.

## Reproduce

Use `python -m projects.track_pilots.reproduce_recovery train /tmp/recovery-train` and follow the three-seed evaluation commands in the [writeup](https://huggingface.co/spaces/sdivyanshu90/effectledger-gemma-halo).

## Platforms used

One Modal H100 trained 48 optimizer steps and evaluated base and adapter with three seeds. The measured function interval for training and evaluation was 127 seconds. A separate local RTX 3050 development run reached 86/108 exact answers. Hugging Face hosts the base, adapter, training data and public writeup.

White Circle scored 23 distinct generated decisions and two controls under a request-scoped policy. The live rewards were reused for repeated actions in 40 completions. A separate Modal H100 ran two 12-step Halo GRPO updates and six evaluations in 201 seconds. Both updates started from identical supervised weights and saw identical sampled completions. Only the reward source changed.

## White Circle trajectory rewards

On the original 108 decisions the supervised adapter, White Circle update and rule-reward update scored 92, 38 and 70. Both RL models eliminated all 12 incorrect retries on escalation cases. The White Circle model correctly chose lookup on 2/54 decisions and retry on 0/18. On 48 fresh paraphrased cases the scores were 4, 3 and 4. The rule and White Circle agreed on 32 of 40 training occurrences. White Circle accepted eight actions the rule rejected. Only six prompt groups had varying White Circle rewards. The original supervised adapter remains the primary checkpoint.

[RL checkpoint](https://huggingface.co/sdivyanshu90/effectledger-gemma-whitecircle-grpo/tree/0b4d2358d978670e2b631eab81c8b5fbbcedeaa0) · [Aggregate results and run metadata](https://github.com/sdivyanshu90/halo/tree/effectledger-ft-gemma/projects/track_pilots/evidence/whitecircle-grpo)

## Scope and attribution

All cases use one policy and synthetic contracts. A deterministic implementation of the stated rule solves every case. The adapter got 54/54 lookup decisions, 14/18 retry decisions and 24/36 escalation decisions right. These decisions were evaluated offline. They do not establish safe deployment for real purchases. This work builds on White Circle Halo, Google Gemma, Transformers and PEFT.

Rules read and accepted by @sdivyanshu90, 2026-12-05.
