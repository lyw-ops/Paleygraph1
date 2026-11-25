# Proposed research mission: clique-supported-completion-dual

Coordinator record: coordination/round-207.json
Record SHA-256: e19bc827666f23547ef7dbdf881eb7e7131301af26c4ee2af8d74ca591bbf1ae
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Does the R201 fully free completion dual admit a sequence with normalized objective tending to 1/8 through eligible primes using one normalized vector supported on a clique of the local graph, or is the limsup for all such vectors strictly below 1/8?

## Why this call is worth making
The subfield obstruction for the unrestricted dual at squares uses one clique indicator. A prime sequence of clique-supported vectors reaching 1/8 would also rule out the entire free-completion approach to a uniform prime gain. Conversely, exclusion would identify a genuine difference between the two controls and all prime clique witnesses. R195 treated the ordinary theta objective on the clique-decomposable cone. This call treats the centered codegree quadratic form, with arbitrary signed weights on the clique. R202 identifies the relevant two-ended dispersion. Higher powers of the dense column are not needed for this test.

## Current proof obligation
cand:free-codegree-prime-saving remains a limsup strictly below 1/8 through all eligible primes. A cofinal sequence of feasible free duals approaching 1/8 would rule it out. The proposed clique-supported test targets actual feasible duals.

## Scope
For Q the nonzero squares, H its local Paley graph and C=A²−(d²/n)J−hI as in R201, take the supremum of v*Cv over unit vectors supported on a clique K in H. Establish the exact connection to translation averages of vv* and convex mixtures, and to the largest eigenvalue of the specified principal block. On a clique E and C agree. Include arbitrary signed real weights; justify the complex case and shifts if used. Compare the known subfield vector in BOTH square-root classes, the nonsquare 125, and eligible primes. Determine what elementary row bounds (off-diagonal elliptic trace) and Hanson–Petridis on K∪{0} already imply, including an explicit necessary clique size for near-saturation. Investigate use of the actual clique constraints, such as the finite-field character sums on edges and simultaneous common-neighborhood restrictions, or a quantitative prime-field uncertainty estimate on that support. Exhibit a separating inequality with uniform slack, or an actual cofinal feasible witness. State precisely if a proposed strengthening instead assumes an unresolved Paley clique bound. For finite comparisons, enumerate maximal cliques up to symmetry or certify the part covered, bound their principal eigenvalues outward and compare with a certified full optimum at the same order. Report any structural gap between clique mixtures and the full signed PSD cone. A finite gap, an indicator-only result, a square witness or lack of pure Jacobi phases is insufficient for an all-prime conclusion. Stop if the remaining input merely restates two-ended dispersion for this subclass. Preserve unrelated files.

## How the result changes the next decision
- If supported: A cofinal prime witness of cost (1/8−o(1))p also gives c_free(p)/p→1/8 on that sequence by the full upper bound, retiring the whole free-completion route to a uniform saving. State the implied clique size, field sequence and exact feasibility.
- If refuted: A uniform gap for every clique-supported vector retires all convex mixtures of their translation averages as prime obstructions. It narrows any cofinal obstruction to more general PSD duals. It cannot furnish an upper bound on c_free without a separate representation theorem.
- If inconclusive: Record an explicit size, arithmetic, or weighted spectral restriction on possible counterexamples and any independently certified finite separation from the full optimum. Identify exactly where present prime-field input runs out. Do not infer asymptotic dispersion from finite enumeration.

## Read these sources

- research/round-206-acceptance.json (SHA-256 993a8416ee37210dcfa89ccf084994d1cc8a46f280b120a290b49ff8b4eec05b)
- research/round-207-acceptance.json (SHA-256 cbe38511929ed938b0982d9d66b2d1e7fd5dd7dc322b42f51dfefb7e6d07a8ab)
- research/gpt-dense-codegree-square-207.md (SHA-256 30c1a473e6d1c5b952e1296420f7c4e885cdd99add1b0b60ecf5947db1e41c36)
- research/gpt-isolated-audit-207.md (SHA-256 6ee6ef6b0d045e5429ff923999b7c8872e95a1a1ec5be2e7c017820d8dbf56bf)
- research/round-201-acceptance.json (SHA-256 2e416e3ef2e0cc61d48039dd5fca85c9cdf9cbf4ec902221af31d6da1598685b)
- research/gpt-codegree-completion-test-201.md (SHA-256 e1b04ebe4ed4ee309b2c7b4e48bc74d0e13fdb5632458c334e373ebfe8a3117d)
- research/native-claude-audit-201.md (SHA-256 48dfc26d2bea94c27394adf5d1c71463b72b49f3ccd8613d54702bedf9187d93)
- research/round-202-acceptance.json (SHA-256 fbc3726d59943bb0c48e386ea46ed623af4b6c256569314abc73be8a157f5b0c)
- research/gpt-free-nonedge-support-202.md (SHA-256 8914c03b56d5029742fd060124af3269088a6682015e7396adf5aa26ec6d923b)
- research/native-claude-audit-202.md (SHA-256 7f45d7652a6b41ab96e10a2a257083464fb37f705930c0d34f5e7ba8d02dee93)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/native-claude-weighted-hp-feasibility-195.md (SHA-256 f838a5e41bd07fd77d3d4a0f12462afebcce08037f6abcba9017adfe50ed1bd7)
- research/round-195-acceptance.json (SHA-256 3b72d66f82a1e4b5c274464c5f95956cb494a23b29f0635ae8bbb4cece69fd8d)
- research/paley-201-codegree-check.py (SHA-256 09fce71a254ba79e36dc42a46504003713ba2114c1e4a38fae89f0f687fc1531)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

