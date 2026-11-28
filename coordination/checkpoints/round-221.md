# R221 research checkpoint

Round 221 tested only the direct static estimate \(S^-\), recorded as cand:static-signed-defect. This is a local research checkpoint. Round 220 remains the latest acceptance.

## What we learned

- Rechecked the equivalence between \(S^-\) and divergence of the fixed-mean defect on both signs at every fixed positive offset. This uses the actual uncapped endpoints at primes \(p\equiv1\pmod4\).
- On any bounded-defect subsequence the actual thresholded primal and dual weights force a signed Paley interaction of order at least \(n^{-1/6}\) on two disjoint even supports of size \(O(n^{5/6})\). The lower bound survives deleting relations of maximum row and column degree \(o(n^{1/3})\).
- Size, amplitude and disjointness bounds alone permit an interaction of order at least \(n^{-1/12}\) on the genuine prime multiplier. This obstruction concerns the generic signed estimate. The exact contact has additional sector and translated-overlap constraints.

## What resists

The remaining issue in this attempt is a strict saving at \(n^{-1/6}\) for the genuine signed interaction in (2), or a proof ruling out the actual bounded-defect contact by another argument within the same criterion. A subsequence giving bounded defect for a fixed sign and positive offset also remains open.

## Proposed next step

Keep the next proof attempt at the same signed defect and use the actual opposite affine constraint in the estimate. The generic support test is too weak. No additional assignment is recorded.

## Scope of the evidence

The bounds are a coordinator derivation pending independent mathematical review. Four finite floating-point checks cover the translated and sector identities in near-minimizers at primes 997 and 22,769. They do not establish either asymptotic outcome.

[Mission](../missions/round-221/static-signed-defect.md) · [Research note](../../research/codex-static-signed-defect-221.md) · [R220 acceptance](../../research/round-220-acceptance.json)
