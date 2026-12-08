You are the R332 route-status auditor (Claude Fable, fresh context). This is a record audit, not a proof round. Read AGENTS.md, docs/WORKFLOW.md and the adjacent exported mission coordination/missions/round-332/route-status-audit-332.md.

Background. The user asked whether the project's old routes can be confirmed dead. R328 to R331 (Claude Fable, Claude Opus, GPT Astra) confirmed the proof pause, but they judged only whether a next decidable step exists, not whether routes are refuted. The coordinator's provisional answer was: most routes are paused for lack of a method, and only a few formulations or method classes are proved to fail (for example, every argument valid over all F_q fails because the local theta at q = r^2 is r - 1; R325 Proposition E bars field-general trace bounds for U(c); R327 Proposition R makes character-linear Stepanov schemes pay full multiplicity; the uniform small-set spectral gap has a counterexample along some primes; the three-column character weights are capped at 1/sqrt 2; R330 and R331 proved several negatives). Your job is to replace that impression with an evidence-backed table.

Sources. research/ledger.md (newest first, about 330 rounds; it contains the "Routes at the 2026-11-18 checkpoint" table and per-round entries), research/README.md, the synthesis checkpoints in coordination/checkpoints/, the acceptance records research/round-*-acceptance.json (their target_status, proof_scope and failed_paths_and_open_bounds fields are the most compact statement of what each round settled), and the linked research notes when a status needs confirming. Work efficiently: use grep and the acceptance JSON fields rather than reading all 1000 notes; open a note only to confirm a barrier or a counterexample.

Task. Identify every distinct route the project has pursued (group rounds that pursue the same route; expect a few dozen routes, not hundreds), and classify each:
(A) Refuted: a counterexample, or a proved cap showing the route cannot reach the target or its milestone. Give the exact result (round, file, theorem or display) and its scope.
(B) Method-barred: a proved barrier excludes a stated method class for this route, while the route's target statement itself is not refuted. Name the barrier and the method class precisely.
(C) Open and paused: stopped for lack of a method or input, by a stop rule, by a quota or by a coordinator decision. Give the reason recorded at the time and the missing input as stated in the record.
(U) Unclassified: the record does not settle it; say why.
Mark conditional results as conditional. Do not upgrade a finite observation to a refutation, and do not downgrade a proved barrier to a pause. Where records disagree (for example a later round superseding an earlier claim, like R328's correction of the R326 subgroup example), use the latest audited record and note the correction.

Deliver research/claude-route-status-audit-332.md in English with:
1. A summary: counts per class and a direct answer to "can the old routes be confirmed dead?"
2. The route table: route name, rounds, class, evidence (round, file, result), missing input for class C.
3. The list of proved barriers that any future proposal must avoid, each with its exact scope and source, phrased as filters.
4. Routes in class C whose missing input is closest to something available (if any), with the reason; do not propose a proof round, just note it.
5. Records you found inconsistent or stale, for the coordinator.
English only, ASCII, no Chinese characters or fullwidth punctuation (many older notes are in Chinese; translate what you cite). Write only that file. Preserve all existing bytes. Do not dispatch, do not commit, do not edit coordination records, and leave no background jobs running. Identify your role. Save the report before returning, and return a short summary with the class counts.
