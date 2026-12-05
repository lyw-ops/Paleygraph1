# In-depth independent review of the R301 reduction

Completed by a Claude Fable 5.2 session on 2026-12-05 at the user's request. Its subject is the conditional energy transfer and the history identity in the [R301 research report](../../research/native-claude-prime-cold-marked-window-301.md). This is an agent assessment, not an acceptance or a coordinator record, and it does not change the status of R301. The original independent review of R301 is Astra session `01a2423b`; this draft was completed independently by a different model, without reading the derivation part of that review.

## Conclusions

1. **The reduction itself is correct.** I re-derived, step by step, the conditional energy transfer, the history identity (1), the bounds on the two small terms and the Gauss sum expansion (3), and found no error. An independent script was run on 10 primes and 4 square orders, and its readings agree with the report on the six fields that overlap with it.
2. **It does not reduce the difficulty, and it states the gap too strongly.** The hypothesis "every window sum has an absolute upper bound" gives `E_b=O(log T)`. The first gate needs only `o(√T)`. The same chain of inequalities shows that the total of the window sums `Σ g_t` and `E_b` plus the total kinetic energy control each other at the scale `√T`, so the new target is an equivalent restatement of the energy target.
3. **On primes the number of positive times is about `2.6√T`.** The report says that the existence of unbounded active sets on the primes "is itself undecided". Numerically it is unbounded, and it sits at the critical scale.
4. **This route cannot see which side it is on.** `r_t`, `μ_t`, `E_t` are the same on both sides, so the input it needs can only be primality. The first gate on the positive side of the square orders holds numerically, while its energy is `2.5√T`, which shows that "small energy" is sufficient for the first gate, and is not a necessary condition independent of the field.

## Step-by-step check

Notation as in the report: `x_{t+1}=(x_t+Kφ_t)/2`, `x_0=0`, `φ_t(0)=√(4+x_t(0)²)`, the other entries are `φ_t(i)=|x_t(i)|`, `r_t=(Kx_t)(0)`, `2μ_t=‖φ_t‖₁/√n`, `E_t=‖x_t‖²`, `g_t=[r_t−2μ_t]_+`, `u_t=[2−r_t]_+`, `b=4T`.

| Step | My derivation | Result |
| --- | --- | --- |
| `Kj=0`, `K²=I−jj*` | The multiplier is 0 at the zero frequency, and its square is 1 at the other frequencies | Holds |
| `r_{t+1}=r_t/2+φ_t(0)/2−μ_t/√n` | Apply `K` to the update formula, then take the marked component | Holds |
| `E_{t+1}−E_t=2−2μ_t²−‖x_{t+1}−x_t‖²` | The midpoint identity, plus `‖Kφ_t‖²=E_t+4−4μ_t²` | Holds |
| `Σμ_t²≤b`, `Σμ_t≤b` | From `E_b≥0` and Cauchy–Schwarz | Holds |
| `u_{t+1}≤u_t/2+μ_t/√n` | Use `φ_t(0)≥2` | Holds |
| `Σ_{t<b}u_t≤4+2b/√n` | Sum, with `u_0=2` | Holds, and is close to equality |
| `[1−μ²]_+≤2[1−μ]_+≤u_t+g_t` | Split into the two cases `μ≤1` and `μ>1` | Holds |
| Dyadic cover and number of windows `1+⌈log₂(2T)⌉` | The `[2^j,2^{j+1})` cover up to `2T−1`, then add `[2T,4T)` | Holds |
| `E_b≤8+4b/√n+2C(1+⌈log₂(2T)⌉)` | Combine all of the above | Holds |
| Hinge `≤|x_b|`, hence `H≤√E_b` | The other terms in the definition of the hinge are nonnegative | Holds |
| `Σ_{t∈D}x_t=KH` and identity (1) | Expand the midpoint recursion, then use that `K` is self-adjoint | Holds |
| `U_D≤(2b+2m)/√n` | `β_s≤1`, `c≤2` | Holds |
| `Σ|x_t(0)|≤2Lb`, `L_D^0≤(4L+2)b/√n` | The recursion for the marked component, plus the entry bound | Holds |
| `H(0)≥2Σ_{t∈D}(1−2^{−t})` | `φ_s(0)≥2` | Holds |
| Expansion (3) | Quadratic Gauss sum, `p≡1 mod 4` | Holds |

`‖k‖₁/√n→2√2/π` is taken from R298 and depends on the equidistribution theorem for the angles of Jacobi sums. I checked only the numerics: on all 14 fields it lies between 0.898 and 0.901.

## Independent recomputation

The script does not reference the companion script of R301. The field symbol is taken from my comparison script of yesterday; the orbit, the readings and the identities are rewritten from the definitions in the report. Everything is binary64.

| Field | `T` | `E_b` | `Σ_{t<4T} g_t` | `max A_m` (position) | Positive times | Count `/√T` |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| 10009 | 18 | 5.4626 | 0.738 | 0.343749 (4) | 1–11 | 2.59 |
| 30013 | 25 | 5.5764 | 0.868 | 0.370184 (4) | 1–14 | 2.80 |
| 30029 | 25 | 5.5376 | 0.836 | 0.370054 (4) | 1–13 | 2.60 |
| 100049 | 37 | 5.6499 | 0.983 | 0.411642 (4) | 1–16 | 2.63 |
| 300017 | 54 | 5.6270 | 1.046 | 0.422495 (4) | 1–19 | 2.59 |
| 300073 | 54 | 5.6413 | 1.054 | 0.425470 (4) | 1–20 | 2.72 |
| 1032193 | 81 | 5.6459 | 1.089 | 0.432449 (4) | 1–23 | 2.56 |
| 3000017 | 115 | 5.6553 | 1.126 | 0.439820 (4) | 1–28 | 2.61 |
| 3000029 | 115 | 5.6479 | 1.120 | 0.437935 (4) | 1–27 | 2.52 |
| 10000121 | 171 | 5.6547 | 1.145 | 0.441217 (4) | 1–35 | 2.68 |
| 103² | 18 | 12.7222 | 3.085 | 1.979328 (36) | 1–71 | 16.7 |
| 317² | 37 | 16.5805 | 5.565 | 3.647967 (74) | 1–147 | 24.2 |
| 1009² | 80 | 22.1212 | 8.733 | 5.898844 (160) | 1–319 | 35.7 |
| 3167² | 172 | 30.4585 | 13.170 | 9.147928 (344) | 1–687 | 52.4 |

- In the six rows that overlap with the table in the report, `max A_m`, the position and the positive times all agree.
- The residuals of the recursion and of the energy identity are below `4·10⁻¹⁴`. The error of identity (1) on the windows that were checked is below `6·10⁻¹⁴`. For `10009`, `30013`, `30029`, `100049`, `103²`, `317²` all windows were checked; for `300017`, `300073` the first 80 were checked; for `1032193`, `1009²` only the first 24 were checked because of memory limits; above `3·10⁶` identity (1) was not checked. The `windows_checked` field in the stored output was computed by an old formula and counts one fewer than the actual number; the script has been corrected.
- The two rows of the history table in the report, `10009` with `m=6` and `103²` with `m=36` (`a₀`, `P`, `C_D`, `U_D`, `L_D`, `A_m`), agree item by item.
- In every computed example the positive times of a prime form one consecutive run starting from 1.

## Four-point assessment

**1. The new target is equivalent to the energy target; it has not become weaker.** For every `t` we have `2(1−μ)−(1−μ²)=(1−μ)²≥0`, so `g_t≥(1−μ_t²)−u_t`. Summing and using the energy identity:

`Σ_{t<b} g_t ≥ ½(E_b+Σ‖x_{t+1}−x_t‖²) − 4 − 2b/√n`.

In the other direction, when `μ_t≤1` we have `g_t≤2(1−μ_t²)+[r_t−2]_+`, so

`Σ_{t<b} g_t ≤ E_b+Σ‖x_{t+1}−x_t‖² + Σ(2[μ_t²−1]_+ + [r_t−2]_+)`.

The last sum is below 0.02 in all computed examples. Therefore, at the scale `√T`, `Σ g_t=o(√T)` and "`E_b` plus the total kinetic energy `=o(√T)`" imply each other. R301 moved the problem from the energy to a scalar time series on the marked column, and gave it a history-dependent expression (1). This is a new handle, but the strength has not changed.

**2. The gap should be written as `o(√T)`, not `O(1)`.** The report and the coordinator record write the unpaid inequality (2) as holding to absolute additive error `O(1)`, and the pause condition is also set according to it. By the same chain, the first gate needs only `Σ_{t<4T} g_t=o(√T)`, that is, the error budget of each dyadic window is `o(√T/log T)`. Numerically the true value is near 1.15 and appears to be converging, which leaves a large margin below the required `o(√T)`. Setting the pause condition by `O(1)` would shut out approaches that prove only a weaker bound.

**3. The active set is unbounded, and it is at the critical scale.** On the 10 primes the number of positive times divided by `√T` lies between 2.52 and 2.80, with no trend. Hence the marked work `P=(1−a₀)H(0)` on the longest active window is about `0.4·|D|≍√T`, and the obstruction in the report, that a flat history "cannot supply this payment on a long active set", actually occurs on primes. Even if the error budget is relaxed to `o(√T/log T)`, the signed `C_D` still has to match `P` in the leading constant. This is of the same nature as the leading constant of the original conjecture being 1. On the other hand, the late `g_t` are very small: on `10000121` the sum over the window `[16,32)` is 0.047, and over `[32,64)` it is 0.0005. The counting bound `A_m≤2|D|` is too crude; what has to be used is the decay of `g_t`.

**4. Primes and square orders separate at times of order `√T`.** The first four dyadic window sums of `1009²` are 0.097, 0.287, 0.440, 0.268, almost the same as the 0.097, 0.286, 0.432, 0.249 of a prime of the same size. They separate from `[16,32)` onward: the square order has 0.072, 0.172, 0.829, 3.701, and the prime has 0.025, 0, 0, 0. The early orbit does not depend on the field, and primality acts only after `t≳√T`. This localizes the required arithmetic input to a time range. The next larger size behaves the same way: the window sums of `3167²` are 0.099, 0.290, 0.444, 0.273, 0.066, 0.065, 0.269, 1.190, 5.008, and those of the prime `10000121` are 0.099, 0.290, 0.441, 0.268, 0.047, 0.0005, and zero after that.

## Two small corrections to the report

- "Existence of unbounded active sets on the primes is itself undecided": it is undecided as far as proof goes; numerically the count is about `2.6√T`. I suggest stating this explicitly.
- After (2), the statement that it is equivalent to the original window bound is correct, but the original window bound itself is stronger than what the first gate needs; see point 2.

## What was not done

- I did not review the proofs of the single-column limit theorem and the entry bound of R298; I checked only the numerics.
- I did not review the readings of the `|v|≤8` truncation in the report, and I did not recompute the 160-bit interval results.
- That `E_b=o(√T)` implies the first gate is taken from the R260 checkpoint; I did not re-derive it.

## Replay

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B coordination/drafts/round-301-reduction-audit-check.py --prime 10009 30013 30029 100049 300017 300073 --square 103 317
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B coordination/drafts/round-301-reduction-audit-check.py --history-cap 48 --prime 1032193 3000017 3000029 10000121 --square 1009 3167
~~~

[Script](round-301-reduction-audit-check.py) · [Output](round-301-reduction-audit.jsonl) · [R301 acceptance](../../research/round-301-acceptance.json) · [Convergence rules](round-296-convergence-rules.md)
