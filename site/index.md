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

[Read Problem 26](./problem-26.md) [See the current campaign](./campaign.md)
:::
::::

::::{div}
:class: paley-home-current

(where-the-search-stands)=
## Where the search stands

The conjecture is open. R324 is the latest round with recorded independent agent review. The search now aims first at a fixed gain over the Hoffman coefficient through the static Fourier linear program of $\vartheta_+$. Its structured half reduces to a spectral-edge bound U(c) on the common neighbourhood of $0$ and $1$. Rounds R325 to R335 form a campaign on that bound, one lemma per round. The bound fails on square-order fields, as it must, so a proof needs arithmetic specific to primes.

[See the campaign](./campaign.md#campaign-target) [See the latest results](./progress.md#recent-results)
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

:::{card} Current campaign
:link: ./campaign.md

See the target U(c), the controls it must pass, the lemma queue, and the decisions that led to it.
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

Afonso S. Bandeira stated the conjecture following numerical work by Mark Magsino, Dustin Mixon and Hans Parshall. This AI-assisted research site follows the chapter structure of the KLS project. Research snapshot dated **8 December 2026**. {span .paley-sources}`[Original problem](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Fourier formulation](https://arxiv.org/abs/1907.05971) · [KLS research site](https://human-ai-mathematics.github.io/kls-conjecture-search/)`
:::
