# Proposed research mission: receiverwise-mixed-marks

Coordinator record: coordination/round-258.json
Record SHA-256: 4b821ed8b41dbc544e80a50ba4706e2817570838af726006f7c8de632d5f077f
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can receiverwise mixing pay or exploit the actual input variation and signed exterior, retaining the full original debit in cand:delayed-window-negative-tail?

## Why this call is worth making
R255 chooses one sign for the whole receiver per time block and R258 leaves matched propagated terms. The current candidate removes the complete matching inside for each inversion atom by exact convex cancellation and introduces an explicit signed temporal input term.

## Current proof obligation
cand:delayed-window-negative-tail. Fix η>0, through primes p≡1 mod 4 put n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a, x_i=(-√n z_b⁰(i))₊ and C_i=|√n z_a⁰(i)|+Σ_{a<t<b}√n A_{+,t}^{1/T}(i). Prove Σ_{i≠0}(x_i−C_i−ηd)₊²=o(n^(7/6)), equivalently the original squared tail o(√n) or the fully charged [−B₀−D−C_v−Z]₊=o(T^(1/4)). E_b comparable to √T and growing E_b/√T up to E_b≤8T both remain.

## Scope
Every fixed η>0 through primes p≡1 mod 4, n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a, I={a+1,…,b−1}. Original zero starts, warm floors, true same-threshold receiver v, complete charged prefix, threshold and occupation, all allowed E_b≤8T. Include empty, singleton or mirror atoms, small, critical and higher energies. Keep the exterior even and reject a claim of actual schedule gain from freedom alone. Ordered Jacobi is outside the call.

## How the result changes the next decision
- If supported: Record any verified improvement for the actual signed and fully charged prime comparison with its energy scope and exact retained variation terms.
- If refuted: Record an exact path obstruction with its scope, keeping analogues distinct from actual prime trajectories.
- If inconclusive: Retain verified identities and diagnostic results, and state the exact unpaid signed comparison and high-energy branch.

## Read these sources

- research/round-257-acceptance.json (SHA-256 d99557c8677cf862561f9d7cf1fdd19b66c5539890adfb8eba597bad007cfa96)
- research/round-258-acceptance.json (SHA-256 2a9b2490dcbfaa6d5c64efbf493360e441c9a586a94417c39ba1a0c9b1ffbe11)
- research/gpt-independent-audit-255.md (SHA-256 ef3d19bc5e28d55cfb8aa427ab5d8f5f6b137f61babfe815e7f11ce6b2804e98)
- research/gpt-independent-audit-257.md (SHA-256 6489c888cdf9f05dd97a7e8fb6bfe743e97ba12f639452ee5db45e0a70a23428)
- research/gpt-independent-audit-258.md (SHA-256 0323bbb8616e3f9edff007d17695f947accad5223c881b138d48480c732a7222)
- research/gpt-random-piece-column-return-258.md (SHA-256 430e13bfad97b772388af41a05bb25ac5c7eb4a33ec1f19f225c5d295c6b1a21)
- research/paley-258-random-piece-column-return-replay.py (SHA-256 912aa10a98e54b85501834d34df26d4756af4fd2800e0b06ef921e7ebbe7c233)
- research/gpt-isolated-audit-220.md (SHA-256 467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

