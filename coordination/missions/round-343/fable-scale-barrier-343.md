# Proposed research mission: fable-scale-barrier-343

Coordinator record: coordination/round-342.json
Record SHA-256: 60109ee20ca9a64cf7150307c363b995302f3f681f86d0b5190b227c63bcf850
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Line S. Decide whether prime-specific inputs at the square-root scale can reach U(c). State exactly the class C of inputs: (i) every sign-statistic inequality on record for point sets of at most K sqrt p points, in every Moebius chart (R341 Theorem W and (1'), R342 line B2's sign balance and signed triangle bound for every set above 0.99 sqrt p, R342 Theorem W^s and Corollary F), and (ii) the field-general identities of T and M (T symmetric with zero diagonal and entries +-1/sqrt p, T^2 = I - J/p, the exact low traces of M, R325 Theorems A to D). Then prove one of the two: (a) a barrier: a family of symmetric sign patterns on a set of size about p/4 inside a pattern on p points that satisfies every member of C and has a unit vector spread over the set with Rayleigh quotient at least 1 - o(1); the coordinator's planted candidate is P(sign_xy = +1) = 1/2 + 2 s_x s_y/sqrt p for a balanced sign vector s, whose bias on K sqrt p points is of relative order p^(-1/2); the open part is whether it can be completed to satisfy (ii), in particular T^2 = I - J/p and the Moebius-chart statistics; or (b) the member of C, or the combination of members, that every such pattern violates, written as an inequality for delocalized vectors on D, with the first step of a proof of U(c) from it. If neither is reached, give the strongest partial result and the exact inequality at which the construction or the proof fails. Note that line B2's bound |H(h)| <= 0.88 s^3 + O(p) holds for masks of every mass s above sqrt p; say what, if anything, it implies at mass of order p.

## Why this call is worth making
R342 proved the first bound for every amplitude above sqrt p (line B2) and a barrier for the Wronskian class at 2 sqrt p (line A2). Both audits say U(c) is unchanged and that a gap at K sqrt p for every K does not give U(c). Before spending rounds on lemma (6) or Lemma H, the campaign needs to know whether any square-root-scale statement can control vectors spread over D. A barrier would redirect the campaign to density-scale inputs; a bridging constraint would be the first statement on record that links the two scales.

## Current proof obligation
The edge bound for unit vectors on D that are not concentrated within l2 distance 10^(-3) on 1.03 sqrt p coordinates, which is U(c) up to the constant. A gap on supports of K sqrt p points for every K would not give it: the constant decays with K and the computed near-top eigenvectors of M are delocalized (R325 Section 7); the step from K sqrt p to |D| = (p - 5)/4 is on record only as an inverse-theorem restatement (filter 13). No prime-specific input at density scale is on record.

## Scope
Primes p = 1 mod 4; chi the quadratic character, T = [chi(x - y)/sqrt p] on F_p, D = D_+ = {x : chi(x) = chi(1 - x) = 1}, M the block of T on D, U(c) as in research/claude-a2-spectral-edge-325.md Section 0. Proved inputs available (agent acceptance): R341 Theorem W and Corollary S, the Redei minor (1) and (1'), R342 line B2 (every amplitude on supports of at most 1.03 sqrt p points; the signed triangle bound |H(V)| <= 0.88 v(v - 1)(v - 2) for every V with |V| > 0.99 sqrt p, of any size, and its mask form), R342 line A2 (Lemma E, Theorem W^s, Corollary F, Theorem B). Every step says where it fails at squares q = r^2, where lambda_max(M) -> 1 (R325 identity (1.1), research/square-order-control.md). Excluded by the R332 filters: trace or moment proofs with term-by-term bounds valid over all finite fields (filter 4); a gap for all sets of a given size for the frequency operator (filter 3: a proposal must use the actual set); per-sum statements about Jacobi sums (filter 10); the quantitative Chebotarev, approximate-inverse and inverse-theorem forms of U(c) offered as answers (filter 13). A stop rule must be checked against known bounds: ||M|| <= 1, R325 Theorems A to D, the R341 indicator results for |A| <= K sqrt p, R342 line B2 and Corollary F. Statements labelled proved, cited, numerical or heuristic. Output: research/claude-scale-barrier-343.md and scripts research/paley-343-scale-*.py. A barrier must state its class exactly and verify every listed constraint for the model, exactly or with explicit probability bounds; a model that fails T^2 = I - J/p is a partial result, not a barrier.

## How the result changes the next decision
- If supported: Outcome (b), a bridging constraint: after the audit, R344 attacks the resulting inequality for delocalized vectors; lemma (6) becomes the supporting small-support step.
- If refuted: Outcome (a), a barrier: square-root-scale inputs are recorded as unable to reach U(c); lemma (6) and Lemma H are not assigned as steps toward U(c); R344 goes to the density-scale input chosen by line N or, if that line found none, the coordinator stops and reports.
- If inconclusive: The strongest partial model or inequality and the exact failing step are recorded; the auditor judges whether one more round on the same question is decidable.

## Shared proof obligations

- `cand:a2-spectral-edge-uc` — U(c) (research/claude-dispersion-proof-route-324.md, spectral form; research/claude-a2-spectral-edge-325.md, Section 0): there are c > 0 and p_0 such that for every prime p = 1 mod 4 with p >= p_0, lambda_max(M) <= 1 - c, where D = D_+ = {x in F_p : chi(x) = chi(1 - x) = 1} and M = [chi(x - y)/sqrt(p)] for x, y in D; equivalently <f, M f> <= (1 - c)||f||^2 for every f : D -> C.

## Read these sources

- research/round-341-acceptance.json (SHA-256 a3012cdaa948996ae2b441541b484d3f27fdab0d4c172df12a59279db748e127)
- research/round-342-acceptance.json (SHA-256 95973941a7b1bea39bbf2feeec0ca76efac7b720bb3312ba3ac0d07f02b3092e)
- research/gpt-weighted-redei-342.md (SHA-256 e38bfbc80f84abbb73dff2645b09fb36f016cc65c3aab5080da270f4e587cc6e)
- research/claude-independent-audit-weighted-redei-342.md (SHA-256 989345c9a2b710f1e582887e89643ca6be951372e610b364cd489151dfc1108a)
- research/claude-weighted-wronskian-342.md (SHA-256 38b699b2a34d37f934f021f7427c846a73793d81a4b3fcef45fe702b42c60572)
- research/claude-independent-audit-weighted-wronskian-342.md (SHA-256 3e31a11de52d007ca15e8a0d1053fc3af07e6a62de3bd1e2a57cc9c3a2781088)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)
- research/claude-dispersion-proof-route-324.md (SHA-256 1db15382f6dc6ba867694e5c9df61b61c87316cc23f406705c6cbb14915bcf0e)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/claude-weighted-stepanov-341.md (SHA-256 a651a2a9968fe4c916b8ff4eac0bbd6964439b32ebaff5903fc6e3f9fcfa3043)
- research/claude-independent-audit-weighted-stepanov-341.md (SHA-256 18ef529281947192bbf625c531e2db43cb2214cb9bba6ed5af8812df7b87671c)
- research/gpt-direction-theorems-341.md (SHA-256 d4c23d885446be0dcce5790cdbd5cdebd390bc58351b7a2c8ec397b08c0a653f)
- research/claude-second-audit-direction-theorems-341.md (SHA-256 4753fd101c3e6d16e6fa084968dad82517753886e4f04b48904655e0d8a5c453)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

