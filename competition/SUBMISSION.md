# CounterProof

Team lead @sdivyanshu90. Branch `counterproof-gpt-oss`. Track `ft-gpt-oss`. Model `openai/gpt-oss-20b`.

A volume rebate can make an invoice cheaper when a buyer orders one more item. Can we prove that a policy rewrite changes how that saving is handled? The model sees one clause and writes a JSON program containing the limit, comparison and two actions. It gets no candidate numbers or action spans. A comparator checks zero, both limits and their successors, the only possible starts of new regions on whole-cent savings. It returns the first disagreement with both actions, or equivalence.

## Evaluation

A pair passes only if both programs match the intended policies everywhere and the result is correct. Invalid outputs fail. Nine seeds give 216 groups of five revisions. Two preserve behavior. The others change the equality case, the limit or an action.

Correct comparisons rose from 350 to 1,071 of 1,080. Complete groups rose from 3 to 207 of 216. The adapter correctly identified 429/432 equivalences and returned 642/648 exact counterexamples. It missed one change, reported three false changes and gave five wrong witnesses. Two training examples in the prompt gave 860/1,080 for the base and 1,057 for the adapter. Three further memo seeds gave 67 and 172 of 180.

The [earlier study](../projects/posttraining/evidence/gpt/routing/run.json) supplied the numeric limit and used three choices per clause. Its 35 wrong approvals fell to zero when we reran those synthetic invoices with the new reader. These cases informed development. A 64-question general check gave 52 and 51.

## Reproduction

One H200 ran Halo 1.3.1 SFT on 2,304 single clauses, seed 73, rank 32, learning rate 0.00005, batch four, 1,152 updates. Both arms kept the pretrained attention sinks. We generated greedily with a 64-token limit. All five files matched in a clean replay.

```bash
python projects/posttraining/amend_run.py --samples 2304 --steps 1152 --rate 0.00005 --split audit --groups 24 --out "$(mktemp -d)" --adapter sdivyanshu90/counterproof-gpt-oss-adapter --revision 63496966519e82a27d122f79e4a32bd223b7d62a
python projects/posttraining/amend_run.py --samples 2304 --steps 1152 --rate 0.00005 --split dev --groups 8 --retention --out "$(mktemp -d)"
python projects/posttraining/amend_check.py projects/posttraining/evidence/gpt/amendments/audit
python projects/posttraining/amend_stats.py projects/posttraining/evidence/gpt/amendments/audit
```

## Limits and platforms

The proof covers the generated functions. A misread clause can still give a wrong answer. Policies here have one threshold and two instructions. A person must check the translations.

Hugging Face Jobs supplied compute. The Hub hosts the weights, data and replay. We used White Circle Halo, OpenAI GPT-OSS, PEFT and Transformers. Codex helped implement and test this work.

[Writeup](https://huggingface.co/spaces/sdivyanshu90/counterproof-gpt-oss-halo) · [Weights](https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter/tree/63496966519e82a27d122f79e4a32bd223b7d62a) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/counterproof-gpt-oss-cases/tree/a3e462773ba0b24b4eb52f0e3ae349c75703d864) · [Public post](https://x.com/divsha22/status/2130863153622003757) · [Run record](../projects/posttraining/evidence/gpt/amendments/run.json)

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
