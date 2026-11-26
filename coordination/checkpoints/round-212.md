# Paley synthesis after round 212

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the induced Paley graph on $Q$. The ordinary theta limit $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Does the sum of the three strict ordered-pair counts at $\tau_p^2>p,2p,3p$ have a uniform deficit from $D=k(k-1)$ on residual large high-energy prime local cliques? Under the HP constraint $k(k+1)\le(p-1)/2$ this would imply a fixed weighted moment deficit from $p^2$. The round also tests the signed block directly.

## What we learned

| Change | Result and scope |
|---|---|
| clique-supported | **Conditional signed deletion.** If $k\ge c_0\sqrt p$ and $U\subseteq K$ lies in a fixed number of dilates of short integer power images, with bounded nonzero integer exponents and lengths at most $C_0\sqrt p$, then $\lVert T_{K,U}\rVert_{\rm op}=O(p^{1-1/2000})$. The centered signed block loses at most that order in its largest eigenvalue on deleting $U$. Thus $k-\lvert U\rvert\le(1/2-\kappa)\sqrt p$ gives a uniform fixed gap, and fixed coverage above $1-1/\sqrt2$ suffices at the largest HP size. The rank-two bilinear theorem acts on arbitrary weighted vectors. |
| clique-supported | **Conditional count bound.** With $B_L=\sum_{a\ne1}(m(a)-L)_+$, $\mu=3/2-(1+\sqrt3)/\pi$, the sum of the strict counts is at most $L(p-5)(\mu+o(1))/4+3B_L$ for fixed $L$. In particular $k\ge(3/5)\sqrt p$ and $B_2\le D/40$ give a deficit of at least $D/25$ eventually. The limiting law applies to the true edge mask before the quotient weights are inserted. |
| clique-supported | **Cofinal square-field controls.** For either prime root residue class, all subfield subsets with $k/r\to c>0$ have tail proportions $2/3,1/2,1/3$. At $c=2/3$, the size-adjusted count bound loses the gap while $W/q^2\to8/9$. At $c=1/\sqrt2$, $W/q^2\to1$, the normalized entrywise absolute operator norm tends to $2\sqrt2/\pi$, and the signed top tends to $1/(8\sqrt2)$. The full subfield gives signed saturation at $1/8$ outside the HP numerical window. |
| clique-supported | **Finite arithmetic.** Both implementations agree on the exact census, counts, bin weights and signed comparisons they share, including the prime orders 229 and 457 with summed counts above $D$ but $W/(pD)<2$, and the extension of order 125. The independent checker certifies the displayed nine-decimal signed and entrywise-absolute values on the specified subfield blocks at roots 1009 and 1019. It also certifies positive normalized nonsquare Gram minima for the selected 229 and 457 cliques. |
| free-completion and prime-theta | **Unchanged.** The remaining actual prime clique class is open, as are the general PSD saving and ETH Problem 26. |

The research checker and independent checker were replayed from their final bytes. The audit used a zero-tool blind dependency review and a second mathematical review against the pinned sources. This is an agent assessment.

## What resists

| Obligation | Scope and affected route |
|---|---|
| Signed clique block | Rule out a cofinal sequence of actual large high-energy prime cliques and real unit vectors with nonsquare-row energy $\sum_{s\notin Q,\ s\ne0}\lvert\sum_{x\in K}\chi(s-x)v_x\rvert^2=o$p$$. R212 forces such vectors to put vanishing squared mass on each fixed bounded short-power cover, with fixed cover constants. No theorem establishes a cover capturing positive mass on this class. For the near-saturating top eigenvectors the R208 bound $\lVert v\rVert_\infty^2\le(2+o(1))/k$ implies positive mass requires a fixed positive fraction of the vertices, which can be lower than the prescribed sufficient coverage fraction. |
| `cand:large-prime-clique-quotient-energy` | Uniform control of the normalized quotient energy on actual large prime cliques remains a distinct sufficient route. Neither the capped first-power excess nor high energy alone gives the other hypotheses of R212. |
| `cand:free-codegree-prime-saving` | Decide whether the unrestricted prime completion objective has limsup strictly below $1/8$ after normalization by $p$. |
| `cand:theta-plus-upper-primes`, `cand:theta-minus-upper-primes` | Prove both ordinary theta bounds at leading constant one in $\sqrt n$. |

## Proposed next step

Test `signed-translated-interval-columns`. Determine whether the R212 signed column estimate still holds for an affine copy of an arbitrary short translated interval, with the shift and multiplier varying in the prime field. Check the shift-and-average collision estimate in the proof of the pinned Type II theorem at the actual scale. A uniform saving enlarges the class of signed columns and exclusions. A failure of the counting argument identifies a method constraint, while a cofinal actual violation requires checking the full signed top before calling it a witness.

| Route set aside | What stops it |
|---|---|
| Three strict thresholds as a necessary condition | Exact bin slack can erase the gap even after the actual size is used. |
| Field-general Frobenius deficit | The size-truncated square subfield saturates the weighted test while the signed top has slack. |
| Arbitrary critical-sized factors in Type II | The published bound retains one short integer factor with a specified range. |
| Cover from high energy | The available results give no positive mass capture by a fixed cover on the prime residual class. |

**Reading path.** [Acceptance](../../research/round-212-acceptance.json), [research report](../../research/gpt-clique-trace-tail-counts-212.md), [isolated audit](../../research/gpt-isolated-audit-212.md), [dispatch and replays](../round-212-inflight.json), [prior synthesis](round-211.md), [FKMS v4](https://arxiv.org/abs/2511.09459v4).
