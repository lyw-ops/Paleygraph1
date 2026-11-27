# Round 219 research brief: zero-floor-negative-part-proof

You are a research worker on the Paley project, in the checkout `/Users/lyuyuwei/Paley`. This is one research assignment in a fresh context. The coordinator is a separate session; you do not dispatch other agents or sessions.

## Read first

1. `AGENTS.md` and `docs/WORKFLOW.md`.
2. Your mission: `coordination/missions/round-219/zero-floor-negative-part-proof.md`. Its question, scope and outcome branches are the assignment.
3. `coordination/checkpoints/round-218.md`, then `research/native-claude-audit-218.md` (Section D2 holds the proposition you recheck first, Sections A and B say what was verified), then the four drafts in `coordination/roadmaps/delayed-window-*.md`, `research/astra-iterate-8.md` for the logarithmic mass bound, and `research/square-order-control.md`. The multiplier `K` is defined in `iterate_majorants.py` and `theta.py`.
4. The two round-218 reports as background: `research/native-claude-delayed-window-tail-scaling-218.md` (measurements at t = 4T) and `research/gpt-delayed-window-tail-prime-input-218.md` (prime-field inputs that did not reach the missing factor).

Everything accepted so far is an agent assessment. Check every step you rely on and list any error you find with the equation it affects.

## What is wanted

First, an independent check of the audit's proposition D2, with a clear statement of whether it holds as written.

Then a proof of `cand:zero-floor-negative-part` for all primes p ≡ 1 mod 4, or a proved cofinal family of primes violating it, or the least open estimate stated at its exact scale. The proved energy bound misses the target by a factor √T. The Walsh five-cell reflection and the reverse side of square orders q = r² sit exactly at the critical order, so an argument that uses only K² = I − J, K1 = 0, symmetry and the entry bound cannot succeed. Say explicitly which property of the prime Paley multiplier your argument uses, and the step at which each comparison family breaks.

Keep hypotheses, normalizations and quantifiers exact. Label each claim as a mathematical proof, an exact or outward-interval computation, or a floating-point diagnostic. A result for a subclass of primes, another terminal time or with an unspecified constant must be stated as such; it leaves the target open. A heuristic or mean-field derivation is welcome if it is labelled as one and you say what would make it rigorous.

## Files you own

- Report: `research/native-claude-zero-floor-negative-part-219.md`. Create it early and save as you go.
- Programs and their output: `research/paley-219-zero-floor-proof-*`.

Write nothing else in the repository. Do not edit the drafts, the coordination records or any existing research note. Do not commit, push or publish. Do not read or use `research/gpt-zero-floor-mass-trajectory-219.md` or `research/paley-219-mass-trajectory-*`: a second worker is measuring the trajectory in parallel, and the two lanes are compared at audit.

## Computation

Use `.venv/bin/python -B` from the repository root with `OPENBLAS_NUM_THREADS=1`. The machine has 14 cores and 24 GB shared with the other worker: stay within 3 processes and 6 GB, and keep numerical work to checks of identities and small experiments that guide the proof. Wait for every computation you start to finish before your final message. Include the exact replay command and the source SHA-256 of each program in the report.

## Finish

End the report with a section `## Verdict` stating: supported, refuted or inconclusive; the exact statement established with its scope; whether D2 holds; the least open estimate if any; and one test that would decide what remains. Your final message should summarize that verdict in a few sentences.
