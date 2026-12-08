---
title: Side results
description: Theorems, constructions, datasets and tools produced along the way that stand on their own, apart from the main line toward Conjecture 26.
---

{span .paley-status}`Research snapshot · 8 December 2026` The search has produced results that can be read without its main line. Some concern Paley cliques, character sums and theta in their own right. Others are certified computations, or tools for running a long multi-agent search. Each entry states its status and links to its proof, audit or code. **Proved** means an independent agent audited the argument. No entry has had human review. {span .paley-sources}`[How to read the record](./progress.md#how-to-read-the-record)`

(side-theorems)=
## Theorems on Paley graphs and character sums

Throughout, $p\equiv1\pmod4$ is prime, $\chi$ is the quadratic character, $Q$ is the set of nonzero squares and $n=(p-1)/2$. A *local clique* is a clique in $H_p$, the graph induced on $Q$.

(side-hoffman)=
### Theta is strictly below the optimized Hoffman bound {span .paley-status .status-proved}`Proved · R200`

For every prime $p\ge13$ the clique-bounding theta $\vartheta_+(p)$ is strictly smaller than the optimized Hoffman ratio bound $H_p=nL/(n/2+L)$, where $L$ is minus the least eigenvalue of the complementary adjacency. At $p=5$ the two are equal. The proof bounds every nonconstant eigenvalue multiplicity by $78$ through Jacobi-sum reductions, excludes equality by Gram dominance for $p>157^2$, and settles the smaller primes by exact modular computation. It gives an explicit but very small additive gap. On square orders the bound is attained. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-hoffman-strictness-200.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-200.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-200-acceptance.json)`

(side-square-order)=
### Exact theta on square orders {span .paley-status .status-proved}`Proved · exact certificate`

Over $\mathbb F_q$ with $q=r^2$, the localized Paley graph has $\vartheta(\overline{H_q})=r-1$ and $\vartheta(H_q)=(r+1)/2$. The nonzero elements of the subfield give the clique, and a matching Fourier row gives the upper bound, so the normalized limit is $\sqrt2$ rather than the conjectured $1$ for primes. Over odd prime squares the optimal row on the clique side is unique. R194 reproduced the values at $7^2$, $13^2$ and $3^6$ independently. {span .paley-sources}`[Square-order control](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-order-control.md) · [Uniqueness](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-endpoint-uniqueness.md) · [R194 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-194-acceptance.json)`

(side-quadratic-image)=
### Local cliques meet short quadratic images sparsely {span .paley-status .status-proved}`Proved · R214`

Fix $C>0$ and let $N=\lfloor C\sqrt p\rfloor$. The zero-diagonal matrix $A_{ts}=\chi(t-s)\chi(t+s)$ on $[1,N]$ has
$$
\|A\|_{\rm op}=O_C\bigl(p^{1/2-1/224}(\log p)^{5/4}\bigr).
$$
The proof bounds $\operatorname{tr}A^4$ by the Pierce–Xu estimate for a four-variable box. Consequently a local clique meets any dilated set of squares $d\cdot\{t^2:1\le t\le N\}$ in at most $1+\|A\|_{\rm op}$ points, which is $o(\sqrt p)$. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-prime-quadratic-image-clique-intersection-214.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-214.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-214-acceptance.json)`

(side-structured-cliques)=
### Size bounds for structured local cliques {span .paley-status .status-proved}`Proved · R209–R210`

Let $p\equiv5\pmod8$.

- **Odd-order subgroups (R209).** If $p>13801$ and an odd-order multiplicative subgroup $L\subset Q$ has square differences between distinct points, then $m=2|L|$ satisfies $m\le10$ or $15m^2\le14(p-1)+110m$. This rules out such cliques of size $m\sim\sqrt p$. The proof counts the roots of a $4\times4$ Hankel determinant.
- **Unions of cosets (R210).** If $K$ is a local clique whose square image is also a local clique, and $K\cup(-K)$ is a union of at most $B$ cosets of a multiplicative subgroup, then $2|K|\le\max\bigl(80B,\sqrt{(1-1/(16B-1))(p-1)}+5\bigr)$.

{span .paley-sources}`[R209 proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-odd-subgroup-indicator-deficit-209.md) · [R209 audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-209.md) · [R210 proof and audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-bounded-coset-rectangular-audit-210.md) · [R210 isolated audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-210.md)`

(side-intervals)=
### Quotient collisions from short intervals {span .paley-status .status-proved}`Proved · R213`

For an interval $J$ of length $L$ and $1\le H\le L$ with $2H<p$, the number of solutions of $n_1/u_1\equiv n_2/u_2\pmod p$ with $n_i\in J$ and $u_i\in[H,2H)$ is $O\bigl((1+HL/p)\,HL\log 2H\bigr)$, uniformly in the position of $J$. The same round bounds a zero-diagonal signed rectangle of side about $\sqrt p$ by $O(p^{1-1/288})$, using the bilinear estimates for trace functions of Fouvry, Kowalski, Michel and Sawin. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-signed-translated-interval-columns-213.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-213.md)`

(side-energy)=
### Multiplicative energy without Balog–Szemerédi–Gowers {span .paley-status .status-proved}`Proved · R187, R190, reviewed again in R193`

R187 proves a popular-quotient lemma that replaces the Balog–Szemerédi–Gowers step: the doubling cost is $K$ rather than $K^4$, at a size loss of $K^{-1/2}$. It also removes a size hypothesis from the Stevens–de Zeeuw incidence bound by applying it to chunks of lines. R190 applies Theorem 37 of Murphy, Petridis, Roche-Newton, Rudnev and Shkredov to geometric progressions $I$ of length about $\sqrt p$, giving $E^\times(I-1)\ll|I|^{32/13+o(1)}$, and checks a condition of their Lemma 33 that the printed proof leaves implicit. The R193 review recommends a human reading of the popular-quotient lemma. {span .paley-sources}`[R187 proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-prime-level-pair-energy-187.md) · [R190 note](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-gp-shifted-energy-literature-190.md) · [R193 review](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-review-lemma-mprime-theorem-a-193.md)`

(side-codegree)=
### The codegree-completion barrier {span .paley-status .status-proved}`Proved · R201–R202`

In a second-moment certificate one prescribes centered common-neighbour counts on edges and chooses entries on nonedges. Over growing prime powers $q\equiv1\pmod4$, the best completion with two global coefficients has normalized cost exactly $1/8$, and $3/16$ when the first coefficient is zero. Freely choosing $o(\sqrt q)$ nonedge orbits per row does not help. Saving $\delta$ below $1/8$ requires at least $c_\delta\sqrt q$ of them. {span .paley-sources}`[R201 proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-codegree-completion-test-201.md) · [R201 audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-201.md) · [R202 acceptance](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-202-acceptance.json)`

(side-kunisky)=
### Links with Kunisky's localization spectra {span .paley-status}`Proved reductions · conditional consequences`

R198 shows, through Kunisky's degree-one theorems, that the optimized Hoffman bound satisfies $H_p/\sqrt n\to\sqrt2$, so Hoffman alone cannot reach the conjectured constant. R324 identifies the common neighbourhood of $0$ and $1$ with Kunisky's localization $G_{p,\{0,\nu\}}$. For any graph, $\vartheta(\overline G)\le1+\lambda_{\max}(S_G)$ with $S_G$ the signed adjacency matrix. A spectral-edge bound of $1-c$ on that neighbourhood would therefore give $\vartheta(\overline{G_{p,2}})\le(1-c)\sqrt p+1$, a weak form of Randomstrasse101 Conjecture 27, and a robust near-clique bound below $\sqrt p$. That edge bound is the target of the [current campaign](./campaign.md). {span .paley-sources}`[R198 note](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-neighbourhood-projectors-198.md) · [R324 audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/claude-independent-audit-dispersion-proof-route-324.md)`

(side-constructions)=
## Constructions

(side-reflection-matrices)=
### Abstract reflection matrices {span .paley-status .status-proved}`Audited construction · R309`

For $m=4^k$ and $n=m^2+2$ there are real symmetric, non-circulant $n\times n$ matrices $K$ with $K\mathbf1=0$, $K^2=I-J$, sign ranks $(n/2-1,n/2)$ and entries bounded by $\sqrt{2n+1}/n$. These are the algebraic properties of the normalized Paley convolution. The family shows which arguments cannot use only those properties. {span .paley-sources}`[Construction and audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-review-cofinal-reflection-budgets-309.md) · [Acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/round-309-acceptance.json)`

(side-data)=
## Certified computations and datasets

All tables are in the repository with the scripts that produced them. The replay guide states which results are exact, which use outward intervals and which are floating point.

- **Theta with rational enclosures** at 20 primes up to $1997$, and certified brackets from the smoothing solver at primes up to $1{,}000{,}033$.
- **Theta at prime powers.** Rational enclosures at $5^3$, $13^3$, $5^5$, $17^3$, $29^3$, $37^3$, $41^3$ and $5^7$, and exact values at $7^2$, $13^2$ and $3^6$ (R194, agent-audited).
- **Floating-point tables.** Theta from two independent LPs up to $10009$, restricted Fourier witnesses up to $200009$, a census of 1,372 primes up to $25{,}000$ (R220), unrestricted dispersion minima at 14 primes up to $32009$ (R323), and spectral edges of the two-vertex localization up to $512009$ (R324).

{span .paley-sources}`[Data directory](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/REPLAY.md) · [R194 certificates](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ns-universality-certified-194.md)`

(side-workflow)=
## Tools and lessons for long multi-agent searches

(side-tooling)=
### Coordination tooling {span .paley-status}`Tool · tested`

Over 300 rounds the search built a small toolkit for running many agents on one open problem. Each round ends in an acceptance record that binds its sources by SHA-256 and links to the previous record. A coordinator record classifies the effect of the round on each route as removed, weakened, reformulated, unchanged, a new obstruction or evidence only. Shared unproved estimates are recorded once and checked before dispatch. A pause set by the user is a file that the export and dispatch tools refuse to pass, and an authorization names a fixed list of rounds for one dispatcher. The tools have unit tests. {span .paley-sources}`[Workflow](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/WORKFLOW.md) · [Round review](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/ROUND_REVIEW.md) · [Scripts](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/scripts) · [Tests](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/tests)`

(side-template)=
### Contributions to the Conjecture Search template {span .paley-status}`Shared upstream`

The search started from a local workflow inspired by the Conjecture Search template of the human–AI mathematics project. Its experience went back upstream in three steps:

- **Feedback (issue #13).** After 91 rounds, a request that a checkpoint record what changed in the proof plan and why the next agent call is worth making. The maintainer's pull request #14 adds a synthesis checkpoint in response.
- **Data on shared dependencies.** From round 132 through round 295 the search recorded 168 reviewed batches and 18 shared dependencies between routes. 14 were found before dispatch and 4 were missed, each because the dependency had not been declared on both routes.
- **A `needs:` field (pull request #15, open).** Each active route declares the open statements it rests on, and the checker groups routes that rest on the same one.

{span .paley-sources}`[Issue #13](https://github.com/human-ai-mathematics/conjecture-search-template/issues/13) · [Pull request #14](https://github.com/human-ai-mathematics/conjecture-search-template/pull/14) · [Pull request #15](https://github.com/human-ai-mathematics/conjecture-search-template/pull/15)`

(side-lessons)=
### What the search learned about its own process

- **A negative control is the strongest filter.** The estimates needed for primes fail on square-order fields because of the subfield. Any input that holds over every finite field therefore cannot supply them, and checking that one question removed most candidate inputs before any proof was drafted.
- **Reviewed rounds can still fail to converge.** In rounds 302 to 309 every step was independently reviewed, yet 37 route assessments removed no obligation. The [convergence rules](./campaign.md#decisions) now require one decidable question per round, controls first, one open draft, an audit before the next round, and a decision by the user after a run of diagnostics.
- **A pause must be state, not prose.** A pause given in conversation was lost across coordinator handoffs. It is now a file that the tools check.
