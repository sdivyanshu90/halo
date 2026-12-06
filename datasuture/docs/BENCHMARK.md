# Benchmark and architecture

## Task and contract

A task gives the model previous and current DuckDB DDL, a legacy transformation, migration notes, the business contract, preserved invariants and a small public database. The structured response chooses repair, no change or clarification. Repairs supply a complete read-only SELECT. A clarification should ask whether a confirmed event is required for eligibility.

The typed spec separates source column types and uniqueness from contract semantics. Facts are keyed by tenant, entry and revision. The latest revision is selected before state or cutoff filtering. An event refers to a tenant and entry. The report grain can be entry, tenant, segment, seven-day period or portfolio. All amounts represent synthetic USD in whole dollars or cents. Output currency uses integer cents. A missing amount remains unknown, negative values remain signed, and an all-NULL group has a NULL total. This first schema family uses day indices and a single currency. Timezone conversion and currency exchange are outside its scope.

## Independent validation

The Python oracle selects revisions using a keyed map, resolves event membership using a set, and folds eligible facts into aggregate output bags. It never runs the SQL generator. Invariants check output-grain uniqueness, source entity bounds, consistency between known counts and null totals, and bounds on distinct tenants. Additional integration and property-based tests cover duplicate event replay, composite identities, missing and multi-revision rows, sample-derived constants, and equivalent output ordering.

Five hidden databases per task include a deliberate edge combination, two randomized combinations, a database without events, and an empty database. Public and nonempty hidden databases originate in distinct seed streams. The query must succeed on every hidden database, produce the required column names in order, preserve integer or string output types, match the reference row bag, and pass the applicable structural invariants. Compatible widths of SQL integer types are accepted. Values use integer equality. Row order is immaterial. Passes are evidence over these databases and carry no equivalence proof over all possible inputs.

Each proposal passes a size-capped SQLGlot AST policy and a second DuckDB statement-type check. A separate Linux process executes approved SQL unchanged over in-memory synthetic tables. External access, extension loading, and temp spill are disabled. The worker has CPU, memory, wall-time, result-size and file-size bounds. The evaluator has no production database route. Network isolation comes from the query allowlist and DuckDB external-access controls. The worker is not intended as a general multi-tenant service.

## Split and selection protocol

| Partition | Groups | Tasks | Purpose |
|---|---:|---:|---|
| Train | 32 | 224 | Invoice ledger and merchant revenue |
| Development | 12 | 84 | Trip segments and unseen mutation combinations |
| Test | 16 | 112 | Clinic periods and distinct mutation combinations |
| Fresh | 8 | 56 | Portfolio sources, independent seed and distinct combinations |
| Challenge | 12 | 84 | Development-only transfer probe using carrier activity SQL with a separate layout |

Each group carries three paired cases and one ambiguous case. Each pair shares SQL, migration, sample rows and hidden databases. It changes whether confirmed events are required. Whole groups stay together. The challenge authorship uses an anti-join for latest revision, an event relation derived by deduplicating confirmed events, a nested eligibility stage, and different implementations of the six families. It retains the same high-level schema graph and oracle.

The auditor checks raw duplicates, identifier-normalized AST signatures, schema signatures, group assignments, held-out compositions and nonempty fixture overlap. Maximum AST similarity is reported even when exact collisions are absent. The main corpora share a schema graph and a base fixture grammar. The challenge isolates source SQL layout transfer inside that graph.

Model selection uses development hidden-database repair success with false modification and clarification reported beside it. The challenge may be used as a separate development transfer gate. Test and fresh model outputs are reserved for evaluation after selection. Run unchanged base, strongly prompted base and both SFT arms under identical BF16 generation settings where applicable. Use 73, 193 and 911 for sampling repetitions. The official manifest requires three repeats. Report paired task-level deltas with groups as bootstrap units. With no proposal or an invalid response, the task remains in the denominator.

## Metrics

The primary denominator is every task labeled repair. The evaluator separately reports successful repair proposals, repair classification precision and recall, false modifications on clean tasks, ambiguity handling, execution validity, invariants, per-corruption and compound strata, and performance on both halves of a counterfactual pair. The clarification metric uses a narrow eligibility-question heuristic and warrants manual inspection of borderline answers. The AST edit count measures preorder SQLGlot token differences and primarily supports failure inspection. It gives no extra credit to smaller incorrect patches.

The basic/strong prompt switch and contract-ablation export preserve evaluator behavior. Controlled invariant ablations, sample-size sweeps and general SQL capability retention require further experiments.
