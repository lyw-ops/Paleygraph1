# Paley synthesis checkpoint after round 348

Scoped agent synthesis after one agent audit by the worker's own model and a coordinator replay. A proof attempt, prove or stop, chosen by the user after R347 ('Attack the polynomial-rate gap.', English rendering, session b04f8911) under the grant of rounds 348 and 349. Mission exported, snapshot captured, request sent and report bound by brain generation 11 (session b04f8911, Claude Fable 5.2); report read in full, audit brief written, audit sent as one GPT Astra 6.3 API call at the user's word ('The audit can be done by the GPT API's Astra.', English rendering, session b04f8911, confirmed in session fea92a0a), numerics replayed and round closed by generation 12 (session fea92a0a, Claude Fable 5.2, by rotation at the user's word 'Open generation 12', English rendering, session b04f8911). [Acceptance](../../research/round-348-acceptance.json), [coordinator record](../round-348.json), [manifest](../round-348-inflight.json).

## Report in three lines

- **Result (agent acceptance): neither polynomial-rate statement is proved or refuted; no recorded obligation removed or weakened.** [Report](../../research/gpt-polynomial-gap-348.md) (GPT Astra 6.3), [audit](../../research/gpt-independent-audit-polynomial-gap-348.md) (GPT Astra 6.3). PG-A (lambda_min(A_t) >= p^(-K) at t = p^(-1/5) for the Gram matrix of the Jacobi hole on D_-): open; not even injectivity is proved for general primes. PG-T (1 - lambda_max(T_{D_+}) >= p^(-K)): open at primes and at squares. Proved: a uniform second moment tr(A_E - I)^2 = e^2/n + O(e/r) and det A_E <= exp(-V_E/4) for every hole on the genuine mask over every field, which bars absolute determinant extraction at this hole size; injectivity for every hole up to about p/8 when (p - 1)/2 is twice a prime; the explicit rate 1 - lambda_max(T_{D_+}) >= exp(-(1 + o(1)) sqrt q log q) at nonsquares; and at large square orders strictness of the compression to D_+ with r^(-1) q^(-C_1 r) <= gap <= (3/4 + o(1))/r.
- **What the audit changed:** the constant 1/2 in the report's opening summary is unproved and withdrawn (leading constant 1); the determinant barrier is a bulk effect and closes no live route; the exponent of the bad-direction count already follows from coherence; Theorem 5's proof gives p/16, the range p/8 follows by a short extension or from Loukaki's theorem on order 2l, and its hypothesis forces p = 5 mod 8; R200 (5) and R347 Corollary 8 are theta bounds, not rates for the compression. The square-order packet analysis is the most substantial new mathematics and says nothing about primes. No usable new input for round 349.
- **Next:** hold; the user chooses. Round 349 of the grant is unused. Rounds without progress: 2 of 3 (347 to 348).

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged (explicit vanishing rates for the compression gap now on record; no fixed gap) |
| r345-s1-core-size | S1 at the core size and the structured half of C24 | unchanged (not addressed) |
| r345-jacobi-rectangles | JR, the Jacobi rectangle target (campaign stopped) | unchanged (not addressed) |
| r347-exact-hole-extension | EH, the exact-hole extension criterion for (G) | unchanged (PG-A open; field-general partial results only) |

Evidence labels: Theorems 1, 2, 5, 6, 10, 11, 12, Corollary 3, Proposition 4, Lemmas 8 and 9, (13), (35) to (37) and the controls are agent proofs by GPT Astra 6.3 checked by one agent audit by the same model without repository access; the closing session followed Theorems 1, 2, 6, 12, (13) and (35) by hand and replayed the numerics, and Lemma 8 was checked line by line by the auditor only. Cited: Xi, arXiv:1809.04286, Theorem 1.1; Tao, arXiv:math/0308286; Loukaki, DOI 10.1112/blms.70192, Theorem A; Griffon, arXiv:1706.07728, Lemma B; Lidl and Niederreiter, Theorem 5.41; R325 input (E1). Numbers are finite evidence (research/paley-348-coordinator-replay.py and research/paley-348-coordinator-replay-audit-checks.py): at p = 1009, 4001, 8009, 10009 the hole at t = p^(-1/5) has 89, 225, 413, 503 modes, lambda_min(A_t) = 0.291, 0.360, 0.407, 0.408, V_E within one percent of e^2/n, log det A_t about -0.56 V_E, and a random hole of the same size is indistinguishable; the compression gap is 0.181, 0.125, 0.132, 0.146 at these primes and 0.562, 0.501, 0.535 times q^(-1/2) at q = 31^2, 43^2, 59^2; at these squares the Gram of the exact endpoint characters has exactly one zero eigenvalue and second eigenvalue 0.57 to 0.66.

## Routes set aside, and why

- Absolute determinant extraction for lambda_min(A_t): even the exact determinant is at most exp(-(1/(2 pi^2) + o(1)) p^(3/5)) (Corollary 3); the conditional norm bound (13) is in this class.
- The relative cofactor estimate (77): PG-A up to a factor e, a restatement.
- The microscopic counts (78) and (79) of multipliers b_j <= q^(-L): the recorded moment bounds for Jacobi sums give a count error O(q^(3/4)) at every width, the product bound gives a count of order sqrt q only at thresholds exp(-c sqrt q log q); a proof would pay a polynomial rate for PG-T by one method and nothing toward PG-A, (35), U(c) or (G).
- Moments: the second moment and the fixed even traces of degree up to 6 cannot exclude one bad direction; any inequality that also holds at squares cannot either.
- Theorem 5 as a density-scale input: qualitative, restricted to p = 4l + 1 with l prime (an order-factorization argument, not a prime-versus-square distinction of the Paley mask), norm-type rate, no bounded extension price.
- A field-general PG-T with right side exactly q^(-1/2): false by Theorem 12; c q^(-1/2) with a small c is not excluded, and the square constant 1/2 is not provable from the report's ingredients.

## Proposed next step

No call is proposed; the user decides. Options recorded in the coordinator record: (1) pause, keep round 349 unused, record the R348 results (the square-order strictness theorem and the explicit rates) for the website and wait for a new idea or input; (2) spend round 349 as one Codex 6.3 Astra session with repository access on a single sharply posed sub-question at density scale that R348 left untouched, first candidate: qualitative injectivity of the Jacobi hole on D_- at t = p^(-1/5) for all large primes, as prove or stop; a round that removes or weakens nothing makes the run three and the gate then asks for the user's decision; (3) an independent Claude Opus line-by-line check of Lemma 8 to Theorem 11, whose only audit is by the worker's own model; a review of a result for the website, not a step toward (G); it needs the user's word under the hold. The coordinator recommends (1), together with (3) if the square-order theorem is to be published. The auditor's plain statement, shared by the closing session: no route on record can make progress toward (G) with the inputs on record; the missing input is quantitative control of a prescribed arithmetic sampling problem beyond square-root scale that detects a single approximate kernel direction, compatible with the exact square counterexample.

## Controls for future proposals

As after R347. In addition: a statement about lambda_min(A_E) must be compared with the second moment e^2/n and the determinant bound exp(-V_E/4), which hold for every hole and at squares; a rate for 1 - lambda_max(T_{D_+}) must be compared with exp(-(1 + o(1)) sqrt q log q) at nonsquares, with the square values (strict, at most (3/4 + o(1))/sqrt q) and with Delta >= t^2 lambda_min(A_t)/4; a claim of injectivity for holes on the genuine mask must be compared with Theorem 5 and Loukaki's theorem (order 2l) and must fail at squares for a reason other than a hypothesis on the factorization of n; R200 (5) and R347 Corollary 8 are theta bounds and must not be quoted as rates for the compression.

## Dispatch status

R348 is closed. Nothing is in flight. The shared-obligation closeout is written (single call, no group). The grant of round 348 is used; round 349 is authorized for the appointed brain (generation 12, through rotation) and unused; the hold stands for everyone else.
