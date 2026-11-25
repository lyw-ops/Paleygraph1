# Proposed research mission: purity-and-prime-power-literature

Coordinator record: coordination/round-193.json
Record SHA-256: 4be44a2c61047e1b0b3de8c57c3acd7478428cdcf6a422a6416d96870cba7e51
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Read at source: do the classification theorems for pure Gauss and Jacobi sums (Evans 1981, Akiyama, Aoki) imply that F_q with q = p^k, k odd, has no character psi of Q for which the Jacobi sum J(psi, chi) with chi quadratic equals +sqrt q or -sqrt q exactly? Alongside: (b) the best published clique bounds for Paley graphs of non-square prime-power order against sqrt(q/2); (c) any published statement on the Lovasz theta or Delsarte LP of local graphs of Paley or generalised Paley graphs over prime powers; (d) whether condition (4.10) of Proposition 4.2 in arXiv:2610.22971 is a deterministic sufficient condition on a sign sequence, and its exact statement.

## Why this call is worth making
The square-order obstruction is carried by exactly pure Jacobi sums on the characters trivial on the subfield. If purity is impossible in odd-degree extensions, the obstruction class has one description valid for every non-square field, which is what the roadmap's NS branch would aim at. The roadmap author stated this from memory; it must be read at source before any mission relies on it.

## Current proof obligation
(A-vertex): a genuinely signed estimate on the layers C^2/p < |F|^2 < a (target depth). (A-slope): X = O(p) or M_sqrt(g) = O(p) logarithm-free behind cand:gp-shifted-energy (sharp form) or cand:gp-sector-constancy. Sigma g^2 >> sqrt p open. (SS*) / (Clean_a) internal and unsourced (status of (V) only). Cold paused. Human review of R187/R188/R190 still open.

## Scope
Literature check at source (papers read, not quoted from memory); write out any short derivation in full, with the source's hypotheses. Exact purity is an exact statement: it says nothing quantitative about near-aligned Jacobi sums, and must not be reported as excluding the critical branch. For (d) quote the condition and say which steps of that paper use independence. Say which sources could not be retrieved. The project's own use of the pure Jacobi classification is in research/square-endpoint-uniqueness.md (not bound by the linked acceptances; read for context). Notation as in research/fourier.md: Q the nonzero squares, n = |Q|, s(x) = chi(1-x), theta_+ = theta(complement of H), theta_- = theta(H), theta_+ theta_- = n. This call belongs to Phase 0 of the planning draft coordination/roadmaps/roadmap-v2-2026-11-24.md (an agent plan, not an accepted record; read it for context only). It does not address (A-slope), (A-vertex) or the cold line. The original prime-order target stays open whatever the outcome.

## How the result changes the next decision
- If supported: Exact purity is confined to even-degree extensions: record the sourced statement; the NS branch formulates its first target (a constant-factor bound limsup theta_+/sqrt q < 1 over non-square q) as a quantitative repulsion-from-purity statement.
- If refuted: Pure Jacobi sums occur in some odd-degree extension: record the family, compute theta_+ there as a new control, and do not use 'non-square' as the hypothesis without excluding it.
- If inconclusive: Record the strongest sourced statement and the exact case left open.

## Read these sources

- research/round-192-acceptance.json (SHA-256 25a7b70e92e6a4640c3d671af94cedbb1f0445934e55f763b9caa577b0cc1041)
- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/joint-law-32.md (SHA-256 b9aae9238545ad13d174732cf2bfed8c0bf2d5446c1843119dd1ec5796681dfd)
- research/native-claude-ordinary-gp-sector-constancy-literature-191.md (SHA-256 738c6594f78658ba8beca24fba4f61ebe9ebfd7e95d9d75e2fed2997679c09c9)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

