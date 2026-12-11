# R342 independent audit brief, line B2

You are the independent auditor of round 342, line B2, of the Paley project. The repository root is the working directory `/Users/lyuyuwei/Paley`. Read `AGENTS.md` first and follow its language rule: every file you write is in English, with no Chinese characters and no fullwidth punctuation. You took no part in the round. Do not trust the worker report, the coordinator or this brief; check everything against the sources and by your own derivation.

## What to audit

The worker report is `research/gpt-weighted-redei-342.md` (GPT Astra, one API call, no repository access; raw output `coordination/drafts/round-342-gpt-weighted-redei-raw-output.md`). The brief it answered is `coordination/missions/round-342/gpt-weighted-redei-342.brief.md`, with the mission export next to it. U(c), D = D_+ and M are defined in `research/claude-a2-spectral-edge-325.md`, Section 0. The worker claims outcome (A), a self-contained proof of a statement that goes beyond R341, so the default assumption is that there is an error to find; equally, if the argument is right, say so plainly. Claims (read the exact statements in the report):

1. **Main theorem.** For every large prime p = 1 mod 4, every A in D with |A| <= 1.03 sqrt p and every complex f supported on A, |<f, M f>| <= (199/200) ||f||^2; more generally the mask bound (4) for 0 <= h <= 1 of total mass at most 1.03 sqrt p.
2. **Anchoring (Section 4.2).** Applying the R341 line B minor after inversion about each anchor turns the indicator estimate into a signed triangle estimate.
3. **Weighted first step (Section 4.3).** The weighted signed triangle count is at most 0.88 (sum h)^3 + o(p^(3/2)) in the critical mass range.
4. **Conversion (Section 4.4).** A second-trace budget and the third-trace bound exclude an outlier of either sign for every complex amplitude at this support scale.
5. **Stop rule (Section 4.5)** and the claim that it cannot be met by known tools; the **record correction** that the R341 line A indicator gap is uniform only for |A| <= K sqrt p; the **square control**; the **filters** (in particular filter 4: is the trace argument on the small compression really outside the barred class, and is its decisive estimate false at squares?).
6. **Open lemma (6)**, the two-anchor test at twice the square-root scale, and its payoff and square check.

## Checks, in this order

1. **The minor after inversion.** Re-derive exactly what R341 line B inequality (1) and the second audit's (1') give (`research/gpt-direction-theorems-341.md`, `research/claude-independent-audit-direction-theorems-341.md`, `research/claude-second-audit-direction-theorems-341.md`), under which hypotheses (sizes, |A|^2 < p, thresholds on p), and whether the anchored application in Section 4.2 meets them for every anchor. Check every constant through to 0.88 and 199/200.
2. **The trace conversion.** Check the second-trace budget at support up to 1.03 sqrt p, the third-trace inequality, and that together they bound both the top and the bottom of the spectrum of the weighted compression for arbitrary complex f (not only nonnegative f). Check the mask generalization.
3. **Scope and payment.** Is the main theorem new against the record (R324 Proposition D, R325 Theorems A to D, R341 Corollaries S and R and (1'))? What exactly does it remove or weaken in the sense of `docs/ROUND_REVIEW.md`; is the worker right that the complementary statement for non-concentrated vectors is equivalent to U(c)? Check the record correction about the line A indicator gap against `research/claude-independent-audit-weighted-stepanov-341.md`, Sections 2.3 and 6.1.
4. **Squares and filters.** Confirm the square control (subfield minus 0, 1) violates a hypothesis; check filters 1 to 13 of `research/claude-route-status-audit-332.md`, especially filter 4 and filter 13.
5. **Exact numerical tests** (repository `.venv`, scripts `research/paley-342-audit-redei-*.py`, integer or exact arithmetic where an exact check is claimed, long runs in the background and finished before you end): the weighted signed triangle bound and the spectral bound on random, structured and adversarially searched supports (maximum cliques, near-cliques, subgroup cosets, hill-climbing on the top eigenvalue of M restricted to supports of size up to 1.03 sqrt p) at primes up to a few thousand; the square control at q = 25, 49, 121, 169 if feasible. Report the closest approach. Run the diagnostic proposed for (6) at p = 4001 if feasible. Say plainly what is finite evidence only.
6. **Literature.** Public pages only; send no repository content. Is the main theorem or the anchoring trick known?

## Output

Write `research/claude-independent-audit-weighted-redei-342.md`: a verdict per claim (confirmed, confirmed with corrections, not confirmed), each correction stated precisely, numerical results with script names and hashes, the literature check, the effect on the record, and a judgment section last. Save the file early and keep it updated. Do not edit any other repository file except your own scripts; do not commit; do not start agents or sessions. Your final message is at most fifteen lines: verdict per claim, every substantive correction, key numbers, and the judgment.
