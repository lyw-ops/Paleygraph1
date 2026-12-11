# Proposed research mission: gpt-fourier-packets-344

Coordinator record: coordination/round-343.json
Record SHA-256: d811c18d75f31782e53fec7089992bc7b2cab3f11bda96b6615574e111f1d4e3
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Can the ratio-deficit bound be turned into a quantitative loss for a specified growing family of signed multiplicative Fourier packets on D? First, in writing and before any proof: (a) the packet family, a set of real functions on D given by an explicit description in terms of multiplicative characters (for example sums of characters psi over a set Psi of growing size with prescribed coefficients, restricted to D), not covered by R342 line B2 (supports of at most 1.03 sqrt p points) or by the single-character test of the record; (b) the inequality, <f, M f> <= (1 - c)||f||^2 or an explicit weaker loss such as 1 - omega(p^(-1/2)), for every f in the family, with the constant; (c) the comparison with known bounds for that family: ||M|| <= 1, R325 Theorems A to D, R342 line B2 and Corollary F, the multiplicative Fourier identity of research/fourier.md, and what the three controls (squares, the quartic block X_4, intervals) give for the same family; (d) the mechanism by which an indicator statement about ratios of a set of about sqrt p points is to act on a signed packet (for example a level-set, sampling or positivity argument), and the exact step where sign cancellation could defeat it. Then attack the inequality for that family to a proof, a refutation, a proved barrier for a stated method class, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
R343 showed that the recorded square-root-scale statements about arbitrary point sets hold verbatim for the quartic block, which has an eigenvalue near 1, so they cannot prove U(c) as they stand. The line S audit found one recorded statistic that separates D from the quartic block and fails at squares: the ratio-deficit form of R342 line B2 (1). It is an indicator statement; whether it can bound a signed quadratic form on any growing family is the one question the auditor would reopen the campaign for. The user chose to spend round 344 on it.

## Current proof obligation
An input about D that fails for X_4 and at squares and bounds a signed quadratic form for spread vectors. Open lemma L343 (sqrt(p)(1 - lambda_max(M_p)) -> infinity) is a weaker rate target with no technique on record.

## Scope
Primes p = 1 mod 4; chi the quadratic character, T = [chi(x - y)/sqrt p] on F_p, Q the nonzero squares, D = D_+ = {x : chi(x) = chi(1 - x) = 1}, M the block of T on D, U(c) as in research/claude-a2-spectral-edge-325.md Section 0; the multiplicative Fourier description of T on Q and of D as in research/fourier.md. Proved input (agent acceptance): R342 line B2 (1), for every V in F_p with at least 0.99 sqrt p points both signs occur in proportion at least 0.06 among the differences; in ratio form, for A in Q with |A| = v >= 0.99 sqrt p, at least 0.06 v(v - 1) ordered pairs (x, y) of distinct points have y/x outside D. Controls that every step must pass: the statement must fail at squares q = r^2 (A = F_r^*), and must fail with D replaced by the nonzero fourth powers X_4 (the quartic control of R343, exact at p = 257, 1297, 65537), and an interval of (p - 5)/4 points is a third control. Excluded by the R332 filters: trace or moment proofs with term-by-term bounds valid over all fields (filter 4); a gap for all sets of a given size (filter 3); per-sum statements about Jacobi sums (filter 10); restatements of U(c), including the least-singular-value, quantitative Chebotarev and inverse-theorem forms (filter 13). Counts of disagreements at height one do not bound weighted energy (R343 line N audit). Statements labelled proved, cited, numerical or heuristic. Single call without repository access; the cited material is inlined. Output saved as research/gpt-fourier-packets-344.md with the raw output under coordination/drafts/.

## How the result changes the next decision
- If supported: A proved loss for a growing packet family: after the audit this is the first estimate on record for vectors spread over D; the user decides on round 345 for the extension to general spread vectors.
- If refuted: A refutation or a barrier for the mechanism: the U(c) campaign has no further question on record; the coordinator stops and the user decides between a route selection for another target and a pause.
- If inconclusive: The packet family, the inequality and the exact failing step are recorded; the auditor judges whether the statement is a restatement under filter 13 and whether another round is decidable.

## Read these sources

- research/round-342-acceptance.json (SHA-256 95973941a7b1bea39bbf2feeec0ca76efac7b720bb3312ba3ac0d07f02b3092e)
- research/round-343-acceptance.json (SHA-256 f63d1741aad949c3a9ea87267e4154e91c428157b615ac8fdc51dba263038e4b)
- research/gpt-independent-audit-scale-barrier-343.md (SHA-256 41909e5d93f7236df2fafba5ac2968922c7c02ab7cb5674c64a45b4108db45ba)
- research/claude-scale-barrier-343.md (SHA-256 39dc09400103d7d8b233d19dcea3b1aaa06b669804677ac1fa8f0e341a179ab2)
- research/gpt-density-scale-input-343.md (SHA-256 1530f7e5307136b377945a32693f2f5a4ecb34220a53b1421343c5c65cba3434)
- research/claude-independent-audit-density-scale-input-343.md (SHA-256 09dbf917f656ac543095a6cd83888e828df6669a5260a624fab7cfb1efe05f66)
- research/gpt-weighted-redei-342.md (SHA-256 e38bfbc80f84abbb73dff2645b09fb36f016cc65c3aab5080da270f4e587cc6e)
- research/claude-independent-audit-weighted-redei-342.md (SHA-256 989345c9a2b710f1e582887e89643ca6be951372e610b364cd489151dfc1108a)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

