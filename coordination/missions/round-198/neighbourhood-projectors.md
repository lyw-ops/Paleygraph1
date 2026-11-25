# Proposed research mission: neighbourhood-projectors

Coordinator record: coordination/round-197.json
Record SHA-256: 8b269b3f80cb16805a2b0ce1129a3cbe7eb58b620557b4523e8bcb4936e1df90
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For Q the nonzero squares, n=(q-1)/2, restrict the two nonconstant additive Paley spectral idempotents to Q. Test the upper bound on theta_+ obtained by pairing their positive semidefinite compressions with a plus-feasible translation-invariant Gram matrix X on Q. What is the exact best inequality from those projector traces (including the trivial projector, nonnegative combinations and unit diagonal/support)? Do they use the single-vertex neighbourhood beyond the usual ambient bound? Compare with the local adjacency ratio/Hoffman bound after subtracting the constant direction on Q. If it collapses to a known bound, stop that family and test one different use of confinement, e.g. a second anchor or a weighted local spectral projection. Identify the first independent constraint or a precise obstruction.

## Why this call is worth making
The R195 additive example attains sqrt(q) without confinement, the direct clique extension fails, and R197 leaves (U) without an admitted entry. Restricting known projectors is a finite-dimensional experiment with a verifiable stopping rule.

## Current proof obligation
cand:theta-plus-upper-primes is open and has no admitted first step.

## Scope
Prime target p=1 mod 4. Distinguish PSD of a matrix from feasibility as a theta dual. State explicitly what the restricted family optimizes, treatment of the constant vector and active constraints. Check signs and normalizations on a prime and controls r² for r=1,3 mod 4 and 5³, using exact arithmetic for decisive conclusions or label numerical results. For any alternative state why its hypothesis is necessary or what smaller unconditional milestone it actually proves, and preserve square obstructions. No growing-depth or weighted HP rerun. Single tightly scoped note. No new unbounded searches.

## How the result changes the next decision
- If supported: Retain only the explicit inequality and its field hypotheses for independent audit. A sharp finite value is only a control. If it yields a weaker unconditional constant, record that milestone and residual gap.
- If refuted: Retire the two-projector trace method at once and record the exact ceiling; examine one specified independent variation with a concrete pass/fail condition.
- If inconclusive: Record the first undecided implication and an exact falsification test; no proof attempt on an unverified sufficient condition.

## Read these sources

- research/round-196-acceptance.json (SHA-256 fb763f710ab2d00bc2c77893eb02c6f9efd69546de3db4415d9a7d45a13a67a4)
- research/round-197-acceptance.json (SHA-256 84ac69604f9e8b4492984b5e1b301b75d3f591142bbbe6dcbb19c7c2331915c8)
- coordination/checkpoints/round-196.md (SHA-256 e985f1e69455f65cb3c9c86eef406b1305f820ff6808b557f1dca132a835f64e)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

