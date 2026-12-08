# Proposed research mission: unrestricted-dispersion-control-323

Coordinator record: coordination/round-322.json
Record SHA-256: e47274dc1ff137734d676f7e0154383f48d7fa7e027cc47ecdcd7e6c3dec8158
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
On ordinary primes p = 1 mod 4 of increasing size, does the unrestricted strip dispersion minimum V*(p,e), the least V over all conjugation-invariant probabilities on nonzero characters of the squares with B <= -1/2+e, stay bounded away from zero at e = 0.01 and e = 0.05, while it is exactly zero on ordinary squares?

## Why this call is worth making
The R322 audit proved the class-restricted statement and named the unrestricted one as the missing sufficient input. The only unrestricted readings (0.4996, 0.3251, 0.3619 at p = 101, 401, 1009) are too few to show a trend. If V* decays toward zero the bounded-coefficient construction for a fixed gain should be retired before any proof effort.

## Current proof obligation
An estimate controlling all near-Hoffman plus competitors: the unrestricted dispersion estimate (every conjugation-invariant probability on nonzero characters with B <= -1/2+e has V >= e, for some fixed e > 0 and all large primes), or a reduction of near-optimal rows to the excluded class; limsup theta_+/sqrt(p) < 1; the sharp bounds; the credited first tail; R287 (7).

## Scope
Finite control only; no proof draft. Reuse or extend research/paley-322-new-route-review-check.py (unrestricted lower column, raw statistic on the ordinary side). Compute V*(p,e) at e = 0.01 and 0.05 on at least five ordinary primes spanning a factor of at least 20 in p, covering both classes modulo 8, up to the largest size the LP solver handles in reasonable time; on ordinary squares (at least three) and on the reversed orientation for comparison, stating which statistic (raw or cell-averaged) each reading is. Report the trend in p with a simple fit and say plainly whether the data support a fixed positive lower limit, a decay to zero, or neither. State the decision rule before looking at the largest sizes. Output: research/gpt-unrestricted-dispersion-control-323.md in English, one checker script and its saved output.

## How the result changes the next decision
- If supported: A stable positive V* supports the route; the next round is a GPT review of how to prove the unrestricted estimate or an inverse theorem reducing near-optimal laws to the R322 class.
- If refuted: A decay toward zero retires the bounded-coefficient construction for a fixed gain in theta_+ (the unrestricted dispersion estimate), leaving the R322 structural exclusion as a diagnostic.
- If inconclusive: The readings and the size limit are recorded; the coordinator stops proof dispatch on this route for the user's review.

## Read these sources

- research/round-321-acceptance.json (SHA-256 0c726588b12f40baa1ae12014a287a864c9e267e4cad1c8aff6bf3121c5fcd43)
- research/round-322-acceptance.json (SHA-256 3e597958377381b3c2471978003acf1f481d2c6a88998995bef284d5a28320b1)
- research/gpt-new-route-review-322.md (SHA-256 f49eeb239f320909329bfd284670ba463bdba5b8c4aa742337298ee8d874ed1e)
- research/gpt-independent-audit-new-route-review-322.md (SHA-256 98f7776bd9e0618619af73133c1ef474b19410aa7dfbffabcfdad7d283389283)
- research/paley-322-new-route-review-check.py (SHA-256 71a20da7478c570b20ba6a4de8d6a8526cf1574bb36b9609defe86077c44ebc3)
- research/paley-322-new-route-review-check.jsonl (SHA-256 87a1ac60a179bc65fe14349cd950cb8456a298630b38f54d4ce5c6726757b237)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

