# Proposed research mission: codex-jacobi-injectivity-349

Coordinator record: coordination/round-348.json
Record SHA-256: 47cf01448be94ede627b345a6cedb3101989a6ed159284a37e6c87aac444d8dc
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Prove or refute, for all sufficiently large primes p = 1 mod 4: at t = p^(-1/5) the Jacobi hole E_t = {0} union {j : |k(j)| >= sqrt(1 - t^2)} (about p^(4/5)/pi characters of Q, notation of R347 and R348) is injective on D_-, that is, no nonzero function g on Q with Fourier support in E_t vanishes identically on D_-; equivalently lambda_min(A_t) > 0, equivalently F_{E_t, D_-} has full row rank. The statement is false at prime squares (the subfield vector 1_Z, Z = F_r^x). On record: R348 Theorem 5 with its audit (Loukaki Theorem A) proves injectivity of every hole up to about p/8 characters when n = (p - 1)/2 = 2 ell with ell prime; field-general coherence covers holes below about sqrt p / 2 characters; the Chebotarev and Tao theorems apply to groups of prime order only. Wanted in order: (A) a proof for all large primes, with whatever rate the proof gives; (B) a proof on an explicitly larger class of primes than n = 2 ell, with the exact class and the exact obstruction for the remaining primes; (C) a refutation by a prime or a family where such a g exists, verified exactly.

## Why this call is worth making
R348 left PG-A open with a determinant barrier (Theorem 2) and named qualitative injectivity at t = p^(-1/5) for general primes as open below PG-A and (35). It is the weakest prime-specific statement at density scale (about p^(4/5) modes, while every proved prime-specific input on record acts on about sqrt p points or modes), it is false at squares, it is not covered by the determinant barrier (which bars only absolute determinant extraction of a rate), and R348 proved it on one factorization class by a CRT-plus-Tao argument that may extend. The user chose this round over a pause.

## Current proof obligation
As after R347: EH at fixed width, and before it (35); below (35), PG-A, or even injectivity at t = p^(-1/5) for general primes. The relative cofactor estimate (77) is PG-A up to a factor e, not a new input. A proof must exclude a single approximate kernel direction at about p^(4/5) modes (the exact direction 1_Z at squares) and separate S from the quartic block; at the moving density p^(-1/5) placement of the hole is not proved necessary (R347 Theorem 9 covers fixed density only). No technique on record addresses this.

## Scope
One Codex CLI session on gpt-6.3-astra (reasoning effort high) with repository access; it may run code and must record exact commands. Prove or stop; not a route selection, not a survey, no new campaign. Controls for every step: prime squares (a step toward the claim must fail there), the quartic block X_4 or a square dilate in place of D_- (R347 Section 5.1), and an arbitrary hole of the same cardinality (an argument valid for every hole of this size on the genuine mask is legitimate, as R348 Theorem 5 is; say whether each step uses the specific hole E_t or only its size). Labels: [P] proved, [C] cited with exact place, [N] numerical or heuristic; every gap marked. Output: research/codex-jacobi-injectivity-349.md ending with a section '## Verdict', scripts as research/paley-349-worker-*.py; no other repository file is changed and nothing is committed. Later rounds need the user's authorization.

## How the result changes the next decision
- If supported: Qualitative injectivity at t = p^(-1/5) is proved for all large primes: after an independent audit it is recorded as a proved prime-specific step at density scale below PG-A and (35); whether EH counts as weakened is the auditor's assessment; the next decision (a rate, PG-A through (77), or a pause) goes to the user.
- If refuted: A counterexample at a prime or in a family is verified exactly: EH at t = p^(-1/5), PG-A and (35) fail as posed on those primes; the record says so and the user decides between a pause and a different route.
- If inconclusive: The exact class of primes covered and the exact obstruction for the rest (for example smooth n) are recorded after the audit; with a third round without progress the mission export refuses until the user records a stall decision.

## Read these sources

- research/round-347-acceptance.json (SHA-256 6c0097dbf3f7b92691903613ca60a3cb04648941a9d34fa7cf8dafd591db18e2)
- research/round-348-acceptance.json (SHA-256 53b77b3f95a27173458900d1cbb95c6d8580f7e2e18a6790a576de168d6fa709)
- research/gpt-polynomial-gap-348.md (SHA-256 47d8ef9da8391790e5810d6b629cd27bccd3f8f933ac14eb23341c6266f43017)
- research/gpt-independent-audit-polynomial-gap-348.md (SHA-256 8574473b092d9b49cf0cea7ee1eb9e7209609e441d2ba521a98abee3e7c92155)
- research/gpt-route-selection-347.md (SHA-256 484d06190cdf7f7a688d09df7d77b89e616af328b52c17f30e5f26e21807ea48)
- research/claude-independent-audit-route-selection-347.md (SHA-256 857b70a7b83aa58c5c1c0fa203d68036d89be70190d8c3eb526fcbb5f8b6baca)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/claude-scale-barrier-343.md (SHA-256 39dc09400103d7d8b233d19dcea3b1aaa06b669804677ac1fa8f0e341a179ab2)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/paley-348-coordinator-replay.py (SHA-256 61dae7326c5ee57fd57d3e1ad426f32a1e573761deca72af936c5f515c210c8e)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

