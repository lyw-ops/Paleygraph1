# R218 independent audit — stage 2 (mathematics)

Your blind report is saved and its hash is recorded. Now audit the round-218 mathematics independently. The repository at `/Users/lyuyuwei/Paley` is unlocked for reading.

## Files you own

- `research/native-claude-audit-218.md` (the audit report)
- `research/paley-218-audit-*.py` and any output files with the prefix `research/paley-218-audit-`

Do not edit, move or delete any other file. Do not commit, push, start agents or sessions, or send messages. An agent audit is not human acceptance or mathematical certification; say so in the report.

## Report layout

1. `## Blind overlap section`: your stage-1 text, verbatim.
2. `## Chronology and overlap after unlock`: now read `coordination/round-218-inflight.json`, `coordination/drafts/round-218-dependency-assessment.json`, `coordination/shared-obligations/round-218-before.json` and the two mission exports in `coordination/missions/round-218/`. Verify the SHA-256 values the manifest records for the mission inputs, the two reports and their programs. State whether the pre-dispatch comparison matches what you found blind, and what stays unknown.
3. The mathematical audit, items A–E below.
4. `## Verdict`: one verdict per audited object (the GPT report, the scaling report, each of the four drafts): correct as stated, correct with the listed corrections, or not established. Then the strongest remaining obligation, and one recommended next assignment.

## Background

Target of the project: the ordinary Lovász theta limit `ϑ/√n → 1` for Paley graphs at primes `p ≡ 1 mod 4`, `n = (p−1)/2`. It is open, and nothing in this round proves it. The round concerns one estimate, recorded as `cand:delayed-window-negative-tail`: for every fixed `η > 0`, `Σ_i (E_i − U_i − η)_+² = o(√n)` over all eligible primes, at the window `T = ⌈n^(1/3)⌉`, `τ = 1/T`, `a = ⌊√T⌋`, `b = 4T`, `d = b − a`. Definitions are in `coordination/roadmaps/delayed-window-negative-spectrum.md`. A second estimate (a nonzero-frequency Jacobi pairing) is ordered after this one and is out of scope.

The four `coordination/roadmaps/delayed-window-*.md` drafts were written by an earlier coordinator (an agent). No acceptance record covers them. Both research reports build on them. Earlier accepted material they cite (for example `research/astra-iterate-8.md` for the logarithmic activation bound, `research/square-order-control.md`, `research/round-217-acceptance.json`) may be read as needed.

## A. The four coordinator drafts

Check each derivation line by line, with signs, normalizations and quantifiers:

- Negative spectrum: `R₊ = U − E`, the zero-frequency mark bound, the padding formula (the GPT report says it is undefined at `p = 5`).
- Terminal occupation: the speed bound `‖δ_t‖² = O(W/√t)`, the exact formula for `E − U`, the sizes of the three error terms, the equivalence at all fixed thresholds, the restriction to the persistently negative set, the cross-floor identity.
- Zero-floor transport: (1)–(8). In particular the lagged identity (1) and its initial cost, the weighted bound (3), the hinge comparison (4) and its direction, the remainder orders in (5), the use of the R8 logarithmic bound at the zero floor and of the entry bound in (6), the support bound, and the claimed equivalence (7) with its perturbation argument.
- Signed-sector obstruction: its identity (1), the bounds (2)–(4), the compression criterion (5), and the Walsh five-cell family: does it satisfy `K² = I − J`, `K1 = 0` and an entry bound of the stated size, and does its tail tend to `(√2 − 1 − η)²/√2`?

## B. The GPT proof-lane report

`research/gpt-delayed-window-tail-prime-input-218.md`. Check statements (A)–(J): the endpoint reduction, the single Legendre-sum form of the marked input, the Burgess step (exact form of the bound used, its hypotheses, uniformity over the affine shifts, and whether block length `≍ T ≈ p^(1/3)` is inside its range), the "proportion `1 − o(1)` of affine orderings" statement, and the block-variation conclusion (I). Decide whether (J) is both necessary and sufficient for the tail as the report claims. Check the refined Walsh entry bound and the two draft corrections. Replay `research/paley-218-tail-prime-adjoint.py`.

## C. The scaling report

`research/native-claude-delayed-window-tail-scaling-218.md` with its programs and CSV files. Write your own implementation, different from the report's where practical (for example dense `K` or a direct length-`n` transform), and recompute at several orders: at least four primes between 10³ and 10⁶ in both classes mod 8, one prime near 3·10⁶, two square orders on both sides, and two Walsh sizes. Compare the four tails, `max(E − U)`, `‖W₋‖₂/(d·n^(1/4))`, `|S|/n` and `1 + RQ(W₋)` with the saved rows. Check that the fitted exponents and the summary tables follow from the CSV files. Check these statements of the report as mathematics:

- the inequality of Section 4.2, `sqrt(tail(η)) ≤ ‖W₋‖₂/(d·n^(1/4)) + ‖ρ‖₂/n^(1/4)` when `B ≤ ηd`;
- the remark of Section 4.3: `𝓛·(1 + RQ(W₋)) → ∞` suffices, and `1 + RQ(W₋) ≥ ‖W₋‖₁²/(n‖W₋‖₂²)`;
- the sentence "any bound `‖W₋‖₂² = o(n^(7/6))` would give the first tail estimate through the draft's (2) and (4)";
- Section 6 item 2: `K_{S,S}` has the eigenvalue −1 exactly when `|S| > n/2`, and the comparison with a free-compression value.

Confirm the report keeps finite floating-point evidence separate from proof, and say whether its verdict "Supported" is worded within what the data allow.

## D. The two lanes against each other

- Is any statement of the proof lane contradicted by, or in tension with, the measurements? Test what can be tested: the objects in (G)–(J) at feasible orders, the size of the left side of (J) divided by `n^(1/4)` along the ladder if it is computable.
- The scaling data suggest much more than the tail: `max_{i≠0}(E_i − U_i) ≈ 2/d`, `max_i(−y_b⁰(i)) = O(1)`, and `‖y_b⁰‖₂² ≈ 5.7·n` at primes, while the reverse square side and the Walsh family have `‖W₋‖₂² ≍ d²√n`. From the drafts as you have verified them, state the cleanest rigorous sufficient condition for the tail in terms of the zero-floor state alone (for example a bound on `‖(−y_b⁰)_+‖₂²`), with its exact hypotheses. Say which step of the drafts it depends on.

## E. Status of every claim

Classify each main statement as proved, proved conditionally on a named unproved estimate, finite evidence, or unproved. Keep the original theta target, the tail estimate, and the reductions separate. The tail estimate counts as open unless you can verify a complete proof for all eligible primes.

## Practical limits

Run Python as `OPENBLAS_NUM_THREADS=1 .venv/bin/python -B …` from the repository root. Keep each run under 20 minutes and 4 GB; do not rerun orders above 10⁷. You may look up a primary source for a cited theorem (for example Burgess's bound); do not put project details in a search query. Record every command you ran with its exit status and the SHA-256 of your programs and outputs.
