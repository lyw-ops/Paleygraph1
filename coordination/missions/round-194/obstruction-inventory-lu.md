# Proposed research mission: obstruction-inventory-lu

Coordinator record: coordination/round-193.json
Record SHA-256: 4be44a2c61047e1b0b3de8c57c3acd7478428cdcf6a422a6416d96870cba7e51
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Is there any accepted record (ledger route rows, or failed_paths_and_open_bounds of the Round 1-193 acceptances) that obstructs a proof of (L) theta_+ >= (1-o(1)) sqrt n, equivalently theta_- <= (1+o(1)) sqrt n, by arguments valid over every finite field? More fully: for each accepted obstruction or method cap, which of (U) theta_+ <= (1+o(1)) sqrt n and (L) does it obstruct, and does it use primality, only non-squareness, or no field hypothesis?

## Why this call is worth making
At square orders theta_+ = r-1 and theta_- = (r+1)/2, so the square control falsifies (U)-type field-general arguments but not (L). The old plan treated both signs inside one contradiction. Whether (L) is open to field-general methods changes which missions are worth dispatching, and the answer is already in the archive.

## Current proof obligation
(A-vertex): a genuinely signed estimate on the layers C^2/p < |F|^2 < a (target depth). (A-slope): X = O(p) or M_sqrt(g) = O(p) logarithm-free behind cand:gp-shifted-energy (sharp form) or cand:gp-sector-constancy. Sigma g^2 >> sqrt p open. (SS*) / (Clean_a) internal and unsourced (status of (V) only). Cold paused. Human review of R187/R188/R190 still open.

## Scope
Read-only audit of the archive; prove nothing new. Sources to sweep beyond the hashed inputs: research/ledger.md (route table and round entries), research/square-order-control.md, research/README.md and the acceptance records it links. Give a table: obstruction, source path, half obstructed ((U), (L), both, neither), field hypothesis used, and whether it is an exact statement, a finite computation or a method cap. Keep each obstruction's own hypotheses and quantifiers; a square-order control is not a counterexample to the prime-order target. Also list any earlier round that already separated the two halves or computed non-square prime-power orders, so the roadmap does not repeat it. Notation as in research/fourier.md: Q the nonzero squares, n = |Q|, s(x) = chi(1-x), theta_+ = theta(complement of H), theta_- = theta(H), theta_+ theta_- = n. This call belongs to Phase 0 of the planning draft coordination/roadmaps/roadmap-v2-2026-11-24.md (an agent plan, not an accepted record; read it for context only). It does not address (A-slope), (A-vertex) or the cold line. The original prime-order target stays open whatever the outcome.

## How the result changes the next decision
- If supported: An accepted field-general obstruction to (L) exists: register it as the control for (L), record that (L) is not easier than (U) for that reason, and do not open a separate field-general (L) mission.
- If refuted: No accepted record obstructs (L) field-generally: open the (L) mission of the roadmap (first an anti-square control search, then a constructive field-general attempt).
- If inconclusive: Record which parts of the archive were not swept and the closest candidate obstruction found.

## Read these sources

- research/round-192-acceptance.json (SHA-256 25a7b70e92e6a4640c3d671af94cedbb1f0445934e55f763b9caa577b0cc1041)
- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/native-claude-ordinary-obligation-map-stocktake-190.md (SHA-256 bced35fcbb697a9bf23e884de3a8c7686a6bf21fc409b6e57bef547f58442c8a)
- research/ordinary-marked-frequency-localization-157.md (SHA-256 ed758de9af41901284daca5c6163bd04d7ff0418f21eb7f16bbea510d96c7fee)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

