# Proposed research mission: prime-signed-negative-work

Coordinator record: coordination/round-313.json
Record SHA-256: 3ae428c31063d0668e2454b75c28e1649fa59d856debab16d4f3096210abbf6f
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Freeze the receiver mask D_b on the off-root sites where x_b<0. Derive exactly how the corresponding signed work compares with the moving negative mask (5) and the actual N_b. Can the resulting restricted movement sum sum_{t<b} ||D_b(x_{t+1}-x_t)||^2 be bounded by o(sqrt(T)) on the genuine ordinary prime orbit, or can the genuine ordinary kernel pay an explicit term of the frozen-mask signed commutator at that scale? Test any shortcut on both square orientations. If the estimate resists, isolate a smaller quantitative obstruction or refute a precise simplification.

## Why this call is worth making
This directly targets the R311 one-sided prime estimate and avoids the failed square strict-to-soft gap. A fixed mask removes its time variation but still depends on the actual terminal state. Establish whether its additional movement charge is subcritical before treating it as equivalent to terminal energy.

## Current proof obligation
For all p=1 mod 4 prime, n=(p-1)/2, T=ceil(n^(1/3)), b=4T, ordinary +K true zero-start orbit with unit soft mark, prove its bulk negative energy N_b=o(sqrt(T)). The original credited first tail keeps both endpoints, complete credit and fixed thresholds.

## Scope
All genuine p=1 mod 4 with n=(p-1)/2, T=ceil(n^(1/3)), b=4T, ordinary symmetric convolution K and actual x_0=0, x_(t+1)=(x_t+K Phi(x_t))/2 with unit soft mark and zero bulk floor. Off-root D_b follows its actual negative endpoint. Keep the mark in Phi and the mean term in K^2=I-J. For each t set H_t=K Phi(x_t); the frozen quadratic term is one half of sum D_b(i)(H_t(i)^2-x_t(i)^2). Keep sums signed, at the same horizon. The original delayed criterion uses a=floor(sqrt(T)), warm bulk floor 1/(nT), full credit and every fixed eta>0. Genuine squares with both orientations are controls. If using an abstract reflection, specify exactly which properties are lost and only refute the corresponding abstract shortcut. Do not use a running maximum as an endpoint lower bound. Exact proofs, conditional estimates and numerical evidence retain distinct scopes.

## How the result changes the next decision
- If supported: If movement is subcritical the frozen-mask budget is equivalent to the endpoint bound at the target scale. A full upper bound on the frozen work would pay the R311 criterion; a partial bound identifies the residual estimate.
- If refuted: Retire the refuted simplification and retain the full signed expression and its exact hypotheses. A reversed-square or abstract failure does not decide the original prime bound.
- If inconclusive: Record the strongest analytic estimate with its full quantifiers, and the first unpaid signed term. End the authorized dispatch window after R314.

## Read these sources

- research/round-312-acceptance.json (SHA-256 5eecf6d07cae79aca9d5f5790cc9fe9d87ae2e30a17aa8c5e75d9155b3e33e9c)
- research/round-313-acceptance.json (SHA-256 a941c638e14ab30885832bcdbae765f3f76d1404473c0ee2a8c1d7fc824a770a)
- research/gpt-one-sided-cold-energy-reduction-311.md (SHA-256 04c27ee9d7689e4c59ad224c5d429660d6ea53f75c8079faaa321696c2b55354)
- research/gpt-independent-audit-square-dyadic-comparator-313.md (SHA-256 104d24c941775cbd58ba9c5a2a3fc16170142881f5217429a2cde93cb96c7381)
- research/gpt-square-dyadic-comparator-313.md (SHA-256 e497263fd1e21864f659efbe5bd3d0537037406f7812eb5eac1db7ca09d5e4db)
- research/gpt-review-direct-optimizer-energy-308.md (SHA-256 333fcba253fcd6bc4837c0df623aa3ab21f7edbedff0fdf1617cf7ff381a009f)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

