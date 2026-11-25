# Proposed research mission: local-strong-square-fibres

Coordinator record: coordination/round-202.json
Record SHA-256: c93dca93e0d8880044e68a3050743c64af43489c3d42f12459d053736e77ec31
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For H induced by the prime Paley graph on the n=(p−1)/2 nonzero squares, prove or refute |C|≤(1+o(1))n uniformly for independent codes C in H⊠H with any fixed bound d on both coordinate fibre sizes. Can d grow with p? Begin at d=2. State an explicit growing range if justified; any fixed d≥2 already covers codes outside single matchings. Keep unrestricted large fibres as an explicit branch.

## Why this call is worth making
Switch from negative results for a sufficient upper certificate to an unconditional necessary consequence of the lower-side estimate. Lovász multiplicativity gives |C|≤θ(H)^2=θ_−^2. One matching always has size at most n; two matchings are the first fibre budget where a fixed excess is combinatorially possible. R195 tested weighted one-coordinate Hanson–Petridis constructions; its explicitly unexamined alternative was the Rédei direction approach. R49 treats a one-coordinate subgroup pattern. Neither concerns arbitrary pairs of partial matchings. At 13 a degree-two code of eight words with n=6 already violates the exact finite inequality. Hence a proof must retain an asymptotic error. This is a necessary test of the lower-side target on a different object from the R201/202 sufficient upper-side constructions.

## Current proof obligation
cand:theta-minus-upper-primes asks for θ₋(p)≤(1+o(1))√n. The bounded-fibre strong-square test is a necessary consequence; even the unrestricted two-letter independence bound would not imply the full theta estimate.

## Scope
Research feasibility rather than assume the full lower side. At d=2 encode C as a bipartite graph of maximum degree two, equivalently a union of two partial matchings. Distinct words must have a coordinate with a nonzero nonsquare difference; equal coordinates are confusable. Use the fact both coordinates are themselves squares. Compare the sharp graph product implication to any direction or collision estimate; read primary Lovász Shannon capacity, Hanson–Petridis, Di Benedetto et al., and Yip's direction theorem (DOI 10.1007/s10623-025-01721-w). Ordinary Rédei counts cannot assume both differences have opposite signs, since two nonsquare differences are allowed. Factorable rectangular codes, an ambient-only argument, a mere restriction of the theta LP, a density-one statement or a finite violation do not decide this test. Check prior work and any applicable general graph theorem before new proofs. At squares, θ_−=(r+1)/2 supplies the correct control for both r mod 4. At 125 R194 gives θ_−∈[8.1902,8.1903] and n=62, so the theta bound alone permits 67 words. Verify explicit finite packings at small primes, 25 and 49, and an odd extension as practical. Exact codes/upper certificates vs floating or heuristic estimates must be distinguished. Stop a failed counting mechanism if it recovers only the ambient or tautological bound. Screen the following tentative counting mechanism before computational search. Pull back adjacency with equality in each coordinate to the words of C. The two off-diagonal edge sets are disjoint. Marginal degree bounds and Paley mixing should quantify the deficit of their total from the complete graph. With two words in a fibre, a word whose second-coordinate adjacency distinguishes their second coordinates forces an unused pair. Estimate the sizes of agreement sets on Q by character sums, allowing arbitrary fibre positions, coincident roots, nonuniform degrees, and multiplicities. For d>2 choose the more heavily used coordinate first, test several points in the same fibre, and avoid overcounting. These are suggestions, not accepted inequalities. Baseline rigorously checked for d=2 at p=13: (1,12),(3,12),(4,4),(4,10),(9,3),(9,9),(10,1),(12,1). Also distinguish general two-letter product codes from the classical rectangular bounds obtained from one-letter independent sets. If the bounded-fibre claim is a direct prior result, transfer it and spend effort only on the smallest genuine extension. No assertion that a code cap is sufficient for the full theta limit.

## How the result changes the next decision
- If supported: A prime-uniform estimate settles the indicated class of two-letter obstructions. Report the degree range proved, any remaining high-fibre or large-code cases, and the distinction from ordinary theta. If a general theorem already suffices, transfer it and retire the duplicated subcase.
- If refuted: An explicit sequence with a fixed fractional excess implies θ_−/√n≥√(1+ε), refuting the asserted prime limit via θ₊θ₋=n. Check all hypotheses and quantifiers independently. A single exceptional prime is only a finite counterexample to a stronger exact inequality.
- If inconclusive: Provide the smallest unsolved incidence estimate (or an explicit counterexample to the proposed proof mechanism), and a certified finite witness or bracket with degree data. If the obstacle is the original theta bound or an existing route in disguise, close this route without proposing a synonymous estimate.

## Read these sources

- research/round-201-acceptance.json (SHA-256 2e416e3ef2e0cc61d48039dd5fca85c9cdf9cbf4ec902221af31d6da1598685b)
- research/round-202-acceptance.json (SHA-256 fbc3726d59943bb0c48e386ea46ed623af4b6c256569314abc73be8a157f5b0c)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/native-claude-weighted-hp-feasibility-195.md (SHA-256 f838a5e41bd07fd77d3d4a0f12462afebcce08037f6abcba9017adfe50ed1bd7)
- research/paley-194-nsuniv-table.csv (SHA-256 e2423a8ffa259dc890b0423ac9b1b1599961365b174ea67f6be30ab0f806d518)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

