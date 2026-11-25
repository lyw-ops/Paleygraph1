# Paley synthesis after round 204

Agent assessment following a fresh GPT audit. The ordinary prime theta limit remains open.

## Question examined

Let $Q$ be the nonzero squares of $\mathbb F_q$, $q\equiv1\pmod4$ odd, $n=(q-1)/2$ and $H=P_q[Q]$. Can an independent partial matching $M$ in $H\boxtimes H$ have at least $(1/2+\varepsilon)n$ words for every sufficiently large eligible prime? Such a construction would imply a fixed proportional improvement in $\vartheta(\overline H)$.

## What we learned

- **matching · ordinary arguments.** Every eligible field permits $n/2+1$ words. Start with the local part of the line $y=ax+1$ of nonsquare slope. Its unused column 1 has nonsquare differences from every occupied column, so a word there in an unused row preserves independence and injectivity.
- **matching · uniform curve obstruction at primes.** If $|M|\ge n/2+2$, a degree-$D$ plane curve contains at most $O(D^2\sqrt p)$ words. When $D=o(\sqrt p)$ the estimate improves to $O(D^2+\sqrt p\sum_i(g_i+d_i))$, summing geometric genus and degree over absolutely irreducible components defined over the base field. The estimates use the entire matching to test each component. For $2\le D=o(p^{1/4})$ the maximum for matchings supported on some such curve is eventually exactly $n/2+1$. This holds for $2\le D=o(\sqrt p)$ if the base-defined absolute components have genus zero. The curve may vary with $p$.
- **matching · unrestricted exponent.** Every monomial graph $y=cx^e$ permits at most $n/2$ words at eligible $q\ge13$. For unit exponents and $c\in Q$ the signs at $t,-t,t^2$ force at least $(n-6)/8$ forbidden ratios. Translated powers satisfy the same size cap, and Möbius transforms of powers allow at most $n/2+O(\sqrt q)$ words.
- **matching · exact finite checks.** For $q=5,13,17,25,29,37,41,49$, the maxima are $2,6,7,9,12,13,13,16$. At 125 the independent audit sharpens the study interval to $[32,61]$. In a full matching the edges absent from both copies of the local graph would form a perfect matching. Exact rational inertia counts exclude that possibility. Attainment of 61 remains open. The unrestricted 125 upper bound of 67 from one-letter theta concerns a larger code class.
- **upper-half and lower-and-completion · unchanged.** The extra word gives $(q-1)/\sqrt{q+3}$, weaker than the known $\sqrt q-1$ upper bound. Neither sharp side of the ordinary theta limit nor the free-completion limsup follows. R200 retains its optimized Hoffman strictness and additive gap under the original prime hypotheses. R203 retains its unrestricted two-letter upper bound.

## What resists

| Obligation | Scope and dependent route |
|---|---|
| `cand:partial-matching-prime-gain` | Does some fixed $\varepsilon>0$ give matchings with at least $(1/2+\varepsilon)n$ words at every sufficiently large eligible prime? Low-degree concentration and power graphs are excluded. Arbitrary, high-complexity matchings remain possible. |
| `cand:theta-plus-upper-primes` | Show $\vartheta(\overline H)\le(1+o(1))\sqrt n$. A fixed gain below $\sqrt p$ is an earlier milestone. The selected R205 call tests a sufficient fractional certificate for that milestone. |
| `cand:theta-minus-upper-primes` | Show $\vartheta(H)\le(1+o(1))\sqrt n$ at primes. R203's upper bound on code size leaves this ordinary semidefinite estimate open. |
| `cand:free-codegree-prime-saving` | Is the limsup of the unrestricted codegree completion cost divided by $p$ strictly below $1/8$ on primes? The previously proved support and amplitude conditions do not determine the answer. |

## Proposed next step

Form the graph $J$ on $Q^2$ in which distinct words are adjacent if one coordinate agrees or both differences are squares. Its independent sets are exactly the matchings studied here. Since $J$ contains $H\boxtimes H$, a feasible ordinary theta matrix for $J$ of objective $(1/2+\varepsilon)n$ gives $\vartheta(H)^2\ge(1/2+\varepsilon)n$. Thus $\vartheta(\overline H)/\sqrt p\le\sqrt{(1-1/p)/(1+2\varepsilon)}$ at the same primes. Square controls already cap $\vartheta(J)$ at $(1/2+o(1))n$.

The auditor proposed adding entrywise nonnegativity and the necessary marginal overlap bounds $\max(0,2-n/k)\le\sum_u a(t,u)\le1$ in both coordinates for a trial size $k$. This gives a smaller set of feasible witnesses within the same investigation. An upper bound for that smaller set could exclude integral matchings, while a feasible gain would transfer to ordinary theta.

Test whether prior product theorems give an exact one-letter transfer, and whether an independently constructed positive-definite row on $Q^2$ can cross the threshold. A prime-uniform feasible witness proves the milestone. A cofinal upper bound at baseline rules out a uniform gain by this relaxation. A barrier for the two-parameter row constant on allowed sign classes retires only that subfamily. Compare certified finite relaxations against the integral results, including the 125 inertia exclusion. Keep a computable gap in the relaxation distinct from a matching construction.

| Route set aside | Reason |
|---|---|
| Increasing the complexity of a fixed-degree rational graph | Even a moving plane curve below the stated degree and genus scales has the exact additive ceiling. |
| Raising a monomial exponent | The multiplicative ratio identity gives a degree-independent obstruction. |
| Rounding a fractional optimum to claim a large matching | A theta witness already has a direct implication for ordinary theta. A combinatorial claim would require a separate rounding argument. |
| Repeating sparse codegree or two-letter upper tests | R202 and R203 already give the relevant support obstruction and unrestricted upper bound. |

**Reading path.** Read the [R204 acceptance](../../research/round-204-acceptance.json), [study](../../research/gpt-partial-matching-gain-204.md), [independent audit](../../research/native-claude-audit-204.md) and [R203 synthesis](round-203.md). Compare the [square-order control](../../research/square-order-control.md) and [rational 125 table](../../research/paley-194-nsuniv-table.csv). Check both punctured axes and the allowed double nonsquares when comparing graph products. [Polyanskiy, homomorphic product](https://people.lids.mit.edu/yp/homepage/data/abmaps.pdf) · [Graph isomorphism products and conic relaxations](https://doi.org/10.1007/s10107-023-01989-7)
