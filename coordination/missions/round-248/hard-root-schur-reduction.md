# Proposed research mission: hard-root-schur-reduction

Coordinator record: coordination/round-247.json
Record SHA-256: d24ed36e8c3467ea475b8621e7b56b1e51edb5c885359c2902c8afb9454b6764
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can the actual single-width rooted response at the hard endpoint be expressed exactly by a regularized two-by-two Schur scalar with a direct critical-scale first-tail implication?

## Why this call is worth making
At the hard width the bulk diagonal squares to one, so the centered involution defect consists only of the marked coordinate and centered mean. This is stronger information than the operator-norm deficit in the actual soft secant.

## Current proof obligation
Seek a prime-uniform bound on the actual low rooted spectral mass or an equivalent estimate on the single inverse. Test an explicit signed-pencil correction using the true hard endpoint.

## Scope
Actual zero-floor t_*, eligible primes, full E=O(T), actual bulk signs with a consistent convention at zeros. Use real counting norms, z=(1−δ)^2, and the hard endpoint only. Verify constants, exact rank correction, stability at small inner entry, and equivalence to endpoint energy rather than to the credited tail in reverse.

## How the result changes the next decision
- If supported: Give the positive sector compressions, positive marked Schur scalar, and exact quantitative threshold. Track mark, constant, and cross terms so no needed cancellation is hidden.
- If refuted: State precisely which projection, root, or Schur comparison fails and retain any valid formula.
- If inconclusive: Give the strongest exact slice and delimit its relation to the original goal.

## Shared proof obligations

- `cand:hard-root-schur-gap` — At the true hard t_* set q=P e0, D_0=w_0/u_0 and D_i=sgn w_i off root with D_i=±1 at zeros, F=PDP, A=K−δF, v=P D j, V=[sqrt(1−D_0²)q,v], z=(1−δ)^2, and M_z=(A²+zI)+δ²V Vᵀ on the centered space. With S_z=I_2−δ² Vᵀ M_z^−1 V, prove that the actual marked Schur scalar S_11−S_12²/S_22 divided by T^(−1/2) tends to infinity through eligible primes. One call checks transfer and one tests the bound.

## Read these sources

- research/round-246-acceptance.json (SHA-256 791894bcd157ef5ad45a06f03fb971359087f88dff4875b24e373815bb07a3f2)
- research/round-247-acceptance.json (SHA-256 2a640f5b8331b2941baa2973621e56cd07c60838ddbf0f0c7814c7f82e0bbcf1)
- research/gpt-finite-secant-root-reduction-247.md (SHA-256 9fee9888551fb1fc5871c098c4872be357b3dceabcf0684ac4cb214f4a5c487d)
- research/gpt-secant-root-prime-estimate-247.md (SHA-256 4027401858569585203d08053a3354607c7dea2afea723dc40864f5b6bf2f973)
- research/gpt-adaptive-paired-damping-234.md (SHA-256 5dd9c438d30148ab1ea90aac1bf05158df0db3a013d27f3210bb6f0a2f289c67)
- research/gpt-damped-trial-audit-227.md (SHA-256 25edf37817780a67486b1d890fb7dd5a36ee3d3f4278575a81d8135697999517)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

