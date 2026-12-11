# Proposed research mission: gpt-weighted-redei-342

Coordinator record: coordination/round-341.json
Record SHA-256: 9f9ebbb7fe4bde6ab1c0473e24a2d682acbad1fda5b60778ccf594a148d99756
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line B2. Extend the R341 line B Redei-remainder minor (inequality (1) and the sharpened (1') of the second audit) from the indicator of A x A to weighted point sets or functions, toward U(c). Choose one target inside this family, for example a weighted direction inequality whose specialization to f on D bounds <f, M f>, or a bound for every nonnegative f or every f with at most K values, uniformly in p, with explicit constants. Say exactly how the target pays toward U(c) (which reduction from a general f remains), give a first step that one round can prove or refute and a stop rule checked against known bounds, then attack the first step to a proof, a refutation or a proved barrier for a stated method class, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
R341 line B proved C25, M1 and RNC by a (k+1)-column Redei minor whose prime-specific input is that zero derivative and degree below p force constancy; the second auditor names a weighted form of the minor as the natural next question, since it is what separates RNC from U(c). A second, independent method on the same target guards against one route failing for method-specific reasons. The user chose this target for R342.

## Current proof obligation
C18 (codes with (1/2 + eps) n words) unchanged.

## Scope
Primes p = 1 mod 4; D = D_+, M and U(c) as in R325 Section 0; by R325 Theorems A and B, U(c) is equivalent to the same statement for the centred matrix. The indicator case (f the indicator of a subset of D) follows from R341 (line A Corollary S and Corollary R; line B (1')); U(c) itself is open. Every step says where it fails at squares q = r^2, where lambda_max(M) -> 1 (R325 identity (1.1), research/square-order-control.md). Excluded by the R332 filters: trace or moment proofs with term-by-term bounds valid over all finite fields (filter 4, R325 Proposition E); the quantitative Chebotarev, approximate-inverse and inverse-theorem forms of U(c) as answers (filter 13). The stop rule must be checked against known bounds, including the indicator case, the trivial bound ||M|| <= 1, R325 Theorems A to D, and perturbation from the indicator case at small weights (the R341 line A audit, correction C3, showed that a rule of the form 'some saving for some two-level weight' is met by known tools). Statements labelled proved, cited or numerical. The worker has no repository access; the dossier is inlined and hashed in the manifest. Output: research/gpt-weighted-redei-342.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: The first step is proved: after an independent audit, the weighted class reached and the reduction left to U(c) go to the user with the next step.
- If refuted: A refutation or a barrier for the stated weighted class is recorded with its scope; the user decides whether the line continues by the Wronskian route alone or stops.
- If inconclusive: The strongest weighted estimate and the exact failing inequality are recorded as the open lemma, after the audit has checked the stop rule against known bounds.

## Shared proof obligations

- `cand:a2-spectral-edge-uc` — U(c) (research/claude-dispersion-proof-route-324.md, spectral form; research/claude-a2-spectral-edge-325.md, Section 0): there are c > 0 and p_0 such that for every prime p = 1 mod 4 with p >= p_0, lambda_max(M) <= 1 - c, where D = D_+ = {x in F_p : chi(x) = chi(1 - x) = 1} and M = [chi(x - y)/sqrt(p)] for x, y in D; equivalently <f, M f> <= (1 - c)||f||^2 for every f : D -> C.

## Read these sources

- research/round-340-acceptance.json (SHA-256 585512862d6b2927b3d38dc76773fb148342f5fe7b7b72558b21670401657725)
- research/round-341-acceptance.json (SHA-256 a3012cdaa948996ae2b441541b484d3f27fdab0d4c172df12a59279db748e127)
- research/gpt-direction-theorems-341.md (SHA-256 d4c23d885446be0dcce5790cdbd5cdebd390bc58351b7a2c8ec397b08c0a653f)
- research/claude-independent-audit-direction-theorems-341.md (SHA-256 70359a333135dded33da358185c7d35afa50994f46a299cbddf11c5fd6ceec8a)
- research/claude-second-audit-direction-theorems-341.md (SHA-256 4753fd101c3e6d16e6fa084968dad82517753886e4f04b48904655e0d8a5c453)
- research/claude-weighted-stepanov-341.md (SHA-256 a651a2a9968fe4c916b8ff4eac0bbd6964439b32ebaff5903fc6e3f9fcfa3043)
- research/claude-independent-audit-weighted-stepanov-341.md (SHA-256 18ef529281947192bbf625c531e2db43cb2214cb9bba6ed5af8812df7b87671c)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

