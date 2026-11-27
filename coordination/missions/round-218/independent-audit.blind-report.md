# Round 218 blind overlap report (stage 1)

Scope: both research reports and the four drafts read in full; `paley-218-tail-prime-adjoint.py` and `paley-218-tail-scaling-run.py` skimmed; the verify/walsh/summary programs and the three checkers not opened. Nothing run. No mathematical verdict is given here.

## 1. Shared estimates

- **Same target, window and scale.** Both address the first tail `n^(-1/2) Σ_i (E_i−U_i−η)_+² = o(1)` for each fixed η>0, p≡1 mod 4 prime, `T=⌈n^(1/3)⌉, τ=1/T, a=⌊√T⌋, b=4T, d=b−a`. GPT states it in norm form (A), `o(n^(1/4))`.
- **`cand:` ID.** GPT names `cand:delayed-window-negative-tail` in its first line. The Claude report body names only the call `delayed-window-tail-scaling`; the same ID appears in the docstring of its run program.
- **Shared endpoint model.** Both use `F=(x−C)/d+remainder` off the root, `x=(−y_b⁰)_+`, `C=|y_a⁰|+Σ_{a<t<b}A*_{+,t}^τ`. GPT re-derives it (`‖e‖=O(n^(1/6))`, `‖u‖_∞=o(1)`); Claude measures the remainder ρ.
- **Shared identity checks:** `R₊=U−E`, the terminal formula, the cross-floor bound `‖z^τ−z⁰‖²≤2tτ`, the speed bound, sector identity (1), entry bound `√p/n`.
- **Shared controls:** square-order reverse side and the Walsh five-cell model (row `1−√2`, norm scale `n^(1/4)`).

**Earlier reuse (drafts/older rounds):** all the above items originate in the four drafts; R8 instantaneous-mass bound and the square-order control note are cited but not in the packet (unassessed). **Contemporaneous overlap:** both reports independently re-verify the same draft identities and controls, and both audit the drafts with disjoint errata. Whether either worker saw the other's output, the dispatch order, and why the drafts say "R218 remains on hold" are **unknown** (chronology not supplied).

## 2. Distinct mechanisms and open terms

- **GPT only (proof claims):** adjoint identity (B) to one Legendre sum; block-mean bound (C); Burgess detail bounds (D),(E); reduced signed estimates (F),(J); affine-ordering sampling (G) via sixth moment; (H),(I) terminal within-block variance restriction; contrast operator D; Walsh entry-bound refinement; draft errata (padding undefined at p=5; pinned checker does not print the `U−E` residual). **Open:** dense signed residual (J); no prime bound or counterexample.
- **Claude only (floating-point evidence):** tails on 78+11 primes to 5.6·10⁷; `‖W₋‖₂²≈2.0n`; `max(−y_b⁰)≈5–9`; `d·max(E−U)∈[1.9,3.2]`; `|S|/n≈0.44`; gap equals free-compression value; Rayleigh-quotient criterion and flatness lower bound (unreviewed); errata (`,qquad`; criterion (5) vacuous at feasible sizes). **Open:** any uniform bound; `G_i`, transport (3),(4),(7),(8) untested; second Jacobi estimate untouched.

## 3. Claims to check after unlock

1. GPT (A): both directions of the η/η/2 transfer and dropping the root; test against Claude's `xc_tail_η` vs `tail_η` and `ρ` columns.
2. GPT (B): sign, `γ_t/(2√n)` weight, `sgn 0=0`, and `‖f_v‖₂≪1` (time-weight sum `≤2b√p`).
3. (C) exact `m−1` average; (D) Burgess r=2 exponent 3/16 for arbitrary progressions; (E) with `M=⌊p^(1/10)⌋` and v-dependent selection.
4. (G): r=6 exponent `p^(−1/144)`, conditioning `A+D₀≠0`, union bound over `p/T` blocks, deterministic choice.
5. (H): `P₊X=P₊Δ_b` in position space and `‖Δ_b‖≤√n`. (I): its hypothesis `‖X‖≫d·n^(1/4)` versus Claude's measured `‖y_b⁰‖₂≈2.38√n` (is (I) vacuous on sampled primes; unassessed).
6. (J): `‖D‖≤1+√3`, `‖(I−D)u‖≤√3‖1_{c=+1}u‖`, mark `X₀=O(√n log)`, credit taken against `v_η` only.
7. Cross-test: GPT's hinge norm at η=0.005, p=1009 (also 13, 101) against Claude's `xc_tail_0.005`; GPT's `I_η` size `O_η(n/T)` against Claude's counts; both say `I_η` empty at large sampled p.
8. Walsh entry bound: GPT's `|K_ij|≤√(2n+1)/n` "for large m" against Claude's `max_entry_sqrt_n=1.89` (which m?).
9. Claude: inequality `√tail≤‖W₋‖/(d n^(1/4))+‖ρ‖/n^(1/4)` needs `B≤ηd`; `I+K=2P₊+J`; eigenvalue −1 multiplicity n/2; free-gap formula; "exactly zero" and "at least like n^(−1/3)" are sample statements only.
10. Independence: Claude's "independent implementation" and GPT's program both import repository `smoothing.kernel_action`; identical residual `3.55e-15` in both (likely 2⁻⁴⁸; unassessed).
11. Verdict labels differ ("Inconclusive" proof report vs "Supported" finite evidence); keep classifications separate at closeout.
