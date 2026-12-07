# Proposed research mission: mark-minus-mean-318

Coordinator record: coordination/round-317.json
Record SHA-256: 30f04efcd14fa0e9232c13c5bdf27ae0cb481bf0cb86687a8e088317676146e8
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On every genuine ordinary prime p=1 mod 4, for the actual fixed terminal negative mask D_b, is [sum_{t<b}(a_t alpha_t - r_t beta_t - Q_t)]_+ = o(sqrt(T))? Before writing a proof, compute the signed cumulative sum, its two large cancelling pieces and their difference over time on the four controls and on more primes if useful, and identify the prime-field structure that makes the difference small. You may replace the question with one better-placed single statement on the same term if you say why. Finish with a proof, a concrete reason it fails (for example a critical positive prime subsequence), or the strongest proved partial estimate with its first unpaid signed term.

## Why this call is worth making
The R317 audit showed that the remaining joint question is equivalent to R314 (10) on primes and that the marked-minus-mean difference carries nearly all of the observed prime residual. Its raw size stays near 3.4 while T grows from 18 to 81, which is compatible with an O(1) or slowly growing bound, and it is large on squares in both orientations, so a prime-field argument is expected.

## Current proof obligation
Prove [sum_{t<b}(a_t alpha_t - r_t beta_t - Q_t)]_+ = o(sqrt(T)) on genuine ordinary primes for the actual fixed terminal mask, or find a critical positive prime subsequence.

## Scope
All genuine p=1 mod 4 with n=(p-1)/2, T=ceil(n^(1/3)), b=4T, ordinary symmetric convolution K with marked column k=Ke_0, J=11*/n, and actual x_0=0, x_(t+1)=(x_t+K Phi(x_t))/2 with unit soft mark and zero bulk floor. D=D_b is the fixed projection onto the actual off-root sites with x_b<0. a_t=phi_t(0), r_t=x_t(0), alpha_t=<k,D x_t>, beta_t=<k,D phi_t>, Q_t=<J phi_t, D phi_t>, exactly as in research/gpt-prime-signed-negative-work-314.md (7)-(10). Keep the sum signed over t<b at the same horizon with the actual terminal mask. Squares in both orientations and reversed primes are controls for retirement only; this term appears to separate by primality, so a proof should use a prime-field input and say where it fails on q=r^2. Exact proofs, conditional estimates and binary64 evidence keep distinct scopes. Output: exactly one report research/gpt-mark-minus-mean-318.md in English, plus at most one script research/paley-318-mark-minus-mean-check.py with saved output research/paley-318-mark-minus-mean-check.jsonl. Do not edit any other file.

## How the result changes the next decision
- If supported: The leading-mark and mean contribution to R314 (10) is paid; the remaining obligation becomes the positive part of the high-degree bulk remainder [B_b(D_b minus L)]_+ alone.
- If refuted: A critical positive prime subsequence shows the R314 criterion needs a compensating negative bulk contribution; the separate mark-minus-mean route is retired with that reason.
- If inconclusive: Record the strongest proved estimate for the marked-minus-mean sum with full quantifiers and its first unpaid signed term.

## Read these sources

- research/round-316-acceptance.json (SHA-256 afb9d7cd12cf3991aed22ce499987c169fd119f3d1c44e4706e187cd5c14d29c)
- research/round-317-acceptance.json (SHA-256 88f9535dbdd3b604ca05b892f7c6a26a8de0a1fdbf14593826e393d006be0f81)
- research/gpt-bulk-commutator-317.md (SHA-256 361d12116aee3346733dd066aabae71d263bf052bad4f286e0df0007246c4a4b)
- research/gpt-genuine-square-critical-comb-margin-312.md (SHA-256 9648be5d8615d3a8d3ee49ab605c98902d527317a07e47b9fba0369f64d22bbb)
- research/gpt-independent-audit-bulk-commutator-317.md (SHA-256 08b5da29211d305c82a57ca0e310d8f52f71d7699348bf29e4a4bc64009b4298)
- research/gpt-independent-audit-prime-signed-negative-work-314.md (SHA-256 22731df107630f64883ebaea2fd6204eafbba62053799c5ade421e49944c4d01)
- research/gpt-prime-signed-negative-work-314.md (SHA-256 1ad331e77119ada64541d59ae26bdc225bc4376711478d5ca54471834fd58c56)
- research/gpt-review-direct-optimizer-energy-308.md (SHA-256 333fcba253fcd6bc4837c0df623aa3ab21f7edbedff0fdf1617cf7ff381a009f)
- research/gpt-signed-high-component-crossings-287.md (SHA-256 1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4)
- research/paley-314-prime-signed-work-check.py (SHA-256 5a46816487ced0fee579e4e5ccf7bbc5c989ec1f1ac89753c6933349ad28b9e6)
- research/paley-314-prime-signed-work-check.jsonl (SHA-256 c729044a3af4aae9dcd93dd572e4670e38b719eccc6662f2aa4628e557f7e8c4)
- research/paley-317-bulk-commutator-check.jsonl (SHA-256 9bb6c22db133e97ba76daf944daedb32d2799daa6762bdf16713f41332cab08a)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

