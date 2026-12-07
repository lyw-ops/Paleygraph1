# Proposed research mission: late-positive-increments-319

Coordinator record: coordination/round-318.json
Record SHA-256: 789c5cf646eb7362f668b80ee768a9079b6290224b0587e09b2b8583ee393b1d
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On every genuine ordinary prime p=1 mod 4, with s_t the time-t increment of the mark-minus-mean sum on the actual fixed D_b, does F_p = sum_{c<=t<4T} [s_t]_+^2 tend to 0, with c=floor(T^(2/5))? Finish with a proof, a cofinal prime sequence with F_p >= epsilon > 0, or the strongest proved partial estimate with its first unpaid term. Do not replace this question: it is the single decisive test for whether the R314 (10) line continues.

## Why this call is worth making
The R318 auditor judged the R315 to R318 record non-convergent and named this as the one test worth running before parking the line. Readings: 0.551, 0.345, 0.215 on ordinary primes against 1.827, 1.537, 1.385 on reversed squares, and from t=T onward below 0.000054 on the primes.

## Current proof obligation
An o(sqrt(T)) upper bound for [A_b]_+ on the actual mask, and separately for the high-degree bulk remainder; or N_b=o(sqrt(T)) directly.

## Scope
All genuine p=1 mod 4 with n=(p-1)/2, T=ceil(n^(1/3)), c=floor(T^(2/5)), b=4T, ordinary symmetric convolution K with marked column k=Ke_0, and actual x_0=0, x_(t+1)=(x_t+K Phi(x_t))/2 with unit soft mark and zero bulk floor. D=D_b is the fixed projection onto the actual off-root sites with x_b<0, and s_t is the time-t increment of the R314 mark-minus-mean sum on D_b, a_t alpha_t - r_t beta_t - Q_t, as in research/gpt-mark-minus-mean-318.md and research/gpt-independent-audit-mark-minus-mean-318.md item 7. Squares in both orientations and reversed primes are controls for retirement only. Exact proofs, conditional estimates and binary64 evidence keep distinct scopes. Output: exactly one report research/gpt-late-positive-increments-319.md in English, plus at most one script research/paley-319-late-positive-increments-check.py with saved output research/paley-319-late-positive-increments-check.jsonl. Do not edit any other file.

## How the result changes the next decision
- If supported: With |s_t| << (1+mu_t)mu_t and the cumulative mean bound, the early part is O(c) and the late part is at most sqrt(4T) sqrt(F_p), so [A_b]_+=o(sqrt(T)): the mark-minus-mean mission is proved and R314 (10) reduces to the high-degree bulk remainder alone.
- If refuted: The positive-time-square approach is retired; the signed mark-minus-mean estimate, R314 (10) and the cold energy stay open, and the coordinator recommends parking the R314 (10) line.
- If inconclusive: Treated as a reason to park the R314 (10) line, per the auditor.

## Read these sources

- research/round-317-acceptance.json (SHA-256 88f9535dbdd3b604ca05b892f7c6a26a8de0a1fdbf14593826e393d006be0f81)
- research/round-318-acceptance.json (SHA-256 1968049e92321d4ea5dcc131f02671146284a25cc6d5521cfdc84ca757a93832)
- research/gpt-bulk-commutator-317.md (SHA-256 361d12116aee3346733dd066aabae71d263bf052bad4f286e0df0007246c4a4b)
- research/gpt-independent-audit-bulk-commutator-317.md (SHA-256 08b5da29211d305c82a57ca0e310d8f52f71d7699348bf29e4a4bc64009b4298)
- research/gpt-independent-audit-mark-minus-mean-318.md (SHA-256 d2e289f3538724cb2987bf76b1701790adc0f1202bb2f45bad59f81bc14eee99)
- research/gpt-independent-audit-prime-signed-negative-work-314.md (SHA-256 22731df107630f64883ebaea2fd6204eafbba62053799c5ade421e49944c4d01)
- research/gpt-mark-minus-mean-318.md (SHA-256 7340feabe8d2bb16c04a4e40fcd573d8fa4c33fc44104c77ce187be5109c2c3d)
- research/gpt-prime-signed-negative-work-314.md (SHA-256 1ad331e77119ada64541d59ae26bdc225bc4376711478d5ca54471834fd58c56)
- research/gpt-signed-high-component-crossings-287.md (SHA-256 1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4)
- research/paley-318-mark-minus-mean-check.py (SHA-256 c1bc291ba805a1c8b3d75c39b865e93b86ef5f737015367e7b91b19473bbd702)
- research/paley-318-mark-minus-mean-check.jsonl (SHA-256 22218ff470a011fbf0b935d64dc38b5f5194ec8c8dabf3bc582a7282029c8fc8)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

