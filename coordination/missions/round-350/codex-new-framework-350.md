# Proposed research mission: codex-new-framework-350

Coordinator record: coordination/round-349.json
Record SHA-256: 70d65e48c918505d4bf14c364bd2dadd9a3d98b8428e5a1584a27f14ae6662f4
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Design a new framework toward the fixed-gain milestone (G), theta_+(p) <= c sqrt p with c < 1 for all large primes p = 1 mod 4, or toward Conjecture 26 (theta_+(p)/sqrt n -> 1, n = (p - 1)/2), that is not a choice among the recorded routes (S1 and C24, U(c), JR, EH with PG-A and INJ, the R340 fourth moment) and not a restatement of any of them, and attack its first step. First diagnose, from the record, why the campaigns since R340 met one wall (proved prime-specific inputs act at about sqrt p points or modes, or are qualitative, while every target needs a quantitative statement at density scale) and which assumptions shared by those routes the wall depends on (for example: working through the theta_- Fourier LP and an explicit feasible row; reducing to a spectral statement on a subset of Q; using only Jacobi-sum or character-sum inputs). Then state a framework that drops or replaces at least one of those assumptions: the object it works with, the chain of implications to (G) or Conjecture 26 with every link labelled proved, cited or open, the one key open lemma, the prime-specific input it needs, the scale at which that input must act and why that input is not known to be out of reach, and the controls (failure at squares q = r^2, where theta_+ = r - 1; the quartic block or square dilates where relevant). Then push the first step of the framework to a proof, a refutation, or the strongest partial result with the exact failing inequality, using computation where it helps. If after the diagnosis no framework passes the square control and the scale test, say so plainly with the reasons, instead of proposing a weak one.

## Why this call is worth making
Three rounds without progress (347 to 349) after five campaigns (R340; U(c) in R342 to R344; JR in R345 and R346; EH in R347 with PG-A in R348 and INJ in R349). The R349 audit, like those of R346 to R348, finds no route on record on which a further round with the inputs on record can remove or weaken an obligation toward (G). The user paused the campaigns and asked GPT Astra 6.3 on the user's Codex to design a new framework. Results proved along the way that a new framework may use: R341 (RNC, M1, C25 at primes), R342 (line B2, Corollary F), R346 Lemma 3 and Theorem 2, R347 Theorem 4 (an exact-hole extension of price C at width t gives theta_+ <= (1 - t^2/(4C))(sqrt p - 1)), R348 Theorems 1, 2, 6 and 10 to 12, R349 Lemma 1 and Theorem 3 (a rectangular rank criterion; injectivity of the Jacobi hole when (p - 1)/2 has a prime factor above (41/6) sqrt p).

## Current proof obligation
As after R348: EH at fixed width, and before it (35); below (35), PG-A, whose missing step is the quantitative relative minor estimate (77) of R348. INJ itself remains open for primes with P^+((p - 1)/2) < C sqrt p (conjectured density about 0.31): Lemma 2's estimates overlap when n has two or more medium prime factors, a composite block has no single residue characteristic, and the finite-characteristic criterion (6) of the report has no mechanism linking the archimedean hole to the F_p-rank. Closing it would not change EH, (35) or PG-A.

## Scope
One Codex CLI session on gpt-6.3-astra (reasoning effort high) with repository access; it may run code and must record exact commands. A framework design plus a first-step attack, not a survey and not a pick among recorded routes: at most 60 lines for the diagnosis and the framework, then the attack. Labels: [P] proved, [C] cited with exact place, [N] numerical or heuristic; every gap marked. The literature check comes first: if (G), Conjecture 26 or the key lemma is known or refuted in the literature, say so with the reference. Controls: squares q = r^2 for every step toward (G); filters 1 to 13 of research/claude-route-status-audit-332.md; the scale test of R347. Output: research/codex-new-framework-350.md ending with a section '## Verdict', scripts as research/paley-350-worker-*.py; no other repository file is changed and nothing is committed. Later rounds need the user's authorization.

## How the result changes the next decision
- If supported: A framework passes the diagnosis, the square control and the scale test and its first step is proved: after an independent audit the framework, its key lemma and a proposed round budget with a stop rule go to the user.
- If refuted: No framework passes, or the first step is refuted: the reasons are recorded after the audit, and the user decides between a longer pause and a different kind of work.
- If inconclusive: The framework and the exact failing inequality of its first step are recorded after the audit as an open lemma; the user decides whether to authorize rounds on it.

## Read these sources

- research/round-348-acceptance.json (SHA-256 53b77b3f95a27173458900d1cbb95c6d8580f7e2e18a6790a576de168d6fa709)
- research/round-349-acceptance.json (SHA-256 d25235c3f303298fadda049ce843987ea5cce15b4fc07929c0eee9cc695d562d)
- research/codex-jacobi-injectivity-349.md (SHA-256 6d16dc0197b1199ef9c8bee7b9575d704db5fbb72b349e5a31fa1ec71bab3280)
- research/claude-independent-audit-jacobi-injectivity-349.md (SHA-256 e3187a4289386622c259388bd2e4380d16370e67c044d9cb3d6582bc9de4f0d4)
- research/gpt-polynomial-gap-348.md (SHA-256 47d8ef9da8391790e5810d6b629cd27bccd3f8f933ac14eb23341c6266f43017)
- research/gpt-independent-audit-polynomial-gap-348.md (SHA-256 8574473b092d9b49cf0cea7ee1eb9e7209609e441d2ba521a98abee3e7c92155)
- research/gpt-route-selection-347.md (SHA-256 484d06190cdf7f7a688d09df7d77b89e616af328b52c17f30e5f26e21807ea48)
- research/claude-independent-audit-route-selection-347.md (SHA-256 857b70a7b83aa58c5c1c0fa203d68036d89be70190d8c3eb526fcbb5f8b6baca)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/claude-scale-barrier-343.md (SHA-256 39dc09400103d7d8b233d19dcea3b1aaa06b669804677ac1fa8f0e341a179ab2)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

