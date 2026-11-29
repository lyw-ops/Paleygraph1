# Proposed research mission: smoothed-high-sign-drift

Coordinator record: coordination/round-235.json
Record SHA-256: 39545d3a4e7d23162ffee99accd6b416f0aecc55a792edba9a1afd7e952030e5
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can a prime-specific weighted sign or Jacobi moment estimate control the genuine positive-floor width drift at the critical scale after discarding a uniformly small low-amplitude piece? Prove one concrete nontrivial arithmetic estimate, or a precise limitation for the proposed moment test.

## Why this call is worth making
The exact positive-floor weighted log derivative is the signed Fourier energy. On a critical family its large contribution must come from actual activations beyond any o(√T)/√n cutoff, so a signed tail estimate can target the difficult part without treating all bulk modes equally.

## Current proof obligation
Prove the averaged damping budget o(T^−1/2) and the independent true smoothed signed drift o(T^−1/2), at their actual masks and widths. Test the paired signed ridge correction separately from the high-amplitude drift.

## Scope
Eligible primes at the actual damped fixed point, logarithmic widths [t_*−1/8,t_*] and a genuine positive floor in the R233 transfer range. Retain actual signed amplitude weights. Fixed-degree or fixed-depth asymptotics must keep that scope. The ordered Jacobi pairing remains outside the first-tail route.

## How the result changes the next decision
- If supported: Quantify what the estimate proves about the prime-uniform root drift at scale o(T^−1/2).
- If refuted: Show the precise accuracy or shape limitation without treating square control or finite diagnostics as a prime counterexample.
- If inconclusive: Isolate a signed high-amplitude weighted Jacobi estimate that is strictly smaller than the full nonlinear drift problem.

## Read these sources

- research/round-234-acceptance.json (SHA-256 7744acef2b387b715c5f0246c89bd881c7f81fb7e5650ebda83c6408d3e1a4bd)
- research/round-235-acceptance.json (SHA-256 fed6380d6d7883d9726a65ced1d6b70b0b10b069b40797b371ed342ad20c62c6)
- research/gpt-positive-floor-root-drift-233.md (SHA-256 c0aac94298f8c4e963b0c12f414853eea21b6d911b9415216d837a40ad237b39)
- research/gpt-moving-width-mass-growth-232.md (SHA-256 3e08f033cb1fcc205210900e2010822e38ed2e6bd42e1386928b9b0dcd1cd5cf)
- research/gpt-moving-mask-damping-budget-235.md (SHA-256 43269290ba91dfe4a3642804f5cfe0a3bcccd9e33f8e4d146a7be432c459840f)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

