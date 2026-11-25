# Proposed research mission: matching-clique-profiles

Coordinator record: coordination/round-205.json
Record SHA-256: 47de1d59b9b5a88e716633d9bc1d0b57aff281afa6861fd7176884fe9f3b1332
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For the partial-matching conflict graph J, do valid clique inequalities for the autocorrelation row rule out every full-size fractional row at q=17 or 29, or improve the certified integer upper bound at q=125? Determine whether the cuts supply an arithmetic obstruction for general large primes.

## Why this call is worth making
The R205 full-size nonnegative witnesses at 17 and 29 coexist with strictly smaller true matching optima. The first independent mathematical auditor identified a concrete rectangle cut violated by the displayed 29 witness. A single violated witness cannot settle feasibility at saturation. These cuts use higher consistency of genuine matchings absent in the R205 overlap relaxation; potential finite exclusions and surviving fractional witnesses distinguish which consistency is missing.

## Current proof obligation
cand:partial-matching-prime-gain is still open for general matchings. Can all rectangle cuts exclude saturation at 17 or 29, or size 52 at 125?

## Scope
For M of k words, a(g)=|M intersect gM|/k is the mean of the indicators of the k translates M/m containing the identity. Thus sums on every clique of J are at most one. First test all clique rectangles C×D for local one-letter cliques, on the original row and at every translate; use all maximal cliques if needed at small orders. Translation invariance of J includes those translates, and row symmetrization must retain the inequalities on every orbit. Enforce exact PSD, injectivity, nonnegativity and both nonlinear lower margins at actual k from R205. Check the excluded interval (n−1,n) and handle the isolated full-size endpoint independently. Derive or disprove the proposed stronger profile test: for a clique C of H, the column vector b_C(u)=sum_{t in C} a(t,u) belongs to STAB(H) for a genuine matching because each translated matching hits C in an independent column set. Rectangles correspond to testing b_C against cliques; TH(H) is a computable intermediate condition, not an integral membership oracle. Compare which constraints are already implied or circular before applying them. At q=17,29 search for an exact full-size surviving row or a rational separation that excludes ALL such rows. At 125 rigorously certify any integer improvement, or report feasibility bounds with their exact direction. Check both square controls (25,49), use R204 integral witnesses as lower controls, and separate arbitrary two-letter codes. Seek a uniform or cofinal prime consequence only through a precise class of cliques/profiles; test whether known Paley clique bounds or one-letter theta already imply the asserted consequence. If rows near n/2 satisfy a whole cut class by size alone, prove the precise scope. A failed fractional witness or finite exclusion supplies no general asymptotic bound. No upper dual here upper-bounds ordinary theta(J). Limit dense SDP work by symmetry and rational enclosures.

## How the result changes the next decision
- If supported: A proof excluding all candidate rows at the specified threshold sharpens the matching upper bound there. Identify exactly which inequalities separate. A cofinal prime upper bound (1/2+o(1))n would rule out all-prime integral matching gain; a uniform such bound would also rule out subsequence gain by integral matchings.
- If refuted: An explicit surviving row satisfying the entire stated cut family gives ordinary theta lower evidence and demonstrates a gap in the matching relaxation when known integral maxima are smaller. Preserve all translates and distinguish rectangles from arbitrary cliques.
- If inconclusive: State the strongest exact finite separation or structural implication, whether it already follows from a one-letter bound, and an explicit remaining obstruction. Stop at the same cut strength if no full-feasibility or strict new bound or independent structural statement follows.

## Read these sources

- research/round-204-acceptance.json (SHA-256 9cf53752c3b49bd849f236ba0e412a35da6d490010d04c04b7b77f04ace7cf7f)
- research/round-205-acceptance.json (SHA-256 1ffe61d2901db9569ffe6c1750c4b4fb20601e7fa9a2b88dae853dba0fa502c7)
- research/gpt-matching-conflict-theta-205.md (SHA-256 43c34185c3da63cc1a0b743d6a1e388f215f1006b474cb943fc4e8ba888ecfa4)
- research/paley-205-conflict-check.py (SHA-256 2c0ee529a77dc822421cd620dbebbd19d51ba3415314f17f5a1869a1859aba44)
- research/native-claude-audit-205.md (SHA-256 15a2654c26c1310aea22861f249ee9d89dcc349d72ec5e37a4a73ce2961b0ae4)
- research/paley-205-audit-spectral.py (SHA-256 0c9a7e703e3c408c888b25c8a6aebde7d8c24d0178279a3285a4cb3c6e29ac7b)
- research/gpt-isolated-audit-205.md (SHA-256 da26e5da196886fcf6d4090d1f930b0f29292c6f03694b67233bef95fda96a09)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

