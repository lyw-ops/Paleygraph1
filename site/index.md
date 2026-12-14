---
title: The Paley localization problem
description: Results on Paley cliques, Fourier certificates and the open Lovász theta limit through R390.
---

:::::{div}
:class: paley-home

::::{div}
:class: paley-home-lead

**Randomstrasse101 · Conjecture 26**

Let $H_p$ be the graph induced by the neighbors of $0$ in the Paley graph. Does $\vartheta(\overline{H_p})\sim\sqrt{p/2}$ as $p\to\infty$ through primes $p\equiv1\pmod4$? Here $\vartheta$ denotes the Lovász theta function.

:::{div}
:class: paley-actions

[Research highlights](./highlights.md) [Read Problem 26](./problem-26.md)
:::
::::

::::{div}
:class: paley-home-current

(where-the-search-stands)=
## Where the search stands

**Conjecture 26 remains open.** At each eligible prime from $13$ onward, ordinary theta strictly improves on the optimized Hoffman bound. Can the improvement stay above a fixed fraction as primes grow? One sufficient condition concerns how the Fourier mass of an optimal solution spreads across frequencies.

[Theta and entropy](./certificates.md) [Latest results · R390](./progress.md#recent-results)
::::

:::{figure} assets/paley-13.svg
:alt: The six neighbors of zero in Paley(13) form the cycle 1, 4, 3, 12, 9, 10, 1. Dotted lines connect those vertices to zero in the original graph.
:width: 460px

{span .classic-runin}`Figure 1.` The six neighbors of $0$ in $G_{13}$ form the outer cycle $H_{13}$. The theta values are $\vartheta(H_{13})=3$ and $\vartheta(\overline{H_{13}})=2$. [Work through the example](./problem-26.md#start-with-six-vertices)
:::

:::::

## Research record

(home-results)=
### Results

::::{grid} 1
:class: paley-reading-links

:::{card} Research highlights
:link: ./highlights.md

Five results on near-cliques, sparse vectors, large prime factors, the Hoffman bound and certificate size.
:::

:::{card} Near-cliques and spectral gaps
:link: ./near-cliques.md

Full proofs of the bounds for sets with missing edges and for arbitrary complex weights on small supports.
:::

:::{card} Side results
:link: ./side-results.md

Theorems on Paley cliques and character sums, Jacobi-hole estimates and certified theta computations that stand apart from the main line.
:::

::::

(home-routes)=
### Routes

::::{grid} 1
:class: paley-reading-links

:::{card} Routes explored
:link: ./routes.md

Every approach, its status, and what it establishes and where it stops.
:::

:::{card} Theta certificates and entropy · latest
:link: ./certificates.md

A conditional bound, eight certified examples and the four optimal vertices at prime 97.
:::

:::{card} Repairing a Fourier witness · paused
:link: ./repair.md

How a correction can restore positivity, what it costs, and why the remaining inequality matters.
:::

:::{card} The spectral edge · paused
:link: ./campaign.md

Why the common neighbourhood matters, which bounds hold on small sets, and where the argument stops.
:::

:::{card} The first gate · parked
:link: ./first-gate.md

The credited negative tail and the two open estimates that lead toward it.
:::

::::

(home-record)=
### Record

::::{grid} 1
:class: paley-reading-links

:::{card} Progress and evidence
:link: ./progress.md

A dated chronology of results, public milestones and selected numerical evidence.
:::

:::{card} About this record
:link: ./about.md

What the review labels mean and how the multi-agent search is run.
:::

::::

:::{div}
:class: paley-colophon

Afonso S. Bandeira stated the conjecture following numerical work by Mark Magsino, Dustin Mixon and Hans Parshall. This AI-assisted research site follows the chapter structure of the KLS project. Snapshot through **R390 · 14 December 2026**. Human review is pending. {span .paley-sources}`[Original problem](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Fourier formulation](https://arxiv.org/abs/1907.05971) · [KLS research site](https://human-ai-mathematics.github.io/kls-conjecture-search/)`
:::
