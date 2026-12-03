---
title: The Paley localization problem
description: Problem 26, the approaches explored so far, and the estimate still missing.
---

**Open problem** · [Current estimate, R287 equation (7)](./first-gate.md#r287-equation-7)

How large is the Lovász theta of a single neighborhood in a prime-order Paley graph? Randomstrasse101 Conjecture 26 asks whether
$$
\vartheta(\overline{H_p})\sim \sqrt{p/2}
\qquad (p\to\infty,\ p\equiv 1\!\!\pmod 4).
$$
Here $H_p$ is the subgraph induced by the neighbors of $0$ in the Paley graph over $\mathbb F_p$. The explicit conjecture is due to Afonso S. Bandeira, following the numerical work of Mark Magsino, Dustin Mixon and Hans Parshall. [Problem 26](https://randomstrasse101.math.ethz.ch/posts/PaleyGraph/) · [Linear programming formulation](https://arxiv.org/abs/1907.05971)

:::{figure} assets/paley-13.png
:alt: The six neighbors of zero in Paley(13) form the cycle 1, 4, 3, 12, 9, 10, 1. Dotted lines connect those vertices to zero in the original graph.
:width: 620px

The neighborhood of $0$ at $p=13$. The outer cycle is $H_{13}$. The dotted spokes are edges of the original Paley graph. This example has $\vartheta(\overline{H_{13}})=2$ and $\vartheta(H_{13})=3$.
:::

## Where the search stands

The archive records an AI-assisted search through direct Fourier certificates, smoothing and iteration, static primal–dual bounds, and signed estimates on a delayed time window. The current route has reduced its first unresolved estimate to a comparison of two signed crossings and a residue-class contribution against one full price. The reductions remove identifiable contributions. A bound on the entire remaining expression, uniform along the relevant prime families, is still missing.

- [Problem 26](./problem-26.md) gives the exact conjecture, the six-vertex example, and the Fourier linear program.
- [Routes explored](./routes.md) traces the approaches and the examples that set their limits.
- [The first gate](./first-gate.md) explains the delayed-window tail, states the signed bound, and records the further estimates the proof plan needs.
- [Progress and evidence](./progress.md) dates the reported advances and links their sources and replay instructions.

This research site follows the chapter structure of [The KLS theorem and its methods](https://human-ai-mathematics.github.io/kls-conjecture-search/). Mathematical claims carry a status and a link to their source when public. The snapshot is dated **3 December 2026**.
