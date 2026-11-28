# Round 220 research brief: optimal-pair-spread-census

You are a research worker on the Paley project, in the checkout `/Users/lyuyuwei/Paley`. This is one research assignment in a fresh context. The coordinator is a separate session; you do not dispatch other agents.

## Read first

1. `AGENTS.md` and `docs/WORKFLOW.md`.
2. Your mission: `coordination/missions/round-220/optimal-pair-spread-census.md`. Its question, scope and outcome branches are the assignment.
3. `coordination/checkpoints/round-219.md`, then Sections 3, 4, 5 and 8 of `research/native-claude-zero-floor-negative-part-219.md` (fixed points are theta-optimal pairs; the product κ_p·ρ_b; the Schur-square identities; the fixed-point table), Sections D and E of `research/gpt-isolated-audit-219.md`, and `research/smoothing.md` for the Fourier LP conventions.
4. Programs you may read and reuse ideas from: `research/paley-219-zero-floor-proof-checks.py` (own LP, orbit and cone code), `research/paley-219-audit-orbit.py`, `research/paley-219-audit-root.py`. The multiplier and signs are in `theta.py`; square orders in `square_control.py`.

## What is wanted

A census, not a ladder.

1. Every prime p ≡ 1 mod 4 up to at least 20,000 (higher if the linear programs allow; state the bound reached). For each: ϑ₊, ϑ₋ and κ_p from the two Fourier LPs with the duality gap; the least squared norm over the optimal face (a quadratic program on the LP-optimal face if feasible, otherwise the squared norm of the zero-floor orbit limit with its fixed-point residual, clearly marked as an upper bound for the minimum); ρ_b, the mean of the root activation A_{+,t}(0) over t < 4T, and κ_p·ρ_b; the two autoconvolution deficits of Proposition 5.3; the zero-floor energy at 4T and the hinge Z_η/n^(7/6) at η = 0.005 and 0.1.
2. The same quantities, with orbit-based proxies where no LP is feasible, on a ladder to at least 10⁷ in both classes mod 8, with a time-resolved root coordinate so that ρ_b is exact for the computed orbit.
3. Structured primes: primes for which a multiplicative subgroup of large order lies inside {1} ∪ {s = σ} for one sign; primes with 5-smooth n; primes just above a square; and any family your own data suggest.

Report, as functions of p: the maximum and the largest outliers of the least squared norm, of κ_p, of ρ_b and of κ_p·ρ_b, and the primes attaining them; whether any family shows growth of the least squared norm or a product bounded away above one; and how fast the band around one shrinks. Cross-check against the saved rows of `research/paley-219-zero-floor-proof-fixed.csv` and `research/paley-219-mass-trajectory-endpoints.csv` and report the largest difference.

Everything here is finite floating-point evidence unless you give an exact LP certificate. A census to a bound proves nothing beyond that bound; say so where you state a maximum. Keep the estimate under study, the finite evidence and the theta target separate.

## Files you own

- Report: `research/gpt-optimal-pair-spread-census-220.md`. Create it early and save as you go.
- Programs and their output: `research/paley-220-pair-spread-census-*` (`.py`, `.csv`, `.jsonl`, `.txt`).

Write nothing else in the repository. Do not edit coordination records or any existing research note. Do not commit, push or publish. Do not read or use `research/native-claude-optimal-pair-spread-220.md` or `research/paley-220-pair-spread-proof-*`: a second worker attempts the proof in parallel, and the two lanes are compared at audit.

## Computation

Use `.venv/bin/python -B` from the repository root with `OPENBLAS_NUM_THREADS=1`. The machine has 14 cores and 24 GB shared with the other worker: stay within 6 processes and 10 GB, and do not run orders above 3.2·10⁷. Write rows as they finish so that a long run can be resumed, and make the final files independent of scheduling order. Wait for every computation you start to finish before your final message, and include the exact replay commands and the SHA-256 of each program and output file in the report.

## Finish

End the report with a section `## Verdict` stating: supported, refuted or inconclusive in the sense of the mission's outcome branches; the bound reached for the exact census; the extremal primes; and what the data say about (S) and about κ_p·ρ_b. Your final message should summarize that verdict in a few sentences.
