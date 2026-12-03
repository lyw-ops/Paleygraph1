# Proposed research mission: quotient-endpoint-price

Coordinator record: coordination/round-287.json
Record SHA-256: dc9796990c3697f516f64a749c5d13d06b1eabb9c2630ecb557f5a7dbafdfdc6
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can the whole R288 exact-order endpoint price S_Lambda be bounded above by o(N_T) on the genuine decision family, including the orders near sqrt(T)? Seek a proof using the real endpoint distributions, signed within-class covariance or new genuine-prime arithmetic.

## Why this call is worth making
R288 budgets periodic means and low within-class variance. Only the signed contribution from the high divisor band can still be of decision size.

## Current proof obligation
Prove limsup_{M→∞} limsup_{p qualifying} [U_ℛ−V_ℛ+∫_𝒞 b_{d(y)}(y)dy−P_M*]_+/N_T=0 in R287 (7), taking the qualifying-prime limsup first at each sufficiently large fixed M. Keep both original crossings, the signed quotient term and the entire price.

## Scope
Exact R287 genuine prime critical decision class including H>=epsilon N_T, fixed eta and energy constants, genuine cold and warm starts, original lag, frozen mask, actual taper and full receiver price. Prime limsup first at each sufficiently large fixed M. For the R288 auxiliary reformulation, use its uniform gate and exact spatial/frequency compensation and retain the signed debit. Derive a signed upper bound or a rigorously narrower criterion for this price alone without relying on the complementary-height worker or spending P_M*. Check the relevant transfer and identify any boundary or scale error. Do not infer asymptotics from the archived rows.

## How the result changes the next decision
- If supported: Remove the entire endpoint debit in the iterated upper test while still paying the complementary heights.
- If refuted: Retain the signed debit, identify what genuinely prime input the model lacks, or record an actual qualifying counterexample if proved.
- If inconclusive: Record a precise remaining arithmetic or orbit estimate, and whether it impacts the upper sign or only an absolute bound.

## Shared proof obligations

- `cand:delayed-window-negative-tail` — Prove limsup_{M→∞} limsup_{p qualifying} [U_ℛ−V_ℛ+∫_𝒞 b_{d(y)}(y)dy−P_M*]_+/N_T=0 in R287 (7), taking the qualifying-prime limsup first at each sufficiently large fixed M. Keep both original crossings, the signed quotient term and the entire price.

## Read these sources

- research/round-286-acceptance.json (SHA-256 3d0f063c7dd6fa2f135bd9857d145aa634a70def51e1ac92e15d37e17673cad4)
- research/round-287-acceptance.json (SHA-256 448c256f7f07abc87bfae373afd07f7e853f79fce7219f45a128b6f51a8c18d6)
- research/gpt-signed-high-component-crossings-287.md (SHA-256 1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4)
- research/gpt-independent-audit-287.md (SHA-256 fbd605f8d8313d3035e05f731f327525ff483efcc0db9590fd7f7c2be2c7cd99)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

