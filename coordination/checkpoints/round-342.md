# Paley synthesis checkpoint after round 342

Scoped agent synthesis after independent audits. Target chosen by the user: U(c) in weighted form, two lines. Dispatched by brain generation 7 (session cf1f356c), which became unreachable when the user moved to a personal Max account; closed by generation 8 (session 5515173f, Claude Fable 5.2), appointed by the user on 2026-12-11 at 21:35 CST. [Acceptance](../../research/round-342-acceptance.json) · [Coordinator record](../round-342.json) · [Manifest](../round-342-inflight.json) · [Shared-obligation closeout](../shared-obligations/round-342-after.json)

## Report in three lines

- **Proved (agent acceptance):** line B2 ([report](../../research/gpt-weighted-redei-342.md), [audit](../../research/claude-independent-audit-weighted-redei-342.md)): for every prime p = 1 mod 4, every A in F_p with |A| <= 1.03 sqrt p and every complex f on A, |<f, T f>| <= (199/200)||f||^2. It is the first bound below 1 on record for every amplitude on supports above sqrt p; the method is the R341 Redei minor in the Moebius chart of each anchor (a signed triangle bound) with a second- and third-trace comparison. Line A2 ([report](../../research/claude-weighted-wronskian-342.md), [audit](../../research/claude-independent-audit-weighted-wronskian-342.md)): Theorem W under every Seidel switching, the flat signed bound (Corollary F), and Theorem B, a barrier: Wronskian degree-profile inequalities inside the support cannot prove the two-level bound at |A| = |B| = sqrt p.
- **Open:** (G), Conjecture 26 and U(c). Both audits record U(c) as unchanged: the remaining statement is U(c) up to constants, and a gap on K sqrt p points for every K would not give it, because the vectors that matter are spread over D. R341 Lemma 2L is proved up to total support 1.03 sqrt p and open above (Lemma H after correction C2; lemma (6)).
- **Next:** the user authorized rounds 343 to 345 for generation 8. R343 asks whether square-root-scale inputs can reach delocalized vectors at all (line S, a barrier or the bridging constraint) and looks for a prime-specific input at density scale (line N). Lemma (6) and Lemma H rank below that question.

## What changed in the plan

| ID | Route | Effect |
|---|---|---|
| r342-uc-small-support | U(c) (B3), cand:a2-spectral-edge-uc | unchanged; a special case proved |
| r342-lemma-2l | R341 Lemma 2L, a sub-obligation of the small-support form | weakened: proved at K <= 1.03; its full proof would not pay U(c) |
| r342-wronskian-degree-profile | Weighted extension of line A through level sets | new_obstruction (Theorem B, local to the class) |

Evidence labels: the two theorems and the barrier are proofs by agents with one agent audit each; the explicit range "every prime" for line B2 (audit E1) rests on an exact evaluation up to p = 60000 and has one reader; the mask form holds for large p only (E2); every numerical statement in the audits is finite evidence. Read the R341 phrase "indicator case of U(c) proved" as "for |A| <= K sqrt p at fixed K" (E3); the R341 records keep their bytes.

## Routes set aside, and why

- Lemma (6) (fourth trace at twice the square-root scale) and Lemma H: sound and decidable, far from their bounds in finite tests, but by both audits their proof leaves U(c) unchanged. They return if line S finds a statement that links the square-root scale to vectors spread over D.
- The Wronskian degree-profile class inside the support: stopped by Theorem B.

## Dispatch status

R342 is closed. Nothing is in flight. Incident: generation 7 and its line A2 auditor were lost with the account change; the audit was run again from the unchanged brief by a Claude Opus subagent of generation 8 after the user's authorization ("Authorized; audit with Opus.", English rendering). The stub of the lost attempt is kept under coordination/drafts/. The shared-obligation closeout is written: one group, cand:a2-spectral-edge-uc over both lines, recognized, dispatch effect same.
