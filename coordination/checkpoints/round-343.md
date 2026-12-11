# Paley synthesis checkpoint after round 343

Scoped agent synthesis after independent audits. Second round of the U(c) campaign authorized by the user for rounds 343 to 345; dispatched and closed by brain generation 8 (session 5515173f, Claude Fable 5.2). [Acceptance](../../research/round-343-acceptance.json) · [Coordinator record](../round-343.json) · [Manifest](../round-343-inflight.json) · [Shared-obligation closeout](../shared-obligations/round-343-after.json)

## Report in three lines

- **Result (agent acceptance): two scoped obstructions, no payment.** Line S ([report](../../research/claude-scale-barrier-343.md), [audit](../../research/gpt-independent-audit-scale-barrier-343.md)): in the genuine Paley pattern with D replaced by the fourth powers X_4, at primes p = d^4 + 1 a flat signed vector is an exact eigenvector with eigenvalue at least 1 - 1.1/sqrt p, while every listed square-root-scale statement and field-general identity holds; at every large prime the quartic edge tends to 1 (Katz). Line N ([report](../../research/gpt-density-scale-input-343.md), [audit](../../research/claude-independent-audit-density-scale-input-343.md)): the characteristic-p rank of the Paley matrix gives a count of exterior disagreements at height one; its upgrade to rms height with extra columns fails.
- **Open:** (G), Conjecture 26 and U(c), unchanged. A proof of U(c) needs an input that fails at squares and also fails for the quartic block; nothing on record does both and bounds a signed quadratic form for vectors spread over D.
- **Next:** hold. Both auditors recommend stopping or pausing; the coordinator reports to the user before using round 344. Rounds 344 and 345 are authorized through rotation and unused.

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged |
| r343-quartic-control | Square-root-scale inputs with the listed facts, as a route to U(c) | new_obstruction, scoped (see the acceptance) |
| r343-rank-extra-columns | The characteristic-p rank as a density-scale input | new_obstruction for the extra-column upgrade |

Evidence labels: the quartic eigenvector is a proved identity checked in exact arithmetic at p = 257, 1297, 65537; the infinite family at the literal class depends on the open conjecture that d^4 + 1 is prime infinitely often; the all-prime statement uses a relaxed class and Katz's equidistribution theorem (checked at source by the auditor). The line S audit was a GPT call without code execution, at the user's instruction when the Claude quota was above its gate; the coordinator replayed the exact check at two primes. The coordinator's planted model is withdrawn (not contractive). Rounds without progress after this round: 1 of 3.

## Routes set aside, and why

- Line N's three-cell height lemma: appears to hold at squares, so it cannot be the prime-specific step (audit).
- L343, lemma (6), Lemma H: no technique, or no payment toward U(c).
- One reopening question from the line S audit, not assigned: a quantitative loss, from the ratio-deficit form of R342 line B2 (1), for a specified growing family of signed multiplicative Fourier packets on D.

## Controls for future proposals

Evaluate any proposed input on (T_p, X_4) at p = 257, 1297, 65537, on an interval of (p - 5)/4 points, and on D at a square. An input that holds in the first two cannot prove U(c); these are falsification tests, not acceptance tests.

## Dispatch status

R343 is closed. Nothing is in flight. The shared-obligation closeout is written: one group, cand:a2-spectral-edge-uc over both lines, recognized, dispatch effect same.
