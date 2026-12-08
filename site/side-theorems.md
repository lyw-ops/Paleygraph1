---
title: Theorems
description: Audited results on theta, Paley cliques and character sums that do not depend on the main line of the search.
---

Throughout, $p\equiv1\pmod4$ is prime, $\chi$ is the quadratic character, $Q$ is the set of nonzero squares and $n=(p-1)/2$. A *local clique* is a clique in $H_p$, the graph induced on $Q$. Each entry gives the statement, why it stands apart from the main line, and its sources. **Proved** means an independent agent audited the argument. None has had human review.

(side-theta)=
## Theta and spectral bounds

(side-hoffman)=
### Theta strictly below the optimized Hoffman bound {span .paley-status .status-proved}`Proved · R200`

**Statement.** For every prime $p\ge13$ the clique-bounding theta $\vartheta_+(p)$ is strictly smaller than the optimized Hoffman ratio bound $H_p=nL/(n/2+L)$, where $L$ is minus the least eigenvalue of the complementary adjacency. At $p=5$ the two are equal.

**Proof idea.** Jacobi-sum reductions bound every nonconstant eigenvalue multiplicity by $78$. Gram diagonal dominance then excludes equality for $p>157^2$, and exact modular computation settles the smaller primes. The proof gives an explicit but very small additive gap.

**Why it stands apart.** It compares two classical bounds on an explicit vertex-transitive family at every prime. It says nothing about the leading constant. On square orders the bound is attained.

{span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-hoffman-strictness-200.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-200.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-200-acceptance.json)`

(side-square-order)=
### Exact theta on square orders {span .paley-status .status-proved}`Proved · exact certificate`

**Statement.** Over $\mathbb F_q$ with $q=r^2$, the localized Paley graph has $\vartheta(\overline{H_q})=r-1$ and $\vartheta(H_q)=(r+1)/2$. Over odd prime squares the optimal row on the clique side is unique.

**Proof idea.** The nonzero elements of the subfield form the clique, and a matching Fourier row gives the upper bound. Uniqueness follows from a classification of the Jacobi sums together with exact rank checks.

**Why it stands apart.** It is a complete evaluation for one family of fields. Its normalized limit is $\sqrt2$, against the conjectured $1$ at primes, so any proof of the conjecture must use primality. R194 reproduced the values at $7^2$, $13^2$ and $3^6$ independently.

{span .paley-sources}`[Square-order control](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-order-control.md) · [Uniqueness](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-endpoint-uniqueness.md) · [R194 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-194-acceptance.json)`

(side-hoffman-limit)=
### The Hoffman bound tends to $\sqrt2$ {span .paley-status .status-proved}`Proved · R198`

**Statement.** The optimized Hoffman bound satisfies $H_p/\sqrt n\to\sqrt2$.

**Proof idea.** Kunisky's degree-one bulk law, a Kesten–McKay limit, bounds the least eigenvalue of the complementary neighbourhood from one side, and an elementary estimate bounds it from the other.

**Why it stands apart.** It shows that no Hoffman-type ratio bound reaches the conjectured constant on its own. This is why the theta LP itself is needed.

{span .paley-sources}`[R198 note](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-neighbourhood-projectors-198.md) · [Kunisky, arXiv:2303.16475](https://arxiv.org/abs/2303.16475)`

(side-two-vertex)=
### Theta of the two-vertex localization from a spectral edge {span .paley-status}`Proved reduction · open hypothesis · R324`

**Statement.** For any graph $G$ with signed adjacency matrix $S_G$, $\vartheta(\overline G)\le1+\lambda_{\max}(S_G)$. The common neighbourhood $D_+$ of $0$ and $1$ is Kunisky's localization $G_{p,\{0,\nu\}}$. So a spectral-edge bound $\lambda_{\max}\le(1-c)\sqrt p$ there would give $\vartheta(\overline{G_{p,2}})\le(1-c)\sqrt p+1$, a weak form of Randomstrasse101 Conjecture 27, and a robust near-clique bound below $\sqrt p$.

**Why it stands apart.** It ties a theta question to Kunisky's localization conjectures at degree two. The edge bound is open, and it is the target of the [current campaign](./campaign.md).

{span .paley-sources}`[R324 audit, sections 1.9, 1.10 and 3](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/claude-independent-audit-dispersion-proof-route-324.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-324-acceptance.json)`

(side-codegree)=
### The codegree-completion barrier {span .paley-status .status-proved}`Proved · R201–R202`

**Statement.** In a second-moment certificate one prescribes centered common-neighbour counts on edges and chooses entries on nonedges. Over growing prime powers $q\equiv1\pmod4$, the best completion with two global coefficients has normalized cost exactly $1/8$, and $3/16$ when the first coefficient is zero. Choosing $o(\sqrt q)$ nonedge orbits per row freely does not help. Saving $\delta$ below $1/8$ requires at least $c_\delta\sqrt q$ of them.

**Why it stands apart.** It is a uniform limit for a natural certificate construction over all prime powers. It complements a public bound of Jig on the same construction.

{span .paley-sources}`[R201 proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-codegree-completion-test-201.md) · [R201 audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-201.md) · [R202 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-202-acceptance.json) · [Jig bound](https://jig.so/p/7?s=6)`

(side-cliques)=
## Cliques in Paley graphs

(side-quadratic-image)=
### Local cliques meet short quadratic images sparsely {span .paley-status .status-proved}`Proved · R214`

**Statement.** Fix $C>0$ and let $N=\lfloor C\sqrt p\rfloor$. The zero-diagonal matrix $A_{ts}=\chi(t-s)\chi(t+s)$ on $[1,N]$ has
$$
\|A\|_{\rm op}=O_C\bigl(p^{1/2-1/224}(\log p)^{5/4}\bigr).
$$
A local clique therefore meets any dilated set of squares $d\cdot\{t^2:1\le t\le N\}$ in at most $1+\|A\|_{\rm op}=o(\sqrt p)$ points.

**Proof idea.** Bound $\operatorname{tr}A^4$ by the Pierce–Xu estimate for a four-variable box.

**Why it stands apart.** It is a structural statement about Paley cliques with a power saving, independent of theta.

{span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-prime-quadratic-image-clique-intersection-214.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-214.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-214-acceptance.json)`

(side-structured-cliques)=
### Structured local cliques stay below $\sqrt p$ {span .paley-status .status-proved}`Proved · R209–R210`

**Statement.** Let $p\equiv5\pmod8$.

- **Odd-order subgroups (R209).** Let $p>13801$, and let $L\subset Q$ be an odd-order multiplicative subgroup whose distinct points have square differences. Then $m=2|L|$ satisfies $m\le10$ or $15m^2\le14(p-1)+110m$. This rules out such cliques of size $m\sim\sqrt p$.
- **Unions of cosets (R210).** Let $K$ be a local clique whose square image is also a local clique, with $K\cup(-K)$ a union of at most $B$ cosets of a multiplicative subgroup. Then $2|K|\le\max\bigl(80B,\sqrt{(1-1/(16B-1))(p-1)}+5\bigr)$.

**Proof idea.** Root counts for a Hankel determinant (R209) and for the maximal minors of a rectangular window (R210), with a nonvanishing argument in characteristic $p$.

**Why it stands apart.** Multiplicatively structured cliques are the natural candidates for large cliques. These bounds keep them a fixed factor below $\sqrt p$.

{span .paley-sources}`[R209 proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-odd-subgroup-indicator-deficit-209.md) · [R209 audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-209.md) · [R210 proof and audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-bounded-coset-rectangular-audit-210.md) · [R210 isolated audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-210.md)`

(side-additive)=
## Additive combinatorics and character sums

(side-energy)=
### A popular-quotient lemma without Balog–Szemerédi–Gowers {span .paley-status .status-proved}`Proved · R187, R190 · reviewed again in R193`

**Statement.** R187 proves a popular-quotient lemma that replaces the Balog–Szemerédi–Gowers step. Its doubling cost is $K$ rather than $K^4$, at a size loss of $K^{-1/2}$. The same round removes a size hypothesis from the Stevens–de Zeeuw incidence bound by applying it to chunks of lines. R190 applies Theorem 37 of Murphy, Petridis, Roche-Newton, Rudnev and Shkredov to geometric progressions $I$ of length about $\sqrt p$, which gives $E^\times(I-1)\ll|I|^{32/13+o(1)}$. It also checks a condition of their Lemma 33 that the printed proof leaves implicit.

**Why it stands apart.** The lemma is a general tool over $\mathbb F_p$ with no reference to Paley graphs. The R193 review recommends that a human read it before it is relied on elsewhere.

{span .paley-sources}`[R187 proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-prime-level-pair-energy-187.md) · [R190 note](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-gp-shifted-energy-literature-190.md) · [R193 review](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-review-lemma-mprime-theorem-a-193.md)`

(side-intervals)=
### Quotient collisions from short intervals {span .paley-status .status-proved}`Proved · R213`

**Statement.** Let $J$ be an interval of length $L$ and $1\le H\le L$ with $2H<p$. The number of solutions of $n_1/u_1\equiv n_2/u_2\pmod p$ with $n_i\in J$ and $u_i\in[H,2H)$ is $O\bigl((1+HL/p)\,HL\log 2H\bigr)$, uniformly in the position of $J$. The same round bounds a zero-diagonal signed rectangle of side about $\sqrt p$ by $O(p^{1-1/288})$.

**Proof idea.** Center the interval and count bounded integer determinants. The rectangle bound uses the bilinear estimates for trace functions of Fouvry, Kowalski, Michel and Sawin.

**Why it stands apart.** The count is uniform in the interval's position, where an earlier uncentered argument fails.

{span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-signed-translated-interval-columns-213.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-213.md)`

(side-constructions)=
## Constructions

(side-reflection-matrices)=
### Abstract reflection matrices {span .paley-status .status-proved}`Audited construction · R309`

**Statement.** For $m=4^k$ and $n=m^2+2$ there are real symmetric, non-circulant $n\times n$ matrices $K$ with $K\mathbf1=0$, $K^2=I-J$, sign ranks $(n/2-1,n/2)$ and entries bounded by $\sqrt{2n+1}/n$.

**Why it stands apart.** These are the algebraic properties of the normalized Paley convolution. The family is a test case for any argument that uses only those properties.

{span .paley-sources}`[Construction and audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-review-cofinal-reflection-budgets-309.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-309-acceptance.json)`
