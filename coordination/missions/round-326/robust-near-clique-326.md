# Proposed research mission: robust-near-clique-326

Coordinator record: coordination/round-325.json
Record SHA-256: 955dc63eeff8dde2a318603d8db10f2c31f5358e36f1956006336c2674b8bc5d
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Are there eps_0, c_0 > 0 such that for all large primes p = 1 mod 4, every set A in F_p with at most eps_0 |A|^2 ordered pairs (a,b), a != b, with a-b a nonsquare satisfies |A| <= (1-c_0) sqrt(p)? Prove it, or find a mechanism (or an obstruction) for Stepanov-type or Hanson-Petridis-type arguments with a positive proportion of exceptional pairs.

## Why this call is worth making
The R325 audit identified RNC as the strongest statement strictly weaker than U(c) that still fails on squares, and the one place where a prime-specific tool (Stepanov's method, Hanson-Petridis) is known to act; exact cliques are already handled.

## Current proof obligation
U(c); next lemma the robust near-clique bound RNC (strictly weaker than U), with the audit's stop rule; then the dispersion estimate and limsup theta_+/sqrt(p) < 1.

## Scope
Proof attempt with controls first: ordinary prime and reversed prime predicted to pass, ordinary and reversed square to fail through the subfield and its nonsquare dilates, odd prime powers predicted to pass. Partial results allowed: RNC with eps_0 depending on p (for example eps_0 = p^{-delta}), RNC for A of special shape, or a weighted version. Output: research/claude-robust-near-clique-326.md in English, plus at most one checker script and saved output.

## How the result changes the next decision
- If supported: RNC proved is a new robust clique bound below sqrt(p) for Paley graphs and a step toward U(c).
- If refuted: Per the R325 audit stop rule, the U campaign stops and the route returns to the user.
- If inconclusive: A partial result with a mechanism tolerating exceptions continues the campaign; otherwise the stop rule applies.

## Read these sources

- research/round-324-acceptance.json (SHA-256 83fbfcd85fba4e5d130fd409d35364bdbea17f20194601cf7e89b2ad03985f9f)
- research/round-325-acceptance.json (SHA-256 b393eec97f309ccede714171e72950c9dadffc062770df3cc82e082fb4652b7b)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)
- research/claude-independent-audit-a2-spectral-edge-325.md (SHA-256 7d1e33eda7c66e0df3aecfdc08e43388437885b3f2c4f238696a20e82c0c2bc1)
- research/paley-325-a2-spectral-edge-check.py (SHA-256 fb072dbc8aecc517581ca72dea2b3ec2d99df92905651c8c0b03265ec15cdbe2)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

