# DataSuture pilot dataset

Prepared for the White Circle Halo Competition. All public samples, hidden probes and assistant targets are synthetic and deterministic. Training targets come from authored transformations and are verified by execution against an independent Python oracle. No teacher model, customer database, benchmark corpus, or user data was used in generation. DataSuture code and synthetic data are intended for Apache-2.0 distribution upon approval.

The 420-row pilot comprises 300 repair tasks, 60 clean controls and 60 clarification tasks. The independent fresh seed adds 56 tasks. The separate alternate-layout development challenge adds 84 tasks. Model-visible JSONL contains DDL, migration notes, SQL, contract, invariants and public samples. Private JSONL contains typed contracts, expected action, grouped IDs, mutation annotations and probe databases. The manifest records generation seed and SHA-256 digests for both files.

To avoid leakage into inference, provide model prompt exports only. Do not train on the model predictions, evaluator outputs or holdout data. The absence of exact and normalized AST duplicates between partitions coexists with high core structural similarity. One fact/event schema graph, synthetic integer amounts, simple eligibility language, and a small number of query layouts limit generalization.
