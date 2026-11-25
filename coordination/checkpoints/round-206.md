# Paley synthesis after round 206

For primes $p\equiv1\pmod4$, with $n=(p-1)/2$ and $H$ the Paley graph induced on the nonzero squares, the limit $\vartheta(\overline H)/\sqrt n\to1$ remains open. This checkpoint records an agent assessment following an isolated GPT dependency review, mathematical audit and local replay.

## Question examined

Can inequalities valid for a true partial matching rule out all full-size fractional solutions at 17 and 29 or lower the integer cap of 52 at 125? The conflict graph $J$ on pairs forbids equal coordinates and simultaneous adjacency in $H$. A clique cut bounds the summed autocorrelation on a clique of $J$ by one. A one-letter profile records the column masses over the rows of a clique in $H$. For actual matchings each such vector lies in the convex hull of independent-set indicators of $H$, written $\operatorname{STAB}(H)$.

## What we learned

| Change | Evidence and consequence |
|---|---|
| matching | **Exact finite certificates.** Full-size rows attain 8 and 14 at 17 and 29 under every one-letter stable-set profile, including every rectangle and theta-body test. A translated cross, formed by a horizontal and vertical arm, supplies a different family. These constraints exclude the isolated full endpoint at each order. All conflict cliques and all stable profiles together have exact real maxima 7 and 13. True matchings have maxima 7 and 12. |
| matching | **Structural proof and finite computation.** A clique has a central rectangle and two compatible sets of assignments. Recursion over pairs of completely adjacent vertex sets gives the largest mass on such a clique. At 125 a size-52 rational row passes all cliques and all one-letter stable profiles. Its largest off-origin mass is $991565/10^6$. Combined with R205, the strengthened real optimum lies in $[52,52.77216]$, and the integral maximum remains in $[32,52]$. Square controls at 25 and 49 attain 9 and 16. |
| fractional | **Prime-field implication.** The R205 explicit row of value $n/2+\sqrt p/2+O(1)$ passes all conflict-clique cuts for all sufficiently large eligible primes. The proof uses the Hanson–Petridis bounds on local cliques and their common neighborhoods, the structure above and a three-shift character bound on the cross arms. Uniform feasibility of all stable profiles for this row is open. [Hanson–Petridis, Theorem 1.2 and Corollary 1.5](https://arxiv.org/pdf/1905.09134) |
| prime-theta | **Unchanged.** A strengthened relaxation can upper-bound matchings, and a concrete feasible row also lower-bounds ordinary conflict theta. R206 supplies no new leading constant for ordinary prime theta or for the free codegree completion. |

The independent referee built the conflict graph over a second field implementation and certified the 125 maximum with an integer search over 2,821 positive vertices. It also supplied a full-size spatial row at 17 that passes every cross and has Fourier coefficient $1-\sqrt2<0$. Thus positivity of the Fourier spectrum is essential to this particular exclusion at 17. At 29 the cross inequalities suffice without Fourier positivity.

## What resists

| Obligation | Required result and affected route |
|---|---|
| `cand:partial-matching-prime-gain` | For some fixed $\varepsilon>0$, produce true matchings of size at least $(1/2+\varepsilon)n$ throughout the eligible large primes, or rule out that quantifier. At 125 the integer maximum is still unknown. |
| `cand:matching-conflict-fractional-gain` | Obtain the corresponding fixed gain for ordinary $\vartheta(J)$, equivalently an R205 doubly stochastic Fourier coupling with $P_{00}\ge1/2+\varepsilon$ and all double-positive inverse coefficients zero. An upper dual using clique or stable-profile inequalities cannot upper-bound this ordinary program. |
| `cand:free-codegree-prime-saving` | Establish a prime limsup below $1/8$ for the normalized largest eigenvalue of a feasible free completion, or a cofinal barrier. R207 tests the three-parameter sufficient family. |
| `cand:theta-plus-upper-primes` | Prove $\vartheta(\overline H)\le(1+o(1))\sqrt n$. Fixed gain in either matching program or a fixed codegree saving would give an intermediate bound. |
| `cand:theta-minus-upper-primes` | Prove $\vartheta(H)\le(1+o(1))\sqrt n$. Together with the plus bound, vertex transitivity gives the ordinary limit. |

## Proposed next step

Test the dense column suggested by the R202 referee. On the nonedge entries take the pointwise square of the centered codegree divided by $\sqrt q$, and optimize its coefficient along with the two R201 coefficients. A uniform prime gap below $1/8$ would improve the theta upper constant through the R201 implication. A cofinal lower bound reaching $1/8$ would retire this family for an all-prime saving. If only a joint arithmetic support assumption emerges, record exactly what additional estimate it requires and whether it is already known or equivalent to the original obstruction. Small-prime optima alone cannot decide the limsup.

| Route set aside | Reason |
|---|---|
| Add more product rectangles or separate one-letter profile tests at the selected orders | Exact membership in the full stable-set polytope still permits saturation at both small primes. |
| Add further conflict-clique cuts at 29 or 125 | The size-13 and size-52 rows already satisfy every conflict clique. A tighter matching bound requires a different necessary condition. |
| Use R206 clique cuts as an ordinary-theta upper dual | The cuts exploit an integral matching's representation as an average of translates. The ordinary programs at 17 and 29 attain their full endpoints. |
| Tune the previous sparse codegree completions | R201 and R202 certify the $1/8$ asymptotic cost for the two-column family and for fewer than order-$\sqrt q$ positional changes. |

**Reading path.** [R206 acceptance](../../research/round-206-acceptance.json), [research and finite checker description](../../research/gpt-matching-clique-profiles-206.md), [isolated blind assessment and mathematical audit](../../research/gpt-isolated-audit-206.md), [R205 checkpoint](round-205.md), [R202 referee’s dense-column proposal](../../research/native-claude-audit-202.md) and [R201 completion normalization and theta implication](../../research/gpt-codegree-completion-test-201.md).
