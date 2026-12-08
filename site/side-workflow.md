---
title: Workflow
description: Tools and lessons from running a long multi-agent search on one open problem, and what was contributed upstream.
---

The search has run for more than 300 rounds with several AI agents and a human user. Running it produced tools, upstream contributions and a few lessons that apply to other long searches.

(side-tooling)=
## Coordination tooling {span .paley-status}`Tool · unit-tested`

- **Acceptance records.** Each round ends in a record that binds its sources by SHA-256 and links to the previous record.
- **Coordinator records.** Each one classifies the effect of the round on every route: removed, weakened, reformulated, unchanged, new obstruction or evidence only.
- **Shared obligations.** An unproved estimate that several routes rest on is recorded once and checked before dispatch.
- **Pause and authorization.** A pause set by the user is a file that the export and dispatch tools refuse to pass. An authorization names a fixed list of rounds for one dispatcher.

{span .paley-sources}`[Workflow](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/WORKFLOW.md) · [Round review](https://github.com/lyw-ops/Paleygraph1/blob/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/docs/ROUND_REVIEW.md) · [Scripts](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/scripts) · [Tests](https://github.com/lyw-ops/Paleygraph1/tree/1cc9f9afffc0c1b1e8975f8e3990f845f52f47e9/tests)`

(side-template)=
## Contributions to the Conjecture Search template {span .paley-status}`Shared upstream`

The search began from a local workflow inspired by the Conjecture Search template of the human–AI mathematics project. Its experience went back upstream in three steps.

1. **Feedback (issue #13).** After 91 rounds, the search asked that a checkpoint record what changed in the proof plan and why the next agent call is worth making. The maintainer's pull request #14 adds a synthesis checkpoint in response.
2. **Data on shared dependencies.** From round 132 through round 295 the search recorded 168 reviewed batches and 18 shared dependencies between routes. 14 were found before dispatch. The 4 misses each came from a dependency that was not declared on both routes.
3. **A `needs:` field (pull request #15, open).** Each active route declares the open statements it rests on, and the checker groups the routes that rest on the same one.

{span .paley-sources}`[Issue #13](https://github.com/human-ai-mathematics/conjecture-search-template/issues/13) · [Pull request #14](https://github.com/human-ai-mathematics/conjecture-search-template/pull/14) · [Pull request #15](https://github.com/human-ai-mathematics/conjecture-search-template/pull/15)`

(side-lessons)=
## Lessons

- **A negative control is the strongest filter.** The estimates needed for primes fail on square-order fields because of the subfield. An input that holds over every finite field cannot supply them. Asking that one question removed most candidate inputs before any proof was drafted.
- **Reviewed rounds can still fail to converge.** In rounds 302 to 309 every step was independently reviewed, yet 37 route assessments removed no obligation. The [convergence rules](./campaign.md#decisions) now require one decidable question per round, controls first, one open draft, an audit before the next round, and a decision by the user after a run of diagnostics.
- **A pause must be state, not prose.** A pause given in conversation was lost across coordinator handoffs. It is now a file that the tools check.
