# Proposed research mission: route-select-315

Coordinator record: coordination/round-314.json
Record SHA-256: 58df393c27266c020783bc19ba9797bf27394a31f76133f8615330cb040bacbb
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
You choose the route. From the open obligations in R314 (the o(sqrt(T)) bound for the signed cumulative combination of bulk boundary, leading mark and exact mean in the frozen-mask identity; a direct proof of N_b=o(sqrt(T)) on the genuine ordinary prime orbit; the genuine-square critical controls; or another reduction you judge closer to the original credited first tail), select the single statement whose resolution would most change the proof plan, and write it as one decidable sentence with full quantifiers. Before writing any proof, compute the quantity it bounds on the four control combinations (ordinary prime, reversed square, reversed prime, ordinary square). An estimate that also holds on the reversed square side cannot close the target: record it as a one-line retirement with its discriminating input (primality, orientation or both) and choose again, at most three times. Then finish with exactly one of: a proof of the selected statement, a concrete reason it fails, or the strongest proved partial estimate with its first unpaid signed term. Explain briefly why you ranked the selected statement above the alternatives.

## Why this call is worth making
R314 closed with decision hold and no ranked call. The user wants mathematical route choice made by GPT and asked the coordinator to avoid the earlier failure mode, in which hundreds of unaudited drafts each ended with the first gate still open. The convergence rules confirmed by the user on 2026-12-04 restrict a round to one decidable question, one proof draft, and controls before proof, so a single GPT-selected question is the right unit.

## Current proof obligation
At n=(p-1)/2, T=ceil(n^(1/3)), b=4T through every p=1 mod 4 prime, prove an o(sqrt(T)) upper bound for the signed cumulative combination of the bulk boundary, leading mark and exact mean in (10), or prove N_b=o(sqrt(T)) directly on the actual ordinary zero-start orbit with the unit soft mark. Restricted movement V(D_b) is only O(sqrt(T)).

## Scope
All genuine p=1 mod 4 with n=(p-1)/2, T=ceil(n^(1/3)), b=4T, ordinary symmetric convolution K and actual x_0=0, x_(t+1)=(x_t+K Phi(x_t))/2 with unit soft mark and zero bulk floor. Off-root D_b follows its actual negative endpoint. Keep the mark in Phi and the mean term in K^2=I-J. For each t set H_t=K Phi(x_t); the frozen quadratic term is one half of sum D_b(i)(H_t(i)^2-x_t(i)^2). Keep sums signed, at the same horizon. The original delayed criterion uses a=floor(sqrt(T)), warm bulk floor 1/(nT), full credit and every fixed eta>0. Genuine squares with both orientations are controls. If using an abstract reflection, specify exactly which properties are lost and only refute the corresponding abstract shortcut. Do not use a running maximum as an endpoint lower bound. Exact proofs, conditional estimates and numerical evidence retain distinct scopes. Output: exactly one report research/gpt-route-select-315.md in English, plus at most one script research/paley-315-route-select-check.py with its saved output research/paley-315-route-select-check.jsonl. Do not edit any other file. Square-order and reversed controls are binary64 finite evidence used only to retire estimates; they are not proofs and not counterexamples to the prime target.

## How the result changes the next decision
- If supported: A proof of the selected statement is frozen and sent to an independent audit in the same round; if it survives, the coordinator records which R314 obligation it pays or removes.
- If refuted: The refuted statement and its exact reason are recorded as a retired route, and the next round takes the next statement in the GPT ranking.
- If inconclusive: The strongest proved partial estimate and the first unpaid signed term are recorded as the new remaining obligation; retirements from the control screen are listed so they are not reopened.

## Read these sources

- research/round-313-acceptance.json (SHA-256 a941c638e14ab30885832bcdbae765f3f76d1404473c0ee2a8c1d7fc824a770a)
- research/round-314-acceptance.json (SHA-256 ea28032b3dfa9db9b67ddb5de09ee822b0294f9dddbb1a1838c45bb7710b7617)
- research/gpt-prime-signed-negative-work-314.md (SHA-256 1ad331e77119ada64541d59ae26bdc225bc4376711478d5ca54471834fd58c56)
- research/gpt-independent-audit-prime-signed-negative-work-314.md (SHA-256 22731df107630f64883ebaea2fd6204eafbba62053799c5ade421e49944c4d01)
- research/gpt-one-sided-cold-energy-reduction-311.md (SHA-256 04c27ee9d7689e4c59ad224c5d429660d6ea53f75c8079faaa321696c2b55354)
- research/gpt-square-dyadic-comparator-313.md (SHA-256 e497263fd1e21864f659efbe5bd3d0537037406f7812eb5eac1db7ca09d5e4db)
- coordination/drafts/round-296-square-order-control-check.py (SHA-256 94c69e8644f3fbd8da2d48f7521c2a111aad1485b136481b204b96a4a7b95e71)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

