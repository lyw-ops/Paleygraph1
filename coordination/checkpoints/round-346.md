# Paley synthesis checkpoint after round 346

Scoped agent synthesis after one independent audit. Second round of the JR campaign, chosen and authorized by the user after R345 ('One round on the low-energy end of JR; authorize 346.', English rendering, session 6d0687dd). Mission exported, request sent, report saved and audit dispatched by brain generation 9 (session 6d0687dd, Claude Fable 5.2); received from the auditor, replayed and closed by generation 10 (session f6dd980d, Claude Fable 5.2, by rotation at the user's word 'Open generation 10.', English rendering, session 6d0687dd). [Acceptance](../../research/round-346-acceptance.json), [coordinator record](../round-346.json), [manifest](../round-346-inflight.json), [shared-obligation closeout](../shared-obligations/round-346-after.json)

## Report in three lines

- **Result (agent acceptance): a field-general fixed loss on the diffuse part of JR; JR weakened, narrowly; no payment.** [Report](../../research/gpt-jr-low-energy-346.md) (GPT Astra 6.3), [audit](../../research/claude-independent-audit-jr-low-energy-346.md) (Claude Opus). Theorem 2: over every large finite field of order q = 1 mod 4, a rectangle A x B of m character sets has |R(A, B)| < 1 - 10^(-40) as soon as one side is Fourier-diffuse (third absolute moment of its spatial Fourier function at most 5, or a trimmed decomposition U + V with ||U||_4 <= 4 and ||V||_2 <= 10^(-6)), with no hypothesis on the other side. Consequence: a rectangle at the JR deficit has smaller energy above 10^5 m^2. Also proved: every exact maximal rectangle at large ordinary prime squares sits in cosets of subgroups of order at most m + 1 (Proposition 1), and a product identity with a prime-specific test from R342 line B2 that the audit finds unusable (it loses by scale).
- **Open:** (G), Conjecture 26, U(c), S1 and both halves of C24, unchanged; JR on the Fourier-peaked class (both sides peaked, energies between 10^5 m^2 and 0.501 m^3), which carries the whole prime-specific difficulty and repeats the JR problem on subgroups at the same scale. Whether squares carry near-maximal rectangles of energy below 0.501 m^3 is open.
- **Next:** hold. The grant of round 346 is used up. The auditor finds no one-round question that would change the assessment and recommends stopping the JR campaign; the user decides.

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged (not addressed) |
| r345-s1-core-size | S1 at the core size and the structured half of C24 | unchanged (a class result pays nothing) |
| r345-jacobi-rectangles | JR, the Jacobi rectangle target | weakened, narrowly (the fixed loss is now needed only on the Fourier-peaked class) |

Evidence labels: Theorem 2 is an agent proof with every constant checked by one agent audit and recomputed by the closing session; its inputs are published and field-general (Xi, arXiv:1809.04286, Theorem 1.1 and Lemma 2.2, citing Katz, ESDE, Theorem 8.4.2, read in Xi's paper and not in Katz's book). Proposition 1 uses Pomerance and Ulmer, arXiv:1204.6705, Theorem 3.2, read at source by the auditor and confirmed by brute force for d <= 2500. Theorem 5 and Corollary 6 are conditional on the agent-accepted R342 line B2. The effect `weakened` follows the audit's first reading: a non-empty part of the recorded obligation that no earlier result covered is proved (rectangles with one diffuse side; diffuse sets of energy between m^2 and about 10^(-11) m^3). It is narrow in three ways the audit states: the argument is field-general and reduces nothing of the prime-specific part; the thresholds are purely asymptotic (at every accessible size the class contains every set, including the exact square extremals at r = 31 and 43); and the random rectangle was already excluded by R345 (38). The audit names `reformulated` as the alternative reading and rejects `unchanged`. Numbers are finite evidence: Lemma 3's normalization holds within 1.006 at seven fields, identities (12) and (41) to machine precision, largest |R| found 0.460, 0.397, 0.442 at p = 4001, 9973, 10009, exactly 1 on the circle at every square tested; the closing session's replay reproduces the audit's script outputs byte for byte and, with an independent script, Lemma 3 and identity (40) at two primes.

## Routes set aside, and why

- The conditional product test (Theorem 5) as an input for the remaining class: it needs conditional product laws on about 1.03 sqrt p points, while low energy forces spatial supports of size at least about r/eta; the statistic is 0.2 to 0.8 on every low-energy and optimized rectangle against the 6 * 10^(-6) it needs, and the pairs it reaches were already excluded by R345 (38). It loses by scale as the R344 pair counts did.
- Extending the field-general moment argument to all low-energy rectangles: low energy bounds the third moment only by sqrt(eta m), and any such extension would have to hold at squares too, that is, it would prove the square stability statement below.
- JR45 and other statements about rectangles with energy a fixed fraction of m^3 near 1/2: as after R345.

## Proposed next step

No call is proposed; the user decides. Options recorded in the coordinator record: (1) stop the JR campaign as the auditor recommends, keep JR on record with Theorem R345, Theorem 2, (10), Proposition 1 and the remaining Fourier-peaked class, and spend one round on a new route selection by GPT Astra 6.3; (2) one more round on JR at the square-stability question: prove, or refute by a construction at squares, that over every finite field of order q = 1 mod 4 a rectangle with |R| >= 1 - 10^(-40) has an energy at least 0.501 m^3 (with Theorem R345 this statement gives JR; the auditor judges it not decidable in one round); (3) pause. Every further round needs a new authorization under the hold. Rounds without progress: 0 of 3 after R346 on the recorded reading; 4 on the audit's alternative reading.

## Controls for future proposals

As after R345. In addition, for any statement about low-energy rectangles: unions of cosets of a subgroup of order h with h tending to infinity and h = o(m) (normalized energy tending to zero, third moment at least sqrt h, outside the R346 class), and the reminder that a field-general argument cannot reach a class that contains the square extremals.

## Dispatch status

R346 is closed. Nothing is in flight. The shared-obligation closeout is written (single call, no group). The grant of round 346 is used up; the hold stands.
