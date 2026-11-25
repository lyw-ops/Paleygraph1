# Proposed research mission: l-criteria-field-test

Coordinator record: coordination/round-194.json
Record SHA-256: 0b78342184afedf9f6317d8c3b05ca779f9ba257121832a7de43e8ec4390bac9
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For the (L)-side sufficient criteria already in the archive (inventory rows E1, E9, E13, E15: bounded ||A_-(tau)||_2 at fixed tau from research/signed-drift.md, the drift d_-(T), and c_-(t,M,q) -> 0 from research/projected-cap-completion-108.md), with definitions exactly as in the cited notes, compute each quantity for the minus sign at squares q = r^2 with r = 1 mod 4 and with r = 3 mod 4 separately, at non-square prime powers, and at primes of matched size, for three values of the parameter (tau, or t and M). Does any criterion fail to hold at squares, where (L) is true?

## Why this call is worth making
The inventory found that no (L)-side criterion was ever evaluated at a square or at a non-square prime power, and its Remark 1 shows one (L)-side reduction failing at squares with r = 1 mod 4 although (L) holds there. A criterion that fails where its conclusion is true is stronger than its conclusion and cannot be a field-general route; this is the cheapest test of the roadmap's '(L) alone' line.

## Current proof obligation
No proof of (L) in any class and no evidence that (L) is easier than (U). The existing (L)-side sufficient criteria (inventory rows E1, E9, E13, E15: bounded ||A_-(tau)||_2 at fixed tau, the drift d_-(T), c_-(t,M,q) -> 0) have never been evaluated at squares or at non-square prime powers for the minus sign.

## Scope
Computation on existing criteria only; no new criterion and no proof. Finite evidence. For each criterion state the exact definition used and the note and section it comes from; if a criterion is not computable as stated, say so and stop on that criterion. Use at least four squares in each residue class of r, at least six non-square prime powers (taking fields from research/paley-194-nsuniv-field.py) and matched primes. Report each criterion separately as holds, fails or unclear in each of the four classes, with the numbers. The archive has d_- only at 43^2 and 389^2; reproduce one of these as a pipeline check.

## How the result changes the next decision
- If supported: If some criterion fails at squares (in either residue class): record it as not field-general, that is, usable only with an input that excludes squares, and remove it from the candidates for a field-general (L).
- If refuted: If a criterion holds in all four classes on the tested range: it becomes the candidate statement for a later (L)-only call, to be stated with its exact hypotheses and tested at larger orders first.
- If inconclusive: If the quantities are not computable at useful sizes or the behaviour depends on the parameter in an unclear way: record the tables as finite evidence and leave the (L)-only line without a candidate.

## Read these sources

- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/round-194-acceptance.json (SHA-256 7a5cc1e05eb99e621c5ce039e2e787fa91429ae0ea5973bcb740cc607c87c24d)
- research/native-claude-obstruction-inventory-lu-194.md (SHA-256 3728911c3863ec97a59fbdaca9b13dc6df3e1c72b73e945618e487622405c2c0)
- research/native-claude-audit-194.md (SHA-256 08ca20a7ea72dfaf4c3a357e5bb39678cf1dc0db1947d4431a82cf78fad03fb1)
- research/signed-drift.md (SHA-256 95220ffd9103736ab9ecb53a535e78fc9cf6fb70bf395bb2092555c673fac1b3)
- research/projected-cap-completion-108.md (SHA-256 2032cc02885dc1acea7f2898414c14bc318d722f7e5b15cdfdaac3dd37c3afd5)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/paley-194-nsuniv-field.py (SHA-256 8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7)
- theta.py (SHA-256 95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

