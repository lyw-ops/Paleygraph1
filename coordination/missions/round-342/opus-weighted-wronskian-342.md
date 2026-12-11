# Proposed research mission: opus-weighted-wronskian-342

Coordinator record: coordination/round-341.json
Record SHA-256: 9f9ebbb7fe4bde6ab1c0473e24a2d682acbad1fda5b60778ccf594a148d99756
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line A2. Extend the R341 line A Wronskian Stepanov scheme (Theorem W and its character-sum form, Corollary S) from indicators of sets to weighted test functions, toward U(c). Choose one target inside this family, for example the two-level Lemma 2L with a corrected statement, a bound for every nonnegative f, or a bound for every f with at most K distinct values or a bounded ratio of values on its support, uniformly in p, stated as <f, M f> <= (1 - c_K)||f||^2 with explicit c_K. Say exactly how the target pays toward U(c) (which reduction from a general f, including sign changes, remains), give a first step that one round can prove or refute and a stop rule checked against known bounds, then attack the first step to a proof, a refutation or a proved barrier for a stated method class, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
R341 proved RNC and M1 at primes by two independent methods (agent acceptance), which settles the indicator case of U(c). Both auditors name the weighted extension (functions in place of indicators) as what separates RNC from U(c); the line A audit found the proposed stop rule for Lemma 2L unsound (C3), so the next step must come with a corrected rule. The user chose this target for R342.

## Current proof obligation
U(c) (weighted form; indicator case proved), an inverse theorem from near-extremal vectors to near-cliques, the diffuse half of C24; RNC does not discharge the structured half of C24 (line A audit C4). Human reading of lines A and B before outside use; second check of the B2 auditor's additions (1') and thresholds.

## Scope
Primes p = 1 mod 4; D = D_+, M and U(c) as in R325 Section 0; by R325 Theorems A and B, U(c) is equivalent to the same statement for the centred matrix. The indicator case (f the indicator of a subset of D) follows from R341 (line A Corollary S and Corollary R; line B (1')); U(c) itself is open. Every step says where it fails at squares q = r^2, where lambda_max(M) -> 1 (R325 identity (1.1), research/square-order-control.md). Excluded by the R332 filters: trace or moment proofs with term-by-term bounds valid over all finite fields (filter 4, R325 Proposition E); the quantitative Chebotarev, approximate-inverse and inverse-theorem forms of U(c) as answers (filter 13). The stop rule must be checked against known bounds, including the indicator case, the trivial bound ||M|| <= 1, R325 Theorems A to D, and perturbation from the indicator case at small weights (the R341 line A audit, correction C3, showed that a rule of the form 'some saving for some two-level weight' is met by known tools). Statements labelled proved, cited or numerical. Output: research/claude-weighted-wronskian-342.md and scripts research/paley-342-wronskian-*.py.

## How the result changes the next decision
- If supported: The first step is proved: after an independent audit, the weighted class reached and the reduction left to U(c) go to the user with the next step.
- If refuted: A refutation or a barrier for the stated weighted class is recorded with its scope; the user decides whether the line continues by the Redei route alone or stops.
- If inconclusive: The strongest weighted estimate and the exact failing inequality are recorded as the open lemma, after the audit has checked the stop rule against known bounds.

## Shared proof obligations

- `cand:a2-spectral-edge-uc` — U(c) (research/claude-dispersion-proof-route-324.md, spectral form; research/claude-a2-spectral-edge-325.md, Section 0): there are c > 0 and p_0 such that for every prime p = 1 mod 4 with p >= p_0, lambda_max(M) <= 1 - c, where D = D_+ = {x in F_p : chi(x) = chi(1 - x) = 1} and M = [chi(x - y)/sqrt(p)] for x, y in D; equivalently <f, M f> <= (1 - c)||f||^2 for every f : D -> C.

## Read these sources

- research/round-340-acceptance.json (SHA-256 585512862d6b2927b3d38dc76773fb148342f5fe7b7b72558b21670401657725)
- research/round-341-acceptance.json (SHA-256 a3012cdaa948996ae2b441541b484d3f27fdab0d4c172df12a59279db748e127)
- research/claude-weighted-stepanov-341.md (SHA-256 a651a2a9968fe4c916b8ff4eac0bbd6964439b32ebaff5903fc6e3f9fcfa3043)
- research/claude-independent-audit-weighted-stepanov-341.md (SHA-256 18ef529281947192bbf625c531e2db43cb2214cb9bba6ed5af8812df7b87671c)
- research/gpt-direction-theorems-341.md (SHA-256 d4c23d885446be0dcce5790cdbd5cdebd390bc58351b7a2c8ec397b08c0a653f)
- research/claude-second-audit-direction-theorems-341.md (SHA-256 4753fd101c3e6d16e6fa084968dad82517753886e4f04b48904655e0d8a5c453)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-robust-near-clique-326.md (SHA-256 f10c58cde9d6235535fcb4326e629735deb7d103f039ad6ca624e3e3e2ee007b)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

