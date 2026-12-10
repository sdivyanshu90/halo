# CounterProof

Team lead: @sdivyanshu90. Track: ft-gpt-oss. Model: openai/gpt-oss-20b.

Verify whether an executed invoice transition refutes a natural-language bound on price decreases. Each held-out history supplies an execution trace where the observed decrease equals the stated limit. An inclusive contract and a strict contract give opposite labels. Prices and quantities vary across worlds. Train and test reuse the same twelve policy formulations. The model selects Y or N. An independent integer comparison supplies the label.

On an NVIDIA H200, correct answers increased from 49/96 to 93/96. The independent checkpoint reload reproduced every single prediction. The executable transition and its price decrease are supplied. This evaluates certificate verification, not open-ended witness discovery. The grammar and range of prices are synthetic.

[Public writeup](https://huggingface.co/spaces/sdivyanshu90/counterproof-gpt-oss-halo) · [Public model](https://huggingface.co/sdivyanshu90/counterproof-gpt-oss-adapter/tree/267819b74d229a4dbc3aa15a0330eb2aee4d454a) · [Dataset](https://huggingface.co/datasets/sdivyanshu90/counterproof-gpt-oss-cases)

## Reproduce

```bash
python projects/posttraining/experiment.py gpt --out "$(mktemp -d)" --steps 256 --adapter sdivyanshu90/counterproof-gpt-oss-adapter --adapter-revision 267819b74d229a4dbc3aa15a0330eb2aee4d454a
```

## Acknowledgment

Rules read and accepted by @sdivyanshu90, 2026-12-05.
