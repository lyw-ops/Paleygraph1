# Paley synthesis after round 208

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the Paley graph induced on $Q$. Whether $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Does a unit vector supported on a clique of $H$ reach cost $(1/8-o(1))p$ in the free centered-codegree completion dual along a cofinal prime sequence? R201's subfield indicator does so at squares in both root classes. The vector may have arbitrary signs. Its translation average is a trace-one PSD matrix vanishing on every nonedge.

## What we learned

| Change | Evidence and consequence |
|---|---|
| clique-supported | **Ordinary argument.** The maximum over clique mixtures equals the maximum top eigenvalue of a clique block. A prime sequence approaching $1/8$ must have $(1/2-o(1))\sqrt p\le k\le(1/\sqrt2+o(1))\sqrt p$ and $E_\times(K)/k^2\to\infty$. When this ratio is bounded by a fixed $M\ge1$, the normalized limsup is at most $(1-\sin^2(\pi/(128M)))/8$. The eigenvalue equation bounds the largest coordinate of the top vector, the quotient multiplicities bound its Fourier fourth moment, and the Jacobi arcsine marginal gives vanishing density at the endpoints. |
| clique-supported | **Exact identity.** For unit $v$ supported on a clique, $h_*-v^*Cv=(1+1/n)|\sum v|^2+\|Mv\|^2/4$, with $h_*=q/8+7/8+1/n$ and $M_{tx}=\chi(t-x)$ on nonsquare rows and square columns. At prime order every proper column subset of $M$ is independent. At both kinds of square orders, the subfield indicator is killed exactly. The referee proved the corresponding global matrix identity by splitting the full-field sign matrix into its square, nonsquare and zero rows. R6’s strict prime endpoints already give the qualitative rank conclusion given the identity. The new modular proof gives only a pointwise determinant loss. |
| clique-supported | **Special prime family.** For odd-order subgroup clique cosets at primes $1\bmod8$, doubling by sign and applying Hanson–Petridis gives normalized limsup at most $1/(8\sqrt2)$. At primes $5\bmod8$ the signed graph of the doubled set gives $k\le(\sqrt p+3)/2$. On an odd-order subgroup the referee showed independently that every nontrivial character has squared real part summing to $k/2$, so the Hasse and Cauchy–Schwarz bounds give the same $1/(8\sqrt2)$ limsup for those modes. Only the indicator remains in that residue class. |
| free-completion | **Finite certificates.** All maximal cliques were covered at six orders. Clique mixtures have strictly smaller optimum than the full dual at $25,125,41,97,401$. At $49$ an alternating four-vertex vector and a matching primal completion give the common normalized optimum $73/1176$. The referee independently reproduced all six pairs, established the exact clique value $1/20$ at 41, and added $37\equiv5\bmod8$, where the clique and full optima lie respectively in $[0.06576501,0.06576502]$ and $[0.08384303,0.08384304]$. Both final checkers passed local replay. |
| prime-theta | **Unchanged.** The unrestricted prime limsup, a fixed gain in the theta upper constant and the ordinary theta limit remain open. |

## What resists

| Obligation | Scope and affected route |
|---|---|
| Odd-order subgroup indicator | At primes $5\bmod8$, decide if the unit indicator on an odd-order clique subgroup with $k\sim\sqrt p/2$ can asymptotically attain $p/8$. A fixed deficit in its signed mean elliptic trace below $2\sqrt p$ suffices. |
| `cand:large-prime-clique-quotient-energy` | For some fixed $\varepsilon>0$, bound $\sum_{a\ne1}|K\cap aK|^2$ by $O(k^2)$ on all sufficiently large prime local cliques of size $k\ge(1/2-\varepsilon)\sqrt p$. This is sufficient to exclude all clique-supported obstructions. A cofinal violation would give supports on which to test the signed spectrum. |
| `cand:free-codegree-prime-saving` | Prove $\limsup c_{\rm free}(p)/p<1/8$, or exhibit cofinal feasible free duals approaching $1/8$ to exclude that saving. General PSD matrices may exceed the clique mixture optimum. |
| `cand:theta-plus-upper-primes` and `cand:theta-minus-upper-primes` | Show respectively $\vartheta(\overline H),\vartheta(H)\le (1+o(1))\sqrt n$ along the eligible primes. |
| `cand:partial-matching-prime-gain` | Construct true matchings of size at least $(1/2+\varepsilon)n$ for every sufficiently large eligible prime, or exclude that quantifier. |
| `cand:matching-conflict-fractional-gain` | Establish a fixed gain for ordinary conflict theta subject to the required Fourier and positional constraints. |

## Proposed next step

Select `odd-subgroup-indicator-deficit`. At primes $5\bmod8$ the size bound on the doubled subgroup is sharp enough to put every candidate at $k\sim\sqrt p/2$. Test whether the signed mean of the cubic elliptic trace over its nonidentity elements can approach $2\sqrt p$ under the actual subgroup clique constraints. A uniform deficit excludes odd-order clique cosets on every eligible prime, for arbitrary signs. A cofinal saturating indicator obstructs the entire free-completion saving. If an argument only recovers the same size coefficient or restates the trace estimate, record the precise remaining estimate and switch lines. The unweighted quotient-energy and weighted trace-second-moment tests for general cliques remain available.

| Route set aside | Reason |
|---|---|
| Recompute signed subgroup modes separately | The block is circulant on the subgroup. R208 excluded all nontrivial modes in the remaining prime class. |
| Repeat endpoint dispersion on arbitrary clique vectors | The fourth-moment argument already converts that hypothesis into a necessary condition on the unweighted support. |
| Use qualitative full column rank to get proportional loss | The determinant lower bound $p^{1-k}$ degenerates with $k$. |
| Conclude a prime obstruction from the subfield vector or the $49$ equality | Both constructions use square orders. |
| Estimate every free dual by its best clique block | The five strict finite gaps exclude this identity in general. |

**Reading path.** [Acceptance](../../research/round-208-acceptance.json), [study](../../research/gpt-clique-supported-completion-dual-208.md), [independent audit](../../research/gpt-isolated-audit-208.md), [study checker](../../research/paley-208-clique-check.py), [audit checker](../../research/paley-208-audit-check.py), [R201 free completion](../../research/gpt-codegree-completion-test-201.md), [R202 dispersion](../../research/native-claude-audit-202.md), [R195 clique cone](../../research/native-claude-weighted-hp-feasibility-195.md).
