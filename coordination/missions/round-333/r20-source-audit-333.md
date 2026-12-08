# Proposed research mission: r20-source-audit-333

Coordinator record: coordination/round-332.json
Record SHA-256: 5ef6926f7b9f213c78e47d0c85618ef7ee6cbc3e4bfda8fc5f1ca1bbd85996c0
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Are the displays (1) and (3) to (7) of research/parallel-rectangle-20.md correct, with the cited theorems (Katz's hypergeometric bound as stated in Xi, arXiv:1809.04286, Lemma 2.2; Xi's interval discrepancy, Theorem 1.1; Mit'kin's bound as stated in Macourt-Shkredov-Shparlinski, arXiv:1701.06192, Lemma 2.1) read at source and applied within their hypotheses, so that the R328 reading X2 (the subgroup case of M1, b <= (1 - 1/M) sqrt(p) + 5) and the related side claims hold unconditionally?

## Why this call is worth making
R322 and R328 rest on R20, which has no acceptance record; R332 named an R20 source check as the nearest available input, and the user chose it.

## Current proof obligation
M1 for general perfect matchings; RNC; U(c); the unrestricted dispersion estimate; limsup theta_+/sqrt(p) < 1; the credited first tail; R287 (7); the code-gain and free-completion routes. Optional record work: R20 source check and acceptance; review of the growing-depth marked-window draft; repair of the stale ledger sections.

## Scope
Audit only. A fresh Claude Opus subagent checks R20 sections 1 to 3 line by line, reads the three cited theorems at source and checks their hypotheses against each application, and then states exactly which R328 consequences (X1, X2, positive-density coset subsets, Proposition N slice) become audited and unconditional. Output: research/claude-r20-source-audit-333.md, plus at most one checker script and saved output.

## How the result changes the next decision
- If supported: X2 and the side claims are recorded as audited results; the subgroup case of M1 is closed qualitatively.
- If refuted: The failing step is recorded and the consequences that depended on it are marked unsupported.
- If inconclusive: The steps that could not be checked at source are listed.

## Read these sources

- research/round-331-acceptance.json (SHA-256 4e075f5b60d658a36d042e01ed6beabffafe30d5026662ffee9bc7169ed807b6)
- research/round-332-acceptance.json (SHA-256 54dd52c814bdfd7a9c6aa99f9c40cc07ec07ea65ddf011ee1c0f73df9030c3c5)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/claude-independent-audit-route-status-332.md (SHA-256 024b55670fb0cbc66e8c9176cefc71b1fd709bd11163e13f108615721d992afa)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

