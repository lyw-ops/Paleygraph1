# Proposed research mission: gpt-campaign-target-345

Coordinator record: coordination/round-344.json
Record SHA-256: 437134aefeb5339ec4069cb7b13ef79451e313df576d4c5ed30d932833b59ef1
This exports a proposal; it does not launch an agent or record a past dispatch.

## Question
Choose a new campaign target toward the fixed-gain milestone (G), limsup theta_+(p)/sqrt p < 1 along primes p = 1 mod 4 (theta_+ = theta of the complement of the Paley local graph on the nonzero squares), or toward Conjecture 26, that is not U(c) (row B3, the a = 2 spectral edge) and not a restatement of it, and attack its first step in this call. The target is one barrier lemma: an inequality with explicit exponents or constants whose proof would pay toward (G) or Conjecture 26 through a stated chain of implications on record, which needs an input known to fail at squares q = r^2, and which passes filters 1 to 13 of the R332 route table, in particular filter 13. Candidates named open on record include the inverse theorem from near-extremal vectors to near-cliques, the diffuse half of C24, C16 and C18; the worker may choose another. Give the campaign plan (target, implication chain, why it avoids the U(c) obstructions of R343 and R344, first step, next two steps, a budget of at most four further rounds, a stop rule checked against known bounds), then push the first step to a proof, a refutation, or the strongest partial estimate with the exact failing inequality.

## Why this call is worth making
R342 to R344 spent the U(c) campaign: square-root-scale inputs hold verbatim for the quartic block X_4 and its square dilates (R343, R344), the characteristic-p rank gives only height-one counts (R343), and the one-sided ratio-deficit method is barred while fixed-proportion pair counts lose a factor of about N/sqrt p (R344). The R344 auditor finds no one-round question toward U(c) that is not a restatement. The user chose a route selection for another target. The R340 campaign showed that a GPT stop rule must be checked against known bounds. (research/gpt-campaign-target-340.md and its audit; not bound by the R343 or R344 acceptance, so the dispatcher inlines them only as background).

## Current proof obligation
U(c) itself. A proof needs an input that fails at squares and for the quartic block and its square dilates, and that bounds a signed quadratic form for spread vectors; on record this means using the multiplicative Fourier identity or the defining relation of D together with a prime-specific input, for which no technique is on record. Pair counts at a fixed proportion lose a factor of about N/sqrt p through the only mechanism on record.

## Scope
A target choice plus a proof attempt, not a survey: at most 25 lines for the campaign plan, then the attack. Controls every step must pass: failure at squares q = r^2; and, if the target is spectral on a subset of Q, failure with D replaced by X_4 or a square dilate aX_4, and an interval of (p - 5)/4 points as a third control. Excluded by the R332 filters: field-general term-by-term trace or moment proofs (filter 4), gaps for all sets of a given size (filter 3), per-sum Jacobi statements (filter 10), restatements of U(c) or of (G) (filter 13). Statements labelled proved, cited, numerical or heuristic. Single call without repository access; the cited material is inlined and hashed in the manifest. Output: research/gpt-campaign-target-345.md from the raw API output saved under coordination/drafts/. Later campaign rounds need the user's authorization.

## How the result changes the next decision
- If supported: The first step is proved: after an independent audit the campaign plan and its next step go to the user with a proposed round budget for authorization.
- If refuted: The first step is refuted: the target is recorded with its barrier and method class; with three rounds without progress the stall gate stops further missions, and the user decides between another target and a pause.
- If inconclusive: The exact failing inequality is recorded as the campaign's open lemma; after the audit the user decides whether to authorize rounds on it under the stated stop rule.

## Read these sources

- research/round-343-acceptance.json (SHA-256 f63d1741aad949c3a9ea87267e4154e91c428157b615ac8fdc51dba263038e4b)
- research/round-344-acceptance.json (SHA-256 4846064c5e56c070b5615da7821ac87f29aff52ade3029b0ad5bc110a0c5c97a)
- research/claude-route-status-audit-332.md (SHA-256 9b5d9784012e64a199dc71313d974c1247ae695795daee016b1954e835ea26c0)
- research/square-order-control.md (SHA-256 2946fe5f1a2b3bc614daef3e00ad38fb142e7b8bab25977b1d121ad191789b6b)
- research/fourier.md (SHA-256 ce9f0f270fe344597d1567368dba853f03351c058e834f5afa16b1bf97e192c4)
- research/claude-scale-barrier-343.md (SHA-256 39dc09400103d7d8b233d19dcea3b1aaa06b669804677ac1fa8f0e341a179ab2)
- research/gpt-independent-audit-scale-barrier-343.md (SHA-256 41909e5d93f7236df2fafba5ac2968922c7c02ab7cb5674c64a45b4108db45ba)
- research/claude-independent-audit-density-scale-input-343.md (SHA-256 09dbf917f656ac543095a6cd83888e828df6669a5260a624fab7cfb1efe05f66)
- research/gpt-fourier-packets-344.md (SHA-256 4b815b2d33d05cb51efe1ff538abe3d5ac3b2560ee5a98907635c20ccfb434ed)
- research/claude-independent-audit-fourier-packets-344.md (SHA-256 425698802aabd0045aab40e031883b5990f09a7cc1477f0058ec13fbf0a71874)
- research/claude-a2-spectral-edge-325.md (SHA-256 8d065181b422b32418dbf746444560d34f596775f5bf632105375366d61f2d23)

Report the argument, its hypotheses, evidence and remaining gap. Preserve unrelated work. A finite check or a failed sufficient bound does not settle the asymptotic target.

