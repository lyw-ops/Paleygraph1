# Proposed research mission: matching-conflict-theta

Coordinator record: coordination/round-204.json
Record SHA-256: 88bcaf6356f6b7fa24e9aca1616c560c0f46b05cd9f615d82b0852f73d8383d8
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For the graph J on Q² in which two distinct words conflict if a coordinate agrees or if both differences are nonzero squares, can a feasible ordinary Lovász-theta matrix certify θ(J)≥(1/2+ε)n at all sufficiently large primes p≡1 mod 4? Establish whether this relaxation can yield a new upper-side theta witness even when no large integral matching is known.

## Why this call is worth making
R204 excludes growing-degree curve and arbitrary-power matching constructions. Independent sets of J are exactly the matchings in R204; J contains H⊠H on the same vertices. Hence α(J)≤θ(J)≤min(n,θ(H)²), and a constructive lower bound beyond n/2 transfers directly to the ordinary upper-side milestone. It requires neither a large integral matching nor concentration on a curve. At both square-root residue classes the square theta bound caps the ratio at 1/2+o(1), supplying a veto on field-uniform fixed gains.

## Current proof obligation
cand:theta-plus-upper-primes requires θ(overline H)≤(1+o(1))√n; an earlier milestone is a fixed proportional gain below √p on all eligible large primes.

## Scope
Retain complete row and column cliques and forbid only the double-square off-axis case. Double nonsquares are allowed. Translate-average on Q×Q: test real positive-definite rows with identity value 1, zero at both punctured axes and at D₊×D₊, nonnegative two-dimensional Fourier transform, objective sum of the row. Ordinary entries may be signed. Check the exact relationship to the homomorphic product H⋉complement(H) and the graph-isomorphism product; both adjacency rules differ. Inspect Polyanskiy, On metric properties of maps between Hamming spaces and related graph homomorphisms (homomorphic product section, https://people.lids.mit.edu/yp/homepage/data/abmaps.pdf), and https://doi.org/10.1007/s10107-023-01989-7. First test whether a known theorem or explicit symmetrization already computes θ(J) in terms of a one-letter optimum. A circular certificate that needs the still-open one-letter bound is a stopping outcome. If there is no direct transfer, seek a prime-uniform feasible construction, or determine sharply the capacity of the concrete two-parameter family constant on the allowed off-axis sign classes (+,−),(−,+) with one common value and (−,−) with the other, and zero on all other nonidentity positions. Account for zero and nontrivial modes, genuine varying prime spectra, degenerate parameters and growing coefficients. Compare its certified optimum, unrestricted θ(J), n/2+1, known matching optima, and min(n,θ(H)²) at small primes and both square controls (25,49), plus q=125 by feasible rational/interval witnesses or useful bounds if full computation is prohibitive. Use finite checks to distinguish a relaxation gap from a true construction. Restrict, justify or abandon any extension beyond this family. Look for a concrete separation, direct theorem or genuinely independent additional witness; avoid simply asking a solver for the original theta number. The R204 auditor independently proposed the narrower nonnegative autocorrelation relaxation, also imposing that each off-identity marginal lies in [max(0,2−n/k),1] for objective k. Treat it as a nested test within this call. Every feasible array there is an ordinary theta witness. Its separating upper dual only bounds actual matchings if all their necessary conditions are retained, and does not upper-bound the larger ordinary program. A positive fractional witness certifies theta directly without constructing a matching. Keep the normalization and marginal inequalities exact; give a proven implication or finite certificate where it distinguishes the two relaxations.

## How the result changes the next decision
- If supported: Give prime quantifiers, PSD and support proofs and explicit δ from n/θ(H)≤n/√θ(J). Distinguish a subsequence result and a fractional witness from an actual matching.
- If refuted: An upper bound θ(J)/n≤1/2+o(1) on an unbounded prime subsequence excludes a uniform fixed gain by this certificate. The same bound on all eligible primes excludes a fixed gain even on a prime subsequence. A barrier for just the two-parameter row family retires only that family. If a general identity makes θ(J) tautological, document its exact dependence and close the reformulation unless an independent feasible construction exists.
- If inconclusive: Give a rigorous finite separation or an explicit restricted-family limit and identify the precise missing prime-specific input. Finite evidence cannot decide the prime limit; retain the unstructured matching branch.

## Read these sources

- research/round-203-acceptance.json (SHA-256 f7b8ae237279a6633929302bfa62781934804a3c6176b00fbccb9d0ce861c983)
- research/round-204-acceptance.json (SHA-256 9cf53752c3b49bd849f236ba0e412a35da6d490010d04c04b7b77f04ace7cf7f)
- research/gpt-partial-matching-gain-204.md (SHA-256 c8aea9d29b445ecc4f60c935d5cd248d67798f20bf0f8015773dbe3fe5f019fd)
- research/native-claude-audit-204.md (SHA-256 42a3895b0f0a140ccb6348efdd7b25e4bddbcecd3d205b976a7618245a60ac75)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/paley-194-nsuniv-table.csv (SHA-256 e2423a8ffa259dc890b0423ac9b1b1599961365b174ea67f6be30ab0f806d518)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

