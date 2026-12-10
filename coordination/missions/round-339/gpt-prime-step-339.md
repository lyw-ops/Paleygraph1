# Proposed research mission: gpt-prime-step-339

Coordinator record: coordination/round-338.json
Record SHA-256: 9ab0a1bf5908f604712e6f17fa5726ac584994483bfb87734ce748abff594ef3
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove the fixed-gain milestone (G): limsup theta_+(p)/sqrt p < 1 along primes p = 1 mod 4, equivalently liminf theta_-(p)/sqrt n > 1/sqrt 2, where theta_+ = theta(complement of H), theta_- = theta(H), H the Paley local graph on the nonzero squares, n = (p-1)/2. (G) fails on squares q = r^2, where theta_+ = r - 1 attains the Hoffman bound sqrt q - 1, so any proof must use that p is prime. First check the literature for any theta, SDP or LP certificate below sqrt p for the Paley local graph or the Paley clique number. Then commit to one line of attack and push it to a proof, a proof conditional on one precisely stated prime-specific hypothesis that is not a restatement of an obligation on record, or the exact inequality that fails.

## Why this call is worth making
The K1 campaign (R336 to R338) stopped under the stop rule: it is field-general, and R337 and R338 proved that field-general fixed-level constructions cap at the Hoffman level 1/sqrt 2. The cap confirms that the prime-specific step is where the problem lies. The user chose to spend one round on it. (G) is the smallest statement on record that separates primes from squares in theta terms.

## Current proof obligation
(M) itself, which needs eps_L(B) -> 0 uniformly in the level, hence joint laws at every depth with control of the separator norm. The general level-two classification (report Section 4 with audit C7). The four conditional inputs have never been rechecked. The prime-specific step of Conjecture 26 is untouched.

## Scope
A proof attempt, not a route review: the worker may name at most five lines of reasons for its choice of line and must then attack it. Any method; the barrier dossier (R332 route status table and filters 1 to 13, the square-order control, the C16 free-completion, C18 matching, C24 dispersion, RNC and M1 records) is inlined. Every step must say where it fails on squares. Labels proved, cited, conjectural. Prime-specific tools allowed: Hanson-Petridis and Stepanov-type polynomial methods, Yip's refinements, Burgess, additive-energy and sum-product bounds, reduction of Jacobi sums modulo p, and any published theorem cited precisely. The worker has no repository access; files are inlined and their hashes are in the round manifest. Output: research/gpt-prime-step-339.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: The first unconditional improvement of the Hoffman bound for the Paley local graph at primes. An independent audit first; then the user decides how to use round 340.
- If refuted: If the worker proves a barrier for its line, it is recorded with its method class. Dispatch pauses; round 340 is not used without the user's decision.
- If inconclusive: The exact failing inequality or the conditional hypothesis is recorded. Dispatch pauses; round 340 is not used without the user's decision.

## Read these sources

- research/round-337-acceptance.json (SHA-256 5b35b5e7ef3633de3109bd60cd70bc7b447ba303b3d22b377dc174d131e8f2b5)
- research/round-338-acceptance.json (SHA-256 f319203975eedd88340a0d0340081133996038d5147bf8aa17a648a33deb7d68)
- research/gpt-level-two-joint-law-338.md (SHA-256 57def19cedc8d22c4f54d682f866922112231cc38c3f476065e96698bb994a88)
- research/claude-independent-audit-level-two-joint-law-338.md (SHA-256 9b2c241e5fed8d4514a389b347d5e9ef5f8aef5e1228e3ebaba1a52a4b8e0b82)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

