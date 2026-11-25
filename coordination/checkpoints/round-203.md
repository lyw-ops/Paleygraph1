# Paley synthesis checkpoint after round 203

Agent assessment after a fresh independent GPT review, final program replays and a replay of the rational order-125 control.

## Question examined

For H induced on the n=(q−1)/2 nonzero squares of P_q, can an independent set in H⊠H with bounded coordinate multiplicities exceed n by a fixed fraction? The target concerns ordinary θ(overline H) along all primes p≡1 mod 4.

## What we learned

- **two-letter · prior theorem and localization.** Let t=ω(P_q)=α(P_q). Translating a maximum clique through 0 shows ω(H)=t−1. Above each multiplicative translate of a local maximum clique every word has a distinct independent second coordinate. Averaging gives |C|≤nα(H)/(t−1)≤nt/(t−1). Ramsey gives t→∞. This removes the unrestricted two-letter upper test for all growing eligible odd prime powers, including the high-fibre branch.
- **two-letter · ordinary argument.** Counting ordered pairs with two nonsquare differences, then testing disjoint pairs within a fibre, gives an eventual exact cap n when both fibre sizes are at most √q/64. Any excess therefore has t>√q/64, and the preceding bound improves to n+(32+o(1))√q without degree restrictions. For d=o(√q) any repeated coordinate gives |C|≤(3/4+o(1))n. The same stability holds at linear size with total squared marginal multiplicities o(q^{3/2}). Any remaining exact excess is covered by O(√q) rows and columns together.
- **two-letter · finite checks.** Degree-two optima for 5, 13, 17, 25, 49 are 4, 8, 10, 9, 16. The first three use finite enumeration. The latter two match one-letter fractional bounds, as well as the square theta certificates. The 125 witnesses and outward rational theta bound give [33,67] with degree two and [49,67] unrestricted. No exact two-letter optimum is claimed at 125.
- **upper-half and completion-support · unchanged.** R200 gives θ₊(p)<H_p for eligible primes p≥13 and the explicit additive formula (5) at p>24649. R202 excludes sub-square-root positional budgets for fixed codegree savings.

## What resists

| Obligation | Routes and scope |
|---|---|
| cand:theta-minus-upper-primes | Bound θ(H)≤(1+o(1))√n. Even an unrestricted two-letter independence upper bound leaves open the size of the semidefinite optimum. |
| cand:theta-plus-upper-primes | Bound θ(overline H)≤(1+o(1))√n. An eventual proportional gain below √p is an earlier milestone. R204 seeks a sufficient certificate for this milestone. |
| cand:free-codegree-prime-saving | A strict sub-1/8 normalized limsup for all free completions at primes is open. R202 supplies necessary support and amplitude estimates for this sufficient route. |

## Proposed next step

Seek a partial matching in H⊠H of size ≥(1/2+ε)n. An affine line with nonsquare slope and nonzero intercept gives exactly n/2 points in Q². For any constructed C, θ(H)²≥|C| and θ(overline H)=n/θ(H). A fixed gain at all sufficiently large eligible primes gives θ(overline H)/√p≤(1+2ε)^(−1/2)+o(1). A gain on a subsequence gives the bound there.

- **Supported.** For a fixed gain at every sufficiently large eligible prime derive the resulting δ with correct normalization and retain the other half. If evidence only covers a subsequence, give the corresponding restricted conclusion. An explicit prime-by-prime exact certificate can be audited independently.
- **Refuted.** An all-matching ceiling (1/2+o(1))n rules out this certificate class; list any restricted degree, algebraic or density cases actually proved and keep open the larger cases. Rule out a uniform claim or a limsup only to the extent justified by the quantifiers.
- **Inconclusive.** Specify the precise density/error regime lacking a rigidity theorem, together with a quantified, genuinely new obstruction or a counterexample to that mechanism. A finite code or an abstract graph model cannot decide the prime limit.

| Route set aside | Reason |
|---|---|
| Another one-sided or unrestricted fibre upper test | The relative strong-square upper bound already holds for every code. |
| Exact eventual unrestricted bound n | The open additive correction has no further implication for the theta limit. |
| Fixed-degree rational-graph constructions alone | The post-lock audit supplies a negative screen via row correlations. A general matching inverse theorem or a growing-degree range would go beyond it. |
| Another sparse codegree perturbation | R202 proved that o(√q) freely chosen pairs cannot give a fixed saving. |

**Reading path**

Read the [R203 acceptance](../../research/round-203-acceptance.json), [proof](../../research/gpt-local-strong-square-fibres-203.md) and [independent audit](../../research/native-claude-audit-203.md), including its separately labelled curve screen. Compare the [square controls](../../research/square-order-control.md), [rational archive including 125](../../research/paley-194-nsuniv-table.csv) and [R202 synthesis](round-202.md). The symmetric-polynomial pseudorandomness result has specific admissibility hypotheses. [Kim–Yip–Yoo, Theorem 1.4](https://arxiv.org/pdf/2405.09319)
