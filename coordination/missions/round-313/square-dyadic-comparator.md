# Proposed research mission: square-dyadic-comparator

Coordinator record: coordination/round-312.json
Record SHA-256: b9c936bfabf9853f9dfacc200f45d506cd179d882e39a37c05c05fe21a0d1750
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can the actual midpoint orbit on genuine square orders be bounded by E_u <= C(u^(1-delta)+u^2/r) for some absolute C,delta>0 for all dyadic u<=L, or by an independently obtained upper estimate that directly pays the late dyadic sum in R312 (7)? Test the strict-to-soft gap route via the negative hard comparator and the actual damped fixed point. If that fails, identify an explicit scale, obstruction or new bound.

## Why this call is worth making
R312 shows that the critical terminal lower bound follows from an explicit finite dyadic energy budget. Existing R306 and R308 comparisons retain the mark and control true undamped prefixes, but have yet to pay the late dyadic sum. A square proof of a uniform upper bound past fixed depth would close that route.

## Current proof obligation
Prove the strict upper bound in R312 (7) under the original genuine-square hypotheses. It suffices to prove E_u=O(u^(1-delta)+u^2/r) uniformly through L, with a fixed delta>0. Prove the separate ordinary-square negative-energy control independently.

## Scope
q=r^2, r any odd prime power, n=(r^2-1)/2, T=ceil(n^(1/3)), b=4T, L=largest power of two <=b, genuine ordinary +K, unit soft root and no bulk floor, zero start. Keep the actual full energy E_u=||x_u||^2 and the precise order d fixed, r->infinity, then d->infinity in R312 (7). At a scale u the R306 transfer can be run with h=u and comparison prefix length u, so an admissible sufficient gap estimate is G_-(u)=O(u^(-delta)+u/r) at eta=1/u, t=1/(2u). Retain the original hard feasibility and actual soft optimum and seek new control on those two values. Identify any reuse of earlier fixed-depth or R306 estimates. A counterexample must specify whether it addresses the comparator, a generalization, or genuine squares.

## How the result changes the next decision
- If supported: A uniform budget below the R312 threshold proves the reversed terminal control on the whole genuine-square family.
- If refuted: An explicit counterexample or lower scale obstruction retires the named comparator input while keeping the exact threshold and square endpoint open.
- If inconclusive: Record the sharpest supported bound and first unpaid quantitative premise. Then prioritize a distinct arithmetic input for the ordinary-prime one-sided energy.

## Read these sources

- research/round-311-acceptance.json (SHA-256 714512cdd073e63dc1d4d1b72a939def6a02fbd8826449bd9cdac623a353e019)
- research/round-312-acceptance.json (SHA-256 5eecf6d07cae79aca9d5f5790cc9fe9d87ae2e30a17aa8c5e75d9155b3e33e9c)
- research/gpt-genuine-square-critical-comb-margin-312.md (SHA-256 9648be5d8615d3a8d3ee49ab605c98902d527317a07e47b9fba0369f64d22bbb)
- research/gpt-independent-audit-square-critical-comb-margin-312.md (SHA-256 b9783cd9fc3e2256f285c61482d184e7febe7d1ccb0083bd052ea5a377c75775)
- research/gpt-review-wide-gap-transfer-square-306.md (SHA-256 65dc073732dc6bd9cfdbd89abbbfb802fb2e109634d52b953fe6f6e09ecb4f88)
- research/gpt-review-direct-optimizer-energy-308.md (SHA-256 333fcba253fcd6bc4837c0df623aa3ab21f7edbedff0fdf1617cf7ff381a009f)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

