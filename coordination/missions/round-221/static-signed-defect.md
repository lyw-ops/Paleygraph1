# Proposed research mission: static-signed-defect

Coordinator record: coordination/round-220.json
Record SHA-256: 03cf32309a422466980c937f4973d49ba4635d3330ee7974563ced095b2540c8
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove divergence of the fixed-mean defect for both signs at every fixed d>0, or exhibit a sign, a fixed d>0 and an explicit unbounded sequence of eligible primes on which the defect stays bounded.

## Why this call is worth making
R220 already connects S⁻ to the first delayed-window tail. This tests the weaker static minimum directly at the actual endpoints.

## Current proof obligation
For all primes p≡1 mod 4 tending to infinity, n=(p−1)/2 and T=⌈n^(1/3)⌉, prove E_p(8T)=o(n^(1/6)). The signed-defect formulation asks that for each fixed d>0 and each sign σ, F_{p,σ}(d)=√n inf ||(v_bulk)_-||² tends to infinity. The infimum is over real even v in U_{−σ} with v_0=1 and √n mean(v)=r_σ−d/√T, using the actual uncapped endpoint r_σ=ϑ_σ/√n and counting norms.

## Scope
cand:static-signed-defect. Preserve the actual uncapped endpoints, both signs and the p≡1 mod 4 prime restriction. Keep all work inside this criterion. Read and independently rederive the fixed-mean and contact formulas in the locally saved brief.

## How the result changes the next decision
- If supported: Verify the static proof and pass it through the audited S⁻ reduction before changing the status of the first tail.
- If refuted: Record the prime subsequence, sign, offset and bounded defect proof. Retire S⁻ as a proof route on this subsequence.
- If inconclusive: Identify the precise estimate and the strongest justified progress. Leave S⁻ and the credited tail open.

## Read these sources

- research/round-219-acceptance.json (SHA-256 9c1975e6a2d595758649e838d6c6ae91ac4ae9b356f2560a0b39768fea65ca5b)
- research/round-220-acceptance.json (SHA-256 fe48291c8c7115817be1f903f7f93de5cab78e48eedf477a721970c38f58de9a)
- research/gpt-isolated-audit-220.md (SHA-256 467288ad2864cb4c2e1dfe5763890b53417d63aea6e79da0d6a4875d697b9e58)
- research/native-claude-optimal-pair-spread-220.md (SHA-256 9c938d9fd031ec1a90a62df6c066560d94a08f69fba4d7350ced938c079a9437)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

