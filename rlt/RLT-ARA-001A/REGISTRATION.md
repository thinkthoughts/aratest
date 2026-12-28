# RLT-ARA-001A — Independent research claim verification

Registered 2026-12-28. Phase 0 only; implementation and execution require explicit approval. Status: REGISTERED / developer NOT_RUN / independent acceptance NOT_RUN.

## Frozen subjects

- Upstream ARA-Labs/aratest and thinkthoughts/aratest share the observed commit ddec47fcfe3257cd0ffed10088cc2c015babf632 (VERSION 0.1.4). Use the commit, not a floating tag.
- Paper: He, Liu and Chen, arXiv:2610.30495v2 (2026-12-22), https://arxiv.org/abs/2610.30495v2 and https://arxiv.org/html/2610.30495v2. Do not substitute v1.
- Supporting fork snapshots, reference only: thinkthoughts/Agent-Native-Research-Artifact e52a925e9d03b4ada3008653e72f99b04116fca2; thinkthoughts/ara-cli 197671e24bd0839aff62e1ba145265e09cc1ec3c. They are not implementation targets.
- The Dec 24 announcement of nine conflicts is a separate unverified claim; do not add it to the paper results without the corresponding artifacts.
- Registration consulted pinned docs, package entry-point metadata and changelog; implementation source and full file inventory remain A01 tasks. No upstream command, package install, experiment, test, Lean build or replay was executed during registration.

## Questions and trust boundaries

Q1 Does the checker implement its documented property semantics and conservative reported-precision decisions?
Q2 Do declarations faithfully represent source claims and evidence? A correct property verdict can still concern a wrong or incomplete declaration. Separate paper → artifact, artifact → declaration, declaration → check, and record → independent replay. A successful check is not scientific proof or a guarantee of causality, generalization, source authenticity or statistical significance.
Q3 Do saved records faithfully replay; which modifications are detected, and which require an externally pinned manifest? A self-consistent recomputation of an untrusted record is not authentication.
Q4 Can a small mathematical core be proved and compared with the implementation using explicit finite controls, without claiming whole-program verification?

## Static intake

Pinned pyproject declares Python >=3.12,<3.13; use lockfile and exact dependency inventory (not PyPI names for aratest/dissclaimer). AGENTS.md governs upstream conventions: no upstream modification; any audit fixtures and independent harness isolated here. Core has 12 named relations and four experiment families (see catalog in registration.json). Six recorded-evidence relations and saved-output reference agreement are the mandatory 001A audit scope. The five experiment relations/four families are inventory-only; actual agent execution, GPU experiments, continuous testing and performance claims are deferred.

Evidence: spec v7 and logic/claims.md; Markdown under evidence/tables, figures and results mapped to measurements via axes, labels, fixed coordinates, layouts, projections, source qualifications and optional integer count parsing. Inputs include printed decimal/scientific notation, percentages, spreads, approximations, skipped/ambiguous cells and exact k/n counts. Source citations may be retained verbatim rather than interpreted; source verification must be independent. Reviewed docs: docs/guide/spec-file.md, claims-file.md, numeric-constraints.md, reference-agreement.md, docs/guide/relations.md, docs/concepts.md and docs/cli.md. Full implementation entrypoint-to-file and parser inventory due A01.

## Paper claim ledger (author-reported, not replicated)

| ID | v2 locus | Published target / required adjudication |
|---|---|---|
| P01 | §5.2 / App B | 243 claims across 33 artifacts; 54 bound, 189 unbound; 31 holds, 8 violated, 15 inconclusive. Preserve denominator and abstentions. |
| P02 | Table 3 | APT C02 and Semantic SC C02 classified by paper as author-confirmed reporting errors; recalculate against original source where available. Independently inspect evidence and distinguish confirmation reported by authors from correspondence directly observed. |
| P03 | Table 3 | SEMA C01, BBox-Adapter C06, LBCS C01: paper attributes these three to compilation (header, sharpening, omitted scope); evaluate original vs compiled artifact separately. |
| P04 | Table 3 | Robust CLIP C01 and NanoGPT C01: disputed readings; retain disagreement and compare explicit interpretations, do not declare source errors on automated verdict alone. |
| P05 | Table 3 / App A.1 | Restricted MLM C11: precision-related false positive; distinguish exact bound from rounded claim; version 0.1.4 tightened rounded interval semantics. |
| P06 | §5.2 / App B.4 | FAST transfer: 9 of 44 headline claims bound; 3 decided, all holds. Coverage vs success distinct. |
| P07 | §5.3 / App C | 208 schema-drift edits reportedly refused; matched-round CI scripts at least equal on shared claims in all five runs; don't claim superiority. |
| P08 | §5.3 / App C.11 | Reported offline replay of 508 packets and 3,382 property records, without drift; reproduce only if authentic packets available. |
| P09 | §5.4 | Fresh experiment sensitivity findings; deferred, not part of 001A pass. |
| P10 | abstract | Median recheck time 0.6 s per artifact; inventory only, not benchmark acceptance. |

For P01–P08, inventory availability, hash original sources, declarations and evidence, identify exact run/version/configuration if recoverable. Do not infer that paper evaluation used frozen release code. Mark a missing original artifact or ambiguous version BLOCKED; any reconstruction is labeled a reconstruction, not an exact replication. P02–P05 are mandatory adjudication targets (8 named findings); if missing, paper track BLOCKED rather than substituting synthetic data. P06–P08 exact replication conditional on released packets/scripts and exact versions; report separately from component result.

## Stages and gates

A01 — Integrity/preflight: from clean checkout of full SHA, produce SHA-256 manifest of every tracked regular file, Git mode/object manifest including symlinks/submodules if present (no following symlinks), paper PDF bytes/hash, source/fixture inventory, exact dependency/tool/environment hashes, full relation and parser inventory. Verify git tree unchanged outside rlt/RLT-ARA-001A. Identify precise paper evaluation source pins or absence. No result may pass based on a manifest manufactured after runs.

A02 — Baseline: in isolated Python 3.12 environment with pinned lock, run documented upstream suite using uv sync --all-packages and uv run pytest; record commands, complete stdout/stderr, exit statuses, counts incl skips/xfails; inventory installed catalog, run uv run ruff check . and uv run mypy src plugins/dissclaimer/src packaging against unchanged checkout. Required: zero unexpected failed tests/errors; record any tooling incompatibility as FAIL or BLOCKED, not a pass. No agent/network credentials, no experiment execution. Dependency acquisition only during setup; run offline thereafter. Use fresh environment and resource limits.

A03 — Correspondence: P01–P08 availability ledger and P02–P05 source-level adjudication plus 12 synthetic pairs (defined below), independent source/claim intent review blind to checker verdict, separate declaration review, full population and denominator including unsupported/undeclared. Required: all synthetic pairs correctly classified by review, no incorrect declaration accepted as faithful; any unavailable source baseline BLOCKED on paper track. Native checker not expected to infer semantics that the docs reserve for review.

A04 — Independent semantic oracle: use exact rational arithmetic and independent parsing/expected values, not imports of ARATest's parser, observations, record code or catalog to compute expectations. Freeze executable fixtures, oracle, expected outcomes and seeds before first audit run. All mandatory controls below must meet expected behavior; compare CLI and applicable public API. Preserve missing/no-verdict vs inconclusive, not collapsed to pass. Use 64 deterministic generated cases per each of six recorded relations plus one saved-output agreement group (448 total); independent oracle covers the documented subset only; freeze partitions and seeds before run. At least one holds/violated/inconclusive per group where reachable, and a separately tracked no-verdict for unavailable evidence. For comparisons use actual documented special cases; don't count identical generated duplicates as independent. Record any exclusions and block if required partition cannot be populated. Add fold permutation/partition checks on each applicable relation for 8 independent cases, comparing semantic outcomes and witness sets (canonicalize ordering, not content).

A05 — Witness/replay and integrity: freeze valid source packets and raw outputs; independent replay in clean process without source artifact or model calls, validate witness IDs/cells/raw precision, semantics, status and provenance. Use the 12 controls below. Distinguish detection by native replay vs external evidence manifest. If attacker changes content and recomputes self-digest, reject the file at the externally pinned manifest boundary; no claim of native authenticity. All mandatory controls must meet expected behavior. Capture exact process/exit codes, not just labels.

A06 — Formal kernel: independent Lean model of rational interval containment and rounded/open-band rules (including endpoint tie and identity special case as explicit premise), strict/non-strict interval comparator soundness, nonempty finite threshold aggregation and permutation invariance, and sampled vs exhaustive agreement conditional on declared finite population. Prove five named obligations L01–L05 below with explicit assumptions and no sorry, admit, project axioms or unreviewed external axioms; disclose all Lean axioms, dependency graph and any classical assumptions. Prove no completeness beyond stated interval conditions. Map each theorem to docs/implementation function and finite counterexample controls. No claim of refinement proof of Python absent a genuine correspondence proof.

A07 — SDK: export Lean artifacts through locally installed RLT-SDK using real pinned verifier backends (identify executable hashes/toolchain; OxiLean and Nanoda where compatible); audit every theorem and dependency closure, compare backend outcomes, refuse deliberately counterfeit theorem/axiom or changed export and tampered receipt controls. Unavailable backend = BLOCKED, never substitute simulated output. Record clean logs, artifacts, hashes and explicit trust base. Independently compare oracle, Lean finite evaluator and actual Python on same finite boundary cases; report mismatches, no whole-program claim.

A08 — Independent acceptance: separate reviewer/operator and fresh VPS checkout of sealed candidate; verify all manifests before executing, re-run required gates, independently generate a sealed holdout with at least 12 controls (2 per recorded relation) plus 4 agreement and 4 correspondence controls, expectations committed privately before candidate outputs, reveal after run. Disclose relationship/shared dependencies and independence limitations. Preserve immutable raw outputs, adjudication and signed/digested manifest. No developer self-acceptance. No upstream issue, PR, site update or author outreach before review.

## Mandatory planted controls (predeclared families and expected decisions)

Each row is a minimum distinct, named control; use source-consistent positive and negative fixture pairs where necessary. Define concrete fixtures and exact oracle in a sealed amendment before first execution; changes thereafter require new amendment and independent rerun. The numbers below are synthetic, not source-paper data.

### Correspondence (12 paired cases, C01–C12)
C01 correct comparator vs reversed direction; C02 speed vs time ratio inversion; C03 all cases vs omit failed case; C04 all baselines vs cherry-picked baseline; C05 absolute vs relative gain; C06 mean vs maximum; C07 percent vs percentage points; C08 exact target vs rounded report; C09 correct denominator vs wrong cohort; C10 stated boundary vs concealed exception; C11 correct evidence cell vs swapped header; C12 finite exhaustive claim vs sampled agreement. Faithful member accepted by independent reviewer, corrupt member rejected or explicitly classified ambiguous with rationale; deliberately unambiguous fixtures must not be ambiguous. Track native verdict separately, including a wrong declaration that holds. This is a review control, not a claim that the library automatically recognizes meaning.

### Semantic deterministic boundary controls (N01–N24)
N01–03 consistency: all pass, definite failure, overlap/tie inconclusive.
N04–06 comparative: documented outside failure, hidden outside failure, ambiguous boundary.
N07–09 compound: passing shifted groups with ID within tolerance; definite group failure; definite excess ID degradation.
N10–12 best baseline: all baselines pass; newly added stronger baseline fails; ambiguous/missing required evidence must not hold.
N13–16 numeric: exact rational difference bound passes/fails; derived rounded interval strictly inside band holds; mean of cells printed 1.0 and 1.2 at quantum 0.1 against target 1.1 is inconclusive.
N17–20 numeric: single unreduced printed target identity holds; off-grid target rejected; denominator interval touching zero inconclusive; disjoint rounded band violated.
N21–24 reported count: exact numerator/denominator match holds; wrong predicate violated; denominator mismatch must not hold; missing count must not hold. Exact status for last two from pinned documented binding contract, sealed before execution.

### Parser and gate controls (G01–G12)
G01 duplicate YAML mapping key reject; G02 duplicate claim ID reject; G03 invalid format version reject; G04 missing or ambiguous selected cell no hold; G05 traversal outside ARA reject; G06 approximate cell no positive assertion; G07 mismatched percent markers inconclusive; G08 equivalent formatting/labels with same meaning preserve verdict; G09 swapped headers that change coordinates reflected or rejected, not silently mapped to original; G10 valid and invalid declarations coexist with exit 2 and invalid claim not holds; G11 unknown kind no verdict; G12 undeclared claim reported not silently counted as holds (CLI may still exit 0 for declared holds). Record exact exit codes per documented command.
 
### Reference agreement (E01–E06)
E01 all complete registered finite vectors agree → holds; E02 one completed vector differs → violated with witness; E03 all sampled vectors agree → inconclusive; E04 missing registered input → inconclusive when admitted batch otherwise gate refusal; E05 inconsistent duplicate observations → inconclusive or earlier refusal, not holds; E06 incomplete/rejected batch → no verdict. Exact expected branch determined by fixture gate conditions before execution.

### Witness and integrity (W01–W12)
W01 genuine violation stable replay; W02 replay without original inputs/artifact; W03 independently recompute original witness arithmetic and identify source cells; W04 mutate recorded outcome; W05 mutate witness ID/details; W06 mutate case data; W07 mutate declared operands; W08 mutate relation version; W09 mutate record/schema identity; W10 change original artifact after capture (offline replay refers to original, new check must record a new revision); W11 rewrite coherent payload with recomputed digest (external manifest refusal); W12 altered external manifest/pin mismatch (refuse). W04–W09 must not be accepted as the original authentic record; report separately whether native replay refused, drifted or accepted under its documented contract, and enforce manifest refusal in every case of changed bytes. If pinned docs require native refusal/drift, register exact expected native result for that variant before run; contract failure is FAIL, not masked by external integrity.

### Lean obligations
L01 rational interval enclosure for difference and positive-denominator ratio, with nonempty ordered endpoints and valid latent values.
L02 bound decisions sound for all interval members under gt/ge/lt/le (both holds and fails).
L03 open rounding band sound for nearest rounding independent of tie convention; touching endpoint alone cannot establish universal rounding; identity case only for same printed cell/quantum.
L04 finite pass-threshold aggregation sound under three-valued observations and invariant to permutation; nonempty domain and valid threshold explicit.
L05 finite exhaustive agreement implies equality on registered domain; a disagreement refutes equality there, and sampled agreement alone has an explicit countermodel for an unobserved input.

## Status and reporting

A01–A08 all NOT_RUN; registration is not a developer verdict. Component, source-paper replication, formal verification, SDK and independent acceptance verdicts are separate. Allowed statuses PASS, FAIL, BLOCKED, NOT_RUN. Mandatory items cannot be silently excluded, xfailed or replaced. PASS for component requires A01,A02,A03 correspondence controls,A04,A05 all pass; any required false acceptance or oracle mismatch fails. Paper track reports P01–P08 individually and is BLOCKED if required provenance unavailable and otherwise FAIL on unreconciled registered mismatch. Formal/SDK track requires A06/A07. Overall acceptance requires required tracks and A08 pass; conditional/deferred P09/P10 and agent/generative execution do not count as passes. Report every tested denominator and limitation. Preserve failures before fixes, make any repairs a separate candidate and register amendments.

No implementation, test-running, paper re-execution, outreach, PR, main changes or acceptance authorized by this phase. Stop after registration and present for approval.
