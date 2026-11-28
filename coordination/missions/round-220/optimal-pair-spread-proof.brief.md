# Round 220 research brief: optimal-pair-spread-proof

You are a research worker on the Paley project, in the checkout `/Users/lyuyuwei/Paley`. This is one research assignment in a fresh context. The coordinator is a separate session; you do not dispatch other agents or sessions.

## Read first

1. `AGENTS.md` and `docs/WORKFLOW.md`.
2. Your mission: `coordination/missions/round-220/optimal-pair-spread-proof.md`. Its question, scope and outcome branches are the assignment.
3. `coordination/checkpoints/round-219.md`, then Sections 3 to 6 of `research/native-claude-zero-floor-negative-part-219.md` (fixed points, budget identity, Schur square), then Sections B and E of `research/gpt-isolated-audit-219.md` (corrections, and the derivation you recheck), then `research/smoothing.md` for the Fourier LP conventions and `research/iteration-parity.md` for the positive-floor fixed point.
4. Background: `research/native-claude-audit-218.md` Section D2, `research/square-order-control.md`, and the Walsh five-cell construction in `coordination/roadmaps/delayed-window-signed-sector-obstruction.md`.

Everything accepted so far is an agent assessment. Check every step you rely on and list any error you find with the equation it affects.

## What is wanted

First, an independent check of Section E of the round-219 audit: from the credited tail itself, `limsup κ_p·ρ_b ≤ 1`, using `⟨R₊,v⟩ = g√n` for an optimal minus-cone vector and `m = ρ_b + o(1)` at this floor and window. Say whether it holds as written.

Then the target `cand:optimal-pair-spread`: for all primes p ≡ 1 mod 4, a theta-optimal pair with `Σ_{a≠1}(F₊(a)² + F₋(a)²) = o(n^(1/6))`; or a lower bound at that scale for every optimal pair on a cofinal family of primes; or the least open estimate at its exact scale. The entry bound gives `2√p`, so the gap is `n^(1/3)`. At square orders the subfield row has squared norm `r − 1` and the Walsh planted block forces `≳ 0.48·n^(1/6)`, so an argument using only `K² = I − J`, `K1 = 0`, symmetry and the entry bound cannot succeed. Say which property of the prime Fourier LP you use and where each comparison family escapes it.

The weaker substitutes named in the mission (approximate cone pair; positive-floor fixed point at τ = 1/T) are acceptable if labelled. Keep hypotheses, normalizations and quantifiers exact. Label each claim as a mathematical proof, an exact or outward-interval computation, a floating-point diagnostic, or a heuristic. A result for a subclass of primes, or one assuming a bound on κ_p, leaves the target open and must say so.

## Files you own

- Report: `research/native-claude-optimal-pair-spread-220.md`. Create it early and save as you go.
- Programs and their output: `research/paley-220-pair-spread-proof-*`.

Write nothing else in the repository. Do not edit coordination records or any existing research note. Do not commit, push or publish. Do not read or use `research/gpt-optimal-pair-spread-census-220.md` or `research/paley-220-pair-spread-census-*`: a second worker runs the census in parallel, and the two lanes are compared at audit.

## Computation

Use `.venv/bin/python -B` from the repository root with `OPENBLAS_NUM_THREADS=1`. The machine has 14 cores and 24 GB shared with the other worker: stay within 3 processes and 6 GB, and keep numerical work to checks of identities and small experiments that guide the proof. Wait for every computation you start to finish before your final message. Include the exact replay command and the SHA-256 of each program and output in the report.

## Finish

End the report with a section `## Verdict` stating: supported, refuted or inconclusive; the exact statement established with its scope; whether Section E of the audit holds; the least open estimate if any; and one test that would decide what remains. Your final message should summarize that verdict in a few sentences with the SHA-256 of each file you wrote.
