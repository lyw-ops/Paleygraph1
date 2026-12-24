---
title: Review, citation and research process
short_title: Process and citation
description: How the search is organized around missing estimates, what the review labels mean and how to cite a result.
---

:::{div}
:class: paley-classic-intro

This AI-assisted research record separates the [open estimates](./obstacles.md) from [results by topic](./highlights.md) and [finite evidence](./evidence.md). Human review is pending throughout.
:::

(how-to-read)=
## How to read the record

- **Scoped agent review** means an independent agent checked the stated argument and recorded its hypotheses. Each review has a limited scope. Some later rounds have only a public summary.
- **Conditional criterion** means the stated implication is available within its hypotheses. Its remaining hypothesis is listed as a proof obligation.
- **Finite evidence** includes exact checks, outward interval certificates, and floating-point diagnostics. The source record states which kind was used and which inputs were checked. The [R220 census](./evidence.md#numerical-tests) through $p=25{,}000$ is floating point. Specific cap-loss examples and the [R287 example at $p=181$](./first-gate.md#r287-example-181) use outward intervals.
- **Obstruction** concerns its specified construction or family. Square-order fields and abstract matrix families test arguments that would apply to them equally. A lower bound there shows where prime-order input is required and does not refute the estimate on primes. For the differing roles of square fields, see the [static Fourier method](./routes.md#static-fourier-lp) and the [delayed-window tests](./first-gate.md#direct-estimate-controls).

{span .paley-sources}`[Public research index](https://github.com/lyw-ops/Paleygraph1/blob/def3cee5834c6a8b3e37e506025c166707232519/research/README.md) · [R220 census and methods](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/research/gpt-optimal-pair-spread-census-220.md) · [Replay guide](https://github.com/lyw-ops/Paleygraph1/blob/571fc78300935d8771b33b879ad1aefc2afbe864/docs/REPLAY.md)`

(how-to-cite)=
## How to cite

For an individual [working paper](./highlights.md#highlights-groups), cite the revision you used. For the project as a whole, use the following entry.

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

Since R433 we have organized the search around missing estimates. For example, [the separated row proof](./separated.md#separated-bound) leaves the sum $W$ of small positive entries. To reach the conjectured upper coefficient this way, we need $W=o(\sqrt p)$ under the separation assumptions. The [same argument](./obstacles.md#shared-inputs) can accept a weaker estimate if the goal is a fixed gap.

**Choosing a method.** We compare the available bound with the required one under the same assumptions. Each proposal explains where a new input would enter, what a partial improvement would give, which example could expose a flaw and when to stop. We can leave an estimate open until a new idea addresses the difficulty.

**Working in parallel.** A method waits only for the reviewed inputs it uses. Other work can continue, and a result that might be useful prompts a fresh comparison. If one argument stops, we check which other arguments actually depended on it. The [methods index](./routes.md) includes earlier approaches and their stopping points.

**Recording a result.** The review distinguishes a change to the main problem from a result about a restricted family, a conditional implication or a finite test. The [chronology](./progress.md) retains round numbers as references. It covers selected results through R433. The [R425 probes](./progress.md#r425) remain provisional after a partially blind review. The [R430 summary](./progress.md#r430) incorporates the corrected square-field comparison. For [R431](./progress.md#r431), the same reviewer completed both stages of the final review.

### Historical sources

The earlier round-based workflow recorded acceptance files and their hashes, checked which estimates were shared and tracked changes to the proof plan.
{span .classic-meta}`[Earlier workflow](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/WORKFLOW.md) · [Scripts at that revision](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/scripts)`

{span .classic-runin}`Upstream.` Feedback to the Conjecture Search template led to its synthesis checkpoint, and a proposed `needs:` field lets routes declare the open statements they rest on. {span .classic-meta}`[Issue 13](https://github.com/human-ai-mathematics/conjecture-search-template/issues/13) · [Pull request 14](https://github.com/human-ai-mathematics/conjecture-search-template/pull/14) · [Pull request 15](https://github.com/human-ai-mathematics/conjecture-search-template/pull/15)`
