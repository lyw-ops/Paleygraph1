# Proposed research mission: gpt-k1-limit-certificate-337

Coordinator record: coordination/round-336.json
Record SHA-256: de90e491b412445e0eb618ccd5b1d39018483469203b2e760c8fe540f1e6c4c8
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove or refute statement (M) of R336 Proposition F5 along all prime powers q = 1 mod 4: there are real even vectors h_q with sup ||h_q||_{2,n} < infinity, ||K h_q + h_q||_{2,n} -> 0, liminf h_q(0)/sqrt n >= 0 and ||(1 - x + h_q)_- 1_{k != 0}||_{2,n} -> 0. By Theorem F4 and Proposition F5 this is equivalent to K1, sup_N limsup_q E_N(q) < infinity. First decidable case: is there such a sequence in the level-one class, h_q built from fixed continuous functions of x and of the level-one fields K T_m(x), whose joint law is on record (round 23)? Wanted: an explicit construction with a complete proof, or a proof that the named class contains no such sequence with the exact inequality that fails, and then the same question one level up.

## Why this call is worth making
R336 reduced K1 to (M) and found neither a construction nor an obstruction. The audit located the level-one joint law on record, so the level-one case is decidable with recorded inputs and was not attempted. The finite readings (energy flat near 7.42, endpoint norm squared near 4 sqrt 2) say a bounded row exists and suggest a closed form. The user asked for an attack on a stated problem and chose this one.

## Current proof obligation
Bounded spread at primes (row C5), with no named tool; K1 and (M); the fixed-depth limits from depth 4; Conjecture 26; and the other R332 open items.

## Scope
A proof attempt, not a route review. Field-general by design: every step must hold on ordinary and reversed primes and on squares, and the worker says so. Allowed inputs: the R336 report and audit, the pass 13 package (I0) to (I3), the round-23 level-one joint law, the round-32 nested joint law, and published theorems cited precisely. The worker has no repository access; the two bound inputs are inlined together with research/parallel-graph-shapes-23.md, research/parallel-fixed-width-13.md and research/joint-law-32.md, whose hashes are in the round manifest. Every step is labelled proved, cited or conjectural. A reformulation of (M) is not an answer. If the worker cannot decide the level-one case it returns the strongest proved partial statement and the single inequality it could not prove. Explaining the value 4 sqrt 2 is wanted only if it comes out of the construction. Output: research/gpt-k1-limit-certificate-337.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: K1 holds: the relaxed form of Conjecture 26 holds in all fields with an explicit limit certificate. After an independent audit, R338 states the prime step as a concrete inequality on that certificate (pointwise nonnegativity at all frequencies) and attacks its first case.
- If refuted: If the level-one class is excluded with a proved inequality, R338 attacks the level-two case, which needs the level-two joint law (the open boundary at depth 4). If (M) itself is refuted, K1 fails, bounded spread fails in every family of fields and the user decides.
- If inconclusive: The single unproved inequality is recorded and becomes the R338 question if it is decidable with recorded inputs; otherwise the coordinator reports to the user before using another round.

## Read these sources

- research/round-335-acceptance.json (SHA-256 70142d3845eee97343cda52be80ae2871ed5697f5ae37c2bde3771bd0096b6c2)
- research/round-336-acceptance.json (SHA-256 897071b373450a78b4b6888dd80486a266581e86271bb4c855dc2e7397f5ee7a)
- research/claude-k1-limit-energy-336.md (SHA-256 56ac745544818329c2231ea14128552f5b9659d6e0f7f7355b527d95bba156a6)
- research/claude-independent-audit-k1-limit-energy-336.md (SHA-256 9e62dbbc6262573377777eadf65f9b47bde314c4353be9e19159e2c597d6f60d)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

