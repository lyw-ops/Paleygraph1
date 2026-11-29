# Proposed research mission: credited-terminal-adjoint

Coordinator record: coordination/round-252.json
Record SHA-256: c776ec8cdd4bc78d29f9ac5b93c44e6a7da06953aff0db12ce45d68e85d5040d
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On the original delayed window, can the actual positive-floor occupation appearing in D2 be paired with the zero-floor adjoint expansion of R218 to bound the signed credited terminal defect at o(n^(1/4)) in counting norm? For every fixed η>0 use the actual unit witness v proportional to (x−C−ηd)_+ off the root, with v=0 when the hinge vanishes. The target is −⟨y_b^0,v⟩/d−⟨C/d+η1,v⟩=o(n^(1/4)). Seek a cancellation using the full Paley operator that compares the adjoint contribution with the genuine positive occupation on the same receiver before taking absolute values.

## Why this call is worth making
R252 reduces susceptibility to a scalar at equivalent strength and yields no prime-uniform gain. D2 keeps the actual credit and is equivalent to the first ordered estimate. R218 removed the coarse input and a limited number of large terms but its signed fine terms retain the full cost. A pairing between those signed terms and the actual occupation would address that cost directly.

## Current proof obligation
cand:delayed-window-negative-tail remains open for every fixed η>0 as p≡1 (mod 4) runs over primes. With n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a and positive floor 1/T, R220 D2 requires Σ_{i≠0}(x_i−C_i−ηd)_+²=o(n^(7/6)), where x_i=(-y_b^0(i))_+, y_t^0=√n z_t^0 is the true zero-floor trajectory, and C_i=|y_a^0(i)|+Σ_{a<t<b}√n A_{+,t}^{1/T}(i) is the original credit. This is equivalent to the o(√n) tail in the original scaled spectrum.

## Scope
Use p≡1 (mod 4) prime, n=(p−1)/2, T=ceil(n^(1/3)), a=floor(√T), b=4T, d=b−a, floor 1/T for the original occupation, and zero floor only for the D2 endpoint fields. Keep the endpoint debit, each actual sign, and every fixed η>0. Check correspondence with R218 equations (A), (B) and (J). Identify a new prime-specific cancellation handle at the required scale or a precise obstruction that distinguishes the full-credit argument from the unsigned or field-general one. Apply any claimed mechanism to the R218 opposite-square and coherent Walsh controls within their stated scope. Do not open the ordered nonzero-frequency Jacobi pairing.

## How the result changes the next decision
- If supported: Audit that all error terms are o(n^(1/4)) at the same normalization and that the comparison applies to the actual receiver without an additional energy premise. A proved uniform result would settle the first credited tail.
- If refuted: Record exactly which cancellation fails and what source or receiver dependence is responsible. Preserve the full credited hinge and the R250 actual spectral criterion as a backup.
- If inconclusive: Preserve the current proof obligations. A regrouping of the signed sum or a finite computation will not count as progress on the uniform bound.

## Read these sources

- research/round-251-acceptance.json (SHA-256 6ed77b87cfcb1e8654f8b88041592768f32d4c4b89a9c439d1cd2ff4cf02351e)
- research/round-252-acceptance.json (SHA-256 8edb030f6c1aa96b1b338beebb4d4f6e9ca4647e80bcaf696dcb2ed2c14ee54a)
- research/gpt-isolated-audit-220.md (SHA-256 467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58)
- research/gpt-damped-trial-audit-227.md (SHA-256 25edf37817780a67486b1d890fb7dd5a36ee3d3f4278575a81d8135697999517)
- research/gpt-delayed-window-tail-prime-input-218.md (SHA-256 8fd3dc4f07133500faa46fe5d5d647ee0ebef6131ab8cd169f98a597b94d833f)
- research/round-218-acceptance.json (SHA-256 0905ac9f2e6952939a6d2896e39b4bc49f3b17c3b687061ea4001ab4d5863561)
- coordination/roadmaps/delayed-window-signed-sector-obstruction.md (SHA-256 6fa69b86d6545d2514657436808c603e1f35a8ea604cba4fb0fd922a4d3cd366)
- research/gpt-uniform-mean-forcing-transfer-252.md (SHA-256 b807d2de900b13cf130829ac8f841e3e6c9c778a6c6d82030e1239c7796c62c0)
- research/gpt-independent-audit-252.md (SHA-256 62cc2632695d254410ccc0275091b1757af9c224ad080b39efa14692532a0e10)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

