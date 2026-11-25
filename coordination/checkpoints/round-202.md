# Paley synthesis checkpoint after round 202

Agent assessment after an independent GPT audit and two final local replays. Human and formal verification remain open.

## Question examined

Can changing an arbitrarily chosen small set of nonedge positions in each circulant row produce a fixed saving in the centered codegree completion? The original target is ordinary θ₊(p)/√n → 1 for p prime, p≡1 mod 4 and n=(p−1)/2.

## What we learned

- **completion-support · ordinary argument.** For all growing eligible odd prime powers q and s=o(√q), the optimized cost divided by q tends to 1/8. Four full-character densities have O(1/√q) coefficients off the identity for each fixed polynomial test, including at −1. Erasing the selected positions and preserving positivity perturbs their slopes by o(1). A convex combination then cancels both actual global slopes. For a fixed saving δq, at least cδ√q inverse pairs are necessary. The audit also derives a row ℓ¹ requirement of order q^{3/2} and hence a linear support requirement if all positional changes have size at most K√q. Constants may depend on the saving and, for the linear count, on K.
- **completion-support · finite certificates.** Independent outward enclosures cover 19 budget/order combinations and 439 placements. At 97, 401 and 1009 one pair suffices to cross below q/8. For example, c₁(1009)/1009 lies in [0.12388963,0.12388964]. The observed saving at a fixed prime does not imply a uniform saving.
- **upper-half · unchanged.** R200 gives strict θ₊(p)<H_p for p≥13, and a positive additive formula for p>24649. The size of the relative gap remains open.
- **lower-half · unchanged.** An independent code C in the strong square of the localized graph H satisfies |C|≤θ(H)²=θ₋² by Lovász multiplicativity. This gives a test of a consequence of the lower side. At p=13 the eight-word code in the mission has both coordinate fibre sizes at most two and n=6. It was verified by exact pair checks. At 125 the archived rational theta enclosure permits at most 67 words, with n=62. Neither finite observation decides the asymptotic test.

## What resists

| Obligation | Scope and routes |
|---|---|
| cand:theta-plus-upper-primes | θ₊≤(1+o(1))√n along all eligible primes. Even an eventual (1−δ)√p upper bound with fixed δ>0 remains open. |
| cand:theta-minus-upper-primes | θ₋≤(1+o(1))√n along all eligible primes, which supplies the other side via θ₊θ₋=n. The two-letter investigation only tests a necessary consequence for a class of independent sets. |
| cand:free-codegree-prime-saving | Is limsup c_free(p)/p<1/8? The audit identifies an equivalent two-ended dispersion question for all full-dual rows. Square fields supply the opposite control. A sufficient completion for fixed theta gain need not exist just because theta has a gain. |

## Proposed next step

For H induced by the prime Paley graph on the n=(p−1)/2 nonzero squares, prove or refute |C|≤(1+o(1))n uniformly for independent codes C in H⊠H with any fixed bound d on both coordinate fibre sizes. Can d grow with p? Begin at d=2. State an explicit growing range if justified; any fixed d≥2 already covers codes outside single matchings. Keep unrestricted large fibres as an explicit branch.

Switch from negative results for a sufficient upper certificate to an unconditional necessary consequence of the lower-side estimate. Lovász multiplicativity gives |C|≤θ(H)^2=θ_−^2. One matching always has size at most n; two matchings are the first fibre budget where a fixed excess is combinatorially possible. R195 tested weighted one-coordinate Hanson–Petridis constructions; its explicitly unexamined alternative was the Rédei direction approach. R49 treats a one-coordinate subgroup pattern. Neither concerns arbitrary pairs of partial matchings. At 13 a degree-two code of eight words with n=6 already violates the exact finite inequality. Hence a proof must retain an asymptotic error. This is a necessary test of the lower-side target on a different object from the R201/202 sufficient upper-side constructions.

- **Supported** — A prime-uniform estimate settles the indicated class of two-letter obstructions. Report the degree range proved, any remaining high-fibre or large-code cases, and the distinction from ordinary theta. If a general theorem already suffices, transfer it and retire the duplicated subcase.
- **Refuted** — An explicit sequence with a fixed fractional excess implies θ_−/√n≥√(1+ε), refuting the asserted prime limit via θ₊θ₋=n. Check all hypotheses and quantifiers independently. A single exceptional prime is only a finite counterexample to a stronger exact inequality.
- **Inconclusive** — Provide the smallest unsolved incidence estimate (or an explicit counterexample to the proposed proof mechanism), and a certified finite witness or bracket with degree data. If the obstacle is the original theta bound or an existing route in disguise, close this route without proposing a synonymous estimate.

| Route set aside | Reason |
|---|---|
| Sparse positional completion | The necessary support diverges at least on the scale √q for a fixed saving. |
| Another global codegree column | A new dense formula would need an arithmetic mechanism at primes. Adding one heuristic column currently has weaker motivation than the necessary lower-side test. |
| Endpoint reformulation of free dual | An exact equivalence still needs an interior-mass estimate uniform over all dual rows. |
| Order-five divisor test | R49 already gives the density-one exclusion, leaving exceptional primes and general rows untreated. |

**Reading path**

Read the [R202 acceptance](../../research/round-202-acceptance.json), [study](../../research/gpt-free-nonedge-support-202.md) and [independent audit](../../research/native-claude-audit-202.md). For the lower-side test compare the [square control](../../research/square-order-control.md), [R194 interval table](../../research/paley-194-nsuniv-table.csv), and [R195 polynomial-method review](../../research/native-claude-weighted-hp-feasibility-195.md). The strong-product inequality and the direction-counting theorem have different hypotheses. [Lovász](https://www.sfu.ca/~mdevos/notes/semidef/lovasz-theta.pdf) · [Yip](https://doi.org/10.1007/s10623-025-01721-w)
