# Proposed research mission: dispersion-proof-route-324

Coordinator record: coordination/round-323.json
Record SHA-256: dc11a7105ae93f63e0b53b9942598d7ee92b5ada60d6a62f366ddf1e694a66b4
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
What is the best single decidable next statement toward proving the unrestricted dispersion estimate (for some fixed e>0 and all large primes p = 1 mod 4, every conjugation-invariant probability on the nonzero characters of the squares with B <= -1/2+e has V >= e), for either the diffuse half or the structured half of the R323 dichotomy, and does it fail on ordinary squares as it must? Rank at most two, or say none is ready.

## Why this call is worth making
R323 found the estimate numerically stable up to p = 32009 with diffuse minimizers, and the audit named the two missing halves. A route review must pick one provable intermediate statement before any proof draft.

## Current proof obligation
Proof of the unrestricted dispersion estimate: an analytic bound for diffuse laws (bilinear cancellation of the Jacobi kernel on the near-aligned set, or a sign-type dual probe with bounded multiplier) and an inverse step for structured laws (approximate-subgroup extension of R20); then limsup theta_+/sqrt(p) < 1; the sharp bounds; the credited first tail; R287 (7).

## Scope
Review only; no proof draft. Candidate statements must have full quantifiers, be proved or refuted by a finite argument plan, state predicted readings on ordinary prime, reversed prime, ordinary square and reversed square (the ordinary square must fail), and say what they pay toward the unrestricted estimate. Short binary64 checks are allowed. Output: research/claude-dispersion-proof-route-324.md in English, plus at most one checker script and its saved output.

## How the result changes the next decision
- If supported: The audited top statement becomes the R325 assignment (proof attempt or decisive check).
- If refuted: The coordinator records that no intermediate statement is ready and pauses the route for the user.
- If inconclusive: The partial ranking is recorded for the user's decision.

## Read these sources

- research/round-322-acceptance.json (SHA-256 3e597958377381b3c2471978003acf1f481d2c6a88998995bef284d5a28320b1)
- research/round-323-acceptance.json (SHA-256 11357bd115d89e243b043b12ac3ca01167f4534cbca0ca805988f02b861118c6)
- research/gpt-unrestricted-dispersion-control-323.md (SHA-256 7e330aa45b11ddf409a537979ea3290a7ea542e8a9483cc25c0466e9e970d22a)
- research/claude-independent-audit-unrestricted-dispersion-control-323.md (SHA-256 766f594654014d95a0887ec041b36bffb8e9ceb5c575c1d4694c593d524831de)
- research/gpt-new-route-review-322.md (SHA-256 f49eeb239f320909329bfd284670ba463bdba5b8c4aa742337298ee8d874ed1e)
- research/gpt-independent-audit-new-route-review-322.md (SHA-256 98f7776bd9e0618619af73133c1ef474b19410aa7dfbffabcfdad7d283389283)
- research/paley-323-unrestricted-dispersion-check.py (SHA-256 6fd4a44be7796dec2df21e1937eb93f23bca3d898502fd8e5962b4ebf2858167)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

