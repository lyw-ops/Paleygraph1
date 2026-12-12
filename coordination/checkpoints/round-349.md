# Paley synthesis checkpoint after round 349

Scoped agent synthesis after one independent agent audit. A proof attempt, prove or stop, chosen by the user after R348 ('Take over and attack injectivity.', English rendering, 2026-12-12T17:49+08:00, Claude Code session 77d3ae2d, desktop local_dc921d1e), who in the same answer appointed that session as brain generation 13 (Claude Opus 5.5) and had round 349 authorized for it. Named correction of the R348 record, mission export, dispatch snapshot, Codex launch, receipt, audit and closeout by generation 13. [Acceptance](../../research/round-349-acceptance.json), [coordinator record](../round-349.json), [manifest](../round-349-inflight.json).

## Report in three lines

- **Result (agent acceptance): INJ is proved on a large class of primes and open on the rest; no recorded obligation removed or weakened.** [Report](../../research/codex-jacobi-injectivity-349.md) (Codex, gpt-6.3-astra, with repository access), [audit](../../research/claude-independent-audit-jacobi-injectivity-349.md) (Claude Opus). INJ: at t = p^(-1/5) no nonzero function with Fourier support in the Jacobi hole E_t (about p^(4/5)/pi characters) vanishes on D_-. Proved for every sufficiently large prime p = 1 mod 4 with P^+((p - 1)/2) >= C sqrt p, any fixed C > 41/6 (Theorem 3), a class of relative lower density at least (25 - sqrt 17)/38 = 0.549 among primes p = 1 mod 4 (Theorem 4). The tool is Lemma 1, a rectangular Chebotarev-type rank criterion for n = mL with L prime not dividing m (at most as many hole characters per class mod m as samples in every class), proved by divided differences and reduction at a prime over L, with field-general class counts (Lemma 2).
- **What the audit changed:** nothing of substance; every claim is correct; the results are qualitative (the only rate is about exp(-c p^(9/5) log p)); Theorem 4's constant would exceed the best literature value found (Yang 2026 preprint, above 0.5436) and is specialist-unreviewed; new exact F_p-rank certificates show INJ at every prime p = 1 mod 4 with 17 <= p <= 20000.
- **Next:** hold; the user decides. Rounds without progress: 3 of 3 (347 to 349); the mission export and the dispatch snapshot refuse until the user's stall decision is recorded in coordination/round-349.json.

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged (not addressed) |
| r345-s1-core-size | S1 at the core size and the structured half of C24 | unchanged (not addressed) |
| r345-jacobi-rectangles | JR, the Jacobi rectangle target (campaign stopped) | unchanged (not addressed) |
| r347-exact-hole-extension | EH, the exact-hole extension criterion for (G) | unchanged (INJ, a qualitative necessary condition for PG-A and (35), proved on a class of density at least 0.549; no obligation smaller) |

Evidence labels: Lemmas 1 and 2, Theorems 3 and 4, the complete-fibre count, the rate (5), the Murty-Whang obstruction, the criterion (6) and the progression exclusion are agent proofs by Codex (gpt-6.3-astra) checked line by line by one independent Claude Opus audit; the closing session followed Lemma 1 and the constant 41/6 by hand. Cited: Tao, arXiv:math/0308286; Loukaki, Bull. LMS 2025, Theorems A and B; Caragea, Lee, Malikiosis and Pfander, arXiv:2505.24326; Murty and Whang, LAA 2012; Xi, arXiv:1809.04286; R346 Lemma 3; R343 Lemma Q; Lidl and Niederreiter, Theorem 5.41; Bombieri-Vinogradov; Brun-Titchmarsh. Numbers are finite evidence: lambda_min(A_t) > 0 at every prime p = 1 mod 4 up to 20000 except the dimension exception p = 13, smallest 0.0397 at p = 113, medians rising to 0.43 (research/paley-349-worker-scan.py); exact F_p-rank certificates for 17 <= p <= 20000 and Lemma 1 tests over finite fields (research/paley-349-audit-checks.py); at q = 7^2 to 43^2 lambda_min(A_t) = 0.

## Routes set aside, and why

- INJ for the remaining primes (n with no prime factor at least C sqrt p, conjectured density about 0.31): Lemma 2's estimates overlap with two or more medium prime factors, composite blocks have no single residue characteristic, the recursive argument fails, and the finite-characteristic criterion (6) has no mechanism linking the archimedean hole to the F_p-rank; above all, closing it would change no recorded obligation.
- Lemma 1 as a route to PG-A: a reduction modulo a prime gives no archimedean lower bound beyond the norm bound (5); PG-A needs the relative minor estimate (77) of R348.

## Proposed next step

No call is proposed; the user decides, and the stall gate requires the decision to be recorded first. Options in the coordinator record: (1) pause and record the R348 and R349 results for the website (recommended); (2) a different kind of round toward (G), such as a fresh route review that may question the framework of the last campaigns; (3) one more round on INJ for the remaining primes, judged unlikely to succeed and without effect on the obligations. The auditor's plain statement, shared by the closing session: no route on record on which one further round with the inputs on record can remove or weaken an obligation toward (G).

## Controls for future proposals

As after R348. In addition: a claim of injectivity or full rank for holes on the genuine mask must be compared with Lemma 1 and Theorem 3, which already cover the primes with a prime factor of (p - 1)/2 above (41/6) sqrt p and separate primes from squares only through the factorization of n; a step that is qualitative (a reduction modulo a prime, a norm bound) does not pay toward PG-A, (35) or EH.

## Dispatch status

R349 is closed. Nothing is in flight. The shared-obligation closeout is written (single call, no group). The grant of round 349 is used; the hold stands for everyone, and the stall gate is closed until the user decides.
