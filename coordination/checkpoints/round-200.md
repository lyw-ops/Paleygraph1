# Paley synthesis checkpoint after round 200

Agent assessment following a GPT research proof, an independent Fable mathematical audit and final-file replays. Human review and formal verification remain open.

## Question examined

Does the ordinary clique-bounding theta of the prime Paley neighbourhood attain its optimized finite Hoffman value? The original target is θ₊(p)/√n → 1 for primes p ≡ 1 modulo 4, where n=(p−1)/2.

## What we learned

- **upper-half · qualitative equality question resolved** — For every prime p ≡ 1 mod 4 with p≥13, theta_+(p)<H_p. At five there is equality. All odd square orders attain H_(r²)=r−1. At 125 the inequality is strict. The all-prime equality question is closed. The proof combines a uniform multiplicity bound of 78 with exact modular checks below the analytic threshold. Equation (5) gives an explicit positive additive gap for p>24649.
- **lower-half · unchanged** — R200 estimates the plus optimum relative to its constant dual. It supplies no sharper upper estimate on the minus optimum.

The proof excludes an optimizer supported on the minimum eigenspace plus the trivial mode. It works analytically above 157². The exact computation handles all 1,356 eligible primes through that cutoff, with a separate equality argument at five. The audit independently replayed the finite part using a different modular reduction. A third path certified strictness at 153 prime orders by interval arithmetic. The real cyclotomic norm gives the factor p^(-(φ(n)/2−1)/2) in equation (5). At the first applicable prime 24677 the right side is roughly 10^(-6523). The claimed scale of sharper bounds based on shrinking spectral windows is heuristic. R6 already certified strictness at 9413. Aoki supplies relevant CM-type prior art; priority and a sharper uniform multiplicity classification are unassessed.

## What resists

- **Upper estimate** (R198–R200 and proposed completion test) — cand:theta-plus-upper-primes requires theta_+(p)≤(1+o(1))sqrt(n) for n=(p−1)/2. Even a fixed δ>0 with theta_+(p)≤(1−δ)sqrt(p) eventually remains open. Control of just the exact spectral edge allows a vanishing relative gap.
- **Complementary estimate** (lower side via the product identity, no call in this batch) — cand:theta-minus-upper-primes requires theta_-(p)≤(1+o(1))sqrt(n) along all eligible primes, giving the matching lower side by theta_+ theta_-=n. Both classes of odd square controls satisfy the desired direction.

## Proposed next step

Move from exact edge equality to a test which can decide a leading-constant question. The public second-moment inequality gives a numerical target for a feasible construction, and the published obstruction to sublinear completion cost leaves an interval up to p/8 to investigate. The necessity of this construction for the theta target is unknown.

**First proposed mission** `codegree-completion-test`

Can a completion of the edge codegree residual with two free real coefficients yield a fixed fractional improvement on the prime upper side? For the plus adjacency A on Q, n=(p-1)/2, d=(p-5)/4, set C=A^2-(d^2/n)J-(d-d^2/n)I, E=A∘C (entrywise), and B=J-I-A. Determine whether limsup_p inf_{t,b real} lambda_max(E+t(C-E)+bB)/p < 1/8, or prove a barrier for that family. Both coefficients can depend on p.
R200 tests exact equality at a single spectral edge. A leading-constant gain needs a different test. Jig #7 statements 5 and 6 give the second-moment ceiling 2+sqrt(p/2+4c) for every valid completion. Statement 18 reports an ordinary obstruction to c=o(p), specifically c>p/192 at p>=1024, which leaves the fixed-gain threshold p/8 open. Read the current primary text at https://jig.so/p/7?s=6 and https://jig.so/p/7?s=18. R198 (4) uses the codegree on edges but tests one scalar inequality. Here C-E and B can vary on nonedges while every specified edge value is preserved. Check for an existing result before treating this as a new test.
A method-feasibility test. The existence of this restricted completion is a sufficient condition with unestablished necessity. Do not make it a new required estimate for Problem 26. Verify the graph orientation, diagonal and trace normalization, zero frequency and all nontrivial Fourier modes. Compare t=0 and t=1, with b free, to the optimized two-parameter family and, at a few modest orders, to the unrestricted completion if it distinguishes failure mechanisms. Work with the actual inverse-even circulant data, controlling all frequencies. Include squares with roots from each class mod 4 and 125. Distinguish finite certified intervals from diagnostics, a cofinal subsequence from all primes, and a bound for this family from a bound for all completions. Do not duplicate the public c=o(p) obstruction or the R198 scalar calculation. An unconditional asymptotic gain needs genuine prime versus square input. Check the trivial character separately, include both primal and dual bounds for a rigorous barrier, and compute a cheap all-mode comparison before any long proof attempt. If the optimum already has a cofinal barrier by an existing result, identify the result and stop. An archived or public bound on a different class of completions does not establish that barrier.

- If supported — An unconditional limsup below 1/8 on primes proves a fixed saving for ordinary theta_+/sqrt(p) by the public second-moment inequality. Record the actual coefficient, whether the construction verifies all modes and its exact field coverage. This alone would not prove the lower side or the target constant.
- If refuted — A rigorous cofinal prime barrier at 1/8 rules out this two-parameter family for uniform gain. Retire it. State whether freer completions survive and identify which simultaneous frequencies cause the obstruction. An equality for a square or failure at finitely many primes does not refute the prime limsup.
- If inconclusive — Return the decisive verified prime and square comparisons and identify the first unresolved simultaneous-frequency bound. If only a new stronger equidistribution assumption, a restatement of the full LP, or another copy of a fixed-support obstruction remains, retire the proposal and reassess the lower half.


| Route set aside | Reason |
|---|---|
| Head count or exact Hoffman equality | R200 excludes exact optimality at every prime above five. A leading gain needs control of near-edge mass as well. |
| Shallow masked duals | R199 excludes a fixed fractional gain at any fixed character budget. |
| Sharpen only the norm in (5) | The bound proves a positive gap. A fixed fractional improvement remains an independent estimate. |
| Seek completion cost o(p) | Jig #7 statement 18 reports an ordinary positive linear cost obstruction. The selected test asks whether cost stays below p/8 by a fixed proportion. |
| Promote the selected completion to a necessary reduction | Its success would prove a leading gain. Failure of the family leaves other completions and the prime theta limit open. |

**Reading path**

- `research/round-200-acceptance.json`
- `research/gpt-neighbourhood-projectors-198.md`
- `research/native-claude-audit-198.md`
- `research/gpt-hoffman-strictness-200.md`
- `research/native-claude-audit-200.md`
- `research/square-order-control.md`

Public inputs for the proposed method are the stated second-moment inequality and the submitter’s separately described linear obstruction. [Jig #7 statement 6](https://jig.so/p/7?s=6), [statement 18](https://jig.so/p/7?s=18).
