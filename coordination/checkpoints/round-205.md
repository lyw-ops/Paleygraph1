# Paley synthesis after round 205

Agent assessment following the research replay, a mathematical referee’s independent order-125 calculation and a separate dispatch-blind GPT review. ETH Problem 26 for primes remains open.

## Question examined

Write $Q=(\mathbb F_q^\times)^2$, $n=(q-1)/2$, $r=\sqrt q$ and $H=P_q[Q]$ for odd $q\equiv1\pmod4$. For distinct pairs in $Q^2$, the conflict graph $J$ joins them if one coordinate agrees or both differences are nonzero squares. Could a fractional witness of objective $(1/2+\varepsilon)n$ at every sufficiently large eligible prime give a fixed proportional improvement in $\vartheta(\overline H)$? Independent sets of $J$ are the R204 partial matchings. Every feasible ordinary theta row of value $k$ yields $\vartheta(\overline H)\le n/\sqrt{k}$.

## What we learned

- **matching · exact finite certificates.** At 17 and 29, even the nonnegative row with both projection-overlap constraints can attain 8 and 14, while actual matchings attain at most 7 and 12. At 125, the ordinary, nonnegative and overlap upper endpoints yield successive integer caps 58, 53 and 52. An independent spectral-coordinate calculation also excludes every size at least 53. The known 32-word construction leaves $[32,52]$. The R204 upper bound 67 on codes allowing repeated coordinates concerns a larger class.
- **matching · one exact cut.** Each actual matching autocorrelation is an average of indicators of translated independent sets. Its sum on any conflict clique is therefore at most one. At 29, the displayed full-size fractional row has mass $10671/10000$ on a nine-vertex product clique. This excludes the displayed row. The existence of another full-size row satisfying all these inequalities is the next finite test.
- **fractional · constructive lower bound and restricted-family obstruction.** The explicit row has value $(r+1)^2/4-r(r+1)/(r^2+3r-2)$. It even satisfies the overlap bounds for all sufficiently large eligible fields. The actual optimum of the family constant on mixed and double-negative signs is $n^2/T^2+r/2+O(1)=n/2+\Theta(r)$, where $T$ is the largest nontrivial absolute Fourier coefficient of $s(t)=\chi(1-t)$. This uses Xi’s uniform angular discrepancy for Jacobi sums. The family gives an additive increase in $k$, with no fixed proportional gain even along an unbounded prime subsequence. [Xi, Theorem 1.1](https://arxiv.org/pdf/1809.04286)
- **fractional · constraint obstruction.** In Fourier coordinates, a signed row corresponds to a doubly stochastic matrix $P$ with $k=nP_{00}$. If the entire double-positive block is constrained only by making its total zero, the maximum lies between $n-O(r)$ and $n$, including on squares. The argument pairs opposite quantiles, using the whole angular distribution. Nonnegativity would make this aggregate zero equivalent to pointwise zero.
- **prime-theta · unchanged.** The explicit value above lies below $(r+1)^2/4$ and gives no improvement on the one-letter bound $r-1$. The finite strict separation of $\vartheta(J)$ from $\min(n,\vartheta(H)^2)$ rules out that candidate identity. Neither side of the prime theta limit follows.

## What resists

| Obligation | What would settle it and where it is used |
|---|---|
| `cand:partial-matching-prime-gain` | Construct a genuine matching of at least $(1/2+\varepsilon)n$ for every sufficiently large eligible prime, or exclude that quantifier. R204 excludes broad algebraic supports. R206 tests a necessary condition on arbitrary matchings. |
| `cand:matching-conflict-fractional-gain` | Find a doubly stochastic coupling with $P_{00}\ge1/2+\varepsilon$ and exact vanishing of every double-positive inverse Fourier coefficient at those primes. The two-parameter family is exhausted. A construction would imply an upper-side milestone without needing an integral matching. |
| `cand:theta-plus-upper-primes` | Prove $\vartheta(\overline H)\le(1+o(1))\sqrt n$. Both gain criteria above give only an earlier fixed-factor milestone. |
| `cand:theta-minus-upper-primes` | Prove $\vartheta(H)\le(1+o(1))\sqrt n$. All upper duals for strengthened matching relaxations have narrower scope. |
| `cand:free-codegree-prime-saving` | Show the normalized free-completion cost has prime limsup strictly below $1/8$, or give a cofinal obstruction. R205 gives no free completion. |

## Proposed next step

Test the entire class of translated product-clique inequalities on the R205 overlap relaxation, starting at 17 and 29. For a one-letter clique $C$ in $H$, investigate the column profile $b_C(u)=\sum_{t\in C}a(t,u)$. In a translated matching the occupied columns over $C$ form an independent set of $H$. This gives a route to testing these profiles by one-letter clique inequalities or the theta body. Verify the precise implication and compare the cost to previous bounds before attempting a large computation.

An exact exclusion at full size settles feasibility for the selected relaxation at that order. A surviving exact full-size row tests every required cut and witnesses a remaining fractional gap. At 125 only an upper bound below 52 improves the integer cap. An exclusion for all sufficiently large or for cofinally many eligible primes must identify its prime arithmetic input; a finite exclusion leaves that question open.

| Route set aside | Evidence or remaining obstacle |
|---|---|
| Tune the two coefficients, including signed or growing choices | The genuine-spectrum optimum has only order-$\sqrt q$ excess. |
| Replace all forbidden zeros by their scalar signed sum | A feasible near-full objective exists even in the square countercontrols. |
| Use a clipped one-letter product to compute ordinary conflict theta | The strict finite gap already occurs at 37. |
| Transfer an overlap upper bound to ordinary theta | At 125 the overlap upper endpoint is below the ordinary lower endpoint. |
| Exclude saturation because a particular array violates a clique inequality | A proof must address every feasible row of that size. |

**Reading path.** Read the [acceptance](../../research/round-205-acceptance.json), [study and finite table](../../research/gpt-matching-conflict-theta-205.md), [independent spectral calculation and rectangle](../../research/native-claude-audit-205.md), [isolated blind assessment and mathematical review](../../research/gpt-isolated-audit-205.md) and [R204 checkpoint](round-204.md). The first referee received the predecessor summary in its startup context. The isolated referee’s initial packet contained only the frozen research sources and workflow instructions.
