# Proposed research mission: bulk-commutator-317

Coordinator record: coordination/round-316.json
Record SHA-256: ed4fed61e7f4f8f7db13a216dd78ea9c63d6c465976365b84c826cb3ae9583de
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On every genuine ordinary prime p=1 mod 4, is the positive part of the cumulative bulk cross-boundary commutator sum_{t<b} C_t^bulk for the actual fixed terminal negative mask D_b of R314 (7)-(10) o(sqrt(T))? Before writing a proof, compute the cumulative sum and its earliest separating time on the four control combinations, and identify which structure of the ordinary prime kernel or mask makes it small there and large on reversed squares. You may replace the question with one better-placed single statement on the same route if you say why. Finish with a proof, a concrete reason it fails (for example a critical positive subsequence), or the strongest proved partial estimate with its first unpaid signed term.

## Why this call is worth making
The receiver route of R315 and R316 has stalled: the remaining cap is equivalent to the R315 cap and the reversed squares pass it. The R316 independent auditor recommended this term because it is a single explicit quantity of R314 (10), its kernel and mask can be studied directly, and its saved readings separate the ordinary primes (at most 0.05 sqrt(T)) from the reversed squares (about 1.7-1.9 sqrt(T)).

## Current proof obligation
Prove [sum_{t<b} C_t^bulk]_+ = o(sqrt(T)) on genuine ordinary primes for the actual fixed terminal negative mask, or show a critical positive subsequence. The leading marked difference and exact mean would remain to be estimated together.

## Scope
All genuine p=1 mod 4 with n=(p-1)/2, T=ceil(n^(1/3)), b=4T, ordinary symmetric convolution K and actual x_0=0, x_(t+1)=(x_t+K Phi(x_t))/2 with unit soft mark and zero bulk floor. D=D_b is the fixed projection onto the actual off-root sites with x_b<0. H_t=K phi_t with phi_t=Phi(x_t), and C_t^bulk is the sum over i in D and j' off the mark and outside D of K_{ij'}(H_t(i)phi_t(j')-H_t(j')phi_t(i)), exactly as in research/gpt-prime-signed-negative-work-314.md (7). Keep the sum signed over t<b at the same horizon and the actual terminal mask; do not replace D_b by a moving mask or a running maximum. Genuine squares in both orientations and reversed primes are controls for retirement only. Exact proofs, conditional estimates and binary64 evidence keep distinct scopes. Output: exactly one report research/gpt-bulk-commutator-317.md in English, plus at most one script research/paley-317-bulk-commutator-check.py with saved output research/paley-317-bulk-commutator-check.jsonl. Do not edit any other file.

## How the result changes the next decision
- If supported: The positive bulk contribution to R314 (10) is paid; the remaining obligation becomes the leading marked difference a_t alpha_t - r_t beta_t together with the exact mean Q_t.
- If refuted: A critical positive subsequence shows that the R314 criterion needs a joint cancellation between the bulk commutator and the marked and mean terms; the separate bulk route is retired with that reason.
- If inconclusive: Record the strongest proved estimate for the cumulative bulk commutator with full quantifiers and the first unpaid signed term, and list control retirements.

## Read these sources

- research/round-315-acceptance.json (SHA-256 5e67c22b44a3997c622b9d3e377645098e8b267bb3798e5daa45ee8512251fb0)
- research/round-316-acceptance.json (SHA-256 afb9d7cd12cf3991aed22ce499987c169fd119f3d1c44e4706e187cd5c14d29c)
- research/gpt-independent-audit-prime-signed-negative-work-314.md (SHA-256 22731df107630f64883ebaea2fd6204eafbba62053799c5ade421e49944c4d01)
- research/gpt-independent-audit-route-select-315.md (SHA-256 839cdc8ebb44585535475928192504a450f1ae2e8b47353e94059e98b9a37d4f)
- research/gpt-independent-audit-signed-return-316.md (SHA-256 484820b07327733ff779f1d2c67df03ee51ac644a4b7e33034b2cd179ed25e93)
- research/gpt-prime-signed-negative-work-314.md (SHA-256 1ad331e77119ada64541d59ae26bdc225bc4376711478d5ca54471834fd58c56)
- research/gpt-route-select-315.md (SHA-256 59e8c902d6a0b2e7dea47e81e630664bbd5abeaf67b55a6447b74bce9d1f21f3)
- research/gpt-signed-high-component-crossings-287.md (SHA-256 1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4)
- research/gpt-signed-return-316.md (SHA-256 5f036d5c7e9a1831a4cb451f66907c5691d8aa9bfa28677af3ddcd4fe868ead5)
- research/paley-314-prime-signed-work-check.py (SHA-256 5a46816487ced0fee579e4e5ccf7bbc5c989ec1f1ac89753c6933349ad28b9e6)
- research/paley-314-prime-signed-work-check.jsonl (SHA-256 c729044a3af4aae9dcd93dd572e4670e38b719eccc6662f2aa4628e557f7e8c4)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

