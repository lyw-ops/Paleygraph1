# Proposed research mission: bounded-coset-rectangular-audit

Coordinator record: coordination/round-209.json
Record SHA-256: 5ea8199f9ac1f12c5ecc6ac08d96f2bb1f5a5732a88b732b8747ffc20ca9e371
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Does the R209 referee’s rectangular-matrix argument give a uniform asymptotic size loss for each fixed orbit budget B on all p≡5 mod 8 prime local cliques K whose squaring image is a clique and whose disjoint doubling U=±K is a union of at most B cosets of G≤Q?

## Why this call is worth making
The original fixed 4×4 minor works only for a single orbit. The R209 referee derived a new mixed collision averaging and replaces a fixed minor by full rectangular rank at T=0 via a formal derivative. An actual doubled clique at (p,g,h)=(853,6,2) and a singular first minor with full rectangular rank at (397,6,3) discriminate between the two formulations. The new proof was not independently reviewed in R209.

## Current proof obligation
General high-energy large prime cliques and all witnesses outside the accepted odd-order coset class remain. Independently verify the referee’s proof for genuine bounded unions under square-image closure (p=5 mod 8); then test the weighted Frobenius norm on general large high-energy prime cliques. Unweighted quotient energy is a separate sufficient test.

## Scope
Start from the R209 independent audit section Referee extension and next task. With h≤B orbits, g=|G|, u=hg, N=(p−1)/g and M=h²g, verify the exact normalization of repetition energy for nonsquare c and the elements (u_i+cu_j a)^g, the degree bound in T=c^g, the root count, signs and coefficient-window indices, full column rank at T=0 for B(W)^(−u), and the rational zero-derivative step in prime characteristic. Address all fixed h (or explicitly a genuine subclass), both signs N−M, inclinations to use a prescribed minor, a uniform gap for fixed B versus a pointwise or subsequence statement, and any small-parameter exceptions. Prefer an explicit epsilon(B) if justified, but do not assume it. Independently reproduce the two-orbit actual control and the three-orbit singular-minor control; add an independently computed representative if useful. Explain why the accepted R209 bound and square/125 controls do not certify this extension. Distinguish squared-image closure and exact bounded orbits from divergent energy. Do not infer any conclusion for general PSD or the original theta problem.

## How the result changes the next decision
- If supported: Independently certify the extended gap for the verified bounded-orbit class and rank the weighted trace second moment next. It eliminates arbitrarily signed or complex clique-supported near-extremizers in that class via the existing entry bound.
- If refuted: Pinpoint a genuine counterexample or missing hypothesis in the intermediate rectangular proof. Preserve R209 and choose a repair only if it closes the precise gap; otherwise change branch to the weighted trace second moment.
- If inconclusive: Record which explicit collision, divisibility, characteristic or formal-series rank condition remains unproved and what subgroup/parameter scope was verified, without claiming that the whole extension holds.

## Read these sources

- research/round-208-acceptance.json (SHA-256 9304d49cc72fb51068d1462ad8def04e5ecfd7c526af458a707e69eb91c20ce3)
- research/round-209-acceptance.json (SHA-256 ef870caffae95b1da26d3517eb5b88b91fa86421d53974b0810ff9a57109fd2d)
- research/gpt-odd-subgroup-indicator-deficit-209.md (SHA-256 49ce0d76f3452c04dea09f1a4184c6ca846413b7e0232968d795defc45db54c0)
- research/gpt-isolated-audit-209.md (SHA-256 7768ff3a27cf1b6d7703da6a57b80b2d9ea9f9be80203b5812aa113aab5124c8)
- research/paley-209-audit-algebra.py (SHA-256 8d09ff8812d791128b0fbda7f9006dd43d838eba4abebd6f2a38067948b632e6)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/gpt-isolated-audit-208.md (SHA-256 11baa933cb1798fc0af64883b7363c05ef4d956c40f5d9ef121573421ab979bc)
- research/gpt-codegree-completion-test-201.md (SHA-256 e1b04ebe4ed4ee309b2c7b4e48bc74d0e13fdb5632458c334e373ebfe8a3117d)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

