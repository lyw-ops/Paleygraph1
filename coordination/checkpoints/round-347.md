# Paley synthesis checkpoint after round 347

Scoped agent synthesis after one independent audit. A route selection, chosen and authorized by the user after R346 ('Stop JR; authorize 347 and let GPT re-choose the route.', English rendering, session 4fa6a576). Mission exported, snapshot captured, request sent and audit brief prepared by brain generation 10 (session f6dd980d, Claude Fable 5.2); report received and saved, audit brief extended and audit dispatched, replayed and closed by generation 11 (session b04f8911, Claude Fable 5.2, by rotation at the user's word 'Open generation 11', English rendering, session f6dd980d). [Acceptance](../../research/round-347-acceptance.json), [coordinator record](../round-347.json), [manifest](../round-347-inflight.json), [shared-obligation closeout](../shared-obligations/round-347-after.json)

## Report in three lines

- **Result (agent acceptance): a new direct criterion for (G), nothing paid; no recorded obligation removed or weakened.** [Report](../../research/gpt-route-selection-347.md) (GPT Astra 6.3), [audit](../../research/claude-independent-audit-route-selection-347.md) (Claude Opus). Target EH: for every point a of S = {1} union D_+ a function h on Q with h = delta_a on S, Fourier transform zero on the hole E_t = {j : b_j <= t} (b_j = sqrt(1 - k(j)^2), the multipliers of the Paley cross-block from squares to nonsquares; the modes with |k(j)| near 1 and the constant mode) and transform bounded by a constant. Theorem 4 (proved, audited): an extension of price C at width t gives theta_+ <= (1 - t^2/(4C))(sqrt p - 1) through an explicit feasible row of the theta_- Fourier LP, so EH at a fixed width gives (G) with no other obligation; it is impossible at squares (the subfield vector). Proved first step: price at most 3 at width p^(-ceil(sqrt p)) (Theorem 7) and the strictness rate theta_+ <= (1 - p^(-2 ceil(sqrt p))/12)(sqrt p - 1) (Corollary 8).
- **What the audit changed:** every statement is correct, but the first step is empty at every tested prime (the hole at that width is the constant mode alone); its prime-specific input (Lemma 2) is the classical fact that no normalized Jacobi sum is real of absolute value 1, plus a norm bound, with no reference to the mask S, acting at about sqrt p / 4 modes; the open lemma (35) (constant 10 at width p^(-1/5), about p^(4/5)/pi modes) is not a one-round question, pays only a vanishing gain, and implies a polynomial-rate gap 1 - lambda_max(T_{D_+}) >= p^(-7/5)/50 that is not on record. The campaign meets the same wall as the R340 target, U(c) and JR.
- **Next:** hold; the user chooses. The user has authorized rounds 348 and 349 for generation 11 ('Then attack the hard problem.', English rendering, session b04f8911), with a report first if the audit finds EH at the same wall, which it does.

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged (two relations added by the audit, no reduction) |
| r345-s1-core-size | S1 at the core size and the structured half of C24 | unchanged (EH bypasses C24; the strip payment is withdrawn) |
| r345-jacobi-rectangles | JR, the Jacobi rectangle target (campaign stopped) | unchanged (not addressed) |
| r347-exact-hole-extension | EH, the exact-hole extension criterion for (G) | reformulated (new sufficient statement with a verified chain; nothing paid) |

Evidence labels: Lemma 1, Lemma 2, Proposition 3, the duality (8)-(9), Theorem 4, Lemma 6, Theorem 7, Corollary 8 and Theorem 9 are agent proofs checked line by line by one agent audit; the controls 5.1 and 5.2 are conditional on the Katz joint equidistribution of Gauss sums as on record in research/fourier.md; the count of the hole uses Xi, arXiv:1809.04286, Theorem 1.1. Propositions G and P are the auditor's, re-derived by the closing session. Numbers are finite evidence: the true extension price at a = 1 (linear program, primal and dual certificates) is 1.3 to 2.1 at p <= 10009 for widths p^(-1/5) and 0.1 to 0.3, with no growth in p; the actual hole behaves like a random hole of its size; the quartic mask X_4 is infeasible for t >= 0.1 and the squares 43^2 and 59^2 are infeasible with the subfield vector as exact certificate; the stated EH (width 10^(-3)) is not tested in its own regime. The closing session's independent script reproduces the p = 4001 values to every printed digit and adds p = 10009. Rounds without progress: 1 of 3 (round 347).

## Routes set aside, and why

- The open lemma (35) as posed: by audit Proposition P it implies a polynomial lower bound for 1 - lambda_max(T_{D_+}), which is not on record and not known to the auditor from the literature; a proof must use the placement of the actual hole relative to S (Theorem 9), separate S from X_4 at density scale and exclude one near-kernel direction; its payment p^(-2/5)/40 tends to zero.
- Lemma 2 as a density-scale input: it is permutation-invariant in the characters and mask-free; it holds verbatim for X_4 and for intervals, where the extension fails.
- The construction (26) through the inverse Gram matrix: a uniform bound for lambda_min(A_t) at fixed width is a two-sided strengthening of U(c) (audit Proposition G), and by the report's (29) even that would not bound the price.
- Extension for arbitrary holes of a given size: false at positive density on the genuine mask (Theorem 9, the Fejer construction of the square-order control; filter 3).

## Proposed next step

No call is proposed; the user decides. Options recorded in the coordinator record: (1) round 348 on the audit's question, a polynomial lower bound 1 - lambda_max(T_{D_+}) >= p^(-K) for some fixed K at primes (a polynomial-rate form of R325 Theorem D), or the same for lambda_min(A_t) at t = p^(-1/5), GPT Astra 6.3, prove or stop, with round 349 used only after a proof or a usable new input; it belongs to the U(c) family (cand:a2-spectral-edge-uc); (2) round 348 on (35) as the worker posed it, which the auditor judges not a one-round question; (3) no round now. The auditor's plain statement: no route on record can make progress with the inputs on record; the missing input is a quantitative prime-specific uncertainty principle at density scale (a lower bound for the least singular value of minors of the prime-order Fourier matrix between a Paley-defined support and a Jacobi-defined frequency set) that fails at q = r^2 and for X_4.

## Controls for future proposals

As after R346. In addition, for any extension or interpolation statement on the mask S: the subfield vector 1_Z at squares (exact infeasibility), the quartic block X_4 and its punctured translates (pairs j, j + zeta inside the hole), a multiplicative-log interval (runs of consecutive modes inside the hole), arbitrary holes of the same cardinality (Theorem 9), and the scale check that a per-sum arithmetic input (Lemma 2, R200) reaches only about sqrt p deleted modes. A statement that implies a rate for 1 - lambda_max(T_{D_+}) must be compared with R325 Theorem D (no rate) and the exponentially small rates of R200 (5) and Corollary 8.

## Dispatch status

R347 is closed. Nothing is in flight. The shared-obligation closeout is written (single call, no group). The grant of round 347 is used; rounds 348 and 349 are authorized for generation 11 through rotation and unused; the hold stands for everyone else.
