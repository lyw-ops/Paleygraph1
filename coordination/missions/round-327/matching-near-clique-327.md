# Proposed research mission: matching-near-clique-327

Coordinator record: coordination/round-326.json
Record SHA-256: 289f97daa085da4e3bc620f305186c4eb2aac0c5d5e5154319bea63fc105f32d
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Is there c_0 > 0 such that for all large primes p = 1 mod 4, every A in F_p whose bad graph (pairs with nonsquare difference) is a matching, that is every a in A has at most one b in A with a-b a nonsquare, satisfies |A| <= (1-c_0) sqrt(p)? Prove it, or prove it for bad graphs of bounded maximum degree, or identify the obstruction.

## Why this call is worth making
R326 and its audit reduced RNC to the energy window (3-delta) n^2 < E_+ < n^3/K and named the perfect-matching bad graph M1 as its smallest open instance: Hanson-Petridis as a black box is vacuous up to sqrt(2p) there and only n <= sqrt(p) + 3 is known.

## Current proof obligation
RNC in the window (3-delta) n^2 < E_+ < n^3/K, minimal instance M1 (perfect-matching bad graph); U(c); the dispersion estimate; limsup theta_+/sqrt(p) < 1; the credited first tail; R287 (7).

## Scope
Proof attempt with controls first (prime and reversed prime predicted pass; ordinary and reversed square fail through the subfield, which has an empty bad graph; odd prime powers predicted pass). Natural routes: a Stepanov-type auxiliary polynomial that uses the matching partner structure (paired vanishing conditions) instead of forcing coefficients to zero; a Hanson-Petridis inequality for A+B in squares with B a perturbation of A; or a counting argument on the matching. Partial results allowed: a constant c_0 below the trivial bound for degree-1 bad graphs at special shapes, or a bound n <= (1-c_0) sqrt(2p) improving the black box. Output: research/claude-matching-near-clique-327.md in English, plus at most one checker script and saved output.

## How the result changes the next decision
- If supported: M1 proved is the first case of RNC beyond structured and low-energy sets, and a template for bounded-degree bad graphs.
- If refuted: The obstruction is recorded; the coordinator reports to the user whether the low-energy window has any tractable entry point.
- If inconclusive: Partial results are audited; the next lemma is chosen from the audit.

## Read these sources

- research/round-325-acceptance.json (SHA-256 b393eec97f309ccede714171e72950c9dadffc062770df3cc82e082fb4652b7b)
- research/round-326-acceptance.json (SHA-256 f9c33d3e3444d79f0e675fdfe08a442a1e851b72fcb23603943314813c3e108e)
- research/claude-robust-near-clique-326.md (SHA-256 f10c58cde9d6235535fcb4326e629735deb7d103f039ad6ca624e3e3e2ee007b)
- research/claude-independent-audit-robust-near-clique-326.md (SHA-256 505a66c61c31a71910976fe9e7355dc61db83494a3be065e327c74d1d9ccddc8)
- research/paley-326-robust-near-clique-check.py (SHA-256 2201c4618bd4120b23a5618191f7a9db0558d204d89d7d5e8f983730d4028b25)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

