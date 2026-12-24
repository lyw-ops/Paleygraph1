---
title: Results by topic
short_title: Results by topic
description: Find theta bounds, Fourier certificates, near-clique estimates and arithmetic results, with links to proofs, assumptions and finite checks.
---

{span .paley-status}`Selected results through R433` [Conjecture 26](./problem-26.md#the-conjecture) remains open. The [open estimates](./obstacles.md) show what the results below leave to prove. Browse the [working papers](#highlights-groups) or find a particular round in the [chronology](./progress.md). AI reviews cover the stated scopes. Human review and checks of priority are pending.

Throughout, $p\equiv1\pmod4$ is prime and $n=(p-1)/2$. Write $\vartheta_+$ and $\vartheta_-$ for the [two theta values](./problem-26.md#two-complementary-linear-programs).

(saturation-results)=
## How mass can spread

Two recent results concern a hypothetical [saturating row](./obstacles.md#fixed-gap), one whose sum approaches $\sqrt p$ in relative terms.

**Fixed heights · R429.** Under a prime-field incidence estimate of Lewko and character sum estimates of Xi, each fixed height $b>0$ has only $o(\sqrt p)$ entries with $|f(x)|\ge b$. The [reflected ratio argument](./reflections.md) yields $\sum f^4=o(\sqrt p)$. Many smaller entries could still contribute a large total.

**Local positivity · R433.** A [relaxed example](./local-tests.md#flat-trial) has sum $\sqrt p-1$ and squared norm tending to five. For any $k=o(\sqrt p)$, a small adjustment lets it pass every $k$-site test on the nonsquare Schur complement. A negative Fourier entry persists, so it cannot serve as a feasible theta row.

**Finite comparison · R427.** At four primes, a [restriction to constant values on one coset](./evidence.md#finite-425-427) keeps minus witnesses below a target that unrestricted witnesses exceed. A smaller uniform gain in that family remains possible.

(theta-results)=
## Bounds on theta

(highlights-separated)=
### A sharp coefficient for separated rows

If the positive entries of a feasible plus row have [one separated band](./separated.md#separated-bound) and the smaller positive entries sum to $W$, R410 gives
$$
\widehat f(0)\le\sqrt{p/2}+W+o(\sqrt p).
$$
The proof covers almost all entries in the band by at most two subgroups that are near-cliques and controls their joint contribution by Fourier positivity. The predicted upper coefficient follows for $W=o(\sqrt p)$. Whether an optimum always has the required structure is [open](./obstacles.md#sharp-comparison).

{span .paley-sources}`[Example and proof](./separated.md) · [Why two subgroups suffice](./separated.md#separated-cover)`

(highlights-hoffman)=
### Hoffman strictness

At every eligible prime $p\ge13$, $\vartheta_+$ lies strictly below the [optimized Hoffman bound](./side-results.md#side-hoffman). Equality holds at $p=5$ and over odd square orders. Strictness at each prime leaves room for the relative gap to shrink to zero, so the [fixed gap](./obstacles.md#fixed-gap) remains open.

{span .paley-sources}`[Proof and finite verification](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/gpt-hoffman-strictness-200.md) · [R200 review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/native-claude-audit-200.md) · [Square-order comparison](./side-results.md#side-square-order)`

(fourier-results)=
## Fourier certificates

(highlights-pairs)=
### Character pairs

A strong minus witness gives an upper bound on $\vartheta_+$ by the product identity. Can a short expression in multiplicative characters produce such a witness? Over prime powers $q\equiv1\pmod4$, the [character-pair bound](./certificates.md#character-pairs) gives maximum mass $(1/2+o(1))\sqrt q$ for $1\le K=o(\sqrt q)$ pairs. A fixed proportional gain requires at least $c_\delta\sqrt q$ pairs for a constant depending on the gain $\delta$. Sufficiency remains open.

{span .paley-sources}`[Precise family and quantitative bound](./certificates.md#character-pairs) · [Earlier one-variable result](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/gpt-sparse-character-dual-199.md) · [Eight certified examples](./spectra.md#eight-prime-table)`

(highlights-entropy)=
### Entropy and degree

**Conditional criterion.** A uniform bound on the [relative entropy](./certificates.md#entropy-criterion) of one plus optimum at each sufficiently large prime would give a fixed gap. [Four vertices at 97](./spectra.md#optimal-face) illustrate why the choice of optimum matters.

**Finite evidence.** For a different family, the [polynomial degree experiment](./degree.md#degree-sample) measures the cost of recovering half the gain at 18 primes. The [low-degree estimate](./degree.md#degree-ceiling) requires additional hypotheses.

(graph-results)=
## Cliques and sparse vectors

(highlights-cliques)=
### Cliques with missing edges

Even with 5% missing pairs, the size bound stays below $0.942\sqrt p+O(1)$. Count both orders of a missing edge and divide by the squared size of the set. A Wronskian counts how many zeros remain available to a polynomial family as edges disappear.

{span .paley-sources}`[Statement](./near-cliques.md#near-clique-bound) · [Five error levels](./near-cliques.md#error-levels) · [Wronskian proof](./near-cliques.md#wronskian-proof) · [R341 review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-weighted-stepanov-341.md)`

(highlights-spectrum)=
### Sparse vectors

The matrix $T_{xy}=\chi(x-y)/\sqrt p$ for the quadratic character $\chi$ has norm one on the whole field. On any set of at most $1.03\sqrt p$ vertices the norm is at most $199/200$, even for arbitrary complex weights. The proof counts differences of each sign, then signed triangles. The [common neighborhood](./campaign.md#campaign-target) has $(p-5)/4$ vertices, well outside this range for large primes.

{span .paley-sources}`[Weighted bounds](./near-cliques.md#small-support-gap) · [Triangle argument](./near-cliques.md#triangle-proof) · [Finite check](./near-cliques.md#finite-gap-check) · [R342 review](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-weighted-redei-342.md)`

(arithmetic-results)=
## Arithmetic and Fourier sampling

(highlights-primes)=
### Large prime factors

Fix $C>41/6$. Among primes $p\equiv1\pmod4$, the class where $n$ has a prime factor at least $C\sqrt p$ has [relative lower density](./side-results.md#side-jacobi-injectivity) at least $(25-\sqrt{17})/38\approx0.5494$ according to R349. Specialist review is pending. For sufficiently large primes in that class, the [rank criterion](./side-results.md#side-fourier-rank) gives injectivity for the Jacobi frequency set at width $p^{-1/5}$. The conditioning and the theta limit remain open even on this class.

{span .paley-sources}`[Injectivity on the Jacobi hole](./side-results.md#side-jacobi-injectivity) · [R349, Theorems 3 and 4](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/codex-jacobi-injectivity-349.md) · [Review and literature comparison](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/claude-independent-audit-jacobi-injectivity-349.md)`

(highlights-other)=
### Related results

[Further results](./side-results.md) collects the bounds on [short quadratic images](./side-results.md#side-quadratic-image), the [popular-quotient lemma](./side-results.md#side-energy) and [a correction to a cited argument](https://github.com/lyw-ops/Paleygraph1/blob/1bd5221a801eb755210a282e7e760bf0ccd97f06/research/native-claude-review-lemma-mprime-theorem-a-193.md), [square-order examples](./side-results.md#side-square-order) and the [Jacobi gap estimates](./side-results.md#side-jacobi). Part of the square-order proof in R348 still awaits a separate line-by-line check.

(highlights-groups)=
## Working papers

These links point to the **24 December 2026 revisions**. Each repository includes the manuscript and its review history. The archived versions identified by the DOIs below predate these revisions. Human review is pending.

- [Strictness of the Hoffman Bound for Theta on Paley Neighborhoods](https://github.com/lyw-ops/paley-hoffman-strictness/blob/76b396b7a2858c0dbb63adae7307779f275e9b98/paper/main.pdf) · [Source and checks](https://github.com/lyw-ops/paley-hoffman-strictness) · [22 December archive](https://doi.org/10.5281/zenodo.25588349)
- [Robust clique bounds and restricted isometry for Paley graphs of prime order](https://github.com/lyw-ops/paley-robust-cliques/blob/fe13d21819d727e043fba8578d851da052807023/paper/main.pdf) · [Source and checks](https://github.com/lyw-ops/paley-robust-cliques) · [14 December archive](https://doi.org/10.5281/zenodo.25588382)
- [Sparsity Barriers for Fourier Certificates of Localized Paley Graphs](https://github.com/lyw-ops/paley-fourier-barriers/blob/b4e6cf028ac7505c8742e9ec75919c6563829e88/paper/main.pdf) · [Source and checks](https://github.com/lyw-ops/paley-fourier-barriers) · [22 December archive](https://doi.org/10.5281/zenodo.25588306)
- [Sparse spectral gaps for the projective Paley matrix](https://github.com/lyw-ops/paley-sparse-spectral-gaps/blob/8752ee600cbc59722ab5cef3055d59fcb567180e/paper/main.pdf) · [Source and checks](https://github.com/lyw-ops/paley-sparse-spectral-gaps) · [22 December archive](https://doi.org/10.5281/zenodo.25588363). The [two spectral estimates](./progress.md#r409-gap) are conditional.

Other research notes cover [large prime factors](#highlights-primes), [spectral entropy](./certificates.md#entropy-criterion), [polynomial degree](./degree.md) and [separated plus rows](./separated.md).

{span .paley-sources}`[Computations and data](./evidence.md) · [Research chronology](./progress.md#recent-results) · [Open estimates](./obstacles.md)`
