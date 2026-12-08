# Proposed research mission: gpt-new-route-330

Coordinator record: coordination/round-329.json
Record SHA-256: 4dfa39500c5409ca7c258780233c0818d34f529c55d2ba1a4eef6bceeceb5eb3
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Propose the single most promising new route toward theta_+/sqrt(n) -> 1 for the Paley local graph, or toward a recorded intermediate milestone (limsup theta_+/sqrt(p) < 1, or a fixed fraction of R287 (7)), that is not a restatement of an open obligation on record or a retired route, state its first decidable question with full quantifiers, and test it against the convergence-rule filters.

## Why this call is worth making
R328 and R329 found no candidate on the two recorded lines; both name missing prime-specific inputs. The user asked GPT, which normally chooses routes, to propose a new route itself rather than review existing ones.

## Current proof obligation
M1 for general perfect matchings; RNC; U(c); the unrestricted dispersion estimate; limsup theta_+/sqrt(p) < 1; the credited first tail; R287 (7). Missing inputs: for L1, an estimate for the priced product sums at critical energy that survives clipping; for L2, prime cancellation on D_- ruling out low dispersion for diffuse or spiked laws.

## Scope
Route proposal only; no proof draft. Single-shot GPT Astra call through the OpenAI Responses API with hosted web search enabled, and the recorded material (convergence rules, checkpoints R315 to R329, R287, R20, the R315 and R322 route reviews, the literature scan, the R327 and R328 audits and the R329 review) inlined in the prompt. Exactly one route, with its first decidable question, four-control predictions, the named prime-specific step, payoff and refutation meaning, and an honest statement of which filters it meets. Output: research/gpt-new-route-330.md, the model's answer saved verbatim by the coordinator with a provenance header.

## How the result changes the next decision
- If supported: The proposal goes to an independent audit; only if the audit agrees does its first question become the R331 assignment.
- If refuted: If Astra finds no route meeting the filters, the pause stands; rounds 331 to 335 stay unused for the user's decision.
- If inconclusive: A proposal failing some filters is recorded with the failures named, for the user's decision.

## Read these sources

- research/round-328-acceptance.json (SHA-256 54c7abfa5d6704b2816b3fd1349726f99ae297aea30ecbefea61b896cf029277)
- research/round-329-acceptance.json (SHA-256 f76f2ebb3c29bff5c8abfab878a46d4effb405f43ec052ec49ac28a1f8fd22b1)
- research/gpt-route-review-329.md (SHA-256 cd416a0d8ca481916fa498e5d3db4411ab0e66aef105b3d25b8697f721479d07)
- research/claude-route-select-328.md (SHA-256 f88c6175268c4e27cfb0ad31d976adebde15fc456be66c52d06d7355a1e39032)
- research/claude-independent-audit-route-select-328.md (SHA-256 1f0d4e4941ab0598d7abc42c00d95811bd6bfe7765861920f2ad803614cfdf53)
- research/parallel-rectangle-20.md (SHA-256 5a2bab72af7de9f1b9abdae5091172ce1375f93e6a3a7480633ea142a612d333)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

