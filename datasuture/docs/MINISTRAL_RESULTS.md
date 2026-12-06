# Ministral 3 14B results

The layout-augmented adapter won development selection among three trained candidates. It trained on the original training domains and on equivalent SQL written with derived tables, grouped joins, or correlated subqueries. The 630 demonstrations comprise 210 originals and 420 rewritten examples. Each rewritten target was checked against the execution oracle. Halo ran 150 optimizer updates on one RTX PRO 6000. The layout run saw 62,889 unmasked output tokens. The shuffled and paired arms each saw 78,860, so the layout comparison is an engineering comparison rather than a token-matched ablation.

## Development selection

Counts are strict successful actions. Each development partition contains 15 repairs, three clean cases and three ambiguous cases. The first three complete groups were evaluated at seed 73. The selector considers total successes, then alternate-layout successes. Transfer cases and held-out test results have zero weight.

| Model | Core development | Alternate layout | Total |
|---|---:|---:|---:|
| base | 0/21 | 0/21 | 0/42 |
| standard | 20/21 | 4/21 | 24/42 |
| counterfactual | 18/21 | 3/21 | 21/42 |
| layout | 21/21 | 11/21 | 32/42 |

## Held-out evaluation

Counts pool three generation seeds (73, 193, 911) over the same cases. Core test contains 112 distinct cases, fresh contains 56, and transfer contains ten in two independently authored synthetic domains. Every reported repair must return the correct results on the hidden probes. Clean and clarification columns give correct decisions.

| Partition | Model | Repairs | Clean | Clarifications | All actions |
|---|---|---:|---:|---:|---:|
| test | base | 0/240 | 0/48 | 0/48 | 0/336 |
| test | standard | 231/240 | 48/48 | 48/48 | 327/336 |
| test | layout | 240/240 | 31/48 | 48/48 | 319/336 |
| fresh | base | 0/120 | 0/24 | 0/24 | 0/168 |
| fresh | layout | 120/120 | 24/24 | 24/24 | 168/168 |
| transfer | base | 0/18 | 0/6 | 0/6 | 0/30 |
| transfer | layout | 10/18 | 6/6 | 6/6 | 22/30 |

### Formatting sensitivity

The secondary scorer accepts one Markdown fence and literal newlines in JSON strings. It preserves field values and the same SQL execution checks. The official strict scores above use raw model responses. The table gives verified repairs per seed after this limited normalization.

| Partition | Model | Seed 73 | Seed 193 | Seed 911 |
|---|---|---:|---:|---:|
| test | base | 17/80 | 16/80 | 16/80 |
| test | layout | 80/80 | 80/80 | 80/80 |
| fresh | base | 2/40 | 1/40 | 1/40 |
| fresh | layout | 40/40 | 40/40 | 40/40 |
| transfer | base | 3/6 | 3/6 | 4/6 |
| transfer | layout | 3/6 | 3/6 | 4/6 |

### Effect size

Differences below use strict repair success. The percentile intervals resample complete task groups and keep the three predictions for each task together. The transfer sample is too small for a useful interval.

- Test improved by 100.0 percentage points over the base (95% group bootstrap interval 100.0 to 100.0, 16 groups).
- Fresh improved by 100.0 percentage points over the base (95% group bootstrap interval 100.0 to 100.0, 8 groups).

### Narrow retention check

The model answered 30 fixed integer arithmetic prompts at seed 73. Scoring required an integer-only response. This checks one unrelated instruction format and does not establish broad capability retention.

- base produced 6/30 correct answers and 30/30 parseable integers.
- layout produced 8/30 correct answers and 30/30 parseable integers.

## Limits and reproducibility

The generator-specific deterministic baseline solves 80/80 core test repairs and 40/40 fresh repairs. Core and fresh results use the same schema graph as training. Transfer and the alternate-layout challenge measure different forms of generalization. Each adapter was trained once. Clarification grading on transfer recognizes topic words, and three seeds repeat the same ten prompts. The transfer cases were visible to the evaluation during decoder development and remained excluded from training and checkpoint selection. All datasets are synthetic.

The first 480-token pilot failed the output contract. A status-first assistant prefix then induced invalid status values in adapter outputs; prefilling a single brace induced unquoted keys. These development trials were retained. Final measurements use a 1,024-token cap and a compact JSON instruction without an assistant prefill. See [training and evaluation](TRAINING.md).

## GPU usage

| Job | Runtime seconds | Estimated GPU charge |
|---|---:|---:|
| [benchmark](https://huggingface.co/jobs/sdivyanshu90/6b151caa5f905d98005f868e) | 181 | $0.18 |
| [matched](https://huggingface.co/jobs/sdivyanshu90/6b151e0ddccc34da9457e890) | 936 | $0.73 |
| [final](https://huggingface.co/jobs/sdivyanshu90/6b1521b85f905d98005f96a6) | 300 | $0.23 |
| [unaltered](https://huggingface.co/jobs/sdivyanshu90/6b1522bedccc34da9457f792) | 1209 | $0.96 |
| [layout](https://huggingface.co/jobs/sdivyanshu90/6b1524afdccc34da9457ff72) | 1346 | $1.05 |
| [robust](https://huggingface.co/jobs/sdivyanshu90/6b1526545f905d98005fa67d) | 211 | $0.18 |

Estimated Mistral GPU charges total $3.35 with each run rounded up to the minute. The canceled partial-object run uses a five-minute allowance where final timing was unavailable. Storage and final billing are unverified.

## Public reproduction

The [published adapter](https://huggingface.co/sdivyanshu90/datasuture-ministral-14b) and [dataset snapshot](https://huggingface.co/datasets/sdivyanshu90/datasuture-mistral-data/tree/4c7b0313c01f3341c56e0673d2edeff1e391bbec) were loaded anonymously in an independent official Halo container. A standard-library SQLite replay matched the local DuckDB verdicts for all 60 raw model responses on the portable transfer subset. The clean run reproduced 7/10 actions by generating new predictions at seed 73. It also replayed the other published seeds. The 56-second clean run and an earlier 3-second failed cache-path check bring the Mistral GPU estimate to **$3.44**. A three-minute-capped CPU dependency probe cost less than one cent. [Clean reproduction job](https://huggingface.co/jobs/sdivyanshu90/6b152a01dccc34da945810b7)
