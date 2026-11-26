# Paley synthesis after round 215

For primes \(p\equiv1\pmod4\), let \(Q\) be the nonzero squares, \(n=(p-1)/2\), and \(H\) the Paley graph induced on \(Q\). The ordinary limit \(\vartheta(\overline H)/\sqrt n	o1\) remains open.

## What we learned

| Change | Accepted scope and evidence |
|---|---|
| clique-supported | For any \(S\subset Q\) with \(s\ge2\), the two smallest eigenvalues of the all-nonsquare-row Gram sum to at least \(2d_p(s)\), with \(d_p(s)=n-(2s/3-1)(1+\sqrt p)\). The real rank-two projection inequality is sharp. For the prime size window this excludes a second signed near-null direction. |
| clique-supported | With fixed \(\delta>0\) and \(S=K\cup aK\) of size at most \((3/4-\delta)\sqrt p\), near-null vectors must be approximately invariant up to sign. For any fixed chain-length cutoff, if the long-chain and complete-cycle vertex count is at most \((1/2-\kappa)\sqrt p\) with fixed \(\kappa>0\), there is a uniform first-eigenvalue gap. For bounded order, the remaining mass is in the allowed real signs on complete orbits, with the compressed Gram of equation (5). |
| clique-supported | The exact \(p=73\) example refutes a positive overlap-mass bound on every finite minimizer. Its normalized minimum is \(32/73\). Editing the two reciprocal-quotient diagonals costs only \(O(\sqrt p)\). The matched-row rational budget improves raw Frobenius on two finite square controls, while its uniform prime threshold remains open. |
| clique-supported | Independent integer inertia reproduced every table, proved the exact \(q=49\) endpoint at 16, and recorded the extra census filter \(m\ge2\) and the \(r=3\) singleton qualification. The square subfield limit uses the signed R211 estimate. The report's overlapping-quotient and divergent-energy classes have no implication established in either direction. |
| free-completion and prime-theta | The unrestricted PSD saving and both ordinary leading-constant bounds remain open. |

## What resists

| Obligation | Scope and affected route |
|---|---|
| Signed clique block | Rule out real near-null vectors on actual residual-size prime local cliques with repeated quotients. R215 limits the number of directions and closes the stated union and component subcase. |
| cand:antipodal-core-signed-gap | For an actual antipodal prime clique \(D=X\sqcup(-X)\), prove order-\(p\) minima of both \(A+F\) and \(A-F\), with \(A=G_{X,X}\) and \(F=G_{X,-X}\). Equivalently, prove a fixed gap below one for the norm of the normalized cross Gram, since \(A/p\) is uniformly well conditioned. This also controls the involution subcase with the R215 union margin. |
| Union extension and other component classes | A uniform union second-eigenvalue gap beyond the size cutoff is equivalent up to constants to the two-smallest sum for this PSD matrix. Either leaves the nearly invariant direction. Other bounded orders and growing-order long chains remain separate component problems. |
| cand:large-prime-clique-quotient-energy | A uniform normalized energy bound on actual large prime local cliques remains separate, including diffuse multiplicities. |
| cand:free-codegree-prime-saving | Decide the unrestricted free-completion saving below \(p/8\). |
| cand:theta-plus-upper-primes and cand:theta-minus-upper-primes | Prove the two ordinary bounds at leading constant one in \(\sqrt n\). |

## Proposed next step

The ready candidate is `antipodal-core-signed-deficit`. Test the absolute row sums of the two paired Legendre traces on actual \(p\equiv1\pmod8\) antipodal cores, then the true signed sectors or the cross-Gram norm if the sufficient row test fails. A uniform paired saving yields both sector gaps. Cofinal failure of the row test retires that sufficient test. A cofinal eligible antipodal clique with an actual near-null sector would refute the arbitrary-overlap criterion at overlap one.

| Route set aside | What stops it |
|---|---|
| Improve only entries at the repeated quotient and its reciprocal | Their total operator norm is at most \(2(1+\sqrt p)\). |
| Infer minimum-vector mass just from positive overlap occupancy | An exact finite minimizer at 73 has zero overlap mass. For cofinal near-null vectors use the R215 quantitative estimates with their respective size conditions. |
| Infer a fixed-linear overlap from divergent normalized energy | The energy count gives only unbounded maximum multiplicity. |
| Reusing short bounded-power covers to capture leading mass | R214 bounds their actual clique occupancy by \(o(\sqrt p)\). |

**Reading path.** [R215 acceptance](../../research/round-215-acceptance.json), [study](../../research/gpt-large-quotient-overlap-signed-deficit-215.md), [independent audit](../../research/gpt-isolated-audit-215.md), [dispatch and replays](../round-215-inflight.json), [ready assessment](../round-215.json), [R214 synthesis](round-214.md).
