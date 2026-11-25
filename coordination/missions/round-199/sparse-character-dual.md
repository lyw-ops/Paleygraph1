# Proposed research mission: sparse-character-dual

Coordinator record: coordination/round-198.json
Record SHA-256: 3c4791402d613b3a738705c97ce6d53fc05fec6a5c057c6da6847eb34cf2a5ef
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For fixed m>=1 (count distinct characters including any constant), optimize the minus-feasible row f=delta_1 + q^(-1/2) 1_{D_-} w on Q, where w is real inversion-even and has multiplicative Fourier support at most m. Coefficients and character locations can be chosen after seeing each field. What is the leading prime-order bound on theta_+ from n/max sum f in this family? Does any fixed m improve the R198 leading constant? Locate a precise obstruction or a certified uniform improvement. If the family fails, state the resulting necessary complexity of any witnesses beating the constant by a fixed factor.

## Why this call is worth making
R195 and Kunisky/R198 give the one-weight benchmark. The opposite-point and triangle weights in research/fourier.md and research/parallel-witness-6.md, and fixed graph shapes in research/parallel-graph-shapes-23.md, are prior art; use their inputs but check whether any of them already treats arbitrary moving sparse Fourier supports. Katz, Gauss sums, Kloosterman sums, and monodromy groups, Thm 9.5 concerns fixed tuple length with varying shifts. Check exact hypotheses on actual lifts. A uniform complexity barrier would eliminate many new restricted-certificate searches at once.

## Current proof obligation
For p=1 mod 4 prime, obtain theta_+ <= (1+o(1))sqrt(n). Even limsup theta_+/sqrt(p)<1 remains open. General two-anchor tests retaining full PSD have no verdict here.

## Scope
Primes p=1 mod 4 going to infinity, n=(p-1)/2. Include real coefficients of either sign, arbitrarily large a priori; handle colliding shifts, order-two characters, exceptional Fourier modes, diagonal and mass. Enforce every Fourier constraint when constructing witnesses. Do not infer joint endpoint support from individual spectral laws. Mark exact, cited and floating results. Check small primes, squares r^2 for r=1 and 3 mod 4 and one odd extension such as 5^3; scope each asymptotic claim separately. Do not extend a fixed-m proof to growing m without a new uniform estimate. Do not assume sparse optimality for full theta. If exact archive duplication, a sharp no-gain argument, or a circular implication is found, stop the construction and give its provenance. No new hierarchy or unbounded computation.

## How the result changes the next decision
- If supported: If the best bound is uniformly below sqrt(p) by a fixed fraction, verify both positivity and all-prime coverage and record the weaker upper-side milestone for independent audit. Quantify its distance from sqrt(n).
- If refuted: If every fixed m attains only the constant-row leading coefficient, retire the entire specified family. Deduce any resulting necessary divergence of support for improving duals, stating the quantifiers on representations and the exact sense in which (U) implies it.
- If inconclusive: State the exact missing inequality or shift coincidence, any subfamily actually settled and whether the result is already in the archive. Keep both prime targets open and avoid promoting a finite fit.

## Read these sources

- research/round-197-acceptance.json (SHA-256 84ac69604f9e8b4492984b5e1b301b75d3f591142bbbe6dcbb19c7c2331915c8)
- research/round-198-acceptance.json (SHA-256 08312628b6bed2388ded07a34536ff010e5c7a01dadc7c5e2be6d688e7be8602)
- research/native-claude-weighted-hp-feasibility-195.md (SHA-256 f838a5e41bd07fd77d3d4a0f12462afebcce08037f6abcba9017adfe50ed1bd7)
- research/native-claude-audit-198.md (SHA-256 faf6e652414ccbc5afd08f17666f1338f2dff258087db9e05d4498d68281d855)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

