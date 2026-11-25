# Proposed research mission: weighted-hp-feasibility

Coordinator record: coordination/round-194.json
Record SHA-256: 0b78342184afedf9f6317d8c3b05ca779f9ba257121832a7de43e8ec4390bac9
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Is there an inequality of Hanson-Petridis type for positive-definite functions: for f on the group Q of nonzero squares of F_q with f(1) = 1, nonnegative Fourier transform and support in {1} and D_+, a bound sum f <= (1+o(1)) sqrt(q/2) obtained from the Hanson-Petridis auxiliary polynomial (Yip's hyper-derivative form at q = p^k), equivalently an explicit dual-feasible spectrum built from it? First deliverable: either such an inequality for a restricted class (for example f a nonnegative combination of clique indicators), with a proof, or a numerical falsification of each natural candidate certificate against the certified LP optima.

## Why this call is worth making
(U) at the exact constant is the weighted form of the Hanson-Petridis clique bound, the only known argument that reaches the constant sqrt(q/2) and, by Yip, one that extends to p^k with p to infinity. Round 194 withdrew the NS-or-P branching, so the (U) side currently has no stated first step.

## Current proof obligation
(U) is open in every class, including primes. Not known: whether a Hanson-Petridis type inequality holds for positive-definite functions supported on {1} and D_+ (equivalently an explicit dual-feasible spectrum built from the Stepanov auxiliary polynomial). At 5^3, 5^5, 5^7 the LP value stays near sqrt n where Yip's bound loses about 17 percent.

## Scope
Mathematics with numerical tests; (U) only; classes: primes, and p^k with k odd fixed and p to infinity. Not an attempt to prove the target. Read Hanson-Petridis and Yip arXiv:2004.01175 Theorem 1.7 at source and state exactly which step uses that the set is a clique (indicator structure). Controls: at q = r^2 every candidate inequality must be violated by f = indicator of F_r^x (value r - 1), and this must be shown, not assumed; at non-square prime powers compare with the certified theta_+(13^3) = 33.264 and theta_+(17^3) = 49.889, and record the expected loss at 5^3, 5^5, 5^7 (7.570, 40.060, 197.07 against Yip's 9.50, 46.52, 231.6). A candidate that does not fail at squares is rejected. Keep proved statements, conditional statements and numerical evidence apart.

## How the result changes the next decision
- If supported: If an inequality is proved for a restricted class of positive-definite functions: record its exact class and constant, and ask next how far the class is from the LP optimisers found numerically.
- If refuted: If every natural candidate is falsified numerically or the method provably needs indicator structure: record the obstruction precisely; the (U) side then has no route through Stepanov-type polynomials and the roadmap's stop rule applies to that tool family.
- If inconclusive: If neither a proof nor a falsification is obtained: record which step of the Hanson-Petridis argument fails to extend and what statement would repair it, with its test at the square control.

## Read these sources

- research/round-193-acceptance.json (SHA-256 1e3ac2cba2d4d3e7a06473416d93c4d754684cae3f119ca2d979b24910476d6a)
- research/round-194-acceptance.json (SHA-256 7a5cc1e05eb99e621c5ce039e2e787fa91429ae0ea5973bcb740cc607c87c24d)
- research/native-claude-audit-194.md (SHA-256 08ca20a7ea72dfaf4c3a357e5bb39678cf1dc0db1947d4431a82cf78fad03fb1)
- research/native-claude-purity-and-prime-power-literature-194.md (SHA-256 b2a6251b521b434944598c329ba670ff83ba651061a384f947548eb4e7746e07)
- research/native-claude-ns-universality-certified-194.md (SHA-256 dd34cda1fd3ea07cebb51428a84faac6856e2d5f6df25e44adbb4a165537a3ee)
- research/paley-194-nsuniv-table.csv (SHA-256 e2423a8ffa259dc890b0423ac9b1b1599961365b174ea67f6be30ab0f806d518)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- coordination/roadmaps/roadmap-v2-corrections-2026-11-24.md (SHA-256 1ee8019db80e181d2efa9fcd72c07c8fa120e321f7bdfd08b0e48296ae1c6c85)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

