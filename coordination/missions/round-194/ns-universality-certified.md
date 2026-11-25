# Proposed research mission: ns-universality-certified

Coordinator record: coordination/round-193.json
Record SHA-256: 4be44a2c61047e1b0b3de8c57c3acd7478428cdcf6a422a6416d96870cba7e51
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For every prime power q = p^k with k odd, k >= 3, q = 1 (mod 4) and q <= 8*10^4 (that is 5^3, 13^3, 5^5, 17^3, 29^3, 37^3, 41^3 and 5^7), what are rational-interval enclosures of theta_+ and theta_- for the Paley graph of F_q induced on the nonzero squares, and is theta_+ - sqrt n of the same size as for primes of comparable n (about 0.5 in absolute value in data/theta-certified.csv and data/theta-large.csv), or of order sqrt n as at square orders?

## Why this call is worth making
Every arithmetic input of the Round 150-193 plan is specific to prime fields. An unreviewed floating run on four non-square prime powers suggests they behave like primes. Whether the right hypothesis is primality or non-squareness decides which tools the next missions may use, and the check is a small computation.

## Current proof obligation
(A-vertex): a genuinely signed estimate on the layers C^2/p < |F|^2 < a (target depth). (A-slope): X = O(p) or M_sqrt(g) = O(p) logarithm-free behind cand:gp-shifted-energy (sharp form) or cand:gp-sector-constancy. Sigma g^2 >> sqrt p open. (SS*) / (Clean_a) internal and unsourced (status of (V) only). Cold paused. Human review of R187/R188/R190 still open.

## Scope
Finite computation only. Define the graph and the circulant LP over F_q exactly (Q is cyclic of order n = (q-1)/2; state the generator and the sign sequence), and verify the construction on square controls (q = 7^2, 13^2, 3^6 must give theta_+ = sqrt q - 1 exactly). Certify with rational enclosures in the manner of theta.py --certify where the LP is feasible; where it is not (the largest orders), use the existing certified bracket tools or report the order as not certified. Label floating values as floating. Report theta_+ - sqrt n and theta_+/sqrt n for each order next to the nearest primes in the saved tables. Do not reuse the numbers in the roadmap; recompute. A finite table does not prove a limit and says nothing rigorous about the prime-order target. Notation as in research/fourier.md: Q the nonzero squares, n = |Q|, s(x) = chi(1-x), theta_+ = theta(complement of H), theta_- = theta(H), theta_+ theta_- = n. This call belongs to Phase 0 of the planning draft coordination/roadmaps/roadmap-v2-2026-11-24.md (an agent plan, not an accepted record; read it for context only). It does not address (A-slope), (A-vertex) or the cold line. The original prime-order target stays open whatever the outcome.

## How the result changes the next decision
- If supported: Non-square prime powers stay within the prime-like fluctuation: record this as finite evidence that 'q not a square' is the operative hypothesis, restate the working target for non-square fields, and take the roadmap's NS branch (tools valid in every non-square field; prime-only incidence and Stepanov inputs leave the main line).
- If refuted: Some non-square prime powers deviate systematically (drift with small p or with k): primality is essential; record the orders and take the roadmap's P branch (feasibility of a Hanson-Petridis/Stepanov inequality for positive-definite functions).
- If inconclusive: Record which orders could not be certified and what computation would settle them; keep both branches open.

## Read these sources

- research/round-192-acceptance.json (SHA-256 25a7b70e92e6a4640c3d671af94cedbb1f0445934e55f763b9caa577b0cc1041)
- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/smoothing.md (SHA-256 cb2490c00d5bf8a01e41a0c86ff8facdf27d990dec2859a3019092b6a5140d95)
- research/iteration-parity.md (SHA-256 9b33ce2acc86cb09e27b7d7272dfe784d9faed99708d989c1c4c2908d83f2ccf)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

