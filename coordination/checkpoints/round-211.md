# Paley synthesis after round 211

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the induced Paley graph on $Q$. The ordinary limit $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Can the weighted squared trace moment $W(K)=\sum_{a\ne1}|K\cap aK|\tau_p(a)^2$ on actual large, high-energy prime local cliques be bounded strictly below $p^2$? A fixed gap would rule out residual clique-supported completion witnesses but not general PSD duals.

## What we learned

| Change | Evidence and consequence |
|---|---|
| clique-supported | **Conditional on short-power coverage.** Fix the number of images, their maximum length coefficient $C$, and the nonzero integer exponent bound. For $U\subseteq K$ covered by images $d_i\{t^{e_i}:1\le t\le C\sqrt p\}$, the Type II bound gives $W(K)\le p[k(k-1)+3(k-|U|)(k-|U|-1)]+O(p^{2-1/2000})$ on the stated square-root-size prime range. A fixed coverage proportion $\rho>1-1/\sqrt3$ gives a fixed deficit even at divergent multiplicative energy; half coverage gives $7/8+o(1)$ after division by $p^2$. Neither squaring closure nor an exact stabilizer is required. The analytic input is [FKMS v4, Theorem 1.3(2)](https://arxiv.org/abs/2511.09459v4), for one arbitrary factor and one short integer factor, not two arbitrary factors. |
| clique-supported | **Exact square-field obstruction.** At $q=r^2$ in either odd root residue class, shrink the subfield clique to the largest $k$ with $k(k+1)\le(q-1)/2$. Uniform Mellin bounds on normalized symmetric powers 2 and 4 give $W/q^2\to1$ for arbitrary subsets of that size, with diverging normalized multiplicative energy. Their signed top divided by $q$ instead tends to $1/(8\sqrt2)$. This disproves a field-general weighted loss at the numerical size cutoff, not the prime assertion. |
| clique-supported | **Exact finite comparisons.** The independent program reproduced the weighted and signed optima on the stated small fields and the selected prime clique at $853$. At $37$, $25$, and $125$ the extrema differ; at $49$ distinct signed maximizers have different weighted moments. At $125$ ties can also have different energies. These observations are not asymptotic statements. |
| free-completion / prime-theta | **Unchanged.** Coverage is not known for arbitrary large high-energy prime cliques. A large weighted moment need not witness a large signed eigenvalue. The unrestricted PSD saving and ordinary theta remain open. |

The independent GPT verified the fixed reference, quotient and singular diagonal terms, and the uniform square comparison. Both exact programs were replayed. This is an agent assessment, not human or formal certification.

## What resists

| Obligation | Scope and affected route |
|---|---|
| Weighted trace second moment | A fixed deficit below $p^2$ on prime cliques of size at least $(1/2-\epsilon)\sqrt p$ with normalized multiplicative energy above a fixed finite budget, outside the previously covered subclasses. The allowed centered sum is $(1-\eta)p-k(k-1)$ over the ordered off-diagonal pairs. |
| `cand:large-prime-clique-quotient-energy` | Bound the unweighted normalized multiplicative energy on large prime cliques; this distinct sufficient estimate is not obtained from partial coverage. |
| `cand:free-codegree-prime-saving` | Prove a bound below $1/8$ for $\limsup c_{\mathrm{free}}(p)/p$, or supply an actual cofinal prime sequence attaining that threshold. |
| `cand:theta-plus-upper-primes`, `cand:theta-minus-upper-primes` | Establish both ordinary theta bounds at leading constant one in $\sqrt n$. Fixed-gain matching and conflict theta also remain open. |

## Proposed next step

Select `clique-trace-tail-counts`. Count ordered pairs in residual actual prime cliques at strict thresholds $\tau^2>jp$, $j=1,2,3$, with full quotient multiplicities. An upper bound on their summed counts by $(1-\delta)k(k-1)$ would suffice. It is a stricter diagnostic, not necessary for the weighted bound. A cofinal failure must be checked against exact within-bin moments and then the signed top before it can change the original proof plan.

| Route set aside | What stops it |
|---|---|
| Apply FKMS with two arbitrary critical-size sets | The cited theorem retains one short integer factor. |
| Infer enough short-power coverage from high energy alone | No such inverse result at this scale was established. |
| Treat high weighted moment as a signed witness | The two square-root classes demonstrate a fixed signed deficit despite weighted near-saturation. |
| Use finite scans as an asymptotic bound | They certify finite arithmetic and comparisons only. |

**Reading path.** [Acceptance](../../research/round-211-acceptance.json), [study](../../research/gpt-weighted-clique-trace-second-moment-211.md), [independent audit](../../research/gpt-isolated-audit-211.md), [dispatch and replays](../round-211-inflight.json), [R210 synthesis](round-210.md), [R207 Mellin correction](round-207-laurent-correction.md).
