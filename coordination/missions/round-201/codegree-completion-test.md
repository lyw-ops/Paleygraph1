# Proposed research mission: codegree-completion-test

Coordinator record: coordination/round-200.json
Record SHA-256: 0bbf66faa60cd18d203a4ba812f626106ab2edc252128d103f621b967d4f2b38
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can a completion of the edge codegree residual with two free real coefficients yield a fixed fractional improvement on the prime upper side? For the plus adjacency A on Q, n=(p-1)/2, d=(p-5)/4, set C=A^2-(d^2/n)J-(d-d^2/n)I, E=A∘C (entrywise), and B=J-I-A. Determine whether limsup_p inf_{t,b real} lambda_max(E+t(C-E)+bB)/p < 1/8, or prove a barrier for that family. Both coefficients can depend on p.

## Why this call is worth making
R200 tests exact equality at a single spectral edge. A leading-constant gain needs a different test. Jig #7 statements 5 and 6 give the second-moment ceiling 2+sqrt(p/2+4c) for every valid completion. Statement 18 reports an ordinary obstruction to c=o(p), specifically c>p/192 at p>=1024, which leaves the fixed-gain threshold p/8 open. Read the current primary text at https://jig.so/p/7?s=6 and https://jig.so/p/7?s=18. R198 (4) uses the codegree on edges but tests one scalar inequality. Here C-E and B can vary on nonedges while every specified edge value is preserved. Check for an existing result before treating this as a new test.

## Current proof obligation
cand:theta-plus-upper-primes requires theta_+(p)≤(1+o(1))sqrt(n) for n=(p−1)/2. Even a fixed δ>0 with theta_+(p)≤(1−δ)sqrt(p) eventually remains open. Control of just the exact spectral edge allows a vanishing relative gap.

## Scope
A method-feasibility test. The existence of this restricted completion is a sufficient condition with unestablished necessity. Do not make it a new required estimate for Problem 26. Verify the graph orientation, diagonal and trace normalization, zero frequency and all nontrivial Fourier modes. Compare t=0 and t=1, with b free, to the optimized two-parameter family and, at a few modest orders, to the unrestricted completion if it distinguishes failure mechanisms. Work with the actual inverse-even circulant data, controlling all frequencies. Include squares with roots from each class mod 4 and 125. Distinguish finite certified intervals from diagnostics, a cofinal subsequence from all primes, and a bound for this family from a bound for all completions. Do not duplicate the public c=o(p) obstruction or the R198 scalar calculation. An unconditional asymptotic gain needs genuine prime versus square input. Check the trivial character separately, include both primal and dual bounds for a rigorous barrier, and compute a cheap all-mode comparison before any long proof attempt. If the optimum already has a cofinal barrier by an existing result, identify the result and stop. An archived or public bound on a different class of completions does not establish that barrier.

## How the result changes the next decision
- If supported: An unconditional limsup below 1/8 on primes proves a fixed saving for ordinary theta_+/sqrt(p) by the public second-moment inequality. Record the actual coefficient, whether the construction verifies all modes and its exact field coverage. This alone would not prove the lower side or the target constant.
- If refuted: A rigorous cofinal prime barrier at 1/8 rules out this two-parameter family for uniform gain. Retire it. State whether freer completions survive and identify which simultaneous frequencies cause the obstruction. An equality for a square or failure at finitely many primes does not refute the prime limsup.
- If inconclusive: Return the decisive verified prime and square comparisons and identify the first unresolved simultaneous-frequency bound. If only a new stronger equidistribution assumption, a restatement of the full LP, or another copy of a fixed-support obstruction remains, retire the proposal and reassess the lower half.

## Read these sources

- research/round-199-acceptance.json (SHA-256 35fc9494decb8ff7c7c2cf95d9f23c446b428fde60e3fcb42aebb9d10b5f910a)
- research/round-200-acceptance.json (SHA-256 5a0cb4048a3fc349ea62958b423bc00b76d1103426d82f4c4497f30ae3763302)
- research/gpt-neighbourhood-projectors-198.md (SHA-256 91b64b7a45a5fae508f646de26d395d6ece0663eea0074f068e3e2315dddc0b8)
- research/native-claude-audit-198.md (SHA-256 faf6e652414ccbc5afd08f17666f1338f2dff258087db9e05d4498d68281d855)
- research/gpt-hoffman-strictness-200.md (SHA-256 eaa57eef995edd2b43117b78242411955dea9f7bec5d70d6be2d994b689dac4c)
- research/native-claude-audit-200.md (SHA-256 0595045b209d395a5e21ae36fc0bb61bf3abdaf51593a3e2a03e0af535fb4587)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

