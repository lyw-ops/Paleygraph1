---
title: Side results
description: Results, computations and tools the search produced along the way that can be read without its main line.
---

{span .paley-status}`Research snapshot · 8 December 2026` Besides its main line toward Conjecture 26, the search has produced work that stands on its own. This section collects it in three parts.

::::{grid} 1 1 3 3
:class: paley-reading-links

:::{card} Theorems
:link: ./side-theorems.md

Nine audited results on theta, cliques and character sums over $\mathbb F_p$, grouped by topic.
:::

:::{card} Computations
:link: ./side-data.md

Certified theta values at primes and prime powers, and the larger floating-point tables, with replay scripts.
:::

:::{card} Workflow
:link: ./side-workflow.md

Tools for long multi-agent searches, contributions to the Conjecture Search template, and lessons learned.
:::
::::

(side-index)=
## All results at a glance

| Result | Topic | Status | Rounds |
| --- | --- | --- | --- |
| [Theta strictly below the optimized Hoffman bound](./side-theorems.md#side-hoffman) | Theta | Proved | R200 |
| [Exact theta on square orders](./side-theorems.md#side-square-order) | Theta | Proved, exact certificate | early rounds, R194 |
| [The Hoffman bound tends to $\sqrt2$](./side-theorems.md#side-hoffman-limit) | Theta | Proved | R198 |
| [Theta of the two-vertex localization from a spectral edge](./side-theorems.md#side-two-vertex) | Theta | Proved reduction, open hypothesis | R324 |
| [The codegree-completion barrier](./side-theorems.md#side-codegree) | Certificates | Proved | R201–R202 |
| [Local cliques meet short quadratic images sparsely](./side-theorems.md#side-quadratic-image) | Cliques | Proved | R214 |
| [Structured local cliques stay below $\sqrt p$](./side-theorems.md#side-structured-cliques) | Cliques | Proved | R209–R210 |
| [A popular-quotient lemma without Balog–Szemerédi–Gowers](./side-theorems.md#side-energy) | Additive combinatorics | Proved, human reading advised | R187, R190, R193 |
| [Quotient collisions from short intervals](./side-theorems.md#side-intervals) | Character sums | Proved | R213 |
| [Abstract reflection matrices](./side-theorems.md#side-reflection-matrices) | Construction | Audited construction | R309 |
| [Certified theta tables](./side-data.md#side-certified) | Computation | Exact or interval certified | through R194 |
| [Large floating-point tables](./side-data.md#side-floating) | Computation | Floating point | R220–R324 |
| [Coordination tooling](./side-workflow.md#side-tooling) | Workflow | Tested tool | from R132 |
| [Conjecture Search contributions](./side-workflow.md#side-template) | Workflow | Shared upstream | 2026 |

(side-status)=
## How to read the status

- **Proved** means an independent agent audited the argument line by line. No result in this section has had human review.
- **Exact or interval certified** means rational arithmetic or outward-rounded intervals. **Floating point** means double-precision diagnostics.
- Each entry gives the statement, why it stands apart from the main line, and its sources: proof, audit and acceptance record where they exist. {span .paley-sources}`[How the record is read](./progress.md#how-to-read-the-record)`
