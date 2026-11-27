# Round 218 independent audit

Author: native Claude auditor (an agent, Claude Fable 5.2, fresh context), 2026-11-27. Two stages: a blind overlap report written from a frozen packet, then this mathematical audit with the repository unlocked.

**Status.** This is an agent audit. It is not human acceptance and not mathematical certification. "Proved" below means: I checked the argument line by line and found no gap; nobody else has reviewed that check. The tail estimate `cand:delayed-window-negative-tail` and the theta target remain open.

## Blind overlap section

The stage-1 text follows verbatim (SHA-256 `a9a72ae91f77354e4598811f38901170d5424e6ffcbbb18b152f066804fe047e`, 4552 bytes, as locked in `coordination/missions/round-218/independent-audit.blind-report.md`).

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

## Chronology and overlap after unlock

**Hashes.** All 40 SHA-256 values in `coordination/round-218-inflight.json` match the files on disk: the accepted checkpoint, the coordinator record, the shared-obligation snapshot, the dependency assessment, the seven draft inputs (identical before and after the lanes), both mission exports, the GPT brief, both reports, five programs, seven CSV files, and the three audit briefs/blind report. The five source hashes quoted in the missions and the GPT report (`round-216-acceptance.json`, `round-217-acceptance.json`, `square-order-control.md`, `smoothing.py`, `theta.py`) also match.

**Chronology from the manifest and file times.**

| event | time (UTC) |
|---|---|
| shared-obligation snapshot captured | 06:05:23 |
| GPT lane requested / thread started | 06:05:59 / 06:06:23 |
| Claude scaling session started | between 06:05:59 and 06:06:25 |
| `paley-218-tail-scaling-walsh.py` last written | 06:20 |
| GPT program / report last written; GPT lane final | 06:29 / 06:32; 06:32:56 |
| `paley-218-tail-scaling-run.py`, first CSV | 06:50, 06:51 |
| scaling report last written; session last active | 09:18:06; 09:18:56 |

The two lanes were dispatched together against one snapshot. The GPT lane ended before any scaling CSV existed, so it could not have used the scaling output. The GPT brief forbids reading the other lane's files. The scaling lane ran for 2 h 46 min after the GPT report was complete in the same checkout.

**Does the pre-dispatch comparison match the blind findings?** Yes on the structure: one shared estimate registered once under `cand:delayed-window-negative-tail`, the same window and floor, both lanes resting on the same four unreviewed drafts, and the same two controls. One prediction did not materialize. The comparison expected the proof lane to propose a sufficient condition in `1+λ_min(K_{S,S})`, `|S|` and `‖W₋‖₂`, which the scaling lane would then measure. The proof lane did not work with those quantities. Its statements concern affine-block Haar details of the Legendre symbol and a terminal block contrast, none of which the scaling lane measured. The only direct contacts are the ones listed blind (items 1, 5, 7, 8); I ran those tests myself in Section D.

**What stays unknown.**

- The text of the scaling lane's prompt (the manifest says it is in the coordinator transcript, which I have not seen), so whether that lane was told not to read the GPT report.
- Whether the scaling worker opened the GPT report after 06:33. Its report contains nothing of the GPT lane's content (no Burgess, Haar or affine-ordering material), which is consistent with no reuse and does not prove it.
- The workers' tool logs. The blind-stage isolation of this audit was by instruction only; I read only packet files in stage 1.
- The drafts say "R218 remains on hold". The manifest records a superseded hold version of the coordinator record and a new coordinator session; I did not audit that decision.

## A. The four coordinator drafts

I rederived every displayed identity and estimate. Notation as in the drafts; `W = Σw_i`, `𝓛 = log(2+T)`.

### A1. Negative spectrum (`delayed-window-negative-spectrum.md`): correct, two corrections

- `R₊ = U − E`: verified. `P₋(z_{t+1}−z_t) = −P₋A_{+,t}` because `P₋K = −P₋`; `J + P₊ + P₋ = I`; the shift of the average needs `JΔz = 0`, which holds since `Jz_{t+1} = Jz_t/2` and `z_0 = 0`.
- Padding: `ℓ_0 = (P₊)_{00} = (1 − 1/n + K_{00})/2 = (n−2)/(2n)` because `K_{00} = −1/n`. **Correction 1:** at `p = 5` (`n = 2`) this is zero and `B = 1 − ℓ/ℓ_0` is undefined, as the GPT report says. The pinned row needs `p ≥ 13`. Nothing asymptotic changes.
- Mark bound `m ≥ c_p/(g + C_pε_p) − ε_p ≥ 1/√2 − O(n^(−1/6))`: verified, including `⟨L₊,R₋⟩ = ng`, `L₊(k) = 1 + (λ_k − 1)/(√p+1) ≥ 0`, `‖L₊‖₂² = n(1 + 2(n−2)/(√p+1)²)`, the energy identity `‖z_{t+1}‖² + ‖z_{t+1}−z_t‖² = ‖z_t‖² + 2W − 2g_t²`, and `‖Δz‖ ≤ ‖z_d‖ ≤ √(2Wd)`.
- Repair cost `av_h` and the square-order bound `√n/θ₋ − 1 → √2 − 1` with `θ₋ = (r+1)/2`: verified (the exact value is in `research/square-order-control.md`).
- **Correction 2 (table and replay).** The linked checker prints only the middle column of the table. I replayed it (exit 0): 0.00993908 and 0.00963286, as in the draft. It does not form `U`, `E` or the residual of `R₊ = U − E`, so the quoted `1.3·10⁻¹⁴` cannot be replayed from it (the GPT report is right about this). My own code gives residuals `≤ 1.8·10⁻¹⁴` at the two primes and confirms the third column (0.00812809, 0.00813659). The first column equals `av_h((E−U)_+)` **without** division by `m` (0.00505501 = 0.00505084·1.000826), while the third column is divided by `m`; the caption should say so.

### A2. Terminal occupation (`delayed-window-terminal-occupation.md`): correct as stated

- Speed bound: the averaged-map inequality, monotonicity of `‖δ_t‖`, the lag sum `Σ_{k<N}‖δ_{k+j}−δ_k‖² ≤ ‖z_j‖² ≤ 2Wj`, and `‖δ_t‖² ≤ 4W/h + 2W(h−1)/N` all hold.
- Exact formula for `E − U`: verified by substitution of `Ky_t = r_t + ψ_t − 2g_t𝟏`. Also `r_t = −2K(y_{t+1}−y_t)` (GPT's remark), which gives the remainder bound in one line.
- Error sizes: `‖(r_b−r_a)/(2d)‖² = O(n/(d²√a)) = O(n^(1/4))`, `|g_b−g_a|/d = O(T^(−1/2))`, activation errors `≤ √τ` and `2√τ`: verified. The equivalence at all fixed thresholds follows.
- Persistently negative set: verified (`L = o(√T)` is what the Minkowski step needs; `L → ∞` is not needed).
- Cross-floor identity and `‖D_t‖² ≤ 2tτ(1−1/n)`: verified.

### A3. Zero-floor transport (`delayed-window-zero-floor-transport.md`): correct as stated

- (1) and (2): verified, including the initial cost `‖z_ℓ⁰‖² ≤ 2ℓ` and `‖V‖² − ‖D‖² = 4τ(1−1/n) − 2Q`.
- (3): verified. On a coordinate with `y⁰_{t+ℓ} < 0` the summand of `Q_{t,ℓ}` is exactly `2(−y⁰_{t+ℓ})A*_{+,t}/n`; averaging over `0 ≤ ℓ ≤ L` gives `(n/2λ)(L + 2bτ)`.
- (4): verified, in the stated direction (deleting occupation raises the hinge; the increase is at most `2Σx_iG_i/d²`). Both example choices give `O(n^(5/12))`.
- (5): verified. With the R8 bound it can be sharpened (Section D2): `|g_b−g_a|/d = O(𝓛/T)`, so the whole remainder is small in `ℓ²`.
- (6): verified. The R8 bound (`research/astra-iterate-8.md` (12): `m_T ≤ √W(√2 + ⌈log₂T⌉/2)`) is proved for every weight vector, so it applies at the zero floor. The entry bound `|K_{ij}| = |λ_{i−j}|/n ≤ √p/n` is the two-lift Jacobi bound. Support bound `|supp W| ≤ Σ|y_b⁰|/B = O(n𝓛³/√T)`: verified.
- (7) and (8): verified. The perturbation argument (threshold `η/2`, absolute `ℓ²` error) is valid in both directions.

### A4. Signed-sector obstruction (`delayed-window-signed-sector-obstruction.md`): correct, one typo and one wording point

- **Typo:** `,qquad` twice in the display defining `W_s` (found by the scaling lane).
- (1): verified. (2): verified; the three terms are `n/√T`, `n𝓛²` (from `‖Jψ‖` and the mark) and `nB𝓛`, and `nB𝓛 = d²√n/(16𝓛)(1+o(1))` is the dominant one. (3), (4): verified.
- (5): verified. The `O(𝓛⁻¹)` constants depend on the failure constant in `‖v‖₂² ≫ √n`. The sufficient criterion is correctly labelled as sufficient only.
- Walsh five-cell family. Algebra verified: `H` fixes `c` and `𝟏_{v=0}` and swaps the constant with the `(0,0)` atom, so `D` is invariant; the six vectors are orthonormal; `K = Kᵀ`, `K𝟏 = 0`, `K² = I − J`; the five-cell space is invariant; `z_t(r_0) = O(√(T/m))`; `R₊ ⟂ V`; the planted block has `R₊ ≤ 1 − √2 + o(1)`. My dense construction from the definition (not the worker's matrix-free code):

| m | n | `K−Kᵀ` | `K𝟏` | `K²−I+J` | `max|K_ij|·√n` | axis–axis `max·m` | elsewhere `max·√n` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 32 | 0 | 2.8e-16 | 4.4e-16 | 1.894 | 0.875 | 1.894 |
| 8 | 128 | 0 | 8.9e-16 | 1.2e-15 | 1.386 | 0.938 | 1.386 |
| 16 | 512 | 1.4e-17 | 4.1e-14 | 6.7e-15 | 1.370 | 0.969 | 1.180 |
| 32 | 2048 | 6.9e-18 | 2.3e-14 | 3.0e-14 | 1.392 | 0.984 | 1.087 |

- **Wording point.** The draft proves `liminf tail ≥ (√2−1−η)²/√2`. That the tail *tends to* this value is finite evidence: 0.11795 at `m = 2¹⁸` against 0.11841 for `η = 0.005`, and the whole tail there equals the planted-block term `(m−1)(0.413415−η)²/√n` to the digits printed.

## B. The GPT proof-lane report

`research/gpt-delayed-window-tail-prime-input-218.md`. I found no mathematical error. Replay of `paley-218-tail-prime-adjoint.py`: exit 0, stdout SHA-256 `d299912c…`, equal to the coordinator's replay and to the numbers in the report.

| statement | finding |
|---|---|
| (A) endpoint reduction | Correct. The supremum is the `ℓ²` norm of `(−y_b⁰/d − C/d − η)_+` off the root; `‖e‖₂ = O(n^(1/6))`, `‖u‖_∞ = o(1)`; both directions of the `η/2` transfer hold. |
| (B) single Legendre sum | Correct and exact (no linearization: `|y| = D_t y` off the root). `‖f_v‖₂ ≤ (b/d)(1+√(p/n))‖v‖` follows from `Σ_{t<b}g_t ≤ b` and the entry bound. Holds for any real test vector. |
| (C) block means | Correct. The offset average of `‖Pc‖²` is exactly `m−1` (translates of `c` have inner product `−1`). |
| (D) Burgess step | Correct. The form used is `|Σ_{M<n≤M+N}χ(n)| ≪ N^(1−1/r)p^((r+1)/(4r²)+ε)`; Treviño's Corollary 1 (arXiv:1412.3062) gives it with constant 2.74 and `(log p)^(1/r)` for every prime `p ≥ 10⁷`, every `r ≥ 1` and all `M`, `N ≥ 1`, with no upper limit on `N`. Uniformity in the affine shift: `χ(1−x_0−jh) = χ(−h)χ(j − (1−x_0)/h)`, a consecutive sum with arbitrary start. `r = 2` gives `3/16`. |
| (E) `M ≤ p^(1/8−δ)` details | Correct (Cauchy–Schwarz over orthonormal details). `M = ⌊p^(1/10)⌋` is admissible. |
| (F) | Correct as an equivalent form of (A): only `o(n^(1/4))` pieces were removed, uniformly in the test. |
| (G) affine orderings | Correct. Single characters: `r = 6` gives `|B|^(−1/6)p^(7/144+ε) = p^(−1/144+ε)`; block length `≍ T ≈ (p/2)^(1/3)` is inside the nontrivial range `N > p^(7/24)`. Product: the sixth moment `≪ l⁻³ + p⁻¹` (Weil for a non-square of degree `≤ 6`), conditioning on `A + D_0 ≠ 0`, Markov at `p^(−1/100)` and the union over `O(p/T)` blocks give probability `O(p^(0.06−1/3))`. The "proportion `1−o(1)`" statement holds. It has no finite content at feasible orders: `p^(−1/144)(log p)^(1/6)·2.74 < 1` needs `p` beyond `10¹⁰⁰`, and `p^(−1/100) > 0.86` for `p < 3·10⁶`. |
| (H) | Correct: in positions `P₊` is multiplication by `𝟏_{s=+1}`, and `P₊X = P₊Δ_b`. |
| (I) | Correct, but **not specific to failing sequences** (see below). |
| (J) | Correct: `‖D‖ ≤ 1+√3`, `‖(I−D)u‖ ≤ √3‖𝟏_{c=+1}u‖`, the mark bound `X_0 = O(√n𝓛)` (the rederivation of R8 is right). (J) is **necessary and sufficient** for the tail family, in the sense that its left side equals the (A) hinge norm at `v_η` up to `o(n^(1/4))`. |
| Walsh entry bound refinement | Confirmed numerically (table in A4): axis–axis entries below `1/m`, all others `(1+O(1/m))/√n`; below the Paley cap `√(2n+1)/n` from `m = 8` on, above it at `m = 4`. |
| Two draft corrections | Both confirmed (A1). |

**Two findings on the weight of (G)–(J).**

1. **(I) holds for every large prime, failing or not.** `‖𝟏_{c=+1}u‖ = ‖P₊Δ_b‖ ≤ √n‖δ_b‖ = O(√n·T^(−1/4))` by the speed bound, while `‖u‖ ≥ X_0 = 2n/(ψ_b(0)+y_b(0)) ≥ n/(|y_b⁰(0)|+√n) ≫ √n/𝓛`. So `‖𝟏_{c=+1}u‖ = o(‖u‖)` unconditionally, and (I) follows from (G) for all eligible primes. It says that `A*_{−,b}` is, in positions, nearly supported off `{s = +1}`, a set of relative density one half in every block. It is true, and it does not separate a failing sequence from the observed one. Measured: `‖P₊Δ_b‖/‖X‖` falls from 0.015 (`p ≈ 10³`) to 0.0004 (`3·10⁶`); the within-block variation fraction of `|u|` is 0.62 to 0.71 at `10⁴ ≤ p ≤ 3·10⁶` for all 32 orderings tried.
2. **(J) is an exact rewriting, not a reduction in size.** The deleted pieces are negligible at tested orders and the remaining signed sum carries everything (table in D1), while the unsigned sum of the retained detail products is about `1.3·n^(1/4)` at every order. The report's own verdict says the same in words ("no bound at the required scale on a sum of many small terms").

The GPT verdict "inconclusive" is the right label.

## C. The scaling report

`research/native-claude-delayed-window-tail-scaling-218.md`.

**Independent recomputation.** `research/paley-218-audit-recompute.py` shares no code with the worker's programs or the repository. It uses unscaled variables, a direct length-`n` transform (the worker pads to a 5-smooth length), a dense cosine-sum matrix at small orders, the second smallest primitive root (so every vector is permuted by an automorphism of `ℤ_n`), its own `F_{r²}` construction, and a dense Walsh matrix. Orders: primes 1009, 1013, 10009, 10037, 100049, 100069, 1000033, 1000037 (four in each class mod 8), 3162317; reverse side at 1009, 10009, 100049; dense `K` at 1009, 1013 (both sides; also 5021, which has no saved row); squares `97²`, `313²`, `997²` on both sides; Walsh `m = 4, 8, 16, 32` dense and `m = 16, 32, 1024, 262144` on five cells.

Result: 30 rows compared with the saved CSV rows in 19 columns each (five tails, `max(E−U)`, `‖W₋‖₂/(d·n^(1/4))`, `|S|/n`, `RQ(W₋)`, `‖y_b⁰‖₂/√n`, `max(−y_b⁰)/d`, `g`, `m`, `‖ρ‖`, the four model tails). The largest relative difference is `4·10⁻¹⁰` (in `‖ρ‖_∞` at the Walsh size `n = 1.4·10¹¹`); for primes and squares it is at most `4·10⁻¹³`. Full list in `research/paley-218-audit-compare.txt`.

**Tables and fits.** Recomputed from the seven CSV files by `research/paley-218-audit-compare.py`: sample sizes (78, 11, 68, 42, 17), the four "largest order with a nonzero tail" tables, all 28 fitted exponents and prefactors, `d·max(E−U) ∈ [1.19, 4.09]` (`[1.86, 3.19]` from `10⁵`), `‖W₋‖₂² ∈ [1.90, 2.04]·n`, `max(−y_b⁰) ∈ [4.7, 9.5]`, `|S|/n ∈ [0.421, 0.445]`, gap over free gap `∈ [0.974, 1.034]`, `1+RQ ∈ [0.639, 0.654]`, the 793 cases of the Section 4.2 inequality with largest ratio 0.982. All agree with the report. (The rms column differs in the third digit, a convention.)

**The four mathematical statements.**

- Section 4.2, `√tail(η) ≤ ‖W₋‖₂/(d·n^(1/4)) + ‖ρ‖₂/n^(1/4)` for `B ≤ ηd`: **correct** (`x ≤ W₋ + B`, `C ≥ 0`, the root term is non-positive). **Note:** as a proof step it needs `‖ρ‖₂ = o(n^(1/4))`, which the drafts do not state (their `u` is controlled in `ℓ^∞` only). It is true, by R8: Section D2.
- Section 4.3, `𝓛·(1+RQ(W₋)) → ∞` suffices and `1+RQ(W₋) ≥ ‖W₋‖₁²/(n‖W₋‖₂²)`: **correct** (`I + K = 2P₊ + J`).
- "`1+RQ(W₋) ≥ c > 0` …, or equivalently any bound `‖W₋‖₂² = o(n^(7/6))`": **correction.** Not equivalent. The first implies the second through the draft's (2); the converse does not hold. Each is sufficient. The second needs only (4), not (2).
- Section 6 item 2: **correct.** `K` has the eigenvalue −1 with multiplicity `n/2` (`#{s = −1} = (p−1)/4`), so `K_{S,S}` has it whenever `|S| > n/2`. The free value: for free projections of traces `1/2` and `ρ < 1/2` the top of the spectrum of the product is `1/2 + √(ρ(1−ρ))`, hence `1+λ_min = 1 − 2√(ρ(1−ρ))`.

**Smaller points.**

- The residual table of Section 2 covers forward prime rows. On the reverse-side rows `lanczos_resid` reaches `3.9·10⁻⁴` (5.6% of the gap).
- "tends to `(√2−1−η)²/√2`, as the draft states": the draft states a lower bound for the liminf (A4).
- The identical figure `3.55e-15` in both lanes is a coincidence of rounding quanta (`2⁻⁴⁸`): in the GPT replay it occurs at `p = 401`, which is not in the scaling sample.
- Shared dependence (blind item 10): the worker's main program does not import `smoothing.kernel_action`; only one cross-check in `paley-218-tail-scaling-verify.py` does, and the GPT program uses the same function. That cross-check is not independent of the GPT lane's kernel. The audit code uses neither, and agrees with both.

**Evidence and proof kept apart?** Yes. The report says at the top and in the verdict that it is finite floating-point evidence and proves no limit. "Supported" is within the data for the question asked (decay on primes, separation from the controls). One qualification: the mission's "supported" branch was phrased as "decay with the compression gap growing". The gap does not grow in the sense of the criterion (`𝓛·gap ≤ 0.056`), and the report says so plainly. Phrases such as "exactly zero from a threshold-dependent order on" describe the sample only.

## D. The two lanes against each other

### D1. Tensions and tests

No statement of the proof lane is contradicted by the measurements.

- (A) against the data: the model tail `xc_tail_η` and the actual tail differ by the amount allowed (`‖ρ‖₂/n^(1/4)` between 0.09 and 0.013).
- `I_η` is empty at every sampled prime above `5.7·10⁶` for `η = 0.005`. There `v_η = 0` and (J) reads `0 = 0`.
- (G): asymptotic only. At `p = 3162317` with `h = 1` the largest block discrepancy of `|B⁺|/|B|` from `1/4` is 0.23 (block length 117).
- (I): satisfied at every sampled prime, although none is near failure (finding 1 of Section B).
- Left side of (J), computed with a (G)-type ordering chosen among `h ≤ 32`, input blocks `h = 1`, `M = ⌊p^(1/10)⌋`, all divided by `n^(1/4)`:

| p | (A) hinge norm | left side of (F) | left side of (J) | coarse part | deleted details (abs) | all details (abs) |
|---:|---:|---:|---:|---:|---:|---:|
| 10009 | 0.01665 | 0.01671 | 0.01404 | 5e-05 | 0.0027 | 1.05 |
| 10037 | 0.02974 | 0.02572 | 0.02571 | −1e-04 | 0.0039 | 1.46 |
| 100049 | 0.00675 | 0.00696 | 0.00695 | −4e-05 | 0.0007 | 1.39 |
| 100069 | 0.00608 | 0.00594 | 0.00594 | 5e-05 | 0.0006 | 1.32 |
| 1000033 | 0.00066 | 0.00058 | 0.00058 | −3e-06 | 8e-05 | 1.32 |
| 1000037 | 0.00068 | 0.00057 | 0.00057 | −2e-05 | 8e-05 | 1.31 |
| 3162317 | 3.1e-05 | 1.1e-05 | 1.1e-05 | −2e-05 | 3e-05 | 1.45 |

The identities behind the table (adjoint identity (B), Haar reconstruction, the contrast identity) hold to `4·10⁻¹⁵`. The left side of (J) follows the hinge norm within 0.005 and falls with it. The signed sum is 50 to `5·10⁴` times smaller than the unsigned sum of the same terms. At 1009 and 1013 no ordering with all `B⁺` nonempty was found among `h ≤ 32`.

### D2. The cleanest sufficient condition in the zero-floor state

**Proposition (audit; proved from the drafts as verified above, not reviewed by anyone else).** Let `p ≡ 1 mod 4` be prime, with the round's window. Put `x_i = (−y_b⁰(i))_+` for `i ≠ 0`, where `y_b⁰ = √n·z_{4T}⁰` is the zero-floor state. Then off the root

    E_i − U_i = (x_i − C_i)/d + ρ_i,   C_i ≥ 0,   ‖ρ‖₂ ≤ c·n^(1/6)·log(2+T),

with an absolute constant `c`, and `E_0 − U_0 < 0` for all large `p`. Consequently, for every `η > 0` and all large `p`,

    ( Σ_i (E_i − U_i − η)_+² )^(1/2)  ≤  ( Σ_{i≠0} (x_i/d − η)_+² )^(1/2) + c·n^(1/6)·log(2+T).

So the tail estimate holds if

    (Z)   for every fixed η > 0:   Σ_{i≠0} ( (−y_b⁰(i))_+ − ηd )_+²  =  o(d²√n)  =  o(n^(7/6)).

Each of the following implies (Z): (a) `‖(−y_b⁰)_+‖₂² = o(n^(7/6))` off the root, that is `‖(z_{4T}⁰)_−‖₂² = o(√T)`; (b) `max_{i≠0}(−y_b⁰(i)) = o(T)`, and then the tail is `O(n^(1/3)log²n)`; (c) `‖z_{4T}⁰‖₂² = o(√T)`, equivalently `2Σ_{t<4T}(1 − g_t²) − Σ_{t<4T}‖δ_t‖² = o(√T)` for the zero-floor masses `g_t`.

*Proof.* The exact terminal formula (A2) gives `E − U = [A*_{−,b} − ψ_a − Σ_{a<t<b}A*_{+,t}]/d − (g_b−g_a)/d + (r_b−r_a)/(2d)` at the floor `τ`. Off the root replace `A*_{−,b}` by `(−y_b^τ)_+` (error in `[0,√τ]`), `ψ_a` by `|y_a^τ|` (error in `[0,2√τ]`), then the two endpoint states by their zero-floor versions (errors bounded coordinatewise by `|y_b^τ−y_b⁰|` and `|y_a^τ−y_a⁰|`, with `ℓ²` norms `≤ √(2nbτ)` and `√(2naτ)` by A3 (2)). Hence `‖ρ‖₂ ≤ [3√(nτ) + √(8n) + √(2na/T) + √n·|g_b−g_a| + 2√(nW)]/d`, using `‖r_t‖ ≤ 2√n‖δ_t‖ ≤ 2√(nW)`. R8 at the floor `τ` gives `0 ≤ g_t ≤ √W(√2 + ⌈log₂t⌉/2)`, so `√n|g_b−g_a|/d = O(n^(1/6)𝓛)`; the other terms are `O(n^(1/6))`. `C ≥ 0` and the mark bound (A1) finish. ∎

Numerical check: the displayed inequality, and the one of Section 4.2 of the scaling report, hold in all 234 cases of the audit rows (primes, squares on both sides, Walsh; smallest slack 0.0015 in units of `n^(1/4)`).

Dependencies: the exact formula and `r_t` bound of the terminal-occupation draft, the cross-floor bound, R8 at the positive floor, and the mark bound. It does **not** use the cutoff `B`, the source `W`, (3), (4), (6), (7), the entry bound or the signed-sector draft. Because the remainder is small in `ℓ²`, the comparison holds at each `η` separately, with no shift to `η/2`. The condition is sufficient only: it drops the credit `C`.

Where the data sit (audit recomputation and saved rows):

| family | `‖(−y_b⁰)_+‖₂²/n` | same over `n^(7/6)` | `max(−y_b⁰)/d` | `‖z_b⁰‖₂²` |
|---|---|---|---|---|
| primes, `10³ → 3·10⁶` | 2.45 – 2.90, flat | 1.03 → 0.26 | 0.24 → 0.019 | 5.0 – 5.7 (5.60 – 5.67 from `10⁵`) |
| squares, forward side, `r = 97 → 997` | 2.4 → 2.7 | 0.59 → 0.30 | 0.13 → 0.027 | 12.5 → 22.4 |
| squares, reverse side | `≍ n^(1/6)` | 2.45 → 2.21 | 0.49 → 0.44 | 12.5 → 22.4 |
| Walsh, `m = 16 → 2¹⁸` | `≍ n^(1/6)` | 2.39 → 1.96 | 0.49 → 0.42 | 8.4 → 143 (`≈ 2√T`) |

The proved bound is `‖z_b⁰‖² ≤ 8T`, that is `O(n^(4/3))` against the needed `o(n^(7/6))`: a gap of `n^(1/6) = √T`. Both failing controls sit exactly at the critical order `n^(7/6)`. At primes the measured energy is bounded (`Σ_{t<4T}(1−g_t²)` is 3.3 to 3.7 at every prime computed), so (c) holds in the sample with a margin of `√T`. `‖y_b⁰‖₂²/n` lies within 1% of `4√2 = 5.657` from `10⁵` on; I do not know whether that is a coincidence.

## E. Status of every claim

**Open.** (i) The theta target `ϑ/√n → 1` at primes. (ii) The tail estimate `cand:delayed-window-negative-tail`. (iii) The second estimate (not examined). Nothing in this round proves or refutes any of them.

**Proved (agent-checked; not accepted).**

- Drafts: `R₊ = U − E`; mark bound `m ≥ 1/√2 − O(n^(−1/6))`; speed bound; exact terminal formula; the `H`-form equivalence; restriction to the persistently negative set; cross-floor identities; transport (1)–(8); sector (1)–(5); the Walsh family's properties and `liminf tail ≥ (√2−1−η)²/√2`.
- GPT report: (A), (B), (C), (H); (D), (E), (G) given the cited Burgess and Weil bounds; (I) (for all large primes); the equivalences (F) and (J) with (A); the refined Walsh entry bound for large `m` (I checked the mechanism and `m ≤ 32` numerically, not every case of its entry-by-entry estimate).
- Scaling report: the inequality of 4.2, the Rayleigh-quotient remark of 4.3, the eigenvalue −1 statement.
- Audit: the proposition of D2.

**Proved conditionally on a named unproved estimate.** The tail follows from any one of: `𝓛(1+λ_min(K_{S,S})) → ∞`; `𝓛(1+RQ(W₋)) → ∞`; `‖W₋‖₂ = o(d·n^(1/4))`; condition (Z) or its forms (a)–(c). The tail is equivalent to (7) of the transport draft and to (J). None of these estimates is proved.

**Finite evidence.** Every number in the scaling report (reproduced here at 30 rows); the decay and vanishing of the tail on sampled primes; the plateau on the reverse square side; convergence of the Walsh tail to the exact value; the sizes in the table of D1; the energy values in D2.

**Not established.** Any separation of primes from the controls by the proof lane's inputs. (G)–(I) are theorems about primes, but they are satisfied at every prime and constrain nothing beyond (H).

## Commands, exit statuses and hashes

All from the repository root with `OPENBLAS_NUM_THREADS=1 .venv/bin/python -B`. Every command exited 0. The longest run took 320 s and peaked at 2.49 GB.

```sh
research/paley-218-tail-prime-adjoint.py                      # replay, stdout only; sha256 d299912c64011fbbc95afeee463b7f159819991f2cdd7a6dde7255b6a6d74652
coordination/roadmaps/delayed-pinned-fourier-check.py         # replay, stdout only (36 s)
research/paley-218-audit-recompute.py --out research/paley-218-audit-primes.jsonl --primes 1009 1013 10009 10037 100049 100069 1000033 1000037 --sides 1 --proof-lane --jtest-eta 0.005    # 72 s, 0.89 GB
research/paley-218-audit-recompute.py --out research/paley-218-audit-prime3m.jsonl --primes 3162317 --sides 1 --proof-lane --jtest-eta 0.005    # 320 s, 2.49 GB
research/paley-218-audit-recompute.py --out research/paley-218-audit-controls.jsonl --square-roots 97 313 997 --sides 1 -1 --walsh-dense 4 8 16 32 --walsh-cells 16 32 1024 262144    # 42 s
research/paley-218-audit-recompute.py --out research/paley-218-audit-controls.jsonl --primes 1009 10009 100049 --sides -1
research/paley-218-audit-recompute.py --out research/paley-218-audit-controls.jsonl --primes 1009 1013 5021 --sides 1 -1 --dense
research/paley-218-audit-unpinned.py 1000033 1000037
research/paley-218-audit-compare.py > research/paley-218-audit-compare.txt
```

The recompute program appends to its output file; delete the three `.jsonl` files before a replay. A hash check of the manifest (40 entries, 0 mismatches) and two small smoke tests were run from the scratchpad and wrote nothing to the repository. One primary source was consulted, arXiv:1412.3062, for the statement of the Burgess inequality.

| file | SHA-256 |
|---|---|
| `research/paley-218-audit-recompute.py` | `1b00759dbddca46bfd5573b2d4180d8406c1db9a4d3cc3b7f288becd188c0980` |
| `research/paley-218-audit-compare.py` | `b5bffcd39cb9312d1a4f9a75b969aba3831659d01824045989e46e7cfae65aad` |
| `research/paley-218-audit-unpinned.py` | `ce479a4673b19fe3d14ba9dc17ddb2c7c6d1f9b4e1aca633298bd086adb79aa5` |
| `research/paley-218-audit-primes.jsonl` | `0013d309ac73d9f39b43b0ebfd21ebd14e45e4c37d0384b6f49033c5737ec6fb` |
| `research/paley-218-audit-prime3m.jsonl` | `9ba045d836dcc6441cc376eb796161badad3b4ca88cde2e22df1c851be8172d3` |
| `research/paley-218-audit-controls.jsonl` | `9a1b120ab4280d0bc2a22d813b792741eab2472270d4f0e4c106ed5074b369a3` |
| `research/paley-218-audit-compare.txt` | `fd1525bbbd36d3cb951f8eddafc3ea4edc7f8f6fba72e9c44f4a159c36d00fe4` |

The `seconds` field of the `.jsonl` rows varies between runs; the other fields are deterministic on one machine.

**Not done.** No order above `3.2·10⁶` was recomputed. `λ_min(K_{S,S})` was not recomputed (the brief did not ask for it); the Lanczos values rest on the worker's code and its dense cross-check at small orders. The second estimate was not touched. The GPT report's entry-by-entry Walsh estimate was checked numerically up to `m = 32` only.

## Verdict

An agent audit; not human acceptance, not certification.

| object | verdict |
|---|---|
| GPT report `gpt-delayed-window-tail-prime-input-218.md` | **Correct as stated.** No error found in (A)–(J). Two findings on weight: (I) holds at every large prime and so does not characterize failure; (J) is an exact rewriting whose remaining sum carries the whole quantity. "Inconclusive" stands. |
| Scaling report `native-claude-delayed-window-tail-scaling-218.md` | **Correct with the listed corrections** (Section C): "equivalently" in 4.3 is wrong (one-way implication); the Walsh limit is a liminf bound in the draft; the 4.2 inequality needs the `ℓ²` remainder bound of D2 to serve as a proof step. All recomputed numbers, tables and fits reproduce. "Supported" is worded as finite evidence. |
| Draft: negative spectrum | **Correct with the listed corrections:** padding undefined at `p = 5`; table columns normalized inconsistently and not replayable from the linked checker. |
| Draft: terminal occupation | **Correct as stated.** |
| Draft: zero-floor transport | **Correct as stated.** (5) can be sharpened to one `ℓ²` remainder `O(n^(1/6)log n)`. |
| Draft: signed-sector obstruction | **Correct with the listed corrections:** the `,qquad` typo. The Walsh family has the stated properties; its tail limit is proved as a lower bound. |

**Strongest remaining obligation.** The tail estimate itself. In its cleanest verified form: for every fixed `η > 0`, `Σ_{i≠0}((−y_{4T}⁰(i))_+ − ηd)_+² = o(n^(7/6))` for the zero-floor orbit at all primes `p ≡ 1 mod 4`. Energy gives `O(n^(4/3))`. The missing factor is `√T`, and the square-order reverse side and the Walsh family sit exactly at `n^(7/6)`. The proof lane's prime-field inputs (Burgess on few details, block equidistribution) do not touch this factor.

**Recommended next assignment.** One proof call on zero-floor energy saturation: prove or refute, for all eligible primes, `‖(z_{4T}⁰)_−‖₂² = o(√T)`, for instance through the masses `g_t = ‖φ_t⁰‖₁/(2√n)` by showing `Σ_{t<4T}(1 − g_t²)_+ = o(√T)`. The worker should state which property of the prime multiplier forces `g_t → 1` and where the square-order block `A` (`|A| = (r+1)/2`, `λ_k = r`) and the Walsh planted block break it. If proved, the tail estimate follows by the proposition of D2 and the next call is the Jacobi pairing estimate. If a cofinal prime family with `‖(z_{4T}⁰)_−‖₂² ≫ √T` is found, the tail is not refuted (the credit `C` remains), and the next step is to test `C` on that family. If inconclusive, the call should report the trajectory `t ↦ (g_t, ‖z_t⁰‖²)` beyond `4T` at primes against both controls, which the current data do not contain.
