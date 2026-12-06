# Halo training and reproduction

## Prepare and verify the inputs

Use the official Halo 1.3.0 Blackwell image on an RTX PRO 6000. SDPA is selected because the image's default FlashAttention backend does not support this card. The base revision and the LoRA module list are pinned in the configuration. Run the data preparation on CPU. [Official Qwen LoRA recipe](https://raw.githubusercontent.com/whitecircle/halo/competition/examples/sft/qwen3/qwen3-4b-ultrachat-lora.yaml) · [Halo on Hugging Face Jobs](https://whitecircle.com/halo/docs/huggingface-jobs)

```bash
python -m pip install -r requirements-training.txt
mkdir -p artifacts/sft
for arm in standard counterfactual; do
  python -m datasuture export-sft artifacts/reproduction/pilot "artifacts/sft/$arm.jsonl" \
    --arm "$arm" --inner-validation "artifacts/sft/$arm-validation.jsonl"
  python -m datasuture.training prepare "artifacts/sft/$arm.jsonl" \
    "artifacts/sft/$arm-validation.jsonl" "artifacts/sft/$arm-arrow" > "artifacts/sft/$arm-tokens.json"
done
python -m datasuture.training check-match artifacts/sft/{standard,counterfactual}-tokens.json
```

Each arm uses 210 identical singleton demonstrations and 90 two-task demonstrations. The standard arm rotates the second case among other groups in the same domain and task type. The counterfactual arm pairs SQL- and sample-identical cases whose eligibility rules differ. The two arms use the same examples, answer targets, train and validation group selection and number of packed cases per row. They have exactly 310,568 rendered tokens and 37,510 completion tokens apiece before training. The longest rows are 1,602 and 1,608 tokens. Both are below 3,072. This check establishes the planned budget. Runtime collator label counts and actual optimizer updates must also match.

## Smoke

Export the first complete training and development groups using `prompts --groups 1`. Prepare the first seven rows with `training prepare --smoke-rows 7`. Mount only the resulting seven training examples, the inference prompts and the small training entry point when executing on shared GPU infrastructure. The placeholder validation view in the smoke job reuses the same seven training examples, and trainer evaluation is disabled. Development scoring uses separate evaluator-side fixtures and occurs after artifact retrieval.

```bash
bash datasuture/configs/smoke.sh SMOKE_DATASET TRAIN_PROMPTS DEV_PROMPTS NEW_OUTPUT
```

This predicts from the base, trains for 20 updates, verifies a PEFT adapter exists, and reloads it under BF16 for the same 14 prompts. Inspect the recorded Halo version, GPU, optimizer updates, loss, assistant-token coverage and adapter reload. Score all four prediction sets locally with the matching split and `--groups 1`. A loss decrease demonstrates trainability. It does not establish transfer.

## Matched experiment and locked evaluation

Choose the same seed, 300-row data layout, batch and accumulation settings and optimizer updates for both arms. A two-epoch pass targets 150 updates at effective batch four. Inspect actual counts and losses. The authorized smoke run covers neither full training arm.

```bash
bash datasuture/configs/train.sh artifacts/sft/standard-arrow artifacts/standard-run 150
bash datasuture/configs/train.sh artifacts/sft/counterfactual-arrow artifacts/counterfactual-run 150
bash datasuture/configs/evaluate.sh base dev artifacts/dev-bf16-base
bash datasuture/configs/evaluate.sh "$(cat artifacts/standard-run/adapter-path.txt)" dev artifacts/dev-bf16-standard
bash datasuture/configs/evaluate.sh "$(cat artifacts/counterfactual-run/adapter-path.txt)" dev artifacts/dev-bf16-counterfactual
```

The evaluation convenience script assumes DuckDB and SQLGlot are installed in the evaluation environment. For split execution, export prompt files locally, run `datasuture.training predict` with the pinned base and optional adapter, then pull prediction files into the local CPU scorer. Apply the same sampling settings and three seeds to both arms. Run test and fresh only after selecting the configuration. The alternate SQL layout is a development gate for transfer.

## Ministral 3 14B competition experiment

Use the two JSONL arms exported above. The profile selects the pinned BF16 Ministral composite model, the language-tower LoRA targets and the [/INST] completion boundary. The original Qwen commands retain their defaults. Run from the project root.

```bash
export DATASUTURE_PROFILE=ministral
mkdir -p artifacts/ministral14b
for arm in standard counterfactual; do
  python -m datasuture.training prepare "artifacts/sft/$arm.jsonl" \
    "artifacts/sft/$arm-validation.jsonl" "artifacts/ministral14b/$arm-arrow" \
    --profile ministral > "artifacts/ministral14b/$arm-tokens.json"
done
python -m datasuture.training check-match artifacts/ministral14b/{standard,counterfactual}-tokens.json
python -m datasuture.transfer validate
bash datasuture/configs/evaluate.sh base challenge artifacts/ministral-development
```

Both arms render to 319,100 tokens, including 39,130 completion tokens across 300 rows, using the pinned tokenizer with the default Transformers regex. Check actual masked token totals in Halo before comparing updates. Set DATASUTURE_GPUS to the number of training ranks. Use the same rank count and update count for both arms. The evaluator loads one entire model on one GPU. Select the training configuration using development evidence, then score the frozen transfer cases across all three seeds.

```bash
bash datasuture/configs/train.sh artifacts/ministral14b/standard-arrow artifacts/ministral14b/standard-run "$UPDATES"
bash datasuture/configs/train.sh artifacts/ministral14b/counterfactual-arrow artifacts/ministral14b/counterfactual-run "$UPDATES"
bash datasuture/configs/evaluate.sh base transfer artifacts/ministral14b/base-transfer
for arm in standard counterfactual; do
  adapter=$(cat "artifacts/ministral14b/$arm-run/adapter-path.txt")
  bash datasuture/configs/evaluate.sh "$adapter" transfer "artifacts/ministral14b/$arm-transfer"
done
```

Frozen transfer prompt digest is `216a11d6e068962f4a1dd01550b2c2e46fd6bb311c12dd40855115ffa6f30584`. The ten hand-authored synthetic cases cover temporal rate intervals and one-to-many refund claims. Each domain contains three repairs, one clean query and one clarification. Each executable proposal faces four database instances and a Python oracle. Clarification scoring uses a topic keyword check. Report these small domain counts separately. No external migration corpus is represented.


### Measured Ministral comparison

Both training arms run for 150 optimizer updates on one RTX PRO 6000, two complete epochs with four examples per update. Each evaluation uses batch size eight, temperature 0.2, and up to 1,024 generated tokens. The final decoder generates from the assistant boundary with no characters prefilled. Earlier development trials prefilled the status field or an opening brace. The initial 480-token run is excluded from the comparison. Use `DATASUTURE_PROFILE=ministral bash datasuture/configs/evaluate.sh base test NEW_OUTPUT` and repeat with a local adapter directory in place of `base`. Supply an optional fourth argument to evaluate one seed. Use different output directories for every invocation.

The development selection uses the first three complete groups of the pilot development and alternate-layout sets. Compare total successful actions, breaking ties by alternate-layout successes and then by preferring the paired curriculum. The selection excludes frozen transfer scores. The final comparison uses all 112 core test cases on three seeds.

### Layout augmentation

Generate the layout-training split from the validated pilot bundle. This generator only reads training tasks and excludes the original inner validation groups. The grouped-join and correlated-subquery forms retain their source task's defect. The generator executes their reference responses and checks that designated repairs still change behavior on the hidden training probes.

```bash
python -m datasuture.layout_training artifacts/pilot artifacts/layout-examples.jsonl
python -m datasuture.training prepare artifacts/layout-examples.jsonl artifacts/sft/standard-validation.jsonl artifacts/layout-dataset --profile ministral
DATASUTURE_PROFILE=ministral bash datasuture/configs/train.sh artifacts/layout-dataset artifacts/layout-run 150
adapter=$(cat artifacts/layout-run/adapter-path.txt)
DATASUTURE_PROFILE=ministral bash datasuture/configs/evaluate.sh "$adapter" fresh artifacts/layout-fresh
```

The layout adapter uses 630 singleton examples and 150 updates. This variant has a different token budget from the matched pair of curricula. Model selection uses the same 42 development decisions before scoring the additional fresh domain. The formatting sensitivity analysis allows a single Markdown fence and literal line breaks within JSON strings and applies the same execution checks.
