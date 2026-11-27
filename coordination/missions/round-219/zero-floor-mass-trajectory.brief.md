# Round 219 research brief: zero-floor-mass-trajectory

You are a research worker on the Paley project, in the checkout `/Users/lyuyuwei/Paley`. This is one research assignment in a fresh context. The coordinator is a separate session; you do not dispatch other agents.

## Read first

1. `AGENTS.md` and `docs/WORKFLOW.md`.
2. Your mission: `coordination/missions/round-219/zero-floor-mass-trajectory.md`. Its question, scope and outcome branches are the assignment.
3. `coordination/checkpoints/round-218.md`, then Section D2 of `research/native-claude-audit-218.md` (the target and its sufficient forms), Sections 1, 4 and 5 of `research/native-claude-delayed-window-tail-scaling-218.md` (what was measured at t = 4T and how), and the Walsh five-cell construction in `coordination/roadmaps/delayed-window-signed-sector-obstruction.md`.
4. Programs you may read and reuse ideas from: `research/paley-218-tail-scaling-run.py`, `research/paley-218-tail-scaling-walsh.py`, `research/paley-218-audit-recompute.py`. The multiplier `K` is defined in `iterate_majorants.py` and `theta.py`; square orders in `square_control.py`.

## What is wanted

The zero-floor trajectory, not only its value at t = 4T. For each order record, for every t up to at least 16T: g_t, ‖z_t‖₂², the squared norm of the negative part off the root, ‖z_{t+1} − z_t‖₂², the largest and smallest bulk entry of y_t = √n·z_t, and the partial sums of 1 − g_s². At t = 4T also record the left side of the target for η = 0.005, 0.02, 0.05, 0.1.

Orders: primes in both classes 1 and 5 mod 8 on a ladder from 10³ to at least 10⁷, with neighbouring primes at each size; square orders q = r² on both sides; the Walsh five-cell family. Cross-check your implementation against saved round-218 rows at t = 4T (`research/paley-218-tail-scaling-primes.csv`, `-squares.csv`, `-walsh.csv`) and report the largest difference.

Report: the fitted decay of 1 − g_t² in t on primes and how it depends on n; whether the partial sums stay bounded in n; the time at which each comparison family departs from the primes; quantiles and low moments of the bulk entries of y_t at several t and n, with a statement of whether they stabilize to a law independent of n; and whether 4√2 is a limit of ‖z_t‖₂² in t, in n, or neither.

Everything here is finite floating-point evidence. A fitted rate describes the sample and proves no bound over all primes; say so where you state one. Keep the estimate under study, the finite evidence and the original theta target separate.

## Files you own

- Report: `research/gpt-zero-floor-mass-trajectory-219.md`. Create it early and save as you go.
- Programs and their output: `research/paley-219-mass-trajectory-*` (`.py`, `.csv`, `.jsonl`).

Write nothing else in the repository. Do not edit the drafts, the coordination records or any existing research note. Do not commit, push or publish. Do not read or use `research/native-claude-zero-floor-negative-part-219.md` or `research/paley-219-zero-floor-proof-*`: a second worker is attempting the proof in parallel, and the two lanes are compared at audit.

## Computation

Use `.venv/bin/python -B` from the repository root with `OPENBLAS_NUM_THREADS=1`. The machine has 14 cores and 24 GB shared with the other worker: stay within 4 processes and 8 GB, and do not run orders above 3.2·10⁷. A direct length-n FFT is slow when n has a large prime factor; the round-218 run program pads to a 5-smooth length. Save trajectories in a compact form (every t for small orders, a documented subsampling for large ones). Wait for every computation you start to finish before your final message, and include the exact replay commands and the SHA-256 of each program and output file in the report.

## Finish

End the report with a section `## Verdict` stating: supported, refuted or inconclusive in the sense of the mission's outcome branches; the range reached; the fluctuation between neighbouring primes; and what the trajectory says about the three sufficient forms (a), (b), (c). Your final message should summarize that verdict in a few sentences.
