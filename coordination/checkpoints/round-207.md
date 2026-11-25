# Paley synthesis after round 207

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the Paley graph induced on $Q$. Whether $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

The free spectral completion prescribes centered codegrees on edges and allows arbitrary entries on nonedges. R201 tested two global nonedge columns. Would adding the entrywise square of the centered codegree on nonedges, divided by $\sqrt q$, give an upper spectral cost below $(1/8-\varepsilon)q$ throughout the large eligible primes?

## What we learned

| Change | Evidence and consequence |
|---|---|
| dense-codegree | **Ordinary proof with a separately reviewed correction.** The optimum divided by $q$ tends to $1/8$ along every growing sequence of odd prime powers congruent to 1 modulo 4. Coefficients may depend arbitrarily on the field. The two sign-twisted symmetric-square traces are dual. Conditional averaging over the derived $\mathrm{SU}_3$ factor splits each of the four old slope corners into two signs. Convex interpolation annihilates all three actual slopes exactly. |
| dense-codegree | **Correction.** On good characters, a negative Jacobi power uses the convolution dual. At the two exceptional lifts, reinstate the bounded raw compact Mellin trace. Reinstating the squared reciprocal would contribute $2q/(q-1)$ from those lifts. A second isolated referee checked the correction against Katz and confirmed the field-uniform moment argument. |
| free-completion | **Exact finite intervals.** Both implementations give $[0.12500977,0.12500978]$ before and $[0.12100367,0.12100368]$ after the added column at 97. There is equality at 25 and 49, and strict finite improvement at 41, 125, 401, 1009 and 9413. At the last three orders both intervals exceed $1/8$. The unrestricted prime optimum remains open. |
| prime-theta | **Unchanged.** The sufficient upper-side criterion still requires a fixed proportional saving. R206's finite matching results concern a different graph and objective. |

## What resists

| Obligation | Scope and affected route |
|---|---|
| `cand:free-codegree-prime-saving` | Obtain a prime limsup strictly below $1/8$ for the free optimum, or a cofinal feasible free dual reaching $1/8$. Such a dual must vanish on each nonedge in position. |
| `cand:theta-plus-upper-primes` | Bound $\vartheta(\overline H)\le(1+o(1))\sqrt n$. A fixed free-completion saving gives an earlier milestone. |
| `cand:theta-minus-upper-primes` | Bound $\vartheta(H)\le(1+o(1))\sqrt n$. Vertex transitivity joins the two sharp estimates. |
| `cand:partial-matching-prime-gain` | Construct true matchings of size at least $(1/2+\varepsilon)n$ on all sufficiently large eligible primes, or exclude that quantifier. |
| `cand:matching-conflict-fractional-gain` | Obtain the corresponding gain for ordinary conflict theta with all required Fourier and positional constraints. |

## Proposed next step

Test translation averages of rank-one PSD matrices formed from arbitrary unit vectors on cliques of $H$. They are genuine free duals. The subfield vector reaches the asymptotic barrier on squares. A cofinal prime sequence reaching it would rule out the entire free route to a uniform saving. A uniform gap for these vectors would also exclude their convex mixtures, leaving general PSD witnesses open. An inconclusive result should state the necessary clique size or missing weighted estimate and its relation to known prime clique bounds.

| Route set aside | Evidence |
|---|---|
| Tune the three coefficients further | The dual cancels their actual slopes at every sufficiently large eligible field. |
| Infer a uniform gain from the finite crossing | The same family returns to normalized cost $1/8$ in the limit. |
| Extend the dual directly to higher powers or free positions | Its proved annihilations cover the three specified columns. |
| Add sparse perturbations to the quadratic family by citing R202 alone | R202 used its own simultaneous dual around the two-column baseline. |

**Reading path.** [Acceptance](../../research/round-207-acceptance.json), [study](../../research/gpt-dense-codegree-square-207.md), [first audit](../../research/gpt-isolated-audit-207.md), [Laurent correction](round-207-laurent-correction.md), [second review](../../research/gpt-laurent-rereview-207.md), [R202 unrestricted dispersion criterion](../../research/native-claude-audit-202.md), [R201 square witness](../../research/gpt-codegree-completion-test-201.md), [R195 on clique-supported factors](../../research/native-claude-weighted-hp-feasibility-195.md).
