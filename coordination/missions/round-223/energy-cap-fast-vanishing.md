# Proposed research mission: energy-cap-fast-vanishing

Coordinator record: coordination/round-222.json
Record SHA-256: 4f8e1c1eebd28dedf5289906ad85d1a0034a5abe733caefa02d5ecccf069247e
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Test E_{p,σ}(d)=O_d(T) at each fixed positive d, equivalently the lower defect scale F_{p,σ}(D)≳_D T^(-1/2) at every fixed positive D. Is there a prime-specific reason the actual optimizing contact cannot have E_d/T→∞, or an eligible prime construction exhibiting the opposite?

## Why this call is worth making
This is weaker than the full energy estimate. It precisely separates the fast-vanishing branch where no R222 high-mode masks survive, without relying on frozen supports.

## Current proof obligation
At primes p≡1 mod 4, n=(p−1)/2, T=ceil(n^(1/3)), for each fixed d>0 and both signs prove F_{p,σ}(d)→∞, where F=√n min ||(v_bulk)_-||² over real even v∈U_{−σ} with v_0=1 and √n mean(v)=r_σ−d/√T at the actual uncapped endpoint. Equivalently E_{p,σ}(d)=o(n^(1/6)) for each fixed d>0. This is S⁻, a sufficient criterion for, not a necessary condition of, the actual first credited tail.

## Scope
cand:static-signed-defect. Eligible primes only, exact uncapped endpoints, counting norm, both signs unless proving a stated one-sign partial result. No second-ordered Jacobi pairing. Cite the corrected R222 audits; distinguish finite evidence, branches and original proof.

## How the result changes the next decision
- If supported: Remove only the faster-vanishing regime, and retain the quantitative hypotheses and the remaining energy scales.
- If refuted: Document the unbounded eligible subsequence and offset; only a true energy lower bound on genuine contacts has the claimed effect.
- If inconclusive: Identify one exact inequality in the E/T→∞ regime that would distinguish the next strategy; reject routes that only cover E comparable to √n or exactly flat caps unless yielding new scoped bounds.

## Shared proof obligations

- `cand:static-signed-defect` — At primes p≡1 mod 4, n=(p−1)/2, T=ceil(n^(1/3)), for each fixed d>0 and both signs prove F_{p,σ}(d)→∞, where F=√n min ||(v_bulk)_-||² over real even v∈U_{−σ} with v_0=1 and √n mean(v)=r_σ−d/√T at the actual uncapped endpoint. Equivalently E_{p,σ}(d)=o(n^(1/6)) for each fixed d>0. This is S⁻, a sufficient criterion for, not a necessary condition of, the actual first credited tail.

## Read these sources

- research/round-221-acceptance.json (SHA-256 42a0895da2333aa8bd3d034f8a4c1f4de01cdb11eafabc31a9352e6ef46f74be)
- research/round-222-acceptance.json (SHA-256 1fcc32e74c310efc96be7b98fa538e9715867939892749ed4c68d318bbc083fa)
- research/native-claude-rooted-prefix-222.md (SHA-256 ca98473648707bcefeb4319122bff5f9268b50132389a24e7d9b201a556b5e76)
- research/gpt-independent-rooted-audit-222.md (SHA-256 c085e5d1efc95bd5cd055f77cfeff63dbf255ddb12d6063a7c9325219e562312)
- research/gpt-mixed-contact-222.md (SHA-256 d2197b0cad3c38b34aee3fb5fa17ae457158c05633d730f6565c02df46779651)
- research/gpt-independent-mixed-audit-222.md (SHA-256 f1d0f260c2ef8fc40c40beaf6c838a372c94160966e34a7db4b5dd93a118d7fb)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

