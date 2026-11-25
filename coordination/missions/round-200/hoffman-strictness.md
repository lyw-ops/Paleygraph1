# Proposed research mission: hoffman-strictness

Coordinator record: coordination/round-199.json
Record SHA-256: a4405b98f3293c6c2e98eab164ab67be7d8454f04efa2785df3370b69a5bb9ad
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For all sufficiently large primes p = 1 mod 4, is theta_+(p) strictly less than the optimized constant certificate H_p=nL/(n/2+L), L=-lambda_min(B), B the adjacency of D_- on Q? Derive and use the exact complementary slackness criterion for equality. Seek an unconditional all-prime proof, an infinite equality family, or a substantive unconditional result on a specified class of primes.

## Why this call is worth making
R198 fixes the denominator and leading Hoffman asymptotic, R199 eliminates all fixed sparse masked duals as a source of a leading improvement. Here even a vanishing strict improvement counts, and squares attain H_q exactly. The initial literature screen covered Magsino–Mixon–Parshall (arXiv:1907.05971), Kunisky (arXiv:2303.16475), the Jig Problem 7 public submissions, and the repository. It found spectral bounds and finite diagnostics. Verify exact prior results before claiming new mathematics. Yves Benoist (https://www.imo.universite-paris-saclay.fr/~yves.benoist/prepubli/24fourierv3.pdf, Prop. 3.1), treats a particular conjugate Jacobi-sum ratio; check its hypotheses before using it to control multiplicities.

## Current proof obligation
For p = 1 mod 4 prime and n=(p-1)/2, establish theta_+(p) <= (1+o(1))sqrt(n). Even a fixed fractional gain over sqrt(p) remains open. An eventual strict inequality theta_+(p)<H_p for the optimized Hoffman value would be a weaker consequence. It could hold with a vanishing gap.

## Scope
Use ordinary Lovász theta with all Fourier constraints. Distinguish the optimized finite-order H_p from sqrt(p)-1 and sqrt(p). Allow arbitrary multiplicity of extremal modes, both inversion classes and composite order of Q. Judge exact equality with algebraic arithmetic or outward bounds. Small primes, squares of odd prime powers from both residue classes and an odd extension such as 125 are controls. Check R195 §4.2 and R198 before any numerical sweep. Do not presume generic simple spectrum, pass a prime-group uncertainty theorem to composite Q, or turn a qualitative gap into an asymptotic constant. If the exact criterion is already known, a restatement does not count as progress. Stop if the only new task is a stronger unmotivated estimate.

## How the result changes the next decision
- If supported: Record proven coverage and any explicit gap, including its scale. Distinguish eventual strictness, a subfamily, and a uniform fractional improvement. A finite test alone gives no asymptotic verdict.
- If refuted: An infinite equality family would refute eventual strictness and, using H_p/sqrt(p) tending to one on that family, refute (U) and the original limit. Verify the sequence, all constraints and the explicit equality independently. Sporadic finite equalities are compatible with eventual strictness.
- If inconclusive: Identify the exact surviving feasibility question and any proven prime subfamilies. If it merely restates theta or needs generic simplicity without evidence, retire this test and switch to the lower side or a distinct prime-sensitive mechanism.

## Read these sources

- research/round-198-acceptance.json (SHA-256 08312628b6bed2388ded07a34536ff010e5c7a01dadc7c5e2be6d688e7be8602)
- research/round-199-acceptance.json (SHA-256 35fc9494decb8ff7c7c2cf95d9f23c446b428fde60e3fcb42aebb9d10b5f910a)
- research/gpt-neighbourhood-projectors-198.md (SHA-256 91b64b7a45a5fae508f646de26d395d6ece0663eea0074f068e3e2315dddc0b8)
- research/native-claude-audit-198.md (SHA-256 faf6e652414ccbc5afd08f17666f1338f2dff258087db9e05d4498d68281d855)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

