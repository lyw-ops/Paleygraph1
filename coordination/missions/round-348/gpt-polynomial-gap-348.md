# Proposed research mission: gpt-polynomial-gap-348

Coordinator record: coordination/round-347.json
Record SHA-256: 97da19a68734324073afc0e04a58b42efa9cfb823def3f8b1c9de298df7945d2
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove or refute a polynomial-rate, prime-specific uncertainty bound at density scale, the weakest statement that would show arithmetic acting above sqrt p modes. Notation of R347: p = 1 mod 4 prime, r = sqrt p, n = (p - 1)/2, Q the squares, D_+ and D_- the squares x with chi(1 - x) = 1 and -1, S = {1} union D_+, k(j) = r^(-1) sum over Q of chi(1 - x) j(x), E_t the constant character together with the characters j with |k(j)| >= sqrt(1 - t^2), A_t = (2/n) F_{E_t, D_-} F_{E_t, D_-}^* the Gram matrix of R347 Lemma 6. Primary statement (PG-A): there is a fixed K with lambda_min(A_t) >= p^(-K) at t = p^(-1/5) for all large primes; equivalently every function in the span of the characters of E_t has at least p^(-K)/2 of its l^2 mass on D_-. It is false at prime squares (lambda_min = 0, the subfield vector) and the hole has about p^(4/5)/pi modes, far above the coherence range of about sqrt p / 2 modes. Secondary statement (PG-T): 1 - lambda_max(T_{D_+}) >= p^(-K) for the compression of the normalized Paley matrix to D_+ (a polynomial-rate form of R325 Theorem D; implied with K = 7/5 by the open lemma (35) of R347). Decide its status over every finite field of order q = 1 mod 4: numerically the gap is about 0.5/sqrt q at prime squares and about 0.13 to 0.18 at primes, so it may be a field-general statement with K = 1/2; prove it, field-general or at primes, or show why neither is within reach. Outcomes wanted, in order: a proof of PG-A (any fixed K, or any bound better than exponential in sqrt p); a proof of PG-T with its exact dependence on the field; a refutation or a proved barrier for a named method class; otherwise the strongest partial bound with the exact failing inequality.

## Why this call is worth making
R347 put on record a direct criterion for (G), the exact-hole extension EH (Theorem 4), whose first step is empty at tested primes and whose prime-specific input (the rank of the cross-block, Lemma 2) is per-sum and mask-free. The audit judged the worker's open lemma (35) not a one-round question and named the polynomial lower bound as the right question: the record has R325 Theorem D with no rate and only exponentially small rates from norm arguments (R200 (5), R347 Corollary 8). Four campaigns (R340, U(c), JR, EH) stopped at the same wall, the absence of any prime-specific input above sqrt p points or modes; a polynomial-rate bound for a density-scale minor would be the first such input, and a proved barrier would say why the arithmetic of Chebotarev type cannot be made quantitative here. The user chose this question for round 348.

## Current proof obligation
EH at fixed width, and before it the open lemma (35): n max over S of |f| <= 10 times the sum over j outside E of |f^(j)| for every complex f supported on S, with E the constant mode and the modes with |k(j)| >= sqrt(1 - p^(-2/5)), about p^(4/5)/pi modes. By the audit, (35) implies 1 - lambda_max(T_{D_+}) >= p^(-7/5)/50 (not on record), its proposed construction passes through a two-sided U(c) at the relevant width, and a proof must use the placement of the actual hole relative to S, separate S from the quartic block X_4 at density scale and exclude a single near-kernel direction (1_Z at squares). No technique on record addresses this; filter 13 applies in substance. Finite evidence: the true price at a = 1 is 1.3 to 2.1 at p <= 10009 at widths p^(-1/5) and 0.1 to 0.3, with no growth in p; the actual hole behaves like a random hole of its size.

## Scope
A proof attempt, not a survey and not a new route selection. One call without repository access; the cited material is inlined and hashed in the manifest. Controls every step must pass: prime squares q = r^2 (PG-A false exactly; PG-T holds numerically with gap about 0.5/sqrt q, so a step toward PG-A must fail at squares and a step toward PG-T with K < 1/2 must fail there); the quartic block X_4 and its translates in place of the mask (R343 and R347 Section 5.1: pairs j, j + zeta inside the hole; the worker must say what rate, if any, survives on X_4); a multiplicative-log interval; arbitrary holes of the same cardinality (R347 Theorem 9); the trivial and recorded bounds (coherence below sqrt p / 2 modes, the determinant bound of R347 Lemma 2, R200 (5), Corollary 8) must be stated for the quantity first, and a result they already give does not count. Excluded: a new target or a reformulation; fixed-gain statements (U(c), EH at fixed width); the open lemma (35) with constant 10 as such. Statements labelled proved, cited, numerical or heuristic. Output: research/gpt-polynomial-gap-348.md from the raw API output saved under coordination/drafts/.

## How the result changes the next decision
- If supported: PG-A is proved at primes with a polynomial or sub-exponential rate: after an independent audit it is recorded as the first prime-specific input above sqrt p modes, and the coordinator proposes round 349 on the step from it toward (35) or the extension price, within the user's grant.
- If refuted: A refutation or a barrier for a named method class is proved: it is recorded with its scope, round 349 is not used, and the user decides between a pause and a different kind of round.
- If inconclusive: Only PG-T or a field-general bound is obtained, or a partial estimate: the exact failing inequality is recorded; round 349 is not used before the coordinator reports to the user.

## Read these sources

- research/round-346-acceptance.json (SHA-256 21722daba914b19bd5476e162e3c3f0f19be37075d85bddd4f2843c0ce4dba64)
- research/round-347-acceptance.json (SHA-256 6c0097dbf3f7b92691903613ca60a3cb04648941a9d34fa7cf8dafd591db18e2)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)
- research/claude-independent-audit-route-selection-347.md (SHA-256 857b70a7b83aa58c5c1c0fa203d68036d89be70190d8c3eb526fcbb5f8b6baca)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/gpt-hoffman-strictness-200.md (SHA-256 eaa57eef995edd2b43117b78242411955dea9f7bec5d70d6be2d994b689dac4c)
- research/gpt-route-selection-347.md (SHA-256 484d06190cdf7f7a688d09df7d77b89e616af328b52c17f30e5f26e21807ea48)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

