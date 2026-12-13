---
title: The Paley localization problem
description: Problem 26, the approaches explored so far, and the estimate still missing.
---

:::::{div}
:class: paley-home

::::{div}
:class: paley-home-lead

**Randomstrasse101 · Conjecture 26**

Let $H_p$ be the graph induced by the neighbors of $0$ in the Paley graph. Does $\vartheta(\overline{H_p})\sim\sqrt{p/2}$ as $p\to\infty$ through primes $p\equiv1\pmod4$? Here $\vartheta$ denotes the Lovász theta function.

:::{div}
:class: paley-actions

[Read Problem 26](./problem-26.md) [Follow the current approach](./repair.md)
:::
::::

::::{div}
:class: paley-home-current

(where-the-search-stands)=
## Where the search stands

**Conjecture 26 remains open.** The current approach aims to beat the Hoffman bound by a fixed fraction. A Fourier construction keeps a positive margin on five tested primes and loses it on five square fields. The missing step is a bound on the first $\lceil5\sqrt p\rceil$ corrections that holds for every sufficiently large prime $p\equiv1\pmod4$.

[Latest results · R370](./progress.md#recent-results) [Prime and square examples](./repair.md#repair-panel)
::::

:::{figure} assets/paley-13.svg
:alt: The six neighbors of zero in Paley(13) form the cycle 1, 4, 3, 12, 9, 10, 1. Dotted lines connect those vertices to zero in the original graph.
:width: 460px

{span .classic-runin}`Figure 1.` The six neighbors of $0$ in $G_{13}$ form the outer cycle $H_{13}$. The theta values are $\vartheta(H_{13})=3$ and $\vartheta(\overline{H_{13}})=2$. [Work through the example](./problem-26.md#start-with-six-vertices)
:::

:::::

## Research record

::::{grid} 1
:class: paley-reading-links

:::{card} Repairing a Fourier witness
:link: ./repair.md

How a correction can restore positivity, what it costs, and why the remaining inequality matters.
:::

:::{card} Near-cliques and spectral gaps
:link: ./near-cliques.md

Bounds for sets with missing edges and for arbitrary complex weights on small supports.
:::

:::{card} The spectral edge
:link: ./campaign.md

Why the common neighbourhood matters, which bounds hold on small sets, and where the argument stops.
:::

:::{card} Routes explored
:link: ./routes.md

See what the static LP, damped optimizer, signed trajectory, Fourier and smoothing approaches establish and where each stops.
:::

:::{card} Progress and evidence
:link: ./progress.md

Find the public milestones, recent working results, and reproducible computations.
:::

:::{card} Side results
:link: ./side-results.md

Theorems on Paley cliques and character sums, certified theta computations, and tools for long multi-agent searches that stand apart from the main line.
:::

::::

:::{div}
:class: paley-colophon

Afonso S. Bandeira stated the conjecture following numerical work by Mark Magsino, Dustin Mixon and Hans Parshall. This AI-assisted research site follows the chapter structure of the KLS project. Research snapshot dated **14 December 2026**. {span .paley-sources}`[Original problem](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Fourier formulation](https://arxiv.org/abs/1907.05971) · [KLS research site](https://human-ai-mathematics.github.io/kls-conjecture-search/)`
:::
