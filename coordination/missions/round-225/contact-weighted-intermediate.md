# Proposed research mission: contact-weighted-intermediate

Coordinator record: coordination/round-224.json
Record SHA-256: 41593605e9023d22d68974fce6bf78967553c66145acaa6d3f50e4fadee0336e
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Try a cone-specific bound on the intermediate positive pairing (3). Test a decomposition of the true level indicator into height layers or a cutoff approximation weighted by the nonnegative actual contact, using the sector identity for K diag(u_d) K. Does it make a fixed saving or give a rigorous obstruction showing precisely what this approach lacks?

## Why this call is worth making
The arithmetic vertex-cover bound already removes the largest transfers. A new estimate must exploit relation of the mask to a true contact, not rank or random-sampling assumptions for arbitrary masks. The generated layer height range is real in the E=o(√n) branch.

## Current proof obligation
For the R223 actual band A under E_d/T→∞, w=u_d 1_A and H=K_A², bound the sum of H_ij w_i w_j over distinct ordered positive intermediate pairs from (3) by (1−η)E_d for a fixed η>0. An unweighted positive Frobenius bound with a fixed gap below 1 would suffice. The branch E/T→∞ alone is under this test.

## Scope
cand:static-signed-defect; actual even mass-√n contact at a fixed positive offset and the uncapped endpoint, both signs, p≡1 mod 4 prime, n=(p−1)/2, T=ceil(n^(1/3)). Work only on the weak scale E=O(T) excluding E/T→∞. Keep counting units, the actual intermediate positive sign gate and as much of the exact cutoff as needed. Do not launch the ordered Jacobi estimate.

## How the result changes the next decision
- If supported: Audit the saving and close only the weaker fast-vanishing branch, using the corrected sandwich at shifted offsets.
- If refuted: Distinguish a counterexample to an auxiliary cutoff estimate from an actual Paley contact witness or a counterexample to the original static test.
- If inconclusive: Record one exact bound or explicit obstruction, and reassess this route rather than repeatedly repackaging the same pairing.

## Read these sources

- research/round-223-acceptance.json (SHA-256 d0c2e4e246ad44140ec08a0b02c8acfb4c3e3c35468e8e13caacd80e2a31eec3)
- research/round-224-acceptance.json (SHA-256 484c6ed05de92d920ba09a95a334e90401cb6abff6e01ea13043bcd6ca962904)
- research/gpt-masked-two-step-224.md (SHA-256 09153050d9e5f21374a43dc4b557fdc592075177adbb71403fb5d3cb8a29abdb)
- research/gpt-independent-audit-224.md (SHA-256 17fdf2e9fe417bf4f5c29967b4154782a18f75741600f601793915ea228e919e)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

