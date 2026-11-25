# Proposed research mission: prime-fluctuation-scan

Coordinator record: coordination/round-193.json
Record SHA-256: 4be44a2c61047e1b0b3de8c57c3acd7478428cdcf6a422a6416d96870cba7e51
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Over all primes p = 1 (mod 4) with p <= 5000 and a stated sample of at least 100 primes in (5000, 20000], is delta_p = theta_+ - sqrt n bounded with no growth trend, and is it statistically unrelated to (a) whether n has a divisor within a fixed factor of sqrt n (subgroups of Q of critical order), (b) the factorisation of p+1, while (c) having the same scale as theta - sqrt n for random circulant graphs on Z/n with independent fair distance bits?

## Why this call is worth making
Rounds 27-49 and 151 spent many calls on subgroup and coset configurations at the critical scale. The saved table has only 27 primes. A scan decides whether subgroup availability influences the actual optimum at all, which decides whether that structured analysis sits on the difficulty.

## Current proof obligation
(A-vertex): a genuinely signed estimate on the layers C^2/p < |F|^2 < a (target depth). (A-slope): X = O(p) or M_sqrt(g) = O(p) logarithm-free behind cand:gp-shifted-energy (sharp form) or cand:gp-sector-constancy. Sigma g^2 >> sqrt p open. (SS*) / (Clean_a) internal and unsourced (status of (V) only). Cold paused. Human review of R187/R188/R190 still open.

## Scope
Finite floating computation with theta.py (state solver tolerances; certify a subsample with rational enclosures). Define the divisor window and the random model before looking at the data (n is even here, unlike the odd-n model of arXiv:2610.22971; state how the element n/2 is treated). Report the full table, the empirical distribution of delta_p, rank correlations with the arithmetic covariates and the random-model comparison with sample sizes. Finite statistics are evidence only; a correlation or its absence proves nothing about the limit. Notation as in research/fourier.md: Q the nonzero squares, n = |Q|, s(x) = chi(1-x), theta_+ = theta(complement of H), theta_- = theta(H), theta_+ theta_- = n. This call belongs to Phase 0 of the planning draft coordination/roadmaps/roadmap-v2-2026-11-24.md (an agent plan, not an accepted record; read it for context only). It does not address (A-slope), (A-vertex) or the cold line. The original prime-order target stays open whatever the outcome.

## How the result changes the next decision
- If supported: delta_p is O(1)-looking, unrelated to divisor structure and comparable to the random model: record that subgroup availability does not drive the optimum; the coset line (R27-R49, R151 (A4)) is not prioritised and the universality framing of the roadmap stands.
- If refuted: delta_p correlates with critical divisors or shows a trend: keep the subgroup line, record the exceptional primes as test cases, and compare them in the next mission.
- If inconclusive: Record the sample size reached and the effect size that could not be resolved.

## Read these sources

- research/round-192-acceptance.json (SHA-256 25a7b70e92e6a4640c3d671af94cedbb1f0445934e55f763b9caa577b0cc1041)
- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/critical-sets.md (SHA-256 1b7adbf29a540f6801d79667ca1ae9245946e56435b9843b724f4b5a07577b10)
- research/ordinary-prime-coset-spread-151.md (SHA-256 2029d03cff0d88b9afb13a1e6a2957cee9d30842213d7ca79240432047823282)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

