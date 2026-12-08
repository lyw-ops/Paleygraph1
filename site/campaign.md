---
title: Current campaign
description: The a = 2 spectral edge U(c), why it is the current target, how the campaign is run, and the decisions that led to it.
---

{span .paley-status .status-current}`Campaign open · rounds R325 to R335` Since 8 December 2026 the project has worked on one fixed target, a spectral-edge bound on the common neighbourhood of two adjacent vertices. Each round proves, refutes or bounds one lemma toward it. Rounds no longer reselect the route.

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

The campaign sits inside the [static Fourier LP route](./routes.md#static-fourier-lp). That route aims first at a fixed gain over the Hoffman coefficient, $\limsup_p\vartheta_+(p)/\sqrt p<1$. The best recorded asymptotic coefficient is $1$, and Conjecture 26 predicts $1/\sqrt2$. A fixed gain would be a milestone short of the conjecture.

- **R322** reduces the fixed gain to an *unrestricted dispersion estimate* on conjugation-invariant probability laws over the nonzero characters. It proves the estimate for a structured class, mixtures of coset packets with few exceptional characters. The square-order subfield attains equality, so the estimate fails exactly on squares, as it must.
- **R323** solves the unrestricted problem numerically on 14 ordinary primes up to $32009$. The minimum shows no visible decay and is exactly zero on ordinary squares. The minimizing laws are diffuse, so a proof needs a structured half and a diffuse half.
- **R324** reduces the structured half to U(c). If U(c) holds, every law in the strip with effective support at most $K\sqrt p$ satisfies the dispersion bound with a constant of order $c^3/K$. The audit corrected this constant and the scope of the implication. The diffuse half has no proof plan.

U(c) also has consequences of its own. It gives $\vartheta(\overline{G_{p,2}})\le(1-c)\sqrt p+1$ for the graph $G_{p,2}$ induced on $D_+$, a weak form of Randomstrasse101 Conjecture 27, which asks for $(2/3)\sqrt p$. It gives a robust near-clique bound below $\sqrt p$, and the audit found no such bound in the literature. It does not bound $\vartheta_+$ directly, because theta has no localization inequality. {span .paley-sources}`[R322 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-new-route-review-322.md) · [R323 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-unrestricted-dispersion-control-323.md) · [R324 review](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-dispersion-proof-route-324.md)`

(campaign-literature)=
### Relation to Kunisky's localization conjectures

The map $x\mapsto\nu x$ with $\nu$ a nonsquare carries $D_+$ onto Kunisky's localization $G_{p,\{0,\nu\}}$ and $M_p$ to $-S/\sqrt p$, where $S=2A-J+I$ is the signed adjacency matrix. Kunisky proves the bulk law and the edge at degree $a=1$ and conjectures both at $a=2$. U(c) implies a non-sharp form of the hard half of his Conjecture 1.9 at $a=2$. The converse fails: his conjecture controls the second eigenvalue, while the rank-one term $J$ can create a top outlier in the all-ones direction. That term has the sign his method can drop for $\lambda_{\min}(A)$ and the wrong sign for U(c). The bulk law at $a=2$, his Conjecture 1.8, is also open. {span .paley-sources}`[Kunisky, arXiv:2303.16475](https://arxiv.org/abs/2303.16475) · [Identification checked at source](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/claude-independent-audit-dispersion-proof-route-324.md#31-kunisky-arxiv230316475-v1-29-march-2023-the-candidates-identification-is-corrected)`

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
## Lemma queue

The order will be revised after R325 reports where the first attempt breaks.

:::{div}
:class: paley-milestones

- **R325** {span .paley-status .status-current}`In progress` A first attack from Kunisky's $a=1$ trace-method template. It should locate the step that fails at $a=2$, or give a genuine partial edge bound, for example on the second eigenvalue or on a positive-density family of primes.
- **Moment degree.** Control $\operatorname{tr}M_p^{2k}$ up to a degree $k(p)$ large enough for an edge bound.
- **Degenerate configurations.** Count them in the expansion of the $D_+$ indicator. The square-field subfield structure must enter exactly here.
- **The all-ones direction.** Treat the rank-one $J$ term separately.
- **Bulk law at $a=2$.** Kunisky's Conjecture 1.8, needed only if the edge argument requires it.
:::

Proving U(c) opens the structured half of the dispersion estimate. The diffuse half still needs an order-one $L^2$ bound on $D_-$ that fails exactly on squares, and a flatness estimate. This campaign is therefore the first of at least two.

(campaign-method)=
## How the campaign is run

- One decidable lemma per round. Controls on the four fields come before any proof draft. At most one draft is open, and an independent audit precedes the next round.
- The target is fixed. A round may report that a lemma is the wrong one, but it does not switch to another route.
- Hard proof attempts go to Claude Fable. Each draft is audited line by line by a separate Claude Opus agent with a fresh context. GPT checks the campaign direction when its quota allows.
- The barrier is treated as the problem to solve. The campaign is carried out within the project.
- Every closed round has an acceptance record and a coordinator record in the repository. These are scoped agent reviews, not human acceptance or mathematical certification.

(decisions)=
## Decisions since 4 December

:::{div}
:class: paley-milestones

- **8 December · Campaign on U(c).** After R324 the dispersion route was paused at two open problems. The decision was to attack one of them directly, the $a=2$ spectral edge, as a fixed-target campaign of rounds R325 to R335.
- **8 December · Dispersion route paused.** The R324 review and audit found the structured half at U(c) and the diffuse half without a plan. The audit named four reopening conditions, and a proof of the $a=2$ edge including the all-ones direction is one of them.
- **7–8 December · Static Fourier LP route.** R322 left the delayed-window framework for the static LP of $\vartheta_+$, with a fixed gain over the Hoffman coefficient as the first milestone. R323 tested the resulting estimate numerically before any proof attempt.
- **7 December · Literature scan.** A scan for new inputs found no advance on Conjecture 26. Every quantitative character-sum input it found rests on Weil, Deligne or Katz and holds over $\mathbb F_{p^2}$ as well, so none separates primes from squares. R321 rejected the three candidate inputs. {span .paley-sources}`[Scan notes](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/coordination/drafts/round-320-literature-scan.md) · [R321 audit](https://github.com/lyw-ops/Paleygraph1/blob/296f64de7e260832f13f251e0022b7faed3e0162/research/gpt-independent-audit-literature-route-review-321.md)`
- **7 December · Signed-energy line parked.** R315 to R318 were four audited diagnostics on the one-sided cold energy. R319 was run as one decisive test, and it was inconclusive. Under the agreed decision rule the R314 (10) line is parked. R320 found no credited estimate ready for a proof round.
- **5 December · Pause and named windows.** New assignments were paused. Since then rounds run only in windows authorized for one named coordinator: R311–R314, R315–R320, R321–R323 with an overnight extension, R324–R326, and now R325–R335. The repository is kept in English.
- **4 December · Convergence rules.** Each round asks one decidable question, runs the four controls before drafting, keeps at most one open draft and passes an independent audit before the next round. The rules were adopted after a backlog of unaudited drafts had built up.
:::
