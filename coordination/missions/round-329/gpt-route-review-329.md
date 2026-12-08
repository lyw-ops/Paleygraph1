# Proposed research mission: gpt-route-review-329

Coordinator record: coordination/round-328.json
Record SHA-256: b8071409797ec443e619bfd7f367dbf7b95a7217e31aefa37a915ad37dbb3647
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Is the R328 pause verdict right, or is there one decidable next question on either open line (L1, the delayed credited first tail and R287 (7); L2, the static Fourier LP route through the unrestricted strip dispersion estimate) that passes the convergence-rule filters and that the Claude selector and auditor missed or wrongly rejected? Confirm the pause, or rank at most two candidates.

## Why this call is worth making
Route choice is normally delegated to GPT. R328 was decided by Claude agents only because the GPT quota was exhausted; the user now has OpenAI API access and asked for a GPT review before anything else.

## Current proof obligation
M1 for general perfect matchings; RNC; U(c); the unrestricted dispersion estimate (both halves); limsup theta_+/sqrt(p) < 1; the credited first tail; R287 (7). Optional record work, not a research round: check Katz's bound via Xi, Xi Theorem 1.1 and Mit'kin's bound at source to make X2 unconditional on R20's citations.

## Scope
Review only; no proof draft. Single-shot GPT Astra call through the OpenAI Responses API with the R328 report and audit, the R327 audit judgment, the convergence rules and the checkpoints R315 to R328 inlined in the prompt (the model cannot read the repository). Filters as in R328. Output: research/gpt-route-review-329.md, the model's answer saved verbatim by the coordinator with a provenance header.

## How the result changes the next decision
- If supported: A named candidate goes to an independent audit; only if the audit agrees does it become the R330 assignment.
- If refuted: The pause is confirmed by GPT as well; rounds 330 to 335 stay unused for the user's decision.
- If inconclusive: The partial view is recorded for the user's decision.

## Read these sources

- research/round-327-acceptance.json (SHA-256 eb270e91a66976caa6370de12dca83eaec83c67855c7fa0b10b6ed50b020b4fa)
- research/round-328-acceptance.json (SHA-256 54c7abfa5d6704b2816b3fd1349726f99ae297aea30ecbefea61b896cf029277)
- research/claude-route-select-328.md (SHA-256 f88c6175268c4e27cfb0ad31d976adebde15fc456be66c52d06d7355a1e39032)
- research/claude-independent-audit-route-select-328.md (SHA-256 1f0d4e4941ab0598d7abc42c00d95811bd6bfe7765861920f2ad803614cfdf53)
- research/claude-independent-audit-matching-near-clique-327.md (SHA-256 00efbf6f0cdd589857fd7ecd4a0ea80519131d7a6f30a62f0c158e0493998a58)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

