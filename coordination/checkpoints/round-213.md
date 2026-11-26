# Paley synthesis after round 213

For primes $p\equiv1\pmod4$, let $Q$ be the nonzero squares, $n=(p-1)/2$, and $H$ the induced Paley graph on $Q$. The ordinary theta limit $\vartheta(\overline H)/\sqrt n\to1$ remains open.

## Question examined

Does the rectangular signed trace estimate still hold when short column supports are arbitrary affine intervals $d(a+[1,N])$, with $N\asymp\sqrt p$ and arbitrary center $a$ and nonzero multiplier $d$? Can this enlarged family capture a fixed positive part of the support of a signed near-saturating vector?

## What we learned

| Change | Result and evidence |
|---|---|
| clique-supported | **Uniform shifted Type II estimate.** The centered determinant collision count for $J=A+[1,L]$ and denominators in $[H,2H)$ is $O((1+HL/p)HL\log(2H))$ for $1\le H\le L$, $2H<p$. It replaces the uncentered divisor-count step in the proof of the weighted Type II estimate and keeps the complete moments. The resulting zero-diagonal Legendre trace rectangle at the square-root scale has norm $O(p^{1-1/288})$ with arbitrary weights. The failed old lift is demonstrated by an explicit shift and collision. [FKMS v4](https://arxiv.org/abs/2511.09459v4) |
| clique-supported | **Ambient separation.** For fixed irrational $\theta\in(0,1)$, the interval starting at $\lfloor\theta p\rfloor$ with length $\lfloor\sqrt p\rfloor$ meets every bounded union of R212 anchored short-power images in $o(\sqrt p)$ points, uniformly in multipliers and fixed bounded signed exponents. This is an assertion about allowed ambient labels. |
| clique-supported | **Affine cover obstruction on actual cliques.** Fourier inversion for the difference-character kernel and the mixed Burgess estimate give $O_{C,\epsilon}(p^{11/24+\epsilon})$ captured vertices per piece of length at most $C\sqrt p$. Hence a fixed number of such pieces cannot change the leading residual-size condition and cannot capture fixed positive squared mass of a near-saturating top eigenvector. Hasse supplies the stronger restricted Frobenius estimate $O_{C,\epsilon}(p^{47/48+\epsilon})$ for actual clique columns. [Heath-Brown–Pierce, Theorem 1.4](https://arxiv.org/pdf/1404.1677v1#page=5) |
| clique-supported | **Finite checks and a square obstruction.** Collision counts and the actual prime rectangles at 457 were recomputed. The inherited controls at square order in both root residue classes have signed rectangle norm of order $q$ with $U=K$ on the shrunk subfield. The extension of order 125 again checks finite normalization. At $p=65537$ the reported collision energies use a padded interval of length 344. The smallest shifted hull has length 314 and gives energies 3214, 2196 and 3208. |
| free-completion and prime-theta | **Unchanged.** General high-energy prime clique witnesses, the unrestricted PSD saving, and the ordinary limit remain open. |

The final worker and independent audit programs were replayed. The assessment follows separate no-tool dependency review and mathematical audit by the independent GPT.

## What resists

| Obligation | Scope and affected route |
|---|---|
| Signed clique block | Exclude real unit vectors with nonsquare-row energy $o(p)$ on a cofinal sequence of residual square-root-size high-energy prime local cliques. Bounded affine intervals cannot supply the positive-mass criterion. Occupancy of nonlinear short images remains a method-feasibility question. |
| cand:large-prime-clique-quotient-energy | A uniform normalized quotient-energy bound on actual large prime local cliques remains a distinct sufficient route. |
| cand:free-codegree-prime-saving | Decide whether $\limsup c_{\rm free}(p)/p<1/8$ in the unrestricted prime PSD problem. |
| cand:theta-plus-upper-primes, cand:theta-minus-upper-primes | Prove both ordinary theta bounds at leading constant one in $\sqrt n$. |

## Proposed next step

Select the mission for actual clique intersections with short quadratic images. Test whether a fixed positive proportion of $\sqrt p$ vertices in an actual local clique can lie in $d\{t^2:1\le t\le C\sqrt p\}$. In the prime square-root-size range and for square $d$, the interaction of distinct representatives is $\chi(t-s)\chi(t+s)$. The independent finite census at $p=457,N=21$ gives maximum occupancy five in the image itself, and four for the specified ten-vertex clique over all square dilates. A uniform subcritical occupancy bound would retire a further source of mass capture. A cofinal actual large occupied clique would show the nonlinear method has a nontrivial support class, whose signed score would still require a separate estimate.

| Route set aside | What stops it |
|---|---|
| Uncentered divisor count on arbitrary shifts | At shifts around $p/2$, actual modular collisions may need a quotient of order $H$ even when $HL/p$ tends to zero. |
| Bounded affine intervals for a leading signed exclusion | Their clique intersection is $o(\sqrt p)$. |
| Reuse the one-variable Fourier proof for squares | The quadratic-image kernel depends on the sum and difference simultaneously. |
| Treat a large cofinal unsigned or signed-rectangle norm as a signed clique witness | The centered signed top and exact nonsquare-row energy measure the witness on actual residual cliques. |

**Reading path.** [Acceptance](../../research/round-213-acceptance.json), [research report](../../research/gpt-signed-translated-interval-columns-213.md), [isolated audit](../../research/gpt-isolated-audit-213.md), [dispatch and replays](../round-213-inflight.json), [R212 synthesis](round-212.md).
