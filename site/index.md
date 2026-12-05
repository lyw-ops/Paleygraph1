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

[Read Problem 26](./problem-26.md) [Follow the proof roadmap](./first-gate.md#proof-roadmap)
:::
::::

::::{div}
:class: paley-home-current

(where-the-search-stands)=
## Where the search stands

The conjecture is open. R309 is the latest round with recorded independent agent review. The search now approaches the first gate through a squared-norm estimate on two dual rows of a static optimizer, required at every eligible prime. Square-order fields and an abstract matrix family show that the estimate needs arithmetic specific to primes.

[See the latest results](./progress.md#recent-results) [Read the open estimate](./first-gate.md#r308-two-dual-norm)
::::

:::{figure} assets/paley-13.svg
:alt: The six neighbors of zero in Paley(13) form the cycle 1, 4, 3, 12, 9, 10, 1. Dotted lines connect those vertices to zero in the original graph.
:width: 620px

The six neighbors of $0$ in $G_{13}$ form the outer cycle $H_{13}$. The theta values are $\vartheta(H_{13})=3$ and $\vartheta(\overline{H_{13}})=2$. [Work through the example](./problem-26.md#start-with-six-vertices)
:::

:::::

## Research record

::::{grid} 1
:class: paley-reading-links

:::{card} Routes explored
:link: ./routes.md

See what the Fourier, smoothing, static pair, and signed trajectory approaches establish and where each stops.
:::

:::{card} Progress and evidence
:link: ./progress.md

Find the public milestones, recent working results, and reproducible computations.
:::

::::

:::{div}
:class: paley-colophon

Afonso S. Bandeira stated the conjecture following numerical work by Mark Magsino, Dustin Mixon and Hans Parshall. This AI-assisted research site follows the chapter structure of the KLS project. Research snapshot dated **5 December 2026**. {span .paley-sources}`[Original problem](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Fourier formulation](https://arxiv.org/abs/1907.05971) · [KLS research site](https://human-ai-mathematics.github.io/kls-conjecture-search/)`
:::
