# Paley synthesis after round 210

Let $p\equiv1\pmod4$ be prime, let $Q$ be the nonzero squares, and write $H$ for the induced local Paley graph on $n=(p-1)/2$ vertices. The ordinary limit $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Does the R209 referee's proposed rectangular-matrix argument rule out the critical doubled size $\sqrt p$ at primes $5\bmod8$ when $K$ and its square image are local cliques and $U=K\cup(-K)$ is a union of a bounded number of multiplicative cosets?

## What we learned

| Change | Evidence and consequence |
|---|---|
| clique-supported | **Ordinary prime-field proof.** For a fixed orbit budget $B\ge1$, write $\alpha_B=1-1/(16B-1)$. Then $2|K|\le\max\{80B,\sqrt{\alpha_B(p-1)}+5\}$. Uniformly over that class, the absolute value of the centered score of every real or complex unit vector divided by $p$ has limsup at most $\sqrt{\alpha_B}/8$. The bound recovers the leading R209 constant for $B=1$, not its sharper finite inequality. |
| clique-supported | **Mechanism.** For $h$ actual orbits of order $g$, take $M=h^2g$, $N=(p-1)/g$. Across nonsquare dilations there are exactly $h(M-2h)$ unordered quotient collision pairs. At duplicate cutoff $4h-1$ the low-collision parameters annihilate all maximal minors of a rectangular inverse-series coefficient window. A derivative argument over the prime field ensures full column rank at zero; the degree of a valid minor is at most $4h((N-M)_++5h-1)$. The minor is chosen by nonvanishing, not prescribed in advance. |
| clique-supported | **Exact finite controls.** At $p=853$ the six-vertex clique has a doubled set of two cosets and full stabilizer order six; over 71 nonsquare parameters total excess is 40. At $p=397$ the first square minor can vanish although the matrix has full rank. The same occurs at $p=941$ for the sharpened cutoff. The latter two examples are algebra controls, not tests of cliquehood. The coefficient window was also exercised on both signs of $N-M$ and at zero. |
| free-completion / prime-theta | **Unchanged.** No theorem proved that divergent quotient energy implies square-image closure or bounded orbit count. General high-energy clique supports, the unrestricted PSD dual and the ordinary theta target are not resolved. |

The independent referee checked the finite bound, both cutoff choices and the absolute score loss. The good-parameter cutoff must be an integer, as both used values are. Both checkers were replayed; the referee also tested an order-three subgroup presentation of the 853 example in which $-1$ is not in the acting subgroup. This is agent review, not human or formal certification.

## What resists

| Obligation | Scope and affected route |
|---|---|
| Weighted trace second moment | For fixed $\epsilon,\eta>0$ and all prime cliques $K\subset Q$ of size $k\ge(1/2-\epsilon)\sqrt p$, seek $\sum_{a\ne1}|K\cap aK|\tau(a)^2\le(1-\eta)p^2$. Only the residual supports with normalized unweighted multiplicative energy above a fixed finite budget are necessary, since R208 covers that budget. The weighted expression is a squared Frobenius norm in which quotient repetitions matter. A true violation is not by itself a signed witnessing vector. |
| `cand:large-prime-clique-quotient-energy` | Bound $\sum_{a\ne1}|K\cap aK|^2=O(k^2)$ in the same large-support regime. This is a distinct sufficient test; it is not implied by the bounded-orbit result. |
| `cand:free-codegree-prime-saving` | Prove $\limsup c_{\mathrm{free}}(p)/p<1/8$, or construct a cofinal feasible sequence saturating $1/8$. A gap on clique mixtures would still leave general PSD matrices. |
| `cand:theta-plus-upper-primes`, `cand:theta-minus-upper-primes` | Establish the sharp ordinary theta bound on both local prime graphs. The current result concerns only a witness class for a sufficient completion criterion. |
| `cand:partial-matching-prime-gain`, `cand:matching-conflict-fractional-gain` | The fixed proportional gain milestones for matching and constrained ordinary conflict theta remain open. |

## Proposed next step

Select `weighted-clique-trace-second-moment`. Use the signed cubic trace and actual quotient multiplicities, and compare with the corrected R207 symmetric-square Mellin calculation with the singular diagonal kept separate. A positive answer controls all remaining general clique mixtures together with the small-clique Hasse bound. A counterexample to this sufficient estimate needs a separate signed spectral test; an unweighted trace marginal or a finite search does not decide the clique-weighted average.

| Route set aside | What stops it |
|---|---|
| Prescribe the first square minor at the zero parameter | $p=397$ and $941$ give exact singular first minors despite rectangular full column rank. |
| Let the number of cosets grow and keep the same fixed gap | The bound depends on the fixed budget and its score gap shrinks with $B$. |
| Assume that high energy forces square-image closure and a small orbit count | Those are separate hypotheses and no such inverse statement has been shown. |
| Move the proof to extension-cardinality fields | The degree-versus-characteristic step needs a prime field. The square and 125 controls are not counterexamples to the prime assertion. |

**Reading path.** [Acceptance](../../research/round-210-acceptance.json), [study](../../research/gpt-bounded-coset-rectangular-audit-210.md), [independent audit](../../research/gpt-isolated-audit-210.md), [dispatch and replays](../round-210-inflight.json), [R209 accepted one-orbit result](round-209.md), [R208 synthesis](round-208.md), [R207 Mellin correction](round-207-laurent-correction.md).
