---
title: Side results
description: Results, computations and tools the search produced along the way that can be read without its main line.
---

Work the search produced along the way that stands on its own. Throughout, $p\equiv1\pmod4$ is prime, $\chi$ is the quadratic character, $Q$ is the set of nonzero squares, $n=(p-1)/2$, and a *local clique* is a clique in $H_p$, the graph induced on $Q$. **Proved** means an independent agent audited the argument. None of these results has had human review.

(side-theta)=
## Theta and spectral bounds

(side-hoffman)=
### Theta is strictly below the optimized Hoffman bound {span .paley-status .status-proved}`Proved`

For every prime $p\ge13$, $\vartheta_+(p)<H_p=nL/(n/2+L)$, where $L$ is minus the least eigenvalue of the complementary adjacency. Equality holds at $p=5$ and on every square order. The additive gap is explicit but very small, so the leading constant is unchanged. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-hoffman-strictness-200.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-200.md)`

(side-hoffman-limit)=
### The Hoffman bound tends to $\sqrt2$ {span .paley-status .status-proved}`Proved`

$H_p/\sqrt n\to\sqrt2$, by Kunisky's degree-one bulk law. No Hoffman-type ratio bound can reach the conjectured constant $1$. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-neighbourhood-projectors-198.md) · [Kunisky](https://arxiv.org/abs/2303.16475)`

(side-square-order)=
### Exact theta on square orders {span .paley-status .status-proved}`Proved`

Over $\mathbb F_{r^2}$, $\vartheta(\overline{H_q})=r-1$ and $\vartheta(H_q)=(r+1)/2$, attained by the subfield clique. Over odd prime squares the optimum is unique. The normalized limit is $\sqrt2$, so a proof of the conjecture must use primality. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-order-control.md) · [Uniqueness](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/square-endpoint-uniqueness.md)`

(side-codegree)=
### The codegree-completion barrier {span .paley-status .status-proved}`Proved`

Complete a second-moment certificate from centered codegrees on edges with two global coefficients on nonedges. Over growing prime powers its normalized cost tends to exactly $1/8$. Saving $\delta$ below $1/8$ needs at least $c_\delta\sqrt q$ freely chosen nonedge orbits per row. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-codegree-completion-test-201.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-audit-201.md)`

(side-two-vertex)=
### Theta of the two-vertex localization {span .paley-status}`Conditional`

For any graph, $\vartheta(\overline G)\le1+\lambda_{\max}(S_G)$ with $S_G$ the signed adjacency matrix. On the common neighbourhood of $0$ and $1$, which is Kunisky's degree-two localization, a spectral edge $\lambda_{\max}\le(1-c)\sqrt p$ would give $\vartheta(\overline{G_{p,2}})\le(1-c)\sqrt p+1$ and a robust near-clique bound below $\sqrt p$. That edge bound is the target of the [current campaign](./campaign.md). {span .paley-sources}`[Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/claude-independent-audit-dispersion-proof-route-324.md)`

(side-cliques)=
## Cliques

(side-quadratic-image)=
### Short quadratic images {span .paley-status .status-proved}`Proved`

For $N=\lfloor C\sqrt p\rfloor$, the matrix $\chi(t-s)\chi(t+s)$ on $[1,N]$ has operator norm $O_C(p^{1/2-1/224}(\log p)^{5/4})$. Hence a local clique meets any $d\cdot\{t^2:t\le N\}$ in $o(\sqrt p)$ points. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-prime-quadratic-image-clique-intersection-214.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-214.md)`

(side-structured-cliques)=
### Multiplicatively structured cliques {span .paley-status .status-proved}`Proved`

Let $p\equiv5\pmod8$. A clique that is an odd-order subgroup $L\subset Q$ satisfies $2|L|\le10$ or $15m^2\le14(p-1)+110m$ with $m=2|L|$, once $p>13801$. A clique $K$ for which $K\cup(-K)$ is a union of $B$ cosets, and whose square image is also a clique, has $2|K|\le\max(80B,\sqrt{(1-1/(16B-1))(p-1)}+5)$. Both stay a fixed factor below $\sqrt p$. {span .paley-sources}`[Subgroups](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-odd-subgroup-indicator-deficit-209.md) · [Cosets](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-bounded-coset-rectangular-audit-210.md)`

(side-additive)=
## Additive combinatorics

(side-energy)=
### Popular quotients without Balog–Szemerédi–Gowers {span .paley-status .status-proved}`Proved`

A popular-quotient lemma over $\mathbb F_p$ with doubling cost $K$ instead of $K^4$, at a size loss of $K^{-1/2}$. Applied with a theorem of Murphy, Petridis, Roche-Newton, Rudnev and Shkredov, it gives $E^\times(I-1)\ll|I|^{32/13+o(1)}$ for geometric progressions of length about $\sqrt p$. A second review recommends a human reading. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-prime-level-pair-energy-187.md) · [Application](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ordinary-gp-shifted-energy-literature-190.md) · [Review](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-review-lemma-mprime-theorem-a-193.md)`

(side-intervals)=
### Quotient collisions in short intervals {span .paley-status .status-proved}`Proved`

For an interval $J$ of length $L$ and $2H<p$, the number of solutions of $n_1/u_1\equiv n_2/u_2$ with $n_i\in J$, $u_i\in[H,2H)$ is $O((1+HL/p)HL\log2H)$, uniformly in the position of $J$. {span .paley-sources}`[Proof](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-signed-translated-interval-columns-213.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-isolated-audit-213.md)`

(side-reflection-matrices)=
### Abstract reflection matrices {span .paley-status}`Construction`

For $n=16^k+2$ there are non-circulant symmetric matrices with $K\mathbf1=0$, $K^2=I-J$, sign ranks $(n/2-1,n/2)$ and entries at most $\sqrt{2n+1}/n$. They share these properties with the Paley convolution, so they test arguments that use only those properties. {span .paley-sources}`[Construction](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/gpt-review-cofinal-reflection-budgets-309.md)`

(side-data)=
## Computations

| Data | Range | Kind |
| --- | --- | --- |
| [Theta, both sides](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/theta-certified.csv) | 20 primes up to $1997$ | Rational enclosures |
| [Theta brackets by smoothing](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/smoothing-certified.csv) | 12 primes up to $1{,}000{,}033$ | Interval certified |
| [Theta at prime powers](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/native-claude-ns-universality-certified-194.md) | $5^3$ to $5^7$; $7^2$, $13^2$, $3^6$ | Certified; exact on squares |
| [Theta by two LPs](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/theta-large.csv) | primes up to $10009$ | Floating point |
| [Fourier witnesses](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data/witnesses.csv) | primes up to $200009$ | Floating point |
| [Spectral edge, two-vertex localization](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/research/paley-324-dispersion-proof-route-check.jsonl) | primes up to $512009$ | Floating point |

{span .paley-sources}`[All data](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/data) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/REPLAY.md)`

(side-workflow)=
## Running a long multi-agent search

- **Tools.** Hash-chained acceptance records, a six-way classification of what each round did to each route, a pre-dispatch check for shared unproved estimates, and a user pause that the dispatch tools enforce. {span .paley-sources}`[Workflow](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/WORKFLOW.md) · [Scripts](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/scripts)`
- **Upstream.** Feedback to the Conjecture Search template led to its synthesis checkpoint, and a proposed `needs:` field lets routes declare the open statements they rest on. {span .paley-sources}`[Issue #13](https://github.com/human-ai-mathematics/conjecture-search-template/issues/13) · [PR #14](https://github.com/human-ai-mathematics/conjecture-search-template/pull/14) · [PR #15](https://github.com/human-ai-mathematics/conjecture-search-template/pull/15)`
- **Lessons.** A field where the target fails, here square orders, is the strongest filter on inputs. Independent review of every step does not by itself make a search converge. A pause has to be state that tools check, not a line in a conversation.
