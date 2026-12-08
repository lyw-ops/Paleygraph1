# Proposed research mission: a2-spectral-edge-325

Coordinator record: coordination/round-324.json
Record SHA-256: e3167dbcaa47de0e803affe216f966d11dca7137afc0012bc3a1665ffd5dd350
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Is there a fixed c>0 such that for all large primes p = 1 mod 4 the top eigenvalue of the matrix chi(x-y)/sqrt(p), x != y, restricted to the common neighbourhood D_+ = {x in Q : chi(1-x) = +1} of 0 and 1, is at most 1-c (statement U(c)), including the all-ones direction? Prove U(c), or prove a weaker but genuine edge bound (for example lambda_2 <= 1-c, or U(c) on a positive-density subfamily of primes), or identify the precise obstruction.

## Why this call is worth making
R324 reduced the structured half of the dispersion estimate to U(c) and the audit listed a proof of the a = 2 edge including the all-ones direction as a reopening condition. Kunisky proved both edge and bulk at a = 1 (arXiv:2303.16475); the question is whether his method extends to a = 2.

## Current proof obligation
U or an equivalent edge bound including the all-ones direction; an order-one L2 bound on D_- failing exactly on squares; a flatness estimate; or an inverse theorem at the core size. Then the unrestricted dispersion estimate, limsup theta_+/sqrt(p) < 1, the sharp bounds; separately the credited first tail and R287 (7).

## Scope
Proof attempt with controls first. Start from Kunisky's a = 1 proof and his a = 2 conjectures (1.8, 1.9), read at source. Moment or trace method, character sums with Weil or Katz bounds, and the rank-one J term must be handled explicitly. Predict and check ordinary prime (pass), reversed prime (bottom edge), ordinary square (must fail by the subfield outlier) and reversed square. Output: research/claude-a2-spectral-edge-325.md in English, with proofs, conditional results and finite checks kept distinct, plus at most one checker script and its saved output.

## How the result changes the next decision
- If supported: U(c) proved reopens the structured half of the dispersion route and gives theta(complement of G_{p,2}) <= (1-c) sqrt(p) + 1.
- If refuted: A precise obstruction is recorded; the dispersion route stays paused.
- If inconclusive: Partial results (for example a lambda_2 bound or a moment bound up to a stated degree) are recorded for audit.

## Read these sources

- research/round-323-acceptance.json (SHA-256 11357bd115d89e243b043b12ac3ca01167f4534cbca0ca805988f02b861118c6)
- research/round-324-acceptance.json (SHA-256 83fbfcd85fba4e5d130fd409d35364bdbea17f20194601cf7e89b2ad03985f9f)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-independent-audit-dispersion-proof-route-324.md (SHA-256 bcea5eaa2cd5916fa2e9ed5a49507943c36908484d629be09c29e365fa7b02da)
- research/paley-324-dispersion-proof-route-check.py (SHA-256 8297db51b6c234b50daf157e57478cb629fdc3d67a0a412522a293a539bec646)
- research/paley-324-dispersion-proof-route-check.jsonl (SHA-256 b205cb2724c8b9d6611b527c4f4287d4eeb022c92b52a295342c61e0c4d8898a)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

