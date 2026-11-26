# Paley synthesis after round 209

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the Paley graph induced on $Q$. The ordinary limit $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Can unit indicators on odd-order multiplicative subgroup cliques approach the centered free-completion dual threshold $p/8$ at primes $5\bmod8$? This was the only surviving mode of the odd-order subgroup clique coset model after R208.

## What we learned

| Change | Evidence and consequence |
|---|---|
| clique-supported | **Ordinary proof, prime field.** Let $L\subset Q$ be an odd-order multiplicative subgroup clique, $U=L\cup(-L)$, $m=|U|$ and $N=(p-1)/m$. On primes $5\bmod8$, $p>13801$ implies $m\le10$ or $15m^2\le14(p-1)+110m$. For nonsquare $c$, the only nonsquare differences of $U$ lie in $2U$ with multiplicity one, giving a mean excess of at most $2(m-2)/N$ in the multiset of quotient values $(1+ca)^m$ indexed by $a\in U$. Parameters with excess at most three annihilate a $4\times4$ Hankel determinant. Its degree is at most $4(\max(N-m,0)+7)$, and its specialization at zero is nonzero over $\mathbb F_p$ by a cubic evaluation argument. Root counting supplies the finite bound. Neither a subgroup trace estimate nor the finite prime scan is used for that bound. |
| clique-supported | **Indicator and other modes.** The finite bound gives $\limsup |L|/\sqrt p\le\sqrt{14/15}/2$, hence indicator score divided by $p$ has limsup at most $\sqrt{14/15}/8<1/8$. R208 bounds every other character mode and the $1\bmod8$ odd-order model. The whole odd-order subgroup clique coset class is excluded, including arbitrary real or complex weights. |
| clique-supported | **Exact finite evidence.** At prime 37 the indicator is $-28/333$ and the two other modes are $14/333$. The subfield leakage is zero at 25 and 49, whose even-order subgroups are outside this theorem. Order 125 is a nonsquare extension, not a prime field. The research checker covers 19,623 eligible primes through $10^6$ and finds only $(37,3)$ among 2,996 eligible subgroup orders at least $0.4\sqrt p$ after the elementary cutoff. Synthetic and actual arithmetic examples exercise the quotient identities without requiring a critical-size clique. |
| free-completion / prime-theta | **Unchanged.** Only a specific witness class for a sufficient completion criterion is excluded. Neither general large high-energy clique witnesses nor general feasible PSD duals have been ruled out, and neither theta bound follows. |

The isolated referee verified the submitted proof, including a separate closed formula for the determinant at zero. Both research programs and both independent programs passed coordinator replay. Acceptance here is an agent assessment, not human review or formal verification.

The optional one-shift comparison is due to [Shkredov and Vyugin, Corollary 1.2](https://arxiv.org/abs/1102.1172). It is not a premise of the accepted root-count proof. The fixed-number-of-cosets result in the referee report is a separate candidate, not part of this acceptance.

## What resists

| Obligation | Scope and affected route |
|---|---|
| Bounded-coset rectangular rank | The R209 referee proposed (but has not itself had independently reviewed) a rectangular full-rank argument for a fixed number of group orbits in the doubled set at primes $5\bmod8$. Check the mixed collision normalization, formal derivative proof and degree-in-characteristic bounds at the critical scale. |
| Weighted trace second moment | A fixed deficit below $p^2$ for $\sum_{a\ne1}m_K(a)\tau(a)^2$ on all remaining large high-energy supports would bound their clique-block spectra. It is not the unweighted energy estimate. |
| `cand:large-prime-clique-quotient-energy` | For fixed small $\varepsilon>0$, bound $\sum_{a\ne1}|K\cap aK|^2=O(k^2)$ on eligible prime local cliques of size $k\ge(1/2-\varepsilon)\sqrt p$. This would suffice for a gap in the clique-supported cone, but a cofinal violation only provides supports to test. |
| `cand:free-codegree-prime-saving` | Prove $\limsup c_{\mathrm{free}}(p)/p<1/8$, or exhibit cofinal feasible PSD witnesses tending to $1/8$. |
| `cand:theta-plus-upper-primes`, `cand:theta-minus-upper-primes` | Prove both sharp one-letter bounds $\vartheta(\overline H),\vartheta(H)\le(1+o(1))\sqrt n$ along eligible primes. |
| `cand:partial-matching-prime-gain`, `cand:matching-conflict-fractional-gain` | Fixed proportional matching gain and the corresponding constrained ordinary conflict-theta gain are still open. |

## Proposed next step

Select `bounded-coset-rectangular-audit`. Independently test the referee’s full-rank extension, including the actual two-orbit doubled clique at $p=853$ and the three-orbit case at $p=397$ where a prescribed square minor vanishes but the full rectangular matrix has full column rank. Verify a uniform asymptotic gap at every fixed orbit budget or identify the precise defect. Keep the accepted one-orbit result separate. Then prioritize the weighted trace second moment on general high-energy supports.

| Route set aside | What stops it |
|---|---|
| Directly estimate the signed elliptic mean for odd-order subgroup indicators | The subgroup size itself cannot reach the necessary scale. |
| Infer exact coset structure from high multiplicative energy | R208 supplies only a necessary divergence condition. No inverse statement at the requisite scale was proved. |
| Transfer the argument to square fields | Their subfield groups are even and the doubled antipodal calculation does not apply; the modular nonvanishing argument also uses characteristic $p$, not just field order. |
| Infer a gap for all feasible PSD matrices from a gap on odd subgroup cliques | Even across finite fields, the best clique block and unrestricted optimum can differ. |

**Reading path.** [Acceptance](../../research/round-209-acceptance.json), [research report](../../research/gpt-odd-subgroup-indicator-deficit-209.md), [independent audit](../../research/gpt-isolated-audit-209.md), [dispatch and replays](../round-209-inflight.json), [R208 synthesis](round-208.md), [R201 centered completion](../../research/gpt-codegree-completion-test-201.md).
