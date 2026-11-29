# Proposed research mission: masked-two-step

Coordinator record: coordination/round-223.json
Record SHA-256: b2cd75101d829206d4daa7a1c646b1f02d0daa1bf4afff13e7c5b5dce25d3bcb
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On the actual R223 contact band, analyze the normalized two-step transfer (K_A²)_{ij}=∑_{k∈A}K_{ik}K_{kj} at distinct i,j. Does the signed four-cycle admit a strict upper bound below 1? Try to separate a genuinely restricted arithmetic estimate (such as the contribution of off-diagonal pairs above a multiple of √|A|/n) from anything false for general even sets.

## Why this call is worth making
The diagonal and short affine relations have already been paid. Since |A|³/n²=o(1), an off-diagonal pointwise O(√|A|/n) estimate would suffice but may be unrealistically strong. Bound the exceptional energy or provide a precise obstruction; do not repeat the random comparison.

## Current proof obligation
At eligible primes p≡1 mod 4, n=(p−1)/2, T=ceil(n^(1/3)), actual uncapped endpoints and real even counting rows, the static sufficient criterion still requires E_{p,σ}(d)=o(n^(1/6)) for every fixed d>0 and both signs. R224 only targets the distinct weaker scale E_d=O_d(T). For the actual even band A retained by the R223 truncation when E_d/T→∞, prove a strict upper bound below 1 for the admissible signed four-cycle sum, or a sufficient upper bound on the unnormalized Frobenius mass of off-diagonal entries of (K_A)^2. The diagonal contribution is O(|A|³/n²)=o(1) and already harmless. Any sparse relation deletion must preserve the R223 degree and congruence hypotheses.

## Scope
cand:static-signed-defect. Use the genuine even band, eligible prime kernel, exact endpoint, fixed positive offset and original counting norms. Preserve both signs and do not assert that E=O(T) proves S⁻. No pairing on the second ordered Jacobi estimate.

## How the result changes the next decision
- If supported: Audit and pass the bound through the R223 necessary four-cycle condition, excluding only E_d/T→∞.
- If refuted: Distinguish arbitrary mask counterexamples from actual contact bands. Only an eligible unbounded-prime counterexample for the genuine band refutes the specific test.
- If inconclusive: Return the strongest justified off-diagonal split or obstruction and one precise input for the exceptional-pair mass.

## Read these sources

- research/round-222-acceptance.json (SHA-256 1fcc32e74c310efc96be7b98fa538e9715867939892749ed4c68d318bbc083fa)
- research/round-223-acceptance.json (SHA-256 d0c2e4e246ad44140ec08a0b02c8acfb4c3e3c35468e8e13caacd80e2a31eec3)
- research/gpt-fast-vanishing-energy-223.md (SHA-256 c3c0a9416cd822f255ad2e39fdf66b7b189ea0f62a2c04dd8310ea8a326cc987)
- research/gpt-independent-audit-223.md (SHA-256 fe2643c9f41adf91d896d0c1bf1e1940f336c23e533732c12d038c8792d8dbe4)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

