---
title: The spectral edge
short_title: The spectral edge
description: How the common neighbourhood enters the search for a fixed improvement to the theta bound, and what the small-support results leave open.
---

{span .paley-status .status-open}`Paused · 12 December 2026` The [near-clique and small-support bounds](./near-cliques.md) answer two questions raised by this approach. The main spectral question remains open for weights spread across the common neighbourhood of two adjacent vertices. It is one step toward a [fixed gap](./obstacles.md#fixed-gap).

(campaign-target)=
## The target

Let $p\equiv1\pmod4$ be prime, let $\chi$ be the quadratic character and let
$$
D_+=\{x\in\mathbb F_p:\ \chi(x)=\chi(1-x)=1\}
$$
be the common neighbourhood of $0$ and $1$ in the Paley graph. Consider the matrix
$$
M_p=\Bigl(\frac{\chi(x-y)}{\sqrt p}\Bigr)_{x\ne y\in D_+},
$$
with zero diagonal.

:::{admonition} Statement U(c)

There is a fixed $c>0$ such that for all large primes $p\equiv1\pmod4$ the top eigenvalue of $M_p$ is at most $1-c$, **including the all-ones direction**.
:::

The statement is open. Every result below that uses it is a conditional criterion. {span .paley-sources}`[R324 audit, section 1](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-dispersion-proof-route-324.md#1-the-reductions) · [R324 acceptance record](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/round-324-acceptance.json)`

(why-this-target)=
## Why this target

The campaign sits inside the [static Fourier LP route](./routes.md#static-fourier-lp). Its first milestone (G) is a fixed gain over the Hoffman coefficient, $\limsup_p\vartheta_+(p)/\sqrt p<1$. The best recorded asymptotic coefficient is $1$, and Conjecture 26 predicts $1/\sqrt2$. A fixed gain would be a milestone short of the conjecture.

- **R322** reduces the fixed gain to an *unrestricted dispersion estimate* on conjugation-invariant probability laws over the nonzero characters. It proves the estimate for a structured class, mixtures of coset packets with few exceptional characters. The square-order subfield attains equality, so the estimate fails exactly on squares, as it must.
- **R323** solves the unrestricted problem numerically on 14 ordinary primes up to $32009$. The minimum shows no visible decay and is exactly zero on ordinary squares. The minimizing laws are diffuse, so a proof needs a structured half and a diffuse half.
- **R324** reduces the structured half to U(c). If U(c) holds, every law in the strip with effective support at most $K\sqrt p$ satisfies the dispersion bound with a constant of order $c^3/K$. The audit corrected this constant and the scope of the implication. The diffuse half has no proof plan.

U(c) also has consequences of its own. It gives $\vartheta(\overline{G_{p,2}})\le(1-c)\sqrt p+1$ for the graph $G_{p,2}$ induced on $D_+$, a weak form of Randomstrasse101 Conjecture 27, which asks for $(2/3)\sqrt p$. It also implies a robust near-clique bound below $\sqrt p$. The [polynomial proof](./near-cliques.md#wronskian-proof) now gives that result independently. It does not bound $\vartheta_+$ directly, because theta has no localization inequality. {span .paley-sources}`[R322 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-new-route-review-322.md) · [R323 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-unrestricted-dispersion-control-323.md) · [R324 review](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-dispersion-proof-route-324.md)`

(campaign-literature)=
### Relation to Kunisky's localization conjectures

The map $x\mapsto\nu x$ with $\nu$ a nonsquare carries $D_+$ onto Kunisky's localization $G_{p,\{0,\nu\}}$ and $M_p$ to $-S/\sqrt p$, where $S=2A-J+I$ is the signed adjacency matrix. Kunisky proves the bulk law and the edge at degree $a=1$ and conjectures both at $a=2$. The initial review raised a concern about the rank-one term $J$. A later argument controls the all-ones direction and shows that Kunisky's Conjecture 1.9 at $a=2$ would imply U(c) for every $0<c<3(1-\sqrt3/2)/35$. The conjectural input remains open. {span .paley-sources}`[Kunisky](https://arxiv.org/abs/2303.16475) · [Proof of the implication](https://github.com/lyw-ops/Paleygraph1/blob/91328198d0256f567d7210e5e8de8f96762d47c8/research/claude-a2-spectral-edge-325.md) · [Review](https://github.com/lyw-ops/Paleygraph1/blob/91328198d0256f567d7210e5e8de8f96762d47c8/research/claude-independent-audit-a2-spectral-edge-325.md)`

(campaign-controls)=
## What the controls show

The readings are binary64 eigenvalue computations, replayed byte for byte by the coordinator, with six sizes recomputed independently by the auditor. They are finite evidence, not proof.

| Field | Prediction for a proof of U(c) | Reading |
| --- | --- | --- |
| Ordinary primes, $4001\le p\le512009$ | Pass | Top eigenvalue $0.863$ to $0.875$, near the free-probability value $\sqrt3/2\approx0.866$, with no outlier |
| Reversed primes | Bottom edge | Bottom edge near $-0.866$ on the complementary set $D_-$ |
| Ordinary squares $q=r^2$ | Must fail | One isolated subfield eigenvalue with $r(1-\lambda)$ between $0.46$ and $0.56$, so $\lambda\to1$ |
| Reversed squares | No outlier | No outlier |

A proof of U(c) must therefore use an input that fails on square-order fields. In the moment expansion that input should enter where degenerate configurations are counted, since the subfield produces the square-order outlier. {span .paley-sources}`[Control table](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-dispersion-proof-route-324.md#2-control-table-confirmed) · [Checker](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/paley-324-dispersion-proof-route-check.py)`

(campaign-lemmas)=
## Where the argument stops

The eigenvalue bound $199/200$ holds for [arbitrary complex weights](./near-cliques.md#small-support-gap) supported on at most $1.03\sqrt p$ vertices. It applies to any such subset of $D_+$. The whole set has $(p-5)/4$ vertices. Even a result at every fixed multiple of $\sqrt p$ would leave the larger scale open.

A second difficulty arises in trying to reach that scale by sampling pairs. A square dilate of the fourth powers, with one point removed, has the same size as $D_+$. For a dilating square that is not a fourth power, this set passes a one-sided test counting ratios outside it, yet it admits spread signed vectors with Rayleigh quotient tending to one. This example limits the test. It does not share the defining relation $D_+=Q\cap(1-Q)$.

The distinction between *strict* and *uniform* is visible on square orders. At $q=r^2$ the [gap on the full common neighbourhood](./side-results.md#side-square-gap) is positive for all sufficiently large $r$, yet at most $(3/4+o(1))/r$ by R325 (E1) and R348. At primes the [explicit lower bound](./side-results.md#side-nonsquare-gap) tends to zero. U(c) asks for a lower bound independent of $p$.

R349 asks whether samples on $D_-$ determine a function whose Fourier support lies in the [Jacobi hole](./side-results.md#side-jacobi) of width $p^{-1/5}$. The [answer on a class of primes](./side-results.md#side-jacobi-injectivity) gives uniqueness. The extension criterion of R347 for (G) requires a uniform bound on the cost of extension at a *fixed* positive width. That estimate remains open. {span .paley-sources}`[R347, Theorem 4](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/gpt-route-selection-347.md) · [Audit](https://github.com/lyw-ops/Paleygraph1/blob/55e52512ba9b6b328a72d96c39f680b7c5c82c9f/research/claude-independent-audit-route-selection-347.md)`

(campaign-method)=
## What a spectral bound would give

A proof of U(c) would establish the dispersion estimate for laws with effective support at most $K\sqrt p$, for every fixed $K$. The diffuse case still requires control of the centred second moment on $D_-$ and a way to pass from that moment to an absolute deviation. See the [route overview](./routes.md#static-fourier-lp).

(decisions)=
## Decisions since 4 December

:::{div}
:class: paley-milestones

- **14 December · Optimal spectra.** After the R384 review the search turned to [certificate size and relative entropy](./certificates.md). The spectral edge question remains open.
- **13–14 December · A different route to (G).** The [Fourier witness construction](./repair.md) aims to beat the Hoffman bound for the complementary program with a bounded witness. It leaves U(c) open. The [comparison of correction costs](./repair.md#repair-residual) concerns signs on the actual sequence of corrections.
- **12 December · Campaigns paused.** R347–R349 removed or weakened no recorded obligation toward (G) or Conjecture 26. The user paused the campaigns on the recorded routes and assigned R350 the design of a new framework and a test of its first step. Both targets remain open. {span .paley-sources}`[Side results](./side-results.md#side-jacobi) · [Decision](https://github.com/lyw-ops/Paleygraph1/blob/4fdddac460f15e0d0cceece0d7384cc2c644481e/coordination/round-349.json)`
- **12 December · Spectral approach paused.** The small-support theorems stand independently. The method based on one-sided ratio counts stops at the example above.
- **8 December · Campaign on U(c).** After R324 the dispersion route was paused at two open problems. The decision was to attack one of them directly, the $a=2$ spectral edge, as a fixed-target campaign of rounds R325 to R335.
- **8 December · Dispersion route paused.** The R324 review and audit found the structured half at U(c) and the diffuse half without a plan. The audit named four reopening conditions, and a proof of the $a=2$ edge including the all-ones direction is one of them.
- **7–8 December · Static Fourier LP route.** R322 left the delayed-window framework for the static LP of $\vartheta_+$, with a fixed gain over the Hoffman coefficient as the first milestone. R323 tested the resulting estimate numerically before any proof attempt.
- **7 December · Literature scan.** A scan for new inputs found no advance on Conjecture 26. Every quantitative character-sum input it found rests on Weil, Deligne or Katz and holds over $\mathbb F_{p^2}$ as well, so none separates primes from squares. R321 rejected the three candidate inputs. {span .paley-sources}`[Scan notes](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/coordination/drafts/round-320-literature-scan.md) · [R321 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-literature-route-review-321.md)`
- **7 December · Signed-energy line parked.** R315 to R318 were four audited diagnostics on the one-sided cold energy. R319 was run as one decisive test, and it was inconclusive. Under the agreed decision rule the R314 (10) line is parked. R320 found no credited estimate ready for a proof round.
- **5 December · Pause and named windows.** New assignments were paused. Since then rounds run only in windows authorized for one named coordinator: R311–R314, R315–R320, R321–R323 with an overnight extension, R324–R326, and R325–R335 in the original schedule. The repository is kept in English.
- **4 December · Convergence rules.** Each round asks one decidable question, runs the four controls before drafting, keeps at most one open draft and passes an independent audit before the next round. The rules were adopted after a backlog of unaudited drafts had built up.
:::
