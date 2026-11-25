# Proposed research mission: ns-regime-scan

Coordinator record: coordination/round-194.json
Record SHA-256: 0b78342184afedf9f6317d8c3b05ca779f9ba257121832a7de43e8ec4390bac9
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
For every non-square prime power q = p^k = 1 mod 4 with 8*10^4 < q <= 2*10^6 (p^3 for p = 53, 61, 73, 89, 97, 101, 109, 113, and 13^5, 17^5, 5^9), compute certified brackets of theta_+ and theta_- for the Paley local graph over F_q, saving the witness rows. With the tests fixed in writing before any new value is computed: (1) is the distribution of delta = theta_+ - sqrt n over the 19 non-square orders (these 11 plus the 8 of Round 194) distinguishable from the prime distribution cand:prime-delta-scale, taken from research/paley-194-pscan-paley.csv and not recomputed (two-sample test on |delta| and on delta); (2) is there a trend in k at p = 5 (k = 3, 5, 7, 9) and at p = 13, 17 (k = 3, 5)?

## Why this call is worth making
Round 194 certified only eight non-square orders, and the audit found their RMS 0.49 against 0.38 for primes (p = 0.08). Whether fixed characteristic may stay in the working hypothesis decides which class later milestones are stated for, and the (U) statement over all non-squares exceeds published clique bounds, so it needs more than three points at p = 5.

## Current proof obligation
No asymptotic statement in any class. Open as measurements: whether fixed characteristic (5^k) drifts away from primes at larger orders; whether the eight non-square values are distributed like the prime benchmark (cand:prime-delta-scale, the empirical distribution of delta_p measured in Round 194 on 438 to 449 primes). Witness rows of the certificates were not saved. The original prime-order target is open.

## Scope
Computation only; finite evidence, no asymptotic claim. Reuse research/paley-194-nsuniv-field.py and research/paley-194-nsuniv-theta.py (smoothing brackets, tau about 1e-4, width about theta*tau) or equivalent; do not use the dense LP above n of a few thousand. Controls in the same pipeline: squares 7^4, 3^8, 5^6 and at least one square with r = 3 mod 4 (for example 19^2 or 3^6) must return r - 1 and (r + 1)/2. Save witness rows or enough data to re-verify each bracket without re-solving. Run long jobs in the background; if an order cannot be reached within the session, report which and why instead of lowering the standard. State the decision rule and the file timestamps so that pre-registration can be checked. Label the 5^k series as three to four points.

## How the result changes the next decision
- If supported: If the non-square distribution is indistinguishable from the prime benchmark and no trend in k appears: fixed characteristic stays in the descriptive hypothesis as finite evidence; milestones may be tested at 5^k controls, still without restating the target for all non-squares.
- If refuted: If a drift in k or a distinguishable offset appears: restrict the working class to k odd fixed and p to infinity, record the fixed-characteristic series as a separate phenomenon, and treat 5^k only as a control where current Stepanov bounds are known to lose.
- If inconclusive: If fewer than about 15 orders are certified or the tests are underpowered: record the values as finite evidence, keep the class question open, and do not base a milestone on fixed characteristic.

## Read these sources

- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/round-194-acceptance.json (SHA-256 7a5cc1e05eb99e621c5ce039e2e787fa91429ae0ea5973bcb740cc607c87c24d)
- research/native-claude-audit-194.md (SHA-256 08ca20a7ea72dfaf4c3a357e5bb39678cf1dc0db1947d4431a82cf78fad03fb1)
- research/native-claude-ns-universality-certified-194.md (SHA-256 dd34cda1fd3ea07cebb51428a84faac6856e2d5f6df25e44adbb4a165537a3ee)
- research/native-claude-prime-fluctuation-scan-194.md (SHA-256 85ef0cdb8755b97554593ee687dbe18a7cf7d5710740576f062c261cdd9d227e)
- research/paley-194-pscan-paley.csv (SHA-256 0851d549f34a5c8ce77fd548d0303e7bab30a15826807ca510184a59747f51e9)
- research/paley-194-nsuniv-table.csv (SHA-256 e2423a8ffa259dc890b0423ac9b1b1599961365b174ea67f6be30ab0f806d518)
- research/paley-194-nsuniv-field.py (SHA-256 8575b103fb9908d2fb77a179b55b884b3325acc5e52f331400ac6ce185ac82c7)
- research/paley-194-nsuniv-theta.py (SHA-256 430cefe2593f1bde5c28041c375bcdcbc8b55e8f2bd7a6880ae3662c77c157f3)
- theta.py (SHA-256 95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2)
- smoothing.py (SHA-256 39c7a64f2473e3c25d6b06f1e14bb154da4913b451fd9413d64137a26e7e12bb)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

