---
title: The Paley localization problem
short_title: Overview
site:
  hide_outline: true
description: Start with the six-cycle at prime 13, see which estimates would settle Conjecture 26, or find a result, computation or source.
---

:::::{div}
:class: paley-home

::::{div}
:class: paley-home-lead

**Randomstrasse101 · Conjecture 26 · Open**

Let $H_p$ be the graph on the neighbors of zero in the Paley graph of prime order $p$. Does the Lovász theta number of its complement satisfy
$$
\vartheta(\overline{H_p})\sim\sqrt{p/2}
$$
as $p$ grows through primes $p\equiv1\pmod4$?

:::{div}
:class: paley-actions

[Problem 26](./problem-26.md) [Open estimates](./obstacles.md)
:::
::::

::::{div}
:class: paley-home-current

(where-the-search-stands)=
## Where the search stands

Under [incidence and character sum assumptions](./reflections.md#fixed-height), a row approaching the Hoffman coefficient must spread its mass among small entries. Can local tests rule this out? [R433 shows why small blocks can miss a violation](./local-tests.md). The [fixed gap](./obstacles.md#fixed-gap) remains open.

[Results by topic](./highlights.md) [Working papers](./highlights.md#highlights-groups)
::::

:::{figure} assets/paley-13.svg
:alt: The six neighbors of zero in Paley(13) form the cycle 1, 4, 3, 12, 9, 10, 1. Dotted lines connect those vertices to zero in the original graph.
:width: 460px

{span .classic-runin}`Figure 1.` At $p=13$ the six neighbors form a cycle. Its theta number is $3$ and its complement has theta number $2$. [Work through the example](./problem-26.md#start-with-six-vertices)
:::
:::::

(research-record)=
## Explore the research

:::::{div}
:class: paley-reading-links

::::{div}
(home-results)=
### [Results and proofs](./highlights.md)

Find a bound by topic, from [near-cliques](./near-cliques.md) to [Fourier certificates](./certificates.md).
::::

::::{div}
(home-computations)=
### [Computations and data](./evidence.md)

Reproduce the six-cycle calculation or compare [bounds at eight primes](./spectra.md#eight-prime-table).
::::

::::{div}
(home-routes)=
### [Methods by goal](./routes.md)

See what each argument needs and where it stops, including the [Fourier repair method](./repair.md).
::::

::::{div}
(home-record)=
### [Research chronology](./progress.md)

Look up a round, check the [review labels](./about.md#how-to-read) or [cite a result](./about.md#how-to-cite).
::::

:::::

:::{div}
:class: paley-colophon

Afonso S. Bandeira stated the conjecture following numerical work by Mark Magsino, Dustin Mixon and Hans Parshall. This AI-assisted record covers selected results [through R433](./progress.md#recent-results) as of 24 December 2026. Human review is pending.

{span .paley-sources}`[Original problem](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Fourier formulation](https://arxiv.org/abs/1907.05971) · [How the search works](./about.md#about-workflow) · [KLS research site](https://human-ai-mathematics.github.io/kls-conjecture-search/)`
:::
