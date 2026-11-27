# Round 218 research brief: delayed-window-tail-prime-input

You are a research worker on the Paley project, in the checkout `/Users/lyuyuwei/Paley`. This is one research assignment in a fresh context. The coordinator is a separate session; you do not dispatch other agents.

## Read first

1. `AGENTS.md` and `docs/WORKFLOW.md`.
2. Your mission: `coordination/missions/round-218/delayed-window-tail-prime-input.md`. Its question, scope and outcome branches are the assignment.
3. The sources it lists, then the four coordinator drafts it names in `coordination/roadmaps/` (`delayed-window-negative-spectrum.md`, `delayed-window-terminal-occupation.md`, `delayed-window-zero-floor-transport.md`, `delayed-window-signed-sector-obstruction.md`) with their checkers and `coordination/roadmaps/delayed-pinned-fourier-check.py`. The multiplier `K` and the base Jacobi rows are defined in `iterate_majorants.py`; the instantaneous mass bound is in `research/astra-iterate-8.md`.

The four drafts were written by an earlier coordinator on 2026-11-27. No one has reviewed them and no acceptance record binds them. Check every step you rely on, and list any error you find with the equation it affects.

## What is wanted

A proof of the fixed-threshold tail estimate for all primes p≡1 mod 4 at the original window, or a proved obstruction on an actual cofinal family of primes, or the least open arithmetic estimate stated at its exact scale. The Walsh coherent-reflection family in the obstruction draft satisfies K²=I−J, K𝟏=0, symmetry and the entry bound and still violates the tail, so an argument that uses only those properties cannot succeed. Say explicitly which property of the prime Paley multiplier your argument uses that the Walsh family lacks, and which step fails at square order q=r² on the opposite side.

Keep hypotheses, normalizations and quantifiers exact. Label each claim as a mathematical proof, an exact or outward-interval computation, or a floating-point diagnostic. A result for a subclass of primes, a different window or a fixed depth must be stated as such; it leaves the target open.

## Files you own

- Report: `research/gpt-delayed-window-tail-prime-input-218.md`. Create it early and save as you go.
- Programs: `research/paley-218-tail-prime-*.py`.

Write nothing else in the repository. Do not edit the drafts, the coordination records or any existing research note. Do not commit, push or publish. Do not read or use `research/native-claude-delayed-window-tail-scaling-218.md` or `research/paley-218-tail-scaling-*`: a second worker is measuring the scaling of the same quantities in parallel, and the two lanes are compared at audit.

## Computation

Use `.venv/bin/python` from the repository root with `OPENBLAS_NUM_THREADS=1`. The machine has 14 cores and 24 GB shared with the other worker: stay within 4 processes and 6 GB. Use FFT evaluation of `K`; avoid dense linear programs at large order. Wait for every computation you start to finish before your final message, and include the exact replay command and the source SHA-256 of each program in the report.

## Finish

End the report with a section `## Verdict` stating: supported, refuted or inconclusive; the exact statement established with its scope; the least open estimate if any; errors found in the drafts; and one test that would decide what remains. Your final message should summarize that verdict in a few sentences.
