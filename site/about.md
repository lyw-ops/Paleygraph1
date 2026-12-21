---
title: About this record
description: How to cite the project and individual results, interpret the review labels and reproduce the computations.
---

:::{div}
:class: paley-classic-intro

This site is an AI-assisted research record. Each statement carries a label for how it was checked. Human review is pending throughout.
:::

(how-to-read)=
## How to read the record

- **Scoped agent review** means an independent agent checked the stated argument and recorded its hypotheses. The scope of each review is in the archive.
- **Conditional criterion** means the stated implication is available within its hypotheses. Its remaining hypothesis is listed as a proof obligation.
- **Finite evidence** includes exact checks, outward interval certificates, and floating-point diagnostics. The source record states which kind was used and which inputs were checked. The R220 census through $p=25{,}000$ is floating point. Specific cap-loss examples and the [R287 example at $p=181$](./first-gate.md#r287-example-181) use outward intervals.
- **Obstruction** concerns its specified construction or family. Square-order fields and abstract matrix families test arguments that would apply to them equally. A lower bound there shows where prime-order input is required and does not refute the estimate on primes. An estimate toward the first gate is expected to fail on reversed squares. The static LP milestone and U(c) must instead fail on ordinary squares.

{span .paley-sources}`[Public research index](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/README.md) · [R220 census and methods](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-optimal-pair-spread-census-220.md) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/docs/REPLAY.md)`

(how-to-cite)=
## How to cite

Yuwei Lyu (2026). *Paley graph 1-localization*. AI-assisted research record. [Download BibTeX](https://raw.githubusercontent.com/lyw-ops/Paleygraph1/main/CITATION.bib)

```bibtex
@misc{lyu2026paley,
  author = {Lyu, Yuwei},
  title = {{Paley} graph 1-localization},
  year = {2026},
  note = {AI-assisted research record},
  url = {https://lyw-ops.github.io/Paleygraph1/}
}
```

For a specific result, include the round number and link to the version you used. For example, the [separated row bound (Lyu, 2026, R410)](https://github.com/lyw-ops/Paleygraph1/blob/81bfe11395cc18b097426269f740df2297db183f/site/separated.md?plain=1#L28-L62) applies to feasible plus rows satisfying the stated separation conditions. Its extension to an unrestricted optimum remains open. Human review is pending.

(about-workflow)=
## How the search is run

{span .classic-runin}`Tools.` Acceptance records chained by hash, a six-way account of what each round did to each route, a check for shared unproved estimates before dispatch, and a pause set by the user that the dispatch tools enforce. {span .classic-meta}`[Workflow](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/WORKFLOW.md) · [Scripts](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/scripts)`

{span .classic-runin}`Upstream.` Feedback to the Conjecture Search template led to its synthesis checkpoint, and a proposed `needs:` field lets routes declare the open statements they rest on. {span .classic-meta}`[Issue 13](https://github.com/human-ai-mathematics/conjecture-search-template/issues/13) · [Pull request 14](https://github.com/human-ai-mathematics/conjecture-search-template/pull/14) · [Pull request 15](https://github.com/human-ai-mathematics/conjecture-search-template/pull/15)`

{span .classic-runin}`Lessons.` A field where the target fails, here the square orders, is the strongest filter on inputs. Independent review of every step does not by itself make a search converge. A pause must be state that tools check, not a line in a conversation.
