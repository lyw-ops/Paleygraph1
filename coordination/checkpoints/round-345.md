# Paley synthesis checkpoint after round 345

Scoped agent synthesis after one independent audit. First round of a new campaign target, chosen by the user after R344 ('New target'); round 345 is the last round of the grant of rounds 343 to 345. Mission exported and first request sent by brain generation 8 (session 5515173f, Claude Fable 5.2); that request was lost to an app restart. Generation 9 (session 6d0687dd, Claude Fable 5.2, by rotation at the user's request) sent the same prompt again and, at the user's word that route and hard-problem tasks go to GPT Astra 6.3, to gpt-6.3-astra, whose answer is the report of record; it audited and closed the round. [Acceptance](../../research/round-345-acceptance.json), [coordinator record](../round-345.json), [manifest](../round-345-inflight.json), [shared-obligation closeout](../shared-obligations/round-345-after.json)

## Report in three lines

- **Result (agent acceptance): a new open target with a proved partial step, no payment.** [Report](../../research/gpt-campaign-target-345.md) (GPT Astra 6.3), [audit](../../research/claude-independent-audit-campaign-target-345.md) (Claude Opus). Target JR: for any two sets A, B of m = floor(n / sqrt p) characters of Q, the average of the normalized Jacobi sums k(a - b) over the rectangle has absolute value at most 1 - 10^(-40). JR implies S1 of R324 at effective support at most sqrt p / 2 for every law. Proved: a rectangle within 10^(-40) of the maximum has a common almost-period subgroup of order below 10^(-4) m and additive energies below 0.501 m^3 (Theorem R345, conditional on R342 Corollary F).
- **Open:** (G), Conjecture 26, U(c), S1 and both halves of C24, unchanged; JR itself. The proved step covers only additively structured rectangles; the generic rectangle sits at the bilinear square-root barrier, with no technique on record.
- **Next:** hold. Rounds without progress are 3 of 3 (343 to 345), so the stall gate stops missions until the user decides, and the grant is used up.

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged (not addressed) |
| r345-s1-core-size | S1 at the core size and the structured half of C24 | unchanged |
| r345-jacobi-rectangles | JR, the Jacobi rectangle target | reformulated (new open sufficient statement, proved high-energy partial step) |

Evidence labels: Theorem R345 is an agent proof with every constant checked by one agent audit, conditional on the agent-accepted R342 Corollary F (`research/claude-weighted-wronskian-342.md`, Section 4.3) made two-sided by a nonsquare dilation (audit correction C1). The reduction from JR to S1 is proved and law-general, but pays K = 1/2, below R324's stated range and below every near-extremal law observed in R323 (C2). Inequality (38) is proved given Jacobi-sum equidistribution as cited (Katz not read at source); the report's (34) is withdrawn. The square failure is exact: |R| = 1 on the norm-one circle with its quadratic character (C4). JR is close to the recorded C24 item 'an inverse theorem at the core size' (C5). Numbers are finite evidence: largest |R| found 0.47, 0.40, 0.44 at p = 4001, 9973, 10009, and exactly 1 at every square tested; the closing session's replay gives 0.46 and 0.38 at p = 4001 and 10009.

## Routes set aside, and why

- JR45 (energies at most 0.45 m^3), the worker's next step and stop rule: decidable in one round, but its threshold is only the limit of the single-translate method and proving it would not change the assessment (audit).
- The retained-line exchange toward C18 (the unaudited GPT Astra 6.2 answer to the same prompt): refuted by its own author; the best net gain with p^(3/5) retained line words is exactly alpha(H). Correct, field-general, and no change to C18.
- U(c): not addressed; as after R344.

## Proposed next step

No call is proposed; the user decides. Options recorded in the coordinator record: (1) one more round on JR at the low-energy end, a fixed loss for rectangles with both additive energies at most eta m^3 or a barrier for the recorded inputs, on GPT Astra 6.3; (2) stop the JR campaign, keep JR on record as a sharpened core-size form of the C24 structured half, and write up the proved prime-specific results of R341 and R342; (3) pause. A further round needs the user's stall decision for the run 343 to 345 and a new authorization under the hold.

## Controls for future proposals

As after R344 for spectral statements on subsets of Q. For statements on the character group: the norm-one circle at squares q = r^2 (|R| = 1 exactly), and random halves of a subgroup of order about 2m (excluded at primes by R342 inputs, |R| about 0.1 to 0.2).

## Dispatch status

R345 is closed. Nothing is in flight. The shared-obligation closeout is written (single call, no group). The grant of rounds 343 to 345 is used up; the hold stands.
