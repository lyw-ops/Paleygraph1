# Proposed research mission: dense-codegree-square

Coordinator record: coordination/round-206.json
Record SHA-256: 674b481d9b9ee56c7c0e72b6aff2b2bbd856a77aa928c65f6dc301b7002efbd8
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For primes p≡1 mod 4, can a dense free nonedge column proportional to the pointwise square of the centered codegree give a fixed saving below the spectral-completion threshold 1/8, or can this entire three-parameter family be ruled out?

## Why this call is worth making
The R202 referee proposed this explicit column but did not test it. Its formula is defined on every nonedge and is allowed a free amplitude. The R202 bound for o(√p) modified locations alone does not determine its effect. R206 tests necessary constraints on integral matchings; this test instead feeds the existing sufficient upper-side theta inequality directly.

## Current proof obligation
cand:free-codegree-prime-saving asks for a prime limsup below 1/8. A successful three-parameter subfamily would imply a sufficient upper-side milestone. The sharp one-letter estimates remain separate.

## Scope
Use R201 normalization Q, n, A, B, C, E, F=C−E. Let S have zero diagonal, equal C_ij²/√q on B-entries and zero elsewhere. Study the infimum over all real t,b,s of λmax(E+tF+bB+sS)/q, allowing coefficients to vary with q. Subtracting any constant times B from S only changes coordinates. Distinguish entrywise squaring on nonedges from matrix multiplication and transform products. First identify exact affine redundancies, exceptional trivial and small-order frequencies, twists, polynomial weights, possible punctual terms and the R201 comparison. In the arithmetic analysis compare the full masked trace with the source theorems for Mellin transforms and local/geometric monodromy; do not assume a new trace factor is independent of the old corners. Explore whether an exact or limiting dual cancels the new slope while preserving the former objective; corner splitting and degeneracy must handle unbounded coefficients. Conversely a positive result needs a feasible primal uniformly on all sufficiently large eligible primes. Separate a cofinal obstruction from an all-prime limit; density-one facts and finite experiments do not prove either. Check both square-root classes (25,49 or larger), nonsquare 125, and primes with earlier finite improvements; enclose each reported decisive optimum or bound with rational/outward arithmetic. Label any remaining missing character-sum estimate exactly and stop on reduction to an equivalent unproved joint-support assumption.

## How the result changes the next decision
- If supported: A uniform limsup below 1/8 gives a valid full free completion and the first fixed proportional upper-side milestone via R201’s prime theta implication. Record the gap and its quantifiers; the sharp constant remains separate.
- If refuted: A cofinal barrier at 1/8 rules out an all-prime fixed saving in this family. A uniform limiting barrier or an exact affine collapse retires it more fully. Neither excludes other dense completions.
- If inconclusive: State which arithmetic correlation or endpoint-slope separation is missing, which finite optima genuinely separate this family from R201, and whether the remaining estimate is already equivalent to the unrestricted free-completion question. Do not launch another coefficient search on finite evidence alone.

## Read these sources

- research/round-205-acceptance.json (SHA-256 1ffe61d2901db9569ffe6c1750c4b4fb20601e7fa9a2b88dae853dba0fa502c7)
- research/round-206-acceptance.json (SHA-256 993a8416ee37210dcfa89ccf084994d1cc8a46f280b120a290b49ff8b4eec05b)
- research/round-201-acceptance.json (SHA-256 2e416e3ef2e0cc61d48039dd5fca85c9cdf9cbf4ec902221af31d6da1598685b)
- research/gpt-codegree-completion-test-201.md (SHA-256 e1b04ebe4ed4ee309b2c7b4e48bc74d0e13fdb5632458c334e373ebfe8a3117d)
- research/paley-201-codegree-check.py (SHA-256 09fce71a254ba79e36dc42a46504003713ba2114c1e4a38fae89f0f687fc1531)
- research/round-202-acceptance.json (SHA-256 fbc3726d59943bb0c48e386ea46ed623af4b6c256569314abc73be8a157f5b0c)
- research/gpt-free-nonedge-support-202.md (SHA-256 8914c03b56d5029742fd060124af3269088a6682015e7396adf5aa26ec6d923b)
- research/native-claude-audit-202.md (SHA-256 7f45d7652a6b41ab96e10a2a257083464fb37f705930c0d34f5e7ba8d02dee93)
- research/paley-202-support-check.py (SHA-256 5e5a71d664514a2fd2ebc63656035c10557eb00637a159e35c42bc1d85a62f13)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

