# R332 independent audit of the route status table

Role: R332 independent auditor, a fresh Claude Opus subagent. I did not write the candidate. This is an agent audit by spot check. It is not human acceptance, not mathematical certification, and not a re-derivation of the table. I wrote only this file. I dispatched nothing, committed nothing, and edited no coordination record.

Candidate audited: research/claude-route-status-audit-332.md, SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0 (hash recomputed before reading; it matches the brief).

What I read. AGENTS.md, docs/WORKFLOW.md, the mission and both briefs in coordination/missions/round-332/, the candidate, and at source: the acceptance fields (target_status, proof_scope, failed_paths_and_open_bounds) of R195, R197 to R207, R218 to R220, R225, R236, R251, R287, R298, R307, R309, R311, R313, R314, R319 to R331, R187, R189, R190, R192, R193, R196; the notes parallel-witness-6.md, parallel-graph-shapes-23.md, mixed-shape-witness-23.md, astra-charged-68.md, gpt-sparse-character-dual-199.md, scalar-seed-25.md, astra-prime-repair-38.md, astra-positive-39.md, square-order-control.md, astra-endpoint-45.md, claude-a2-spectral-edge-325.md (section heads and section 8 table), claude-route-select-328.md (sections 1 and 3.4), claude-independent-audit-route-select-328.md, claude-independent-audit-new-route-330.md, claude-independent-audit-five-routes-331.md, native-claude-audit-194.md, native-claude-obstruction-inventory-lu-194.md (Remark 1), native-claude-audit-202.md (consequence section), parallel-depth-window-30.md (statement); coordination/roadmaps/psd-fourier-reassessment-after-r217.md, roadmap-v2-corrections-2026-11-24.md (items 1 to 10), delayed-window-passage-static-velocity-obstruction.md (head); checkpoints 197, 287, 307 (static fifth-moment note), 328, 329, 330; the 2026-11-18 route table of research/ledger.md (rows cited and a keyword scan of the limitation column for "fails", "refut", "obstruct", "cannot", "rules out"); and the ledger's acceptance-link coverage, computed by script. I did not re-check any proof line by line.

## Verdict table

| Item | Brief task | Verdict | Short reason |
|---|---|---|---|
| A1 | 1 | Confirmed, scope slightly wider than stated | Caps at the benchmark verified in parallel-witness-6.md, parallel-graph-shapes-23.md, R199, R207, pass 35. R68 covers growing degree o(p^{1/6}) in its once-projected family, so "fixed complexity only" understates it. A1 already contains the degree-eight path family that U3 lists as unsettled (internal inconsistency, see U3). |
| A2 | 1 | Confirmed | scalar-seed-25.md: no fixed continuous scalar correction for 0 < mu < sqrt(2) a; joint or growing-residual corrections left open. |
| A3 | 1 | Confirmed | R38 (tau = 1/5, depth 1; depth 2 for 0 < tau <= 1/10) and R39 (tau = 7/50), every large prime. |
| A4 | 1 | Confirmed | square-order-control.md, explicit Fejer construction along primes p = 1 mod 8 prod(4^j - 1); scope the unrestricted gap only. |
| A5 | 1 | Confirmed, with a wording note | R198 and R331 route 2 are proved caps. R200 is a strictness result, not a cap, and serves as context only. The row title "two-anchor codegree relaxations" should read "the tested scalar two-anchor inequality" (R198 leaves general two-anchor PSD arguments open, as the row's scope sentence says). |
| A6 | 1 | Confirmed | R195 failed paths: K1, K2, K2c (K3 at primes) false on certified values. These are exact inequalities, so finite counterexamples refute them as stated. |
| A7 | 1 | Confirmed | R330 acceptance and audit: maximum ambient codes give (p-1)/4 words; sub-case of C18. |
| A8 | 1 | Confirmed, caveat kept | R331 route 3, proved negative for this encoding family; Burgess for conductor ps recalled, not read. |
| A9 | 1 | Confirmed | R331 route 4, Gross Lemma 9 and Theorem 6 read at source. |
| A10 | 1 | Confirmed | Roadmap corrections item 3; R194 audit lines 39, 226, 270. |
| A11 | 1 | Confirmed | R194 acceptance failed paths: "fails at squares q = r^2 with r = 1 mod 4 for c < 1/2 (inventory Remark 1, one agent check)". |
| A12 | 1 | Confirmed | R298, R307, R313 acceptance records; each failure is scoped to the sufficient statement and gives no lower bound on the true quantity. |
| No A row should move | 1 | Confirmed | None of the twelve is conditional or finite-only in the sense of the brief. A6 rests on finite certified values, but it refutes exact inequalities, which is a valid refutation. |
| B1 | 2 | Confirmed, conditionality to add, one wording error | The barrier (exact iterate unbounded at squares) uses the fixed-depth draft at squares; square-order-control.md says "conditional on the fixed-depth proof draft". R197 accepted that draft with corrections (agent review, valid for all prime powers q = 1 mod 4, not human or specialist review). The row's "Open: the fixed-depth statement itself" is wrong: the fixed-depth statement is agent-accepted; the open items are the prime-specific uniform l2 bound and growing depth. |
| B2 | 2 | Confirmed | astra-endpoint-45.md, display (1): exact agreement on any k tests with norms growing, every large prime, tests chosen after the endpoint. |
| B3 | 2 | Confirmed | R325 Proposition E (a), (b) proved and audited; (c) audited as a method barrier, not a theorem about U; the R325 brief's plan was a trace proof (note section 9 item 3), so B fits the candidate's own rule. |
| B4 | 2 | Confirmed | R326 Proposition 2 (scope narrowed by the audit to Hanson-Petridis applied to subsets of A), Lemmas 3 to 5. |
| B5 | 2 | Confirmed | R327 Proposition R and Corollary R1, audited; exclusions (paired schemes, products of characters, non-polynomial methods) stated correctly. |
| C rows spot-checked | 3 | Confirmed: C1, C3, C4, C5, C10, C11, C13, C14, C15, C16, C18, C19 (with a correction), C20, C21, C22, C23, C24, C25 | Reasons and missing inputs match the cited T-rows, ledger entries and acceptance fields. I found no proved barrier or refutation that moves any of them to A or B. Two omissions and one misattribution, listed below (C16, C19). |
| U1 | 4 | Settle as C | The cited note records a decision: "R218 remains on hold" and "the current evidence is not enough to dispatch an attempt" (psd-fourier-reassessment-after-r217.md, Decision). The candidate's "neither a cap nor a pause decision is recorded" is not right. |
| U2 | 4 | May be settled as C; U is defensible | R197 records cand:growing-depth-marked-window as an unreviewed draft, and checkpoint 197 lists its review as the first proposed call, not dispatched under the search hold since R196. This is a held review, a paused state. |
| U3 | 4 | Split | The degree-eight Chebyshev basis with the opposite-point feature is the "Paths" library of mixed-shape-witness-23.md, and parallel-graph-shapes-23.md ("A fixed number of path columns gives no leading gain") proves its limit is 1/sqrt 2 for every fixed degree M. The finite values 0.71484 and 0.71434 at p = 200009 are the o(1) excess of a capped family. That part belongs in A1. The "Mixed" and "Absolute value" libraries remain open: mixed-shape-witness-23.md sketches a cap of 1/sqrt 2 under unverified hypotheses (component comparison, exceptional subfield contributions, Gram estimate), and its fitted lower bounds above 0.7439 sqrt(n) at p = 4000037 are finite. Keep that residual as U, or as C with that missing input. |
| Correction 1 (field-general obstruction) | 5 | Confirmed, one citation slip | Roadmap corrections item 6 (U-side must fail at squares, L-side must hold, both r classes) and item 10 (non-squareness, not primality) say this. The Yip and Stepanov sentence (tools work for p^k, k odd fixed) is item 4, not item 10. |
| Correction 2 (1/sqrt 2 cap) | 5 | Confirmed | In units of sqrt(n) it is a lower-bound witness value; through theta_+ theta_- = n it is the Hoffman benchmark sqrt(2) sqrt(n). Covers the path family (pass 23), the nested affine family (pass 35), m characters (R199), the R68 family and the three-column completion (R207). |
| Section 3 filters | 5 | Usable after three corrections | Filters 1 to 6, 9 to 11 and 13 match their sources. Filter 8's last clause cites an unreviewed note and a wrong round. Filter 7 should carry the R331 route 3 Burgess caveat. Filter 12 rests on an external public entry. Details below. |
| Section 4 near-available inputs | 5 | Confirmed | Checkpoint 328 lists the R20 source check as "optional record work, not a research round"; R197 lists the window review; the A8 Burgess caveat is in the R331 audit. The U3 item should now be narrowed to the mixed and absolute-value libraries. |
| Section 5 stale records | 5 | 12 of 14 confirmed as written; item 1 inaccurate in detail; item 13 confirmed for C18 and only partly for C16 | Details below. |
| Final verdict | 6 | Reliable enough to serve as the filter, with the corrections listed | No class A or B entry was found wrong. The defects are scope wording, one unreviewed result cited as a barrier, and the three U rows. |

## 1. Class A rows

All twelve A rows check out against the cited acceptance record or note. Each is a counterexample or a proved cap with the scope the row states. None is conditional, and none is a finite observation upgraded to a refutation. Points of detail:

- A1. parallel-witness-6.md line 3: the three columns jointly have restricted optimum 1/sqrt 2 after division by sqrt(n), coefficients arbitrary and field-dependent, "an obstruction to these certificates, not an upper bound on the full theta LP". parallel-graph-shapes-23.md proves the same constant for any fixed number M of path columns plus the constant and opposite-point columns. R199 acceptance: M_m(q) = (1/2 + o_m(1)) sqrt(q) for every fixed m, and a fixed gain needs diverging minimum support. R207 acceptance: "The three columns are exhausted." Pass 35 (ledger line 735): the nested affine extension. R68 covers every polynomial of degree o(p^{1/6}) in its once-projected family (N_I = o(sqrt p)), so this part of A1 is not limited to fixed complexity. The row's closing scope sentence should say "fixed complexity, or degree o(p^{1/6}) in the R68 family".
- A5. R200 proves theta_+ < H_p at every p >= 13 with an additive gap that allows vanishing relative gain. It belongs in the row as context, not as a cap. R198 and R331 route 2 carry the cap.
- A6. The R195 falsifications use certified finite values, but K1, K2 and K2c are exact inequalities claimed at every p, so the counterexamples refute them as stated. The row says so correctly.
- A11. The obstruction comes from one agent check (R194 acceptance). That is enough for A, since the Remark 1 identity is short and exact, but "one agent check" should appear in the row.

No A row should move to B, C or U.

## 2. Class B rows

- B1. The barrier is proved, conditional on the fixed-depth draft research/iteration-parity.md. R197 accepted that draft with corrections as an agent review and agent audit, valid through all prime powers q = 1 mod 4, squares included ("the arithmetic input of the conditional growth of the plus norm at squares" is listed among the covered downstream uses). The row should state this dependency. Its sentence "Open: the fixed-depth statement itself (agent-reviewed in R197)" should read "Open: a prime-specific uniform l2 bound for the exact interior solution, and any growing-depth or rate version (the fixed-depth statement is agent-accepted in R197)."
- B2. Confirmed. astra-endpoint-45.md proves the measurement-fibre construction at every large prime, for either sign, with tests chosen after the endpoint is known.
- B3. Confirmed. Proposition E (a), (b) are proved and audited. (c) is audited as an accounting of the method class "term-by-term bounds valid over all finite fields", which follows from the square value tr M^{2k} >= 1 - 6k/r. Section 9 of the R325 note says the brief's trace plan cannot work, so the route was built on the barred method.
- B4. Confirmed. The method class is as narrowed by the audit (Hanson-Petridis applied to subsets of A). Theorem 1', Theorem S and Proposition A are stated correctly.
- B5. Confirmed, including the exclusions and the conditional NV count.

## 3. Class C spot checks

Checked against source, across eras:

- Early (2026-11 passes and rounds up to R190): C1 (T-row "Fixed damping with finitely many marks", ledger line 494), C3 (T-rows lines 487, 493), C4 (line 541), C5 (line 555), C10 (R189 and R190 failed paths: "Cold paused: per-simple prices retired; only signed mechanisms remain"), C11 (ledger line 839: "needs a bound using primality at colder floors"), C13 (R187, R190, R192, R193 failed paths; the scheme floors and the cand:gp-* dependence are quoted correctly).
- R194 to R290: C14 and C15 (R195, R196), C16 (R201, R202, R207, reassessment after R217), C18 (R203 to R206, R330), C19 (R219, R220, R225, R236, R251), C20 (R218, R287; checkpoint 287: "Hold after R287 at the user's request").
- R297 to R331: C21 (R298, R307, R309, R311, R313), C22 (R314, R319), C23 (R320, R321, R329), C24 (R322 to R324, R328, R329), C25 (R331 route 5).

All recorded reasons and missing inputs match. No C row should move to A or B. Corrections:

- C16, omitted partial barrier. R202 (acceptance and native-claude-audit-202.md) proves that s = o(sqrt q) free nonedge inverse orbits per row still give c_s(q)/q -> 1/8, and that a fixed saving needs residual l1 mass of order q^{3/2}. A positive fraction of positions must change if each change is O(sqrt q). It does not move the row, but it belongs in C16 and in filter 2 or 12. The same audit reduces the free question exactly to a two-ended dispersion statement: a uniform interior mass bound w({|X_k| <= 1 - eps}) >= eta for every inversion-even Fourier probability w whose nonedge positional coefficients vanish. This is relevant to stale item 13 (section 6 below).
- C19, misattributed and unreviewed barrier. The row cites "the static velocity obstruction 'rules out using the spatial cutoff conditions alone' (R220, abstract Walsh five-cell family)". The quoted sentence is from an unlabeled ledger paragraph (line 417) that links coordination/roadmaps/delayed-window-passage-static-velocity-obstruction.md. That note is a synthetic construction on the prime kernel, not a Walsh family, and says "The argument awaits independent review". It appears in no acceptance record. The audited R220 negative is different: "The Walsh comparison has E(8T) of order T, and is an obstruction to abstract reflection arguments at the required scale. It is not a prime Paley family." The row should cite the R220 Walsh obstruction as audited, and the static velocity construction as an unreviewed draft.
- C20. "Research dispatch is paused at R287, on the user's hold" is accurate (checkpoint 287 line 27).

Not found: no other proved barrier in the 2026-11-18 table's limitation column that the candidate omits. The table keyword scan returns rows already covered (A2, A4, B1, C1, C2, C4, C5, C7, C9), external context (the Jig #7 completion obstruction, folded into C16 and filter 12), or explicitly non-Paley models. The R307 static fifth-moment construction (checkpoint note) "awaits independent review" and is rightly not cited.

## 4. The three U rows

- U1, settle as C. The decision section of psd-fourier-reassessment-after-r217.md reads, in substance: R218 stays on hold; both rerooting restrictions lose strictly at every tested prime; the evidence does not justify dispatching a proof that either construction attains the main constant. That note also says the route would be reassessed only on "a uniform asymmetric construction, or a positivity repair that preserves the support and the marks". Proposed C row: reason, coordinator hold after finite outward-interval losses at five primes (unreviewed); missing input, a uniform asymmetric construction or a support- and mark-preserving positivity repair. The finite intervals are not a cap.
- U2, may be settled as C. R197 acceptance and checkpoint 197 (line 33, line 43 item 1) record the statement as unreviewed and propose its review as the first call, under the hold since R196. The draft (parallel-depth-window-30.md, display (1)) claims a field-general window up to log-star depth, for primes and squares. Missing input: an independent review of that draft. Leaving it as U is not an error, but the record does say why it is paused.
- U3, split. The degree-eight Chebyshev basis with the opposite-point feature is covered by the pass-23 theorem. In parallel-graph-shapes-23.md the constraint on even modes involves c_m (T_m(X_k) + sigma Y_m(k)), which is the masked T_m(X) column of mixed-shape-witness-23.md equation (1), and the proof gives limiting optimum 1/sqrt 2 for every fixed M. Move this part into A1. The T-row "Character weights on allowed edges" (ledger line 480) still says the degree-eight values "provide no asymptotic bound on that larger family". That is stale against pass 23, which the candidate's own A1 cites. The residual is the "Mixed" library (XY, Y^2, X^2Y, XY^2, Y^3, XZ, YZ, Z^2) and the "Absolute value" library. For these, mixed-shape-witness-23.md proves that the only nonzero limiting objective sits on the constant feature. It gives a cap of 1/sqrt 2 conditional on the arithmetic component comparison, the exceptional subfield contributions in its (3), and the Gram estimate, "to be verified for the full polynomial library". R199 does not cover these libraries: its rows have at most m Fourier frequencies, while these symbols have dense frequency support. Keep the residual as U, or as C with that missing input. Filter 2 stays unchallenged by recorded data for fixed-degree path families. The open point is only the mixed and absolute-value libraries.

## 5. Scope corrections, filters, near-available inputs

Scope correction 1 is supported by roadmap corrections items 6 and 10. The added sentence about Stepanov tools for p^k with k odd fixed (Yip Theorem 1.7) is item 4 of that file, not item 10.

Scope correction 2 is supported (see A1).

Filters (section 3 of the candidate):

- Filters 1, 3, 4, 5, 6, 9, 10, 11, 13: match their sources and scopes.
- Filter 2: correct. Add the R68 extent (degree o(p^{1/6}) in that family) and the R202 sparse-modification cap. Note that U3's open residual is the mixed and absolute-value libraries only.
- Filter 7: correct. Add the caveat that R331 route 3 rests on a recalled, not read, Burgess bound for conductor ps.
- Filter 8: the clause "Spatial cutoff conditions alone cannot give the first tail (R220)" must be removed or relabelled. Its source is the unreviewed static velocity note, not R220. Replace it with the audited R220 statement: the Walsh comparison obstructs abstract reflection arguments at the required scale. The other three clauses (R45; T-row "Negative-part certificates at zero floor"; R225, an exact square-field control excluding a field-general proof from sector positivity, heights, approximate sector membership and a bounded mark alone) are correct.
- Filter 12: the c > p/192 bound is "the ordinary mathematical argument of the public entry" (Jig #7), cited in the reassessment note. It has not been reproduced in the project. The filter should say it is external and unverified on record. The arithmetic is right: theta_+ <= 2 + sqrt(p/2 + 4c) with c > p/192 gives the floor sqrt(25/24) after division by sqrt(n). This floor bars only the sharp constant, not a fixed gain.

Near-available inputs (section 4 of the candidate): all four claims check out at source. Narrow the U3 item to the mixed and absolute-value libraries.

## 6. Stale records (section 5 of the candidate)

- Item 1, inaccurate in detail. By script, research/ledger.md links acceptance records for rounds 37 to 180, 220 to 295 and 303 to 331. The missing entries are R181 to R219 and R296 to R302. R296 appears only as an unlinked "R296 draft" paragraph, and R298 is named only inside the R305 entry. The candidate omits the 37 to 180 coverage and leaves R298 off the missing list.
- Item 2, confirmed. After the "Round 220" paragraph (ledger line 219) there are 127 non-empty paragraphs before the route table. Five of them name a round or acceptance. The 35 paragraphs above it are labelled "Round N" in prose, not "**RN**".
- Item 3, confirmed (ledger line 481). Add: the "Character weights on allowed edges" limitation is superseded by pass 23 for the degree-eight path family (see U3).
- Item 4, confirmed. 62 acceptance files for rounds 28 to 88 lack the field; 51 of them are round-N-acceptance.json for R37 to R88 (all but R87), and the rest are the older named files.
- Items 5 to 12, confirmed at source (R328 audit section 2.3; R325 Theorem B against R324 source identification; R322 proof scope; checkpoint 329 line 8; R330 acceptance against checkpoint 330 line 8; R181 acceptance; roadmap corrections items 1, 2, 4; R195, pass 36, R323).
- Item 13, confirmed for C18, partly for C16. claude-route-select-328.md section 3.4 says "Every upper-bound route on record passes through one of the two lines." Its "What I read" list covers the ledger head R315 to R327 and the 2026-11-18 table, not R201 to R217. For C18 the R330 audit states the code-gain question is a separately recorded open question with the right control orientation and no prime-specific mechanism. So the R328 sentence overlooks it. C16 is formally a separate sufficient statement (limsup c_free/p < 1/8, open per R201, R202, R207 and the reassessment, which says "the full completion continues as a separate intermediate milestone"). By the R202 audit, though, it is equivalent to a two-ended dispersion bound over all plus-feasible Fourier laws, a close relative of L2's strip dispersion estimate. The record does not say whether either implies the other. Recommended wording: "R328 section 3.4 overlooks the open code-gain route (C18) and the free-completion route (C16); the latter is a separate sufficient statement whose R202 reformulation is a dispersion statement of the same type as L2."
- Item 14, confirmed.

## 7. Verdict

The table is reliable enough to serve as the filter for future route proposals, once the corrections below are applied. All twelve A rows and all five B rows hold at source with the stated scopes. Eighteen C rows checked across eras hold, with no missed refutation or barrier that would move a row. The defects are:
- a misattributed, unreviewed barrier in C19 and filter 8;
- an understated dependency and one wrong word in B1;
- three U rows that the record largely settles;
- small scope and citation slips;
- an inaccurate ledger-coverage sentence.

None changes the candidate's answer to "can the old routes be confirmed dead?". The answer stays no as a whole; twelve restricted families or over-strong statements are refuted, and five routes are dead for their method only.

Class counts after these corrections: A 12 (A1 absorbs the degree-eight part of U3), B 5, C 28 (U1 and U2 added), U 1 (residual U3: mixed and absolute-value libraries), total 46. If the coordinator prefers to keep U2 as U, the counts are C 27, U 2.

## Row corrections

1. A1: scope sentence to read "fixed complexity, or degree o(p^{1/6}) in the R68 once-projected family"; add the degree-eight Chebyshev plus opposite-point basis (T-row "Character weights on allowed edges") as covered by parallel-graph-shapes-23.md.
2. A5: title "two-anchor codegree relaxations" to "the tested scalar two-anchor inequality"; mark R200 as context (strictness), not a cap.
3. A11: add "one agent check (R194 acceptance)".
4. B1: state that the barrier is conditional on the R197 agent-accepted fixed-depth draft; replace "Open: the fixed-depth statement itself" by "Open: a prime-specific uniform l2 bound for the exact interior solution, and growing depth".
5. C16: add the R202 cap for s = o(sqrt q) free orbits and the order q^{3/2} residual-mass requirement; add the R202 two-ended dispersion reformulation.
6. C19: replace the R220 attribution. The audited R220 negative is the Walsh obstruction to abstract reflection arguments. The "spatial cutoff conditions alone" construction is the unreviewed delayed-window-passage-static-velocity-obstruction.md.
7. U1: reclassify as C. Reason: coordinator hold (psd-fourier-reassessment-after-r217.md, Decision). Missing input: a uniform asymmetric construction or a support- and mark-preserving positivity repair.
8. U2: optionally reclassify as C. Missing input: independent review of parallel-depth-window-30.md and vanishing-floor-38.md section 1 (checkpoint 197 item 1), held.
9. U3: move the degree-eight path part to A1; keep the mixed and absolute-value libraries as U (or C with the missing input named in mixed-shape-witness-23.md).
10. Section 1, correction 1: cite item 4, not item 10, for the Yip and Stepanov sentence.
11. Filter 7: add the R331 route 3 Burgess caveat. Filter 8: drop or relabel the R220 clause as above. Filter 12: mark the p/192 bound as external (Jig #7), not reproduced on record.
12. Section 5 item 1: ledger links 37 to 180, 220 to 295 and 303 to 331; missing R181 to R219 and R296 to R302. Item 3: add the stale "Character weights on allowed edges" limitation. Item 13: use the narrower wording in section 6 for C16.

## Report in three lines

- Every A and B row is confirmed at source. No A row should move. B1 needs its R197 dependency stated and one wrong "open" removed.
- Rows to change: U1 becomes C (a recorded hold). U2 may become C. U3 splits, with its degree-eight part already capped by pass 23 and so moving into A1. C19 and filter 8 cite an unreviewed construction as R220. C16 omits the R202 partial cap.
- Verdict: reliable enough to be the proposal filter after these corrections. Corrected counts: A 12, B 5, C 28, U 1.
