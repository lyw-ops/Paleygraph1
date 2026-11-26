# Proposed research mission: weighted-clique-trace-second-moment

Coordinator record: coordination/round-210.json
Record SHA-256: 03ead7cb359c3a4509ebcec1bc6665e01a739d191fa2501440fab06228bb2f59
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Do there exist fixed positive epsilon, eta and finite A such that on all sufficiently large eligible prime local cliques K with k≥(1/2−epsilon)√p and unweighted multiplicative energy exceeding A k², the squared Frobenius norm of the off-diagonal signed cubic trace matrix is at most (1−eta)p²? Otherwise give a substantive obstruction or a new bound on a class not already ruled out.

## Why this call is worth making
R208 reduced saturation to large supports and divergent normalized multiplicative energy; R209 closed the odd-order exact subgroup model. The weighted second moment can constrain arbitrary weights directly, without assuming closure under squaring, an exact stabilizer, bounded unweighted energy, or sign cancellation. R210 supplies a gap at each fixed orbit budget with square-image closure; the two structural restrictions are not consequences of high energy. R207 already computes the right symmetric-square trace function and its Mellin normalization; it does not estimate the clique-weighted average.

## Current proof obligation
General high-energy prime cliques without these hypotheses remain. Seek a uniform fixed deficit below p² for the squared Frobenius norm of the signed trace block, combining it with the existing small-clique bound.

## Scope
Use tau(a)=sum_t chi(t(t−1)(t−a)) for a≠1, m_K(a)=|K∩aK|, and the centered objective. Weighted sum Σ_{a≠1}m_K(a)tau(a)^2 equals the squared Frobenius norm of the zero-diagonal trace block; verify exact b+sqrt(1−eta)p/8 transfer and treat all k within the real prime clique bound. Try the actual clique difference constraints together with joint trace multiplicities/Legendre family symmetries, or an appropriate prime-field trace or incidence calculation; do not assume uniform distribution of tau(a) in the quotient multiset. Distinguish multiset repetitions m_K(a), signed spectrum, and weighted energy. Reproduce exact finite scores/weighted moments for mathematically informative actual prime cliques and both square controls plus 125; state which controls test prime necessity. No certification of the asymptotic target from exhaustive finite cases or from an unconstrained surrogate. Compare the actual functional with the corrected R207 symmetric-square Mellin traces, including the singular diagonal and trivial frequency; you may try a Fourier, additive incidence or trace-geometric approach, but record constants, surviving high-energy regimes, and every inherited input. If low energy is easier, do not present that as new uniform progress without a strictly stronger quantitative bound or subclass. Restrict the required estimate to the residual set above the fixed unweighted energy budget A, using the already accepted R208 fixed-budget loss on its complement. A stronger bound covering all large cliques is welcome but is not necessary to settle this sufficient test.

## How the result changes the next decision
- If supported: Together with the small-clique Hasse loss and the fixed energy budget loss from R208, a fixed deficit on the remaining supports excludes all clique mixtures as witnesses. The general PSD cone and ordinary theta remain open.
- If refuted: Construct a cofinal actual Paley clique sequence violating the uniform Frobenius bound and test its actual signed top eigenvalue; violation alone does not supply a dual witness.
- If inconclusive: Give a mathematical strength or obstruction for the weighted estimate itself, on a useful strictly enlarged class, or a precise unproved trace/quotient estimate with quantifiers; stop if the argument merely restates R208 or a false domain-general shortcut.

## Read these sources

- research/round-209-acceptance.json (SHA-256 ef870caffae95b1da26d3517eb5b88b91fa86421d53974b0810ff9a57109fd2d)
- research/round-210-acceptance.json (SHA-256 6a8da5db83887ac37db3e4fc9ee7a5d02b6fcc8be86e07989372aff22d0d6163)
- research/gpt-clique-supported-completion-dual-208.md (SHA-256 6d90ea47792c8ab6563e7158042276a1af9fa3fbc4e7f37e16fbf17112c66dbc)
- research/gpt-isolated-audit-208.md (SHA-256 11baa933cb1798fc0af64883b7363c05ef4d956c40f5d9ef121573421ab979bc)
- research/gpt-codegree-completion-test-201.md (SHA-256 e1b04ebe4ed4ee309b2c7b4e48bc74d0e13fdb5632458c334e373ebfe8a3117d)
- research/gpt-free-nonedge-support-202.md (SHA-256 8914c03b56d5029742fd060124af3269088a6682015e7396adf5aa26ec6d923b)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/gpt-bounded-coset-rectangular-audit-210.md (SHA-256 fc678fff23be24387c0a0defa6d0a09a960ed85dd601f9bb8cf976bd4ee78282)
- research/gpt-isolated-audit-210.md (SHA-256 f49185e24ce49805e635c2009059c6c85f21d8b9089d1c27b1695b5be98860fe)
- research/gpt-dense-codegree-square-207.md (SHA-256 30c1a473e6d1c5b952e1296420f7c4e885cdd99add1b0b60ecf5947db1e41c36)
- coordination/checkpoints/round-207-laurent-correction.md (SHA-256 7ad2d7406133d8f7f770fdd23fa783a9fa5bb9ca4bfbf9009c01f3d4a6216d7d)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

