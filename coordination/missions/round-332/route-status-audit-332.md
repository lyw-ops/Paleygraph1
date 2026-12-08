# Proposed research mission: route-status-audit-332

Coordinator record: coordination/round-331.json
Record SHA-256: adf8f431488cf8e4cf3319501cf6d0aca7e604e036661dcb12567e444f5ac836
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For every route recorded in the research ledger and its linked notes, is it (A) refuted (a counterexample, or a proved cap on what it can give), (B) barred for a stated method class by a proved barrier, or (C) open and paused for lack of a method or input, and what is the evidence (round, file, result) and, for (C), the missing input?

## Why this call is worth making
R328 to R331 confirmed the pause but judged only whether a next decidable step exists, not whether routes are dead. The user asked whether the old routes can be confirmed dead and requested a full-ledger audit after R331.

## Current proof obligation
M1 for general perfect matchings; RNC; U(c); the unrestricted dispersion estimate; limsup theta_+/sqrt(p) < 1; the credited first tail; R287 (7). Also: no systematic classification exists of which recorded routes are refuted, method-barred, or merely paused.

## Scope
Record audit; no new proofs beyond checking that a cited barrier says what the record claims. Worker: Claude Fable reading the ledger, checkpoints, acceptance records and linked notes; output research/claude-route-status-audit-332.md, a table of routes with class, evidence and missing input, plus a short list of the proved barriers that filter future proposals. An independent Opus audit spot-checks the classification.

## How the result changes the next decision
- If supported: The table becomes the filter for future route proposals.
- If refuted: Where the record does not settle a route's status, it is listed as unclassified with the reason.
- If inconclusive: The partial table is recorded with its unclassified rows.

## Read these sources

- research/round-330-acceptance.json (SHA-256 ab159ac3197479605770ecee13bb94d4f66bbc10c8f2e698d59e526845d138c1)
- research/round-331-acceptance.json (SHA-256 4e075f5b60d658a36d042e01ed6beabffafe30d5026662ffee9bc7169ed807b6)
- research/gpt-five-routes-331.md (SHA-256 2897d75ac4ffccffe9ce86db10b3200424fc4b795eba52570056b022e180f768)
- research/claude-independent-audit-five-routes-331.md (SHA-256 4287e8eed787e02ce9a22e577927e3c0a5a22defa2a20b0d404d8644fabc9b80)
- research/claude-independent-audit-new-route-330.md (SHA-256 29255852601cfa910edb7fd696746f075a2f967360d06b8ce75f483f8812e4c6)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

