# Proposed research mission: mixed-contact

Coordinator record: coordination/round-221.json
Record SHA-256: d7c1e194d858ce7d368bbd75d68e4ba174051869c5dd61b6a1e5c5d5876a5bb1
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Audit the two-offset clipped mixed-contact integral and try to obtain its o(√T) bound (or a genuine prime obstruction) using the actual affine rows, one fixed receiver, and the exact opposite endpoint where useful.

## Why this call is worth making
This offers a signed convolution route without tracking support intervals and does not rely on small root-gap approximations. Compare with the existing mask/exterior sample bounds rather than repeating a generic cancellation attempt.

## Current proof obligation
For each fixed d>0 and both σ, F_{p,σ}(d)=√n min ||(v_bulk)_-||²→∞ as p≡1 mod 4 tends to infinity through primes. Here n=(p−1)/2, T=ceil(n^(1/3)), v is real and even in U_{−σ}, v_0=1, √n mean(v)=r_σ−d/√T, r_σ is the actual uncapped endpoint, and the norm counts coordinates. Equivalently S⁻: E_p(8T)=o(n^(1/6)); sufficient for, not asserted necessary for, the actual credited tail.

## Scope
cand:static-signed-defect. Preserve both signs, actual endpoints, fixed positive offsets and the prime restriction. Include the branch where all inner defects tend to zero; finite diagnostics and square controls are not prime asymptotics. Do not work on nonzero-frequency Jacobi pairing.

## How the result changes the next decision
- If supported: Check the weighted integral and its scale for both signs, audit separately, then transfer to S⁻.
- If refuted: Separate a failed bound or relaxation from a real bounded-defect prime subsequence.
- If inconclusive: Give the strongest justified scale or explicit obstruction and specify what genuinely new prime input would decide it.

## Shared proof obligations

- `cand:static-signed-defect` — For each fixed d>0 and both σ, F_{p,σ}(d)=√n min ||(v_bulk)_-||²→∞ as p≡1 mod 4 tends to infinity through primes. Here n=(p−1)/2, T=ceil(n^(1/3)), v is real and even in U_{−σ}, v_0=1, √n mean(v)=r_σ−d/√T, r_σ is the actual uncapped endpoint, and the norm counts coordinates. Equivalently S⁻: E_p(8T)=o(n^(1/6)); sufficient for, not asserted necessary for, the actual credited tail.

## Read these sources

- research/round-220-acceptance.json (SHA-256 fe48291c8c7115817be1f903f7f93de5cab78e48eedf477a721970c38f58de9a)
- research/round-221-acceptance.json (SHA-256 42a0895da2333aa8bd3d034f8a4c1f4de01cdb11eafabc31a9352e6ef46f74be)
- research/codex-static-signed-defect-221.md (SHA-256 7ca8968d4388baedfbdb1d65cfc02c09bad0fb6e45f6c930f0eb2ab6f0779a31)
- research/gpt-independent-audit-221.md (SHA-256 27893119979778aa9ba8189ae6ec208f74a6d632354fb21d75609b4db6c81b95)
- research/codex-static-contact-interaction-221.md (SHA-256 91deb2f5198c25f73f2ac5283d909f76af822f5f4f5aa1626366b8c5a0394c9d)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

