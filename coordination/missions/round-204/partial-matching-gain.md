# Proposed research mission: partial-matching-gain

Coordinator record: coordination/round-203.json
Record SHA-256: 9b3d00c4a119cf6c08dc868bfab0cb4c76364a710506c81522420c9f34eac89c
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can arbitrary partial matchings C⊂H⊠H attain |C|≥(1/2+ε)n for some fixed ε>0 at all sufficiently large primes p≡1 mod 4? Seek a construction or an inverse bound. If general rigidity is out of reach, obtain a discriminating obstruction beyond the rational-graph screen, such as an explicit growing-complexity range.

## Why this call is worth making
R203 settles the unrestricted upper test for the lower side. The opposite inequality on the size of an explicitly constructed code supplies a certificate for the upper side: θ(H)≥√|C| and θ(overline H)=n/θ(H). A nonsquare affine line with a nonzero intercept gives exactly n/2 words at each eligible prime. Beating this baseline by a fixed fraction gives the first proportional gain θ(overline H)≤(1−δ)√p at those primes. The two-sided endpoint dispersion question for free completions would otherwise still require new prime-specific input.

## Current proof obligation
The two-letter upper test is settled. cand:theta-minus-upper-primes still asks for θ(H)≤(1+o(1))√n. Exact unrestricted finite excess, a separate question, would require high fibres.

## Scope
For distinct words of a matching, independence permits one or two nonsquare differences. R203 implies at most √p·|C| ordered double nonsquares, so after scaling one coordinate by a nonsquare the map preserves difference signs for all but O(p^{3/2}) ordered pairs at linear size. Retain the exact one-sided prohibition. Test applicability of partial/robust quadratic-character preserver or direction results, including their density and error thresholds. A global affine sign-reverser with nonzero intercept has exactly n/2 words in Q². A structural theorem forcing o(p) deviations from such a line at densities >1/4 would rule out fixed matching gain; a positive construction must evade it. The R203 auditor separately screened bounded-degree rational graphs (see audit supplement), and Kim–Yip–Yoo arXiv:2405.09319 Theorem 1.4 concerns admissible symmetric polynomials. Do not merely reprove that rational screen. If needed, test a genuine extension: uniform p-dependent reducible plane curves with an explicit increasing degree bound, using normalization, odd divisors, cross-component correlations, singularities, vertical/horizontal projections and inseparability as applicable. Distinguish a fixed-degree bound from an arbitrary-matching bound. No assumption that Q has a nontrivial anti-automorphism. Independent finite anchor matchings: p=13 has six pairs (1,1),(3,3),(4,9),(9,4),(10,12),(12,10); p=17 has seven (1,1),(2,4),(4,9),(8,2),(9,8),(13,15),(16,13). Check signs and fibre degrees independently, compare both square classes and one odd extension, and identify whether finite upper bounds are exact. Restricting to matchings is a sufficient construction for the upper milestone, and other codes and theta certificates remain open.

## How the result changes the next decision
- If supported: For a fixed gain at every sufficiently large eligible prime derive the resulting δ with correct normalization and retain the other half. If evidence only covers a subsequence, give the corresponding restricted conclusion. An explicit prime-by-prime exact certificate can be audited independently.
- If refuted: An all-matching ceiling (1/2+o(1))n rules out this certificate class; list any restricted degree, algebraic or density cases actually proved and keep open the larger cases. Rule out a uniform claim or a limsup only to the extent justified by the quantifiers.
- If inconclusive: Specify the precise density/error regime lacking a rigidity theorem, together with a quantified, genuinely new obstruction or a counterexample to that mechanism. A finite code or an abstract graph model cannot decide the prime limit.

## Read these sources

- research/round-202-acceptance.json (SHA-256 fbc3726d59943bb0c48e386ea46ed623af4b6c256569314abc73be8a157f5b0c)
- research/round-203-acceptance.json (SHA-256 f7b8ae237279a6633929302bfa62781934804a3c6176b00fbccb9d0ce861c983)
- research/gpt-local-strong-square-fibres-203.md (SHA-256 02c88e2bc5b21f45b93bf823669d901ca9766dc16ae1abd3763ace15e59e72ce)
- research/native-claude-audit-203.md (SHA-256 89995503b82ed92cec859bb1fd62b5016c448d3c6ff26266c603a1421c0a7a24)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/paley-194-nsuniv-table.csv (SHA-256 e2423a8ffa259dc890b0423ac9b1b1599961365b174ea67f6be30ab0f806d518)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

