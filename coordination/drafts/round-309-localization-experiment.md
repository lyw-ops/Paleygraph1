# Localization experiment: where the difference between primes and square orders lies

A Claude Fable 5.2 session completed this on 2026-12-05 at the user's request. This is an agent assessment and a numerical diagnostic, not an acceptance or coordinator record, and it does not change the status of any round. All computations are in binary64. The operators obtained in the experiments by "replacing" and "planting" are artificial reflection operators, not the Paley operator of any field, and are used only to locate the threshold.

## Conclusions

1. **The entire difference between square orders and primes lies on the subfield frequencies.** Replace the `r−2` values of the square-order symbol on the subfield subgroup with random signs (fewer than 2% of all frequencies, and 0.2% on `1009²`), leave the rest unchanged, and the energy of the cold orbit, `Σg_t` and the number of positive times all return to the values of primes of the same size.
2. **Runaway happens only when the order of the coherent subgroup exceeds `√n`.** In the symbol of a genuine prime, change all the frequencies of a subgroup of order `d` to the same sign: for `d≤√n` the energy is unchanged, and for `d>√n` the subgroup component grows quadratically in time. The threshold falls at `d/√n=1` at all three sizes `n≈5·10⁴`, `5·10⁵` and `5·10⁶`.
3. **The mechanism is an exact recursion.** The mean on the comb `i≡0 (mod d)` increases by at least `1/m−1/√n` per step (`m=n/d` is the number of points of the comb): the marked point injects `2/m` into the comb at each step, and the global mean deducts `2μ_t/√n≈2/√n` at each step. The resulting prediction `E_sub≈(b²/m)(1−m/√n)²` differs from the measured value by at most 13% in every row with `n≥5·10⁵` and `d/√n≥1.1`, and on square orders it gives `E_b≳1.94√T` (conditional on the marked component being small; see the "Mechanism" section).
4. **This threshold coincides with the Hanson–Petridis clique bound.** A fully coherent subgroup of order `d` is a clique or an independent set of the Paley graph, and Hanson–Petridis gives `d(d−1)≤n`, that is, `m≥d−1`. The runaway condition is `m<d`. The only supercritical case not excluded in prime fields is `m=d−1`, and in that case the total of the linear term over `b=4T` steps is about `2T/√n`, which tends to zero.
5. **What is not excluded is "near-coherent".** After part of the coherence is erased at random, the comb mean no longer grows linearly but saturates after about `2λ/(1−λ)` steps (`λ` is the mean of the symbol on the subgroup). For fixed `λ<1` the subgroup energy tends to zero with `n`; to produce energy of order `√T` within `4T` steps one needs `1−λ≲1/T`. On whether a prime field can contain a subgroup of order between `√n` and `√(2n)` with defect proportion below `1/T`, I found no known result.

These conclusions concern only subgroup-type obstructions. They do not prove the first gate, and they do not exclude coherent structures of other shapes.

## Setup

The cold orbit is as in R301: `x_{t+1}=(x_t+Kφ_t)/2`, `x_0=0`, `φ_t(0)=√(4+x_t(0)²)`, and otherwise `φ_t(i)=|x_t(i)|`, `T=⌈n^{1/3}⌉`, `b=4T`, `2μ_t=‖φ_t‖₁/√n`. `K` is a symmetric circulant operator with symbol `s(0)=0` and otherwise `s(h)=±1`.

Take `d | n` and `m=n/d`. The frequency support of the functions of period `d` is the multiples of `m`, which correspond to the subgroup `U` of order `d` inside the subgroup of squares of `F_q^×`; the values of the symbol on it are `χ(1−u)`. Readouts:

- `E_sub`: the energy of `x_b` on these nonzero frequencies; `E_rest=E_b−E_sub`.
- Comb mean `y_t`: the average of `x_t` over the `m` points `i≡0 (mod d)`.
- `λ`: the average of the symbol on `U∖{1}`.

## Experiment 1: replacing the subfield frequencies

Square order `q=r²`, `d=r−1`, `m=(r+1)/2`, `d/√n≈1.41`. "Replaced" means that the symbol on the subfield frequencies is replaced by symmetric random `±1`, with the other frequencies unchanged.

| Field | `T` | `λ` | `E_b` | `E_sub` | `E_rest` | `Σg_t` | Positive times |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `103²` as is | 18 | 1.000 | 12.722 | 9.110 | 3.612 | 3.085 | 71 |
| `103²` replaced | 18 | −0.050 | 5.548 | 0.077 | 5.471 | 0.709 | 10 |
| `317²` as is | 37 | 1.000 | 16.580 | 12.341 | 4.240 | 5.565 | 147 |
| `317²` replaced | 37 | 0.137 | 5.625 | 0.036 | 5.589 | 0.996 | 16 |
| `1009²` as is | 80 | 1.000 | 22.121 | 17.429 | 4.692 | 8.733 | 319 |
| `1009²` replaced | 80 | 0.007 | 5.659 | 0.010 | 5.649 | 1.102 | 22 |

Control: for the 24 genuine primes used in this experiment, `E_b` is between 5.58 and 5.67 and `E_sub` is at most 0.053. For the 15 primes with `n≈5·10⁴`, `Σg_t` is between 0.95 and 0.99 and there are 16 to 17 positive times; for the 9 primes with `n≈5·10⁵`, `Σg_t` is between 1.089 and 1.097 and there are 22 to 23 positive times. After replacement, `317²` and `1009²` differ from primes of the same size by less than 1%. The prime of the same size as `103²` is the `10009` of the [R301 independent audit](round-301-reduction-audit.md): `E_b` 5.463, `Σg_t` 0.738, 11 positive times.

In the square orders as is, `E_rest` is actually smaller than for primes (3.6 to 4.7, against 5.6 for primes). The extra energy is entirely on the subfield component.

## Experiment 2: planting a coherent subgroup in a genuine prime

Take a prime `p≡1 (mod 4)` such that `n=d·m` and `d` is close to a given `ρ√n`, and change the symbol to `+1` on all of `U∖{1}`. For the "Lower bound" and "Model" of the table below, see the next section.

| `n` | `T` | `d/√n` | `E_b` | `E_sub` | Model `E_sub` | `m·y_b` | Lower bound | Positive times |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50076 | 37 | 0.349 | 5.623 | 0.012 | 0 | 2.43 | −269.43 | 17 |
| 49298 | 37 | 0.707 | 5.627 | 0.020 | 0 | 2.22 | −57.93 | 16 |
| 50250 | 37 | 0.897 | 5.663 | 0.045 | 0 | 3.13 | −15.07 | 17 |
| 50400 | 37 | 0.998 | 5.625 | 0.070 | 0 | 3.68 | 1.41 | 16 |
| 51230 | 38 | 1.038 | 5.782 | 0.344 | 0.144 | 8.55 | 7.27 | 17 |
| 49938 | 37 | 1.101 | 6.501 | 1.218 | 0.905 | 15.64 | 15.01 | 17 |
| 50384 | 37 | 1.194 | 8.272 | 3.351 | 3.075 | 25.02 | 24.88 | 96 |
| 50400 | 37 | 1.403 | 15.476 | 11.146 | 11.300 | 42.15 | 42.15 | 147 |
| 50064 | 37 | 1.998 | 44.468 | 41.466 | 48.784 | 68.07 | 68.07 | 147 |
| 497970 | 80 | 0.701 | 5.650 | 0.009 | 0 | 2.79 | −133.12 | 22 |
| 501804 | 80 | 0.898 | 5.643 | 0.014 | 0 | 3.00 | −33.94 | 23 |
| 503384 | 80 | 0.996 | 5.673 | 0.045 | 0 | 5.52 | 0.78 | 23 |
| 502334 | 80 | 1.047 | 5.952 | 0.419 | 0.304 | 16.78 | 16.04 | 24 |
| 501810 | 80 | 1.098 | 6.845 | 1.436 | 1.271 | 30.38 | 29.98 | 102 |
| 500910 | 80 | 1.200 | 10.162 | 5.007 | 4.804 | 54.31 | 54.17 | 285 |
| 502488 | 80 | 1.406 | 21.591 | 16.892 | 16.970 | 92.22 | 92.20 | 319 |
| 4995648 | 171 | 0.950 | 5.659 | 0.006 | 0 | 3.70 | −33.53 | 33 |
| 5017584 | 172 | 0.998 | 5.660 | 0.012 | 0 | 4.94 | 0.88 | 34 |
| 4996544 | 171 | 1.050 | 6.159 | 0.595 | 0.507 | 35.55 | 34.66 | 34 |
| 4998720 | 171 | 1.100 | 7.533 | 2.049 | 1.913 | 64.50 | 64.08 | 500 |

- At the critical point (`d/√n≈1`), `E_sub` decreases with size: 0.070, 0.045, 0.012. At `d/√n≈1.05` it increases: 0.344, 0.419, 0.595. The position of the threshold does not drift with size.
- Planting `−1` gives a symmetric result. At `n≈5·10⁴` both signs were run for each of seven orders; `E_sub` differs by at most 0.14, and `m·y_b` has the opposite sign.
- The planted primes with `d/√n=1.40` are numerically close to the genuine square orders `317²` and `1009²` of the same size (`E_sub` 11.15 against 12.34, and 16.89 against 17.43).

## Mechanism: the recursion for the comb mean

Suppose the symbol equals one and the same `ε=±1` on all nonzero multiples of `m`. `K` is a Fourier multiplier, it commutes with "averaging over the residue classes modulo `d`", and on functions of period `d` it equals `ε(I−jj*)`. Write `a_t` for the average of `φ_t` over the comb; then

`y_{t+1} = (y_t + ε(a_t − 2μ_t/√n))/2`.

This is an identity. In the 42 fully coherent runs its residual is at most `2.3·10⁻¹⁶`.

The comb contains the marked point. Write `δ_t=φ_t(0)−|x_t(0)|`; by the convexity of `|·|`, `a_t ≥ |y_t| + δ_t/m`. Also `(εy+|y|)/2≥εy`, so

`ε·y_b ≥ Σ_{t<b} (δ_t/(2m) − μ_t/√n)`.

This is the "Lower bound" of the table (multiplied by `m`). It is not violated in any of the 42 runs; for `d/√n≥1.1` it differs from the measured value by less than 5%.

Using in addition `δ_t≥2−|x_t(0)|` and the `Σ_{t<b}μ_t≤b` given by the energy identity:

`ε·y_b ≥ b(1/m − 1/√n) − Σ_{t<b}|x_t(0)|/(2m)`, `E_b ≥ m·y_b²`.

- This is a conditional statement: provided `Σ|x_t(0)|=o(b)`, every reflection operator with a fully coherent subgroup and `m<√n` has `E_b ≥ (b²/m)(1−m/√n−o(1))²`. For `Σ|x_t(0)|/b` I have only numerical values: on square orders it is 0.059, 0.036, 0.029, decreasing with size; there is no proof.
- The "Model" of the table is `E_sub=(b²/m)(1−m/√n)²`, that is, taking `δ_t=2` and `μ_t=1`.
- Written in terms of `ρ=d/√n`: `E_sub≈16ρ(1−1/ρ)²·√T`. For square orders `ρ→√2`, and the coefficient is 1.94. Measured `E_sub/√T`: `103²` 2.15, `317²` 2.03, `1009²` 1.95.
- The reverse direction (no growth when `m>√n`) is not proved. Numerically `m·y_b` stays between 1.9 and 5.5. The reason is that the fluctuation `√(E/n)` on the comb is larger than `y`, the convexity inequality is far from equality, and at each step the comb mean is roughly halved and then `1/m` is added back.

## Experiment 3: partial coherence

Change only a randomly chosen part of the subgroup frequencies to `+1`, and keep the original values on the rest. Replacing the symbol on the subgroup by its mean `λ` and ignoring the fluctuating part, the recursion above becomes `y_{t+1}≈((1+λ)/2)y_t+λ(1/m−1/√n)`, whose solution is

`m·y_t ≈ (2λ/(1−λ))(1−m/√n)(1−((1+λ)/2)^t)`.

This is a heuristic model, not an identity.

| `n` | `d/√n` | `λ` | `E_b` | `E_sub` | Model `E_sub` | `m·y_b` | Model `m·y_b` | Saturation steps `2λ/(1−λ)` |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 50400 | 1.403 | 0.478 | 5.623 | 0.041 | 0.002 | 0.87 | 0.53 | 1.8 |
| 50400 | 1.403 | 0.720 | 5.630 | 0.063 | 0.014 | 2.19 | 1.48 | 5.1 |
| 50400 | 1.403 | 0.834 | 5.647 | 0.094 | 0.052 | 3.10 | 2.90 | 10.1 |
| 50400 | 1.403 | 0.936 | 5.906 | 0.496 | 0.439 | 8.25 | 8.38 | 29.4 |
| 50064 | 1.998 | 0.534 | 5.660 | 0.069 | 0.012 | 1.17 | 1.14 | 2.3 |
| 50064 | 1.998 | 0.695 | 5.683 | 0.099 | 0.046 | 1.98 | 2.28 | 4.6 |
| 50064 | 1.998 | 0.848 | 5.812 | 0.345 | 0.275 | 5.09 | 5.55 | 11.1 |
| 50064 | 1.998 | 0.964 | 9.006 | 4.068 | 5.581 | 20.40 | 25.00 | 53.8 |
| 50064 | 1.998 | 0.991 | 21.450 | 17.294 | 25.673 | 43.35 | 53.62 | 221.0 |
| 502488 | 1.406 | 0.731 | 5.645 | 0.019 | 0.005 | 2.05 | 1.57 | 5.4 |
| 502488 | 1.406 | 0.847 | 5.652 | 0.033 | 0.020 | 3.26 | 3.21 | 11.1 |
| 502488 | 1.406 | 0.952 | 5.822 | 0.275 | 0.258 | 11.12 | 11.41 | 39.5 |
| 502488 | 1.406 | 0.992 | 9.801 | 4.597 | 5.301 | 47.65 | 51.69 | 247.0 |
| 503384 | 1.993 | 0.686 | 5.658 | 0.035 | 0.013 | 2.25 | 2.17 | 4.4 |
| 503384 | 1.993 | 0.867 | 5.749 | 0.160 | 0.118 | 6.45 | 6.49 | 13.0 |
| 503384 | 1.993 | 0.949 | 6.459 | 0.996 | 0.967 | 17.81 | 18.55 | 37.3 |
| 503384 | 1.993 | 0.994 | 27.970 | 23.349 | 30.593 | 90.49 | 104.36 | 351.2 |

- For `λ≤0.85` the subgroup energy is below 0.35, and at the same `λ` it is smaller the larger the size (`λ≈0.85`, `d/√n=1.4`: 0.094 falls to 0.033).
- In the rows with `λ` between 0.83 and 0.95, the model value of `m·y_b` differs from the measured value by at most 9%. In the four rows with `λ>0.96` the model overestimates by 8% to 24%. In the rows with `λ<0.75` the signal is below the fluctuations and no comparison is possible.
- According to the model, the subgroup energy after saturation is `(4λ²/(1−λ)²)(1−m/√n)²/m`, which for fixed `λ<1` tends to zero with `n`. To reach order `√T` within `b=4T` steps, the number of saturation steps must be of the same order as `T`, that is, `1−λ≲1/T`.

The defects here are chosen at random. In a genuine field the incoherent part of the symbol has structure, and the model may not apply to it.

## Implications for primes

Let `U` be a subgroup of order `d` inside the subgroup of squares, with `χ(1−u)` identically `+1` on `U∖{1}`. Then for `u≠u'`, `u−u'=−u'(1−u/u')` is a square, and `U` is a clique of the Paley graph. When it is identically `−1`, `U` is an independent set, and it is a clique after multiplication by a non-square.

Hanson–Petridis (Stepanov's method, for prime fields only): when `A−A` lies in the `k`-th roots of unity together with `{0}`, `|A|(|A|−1)≤k`. Taking `k=n` gives `d(d−1)≤n=dm`, that is, `m≥d−1`. The runaway condition is `m<√n`, that is, `m<d`.

- In a prime field a fully coherent and supercritical subgroup can only have `m=d−1`. In that case `1−m/√n≈1/(2d)`, and the total of the linear term in the lower bound is `b/(2d)≈2T/√n`, which tends to zero.
- In square order the subfield gives `d=r−1` and `m=(r+1)/2`, with `d/√n→√2`. The Hanson–Petridis proof does not apply here, and the clique bound `√q` is attained by the subfield.
- So for subgroup-type obstructions, the dynamical threshold and the clique bound of prime fields coincide in the leading term, with neither margin nor gap.
- The Weil bound gives `|Σ_{u∈U}χ(1−u)|<√p`, that is, `|λ|≲√(2n)/d`. For `d>√(2n)` it gives that `λ` is far from 1, and for `d≤√(2n)` it gives no information. The Weil bound holds equally in square order, and the subfield of a square order attains `λ=1` exactly at `d≈√(2n)`.
- The remaining window is `√n<d≤√(2n)` with `1−|λ|≲1/T`: a subgroup that is fewer than `d/T≈n^{1/6}` elements short of being a clique. Excluding it requires a stability version of Hanson–Petridis. I ran one search and did not find such a result; the search was not thorough.
- Genuine primes are far from this window. Over the 24 primes the largest `|λ|` is 0.24, and its order of magnitude is `d^{-1/2}`.

There are two implications for the route.

**First, the prime input that is needed is at the `√p` scale and is a conclusion of clique-bound type.** The [input ledger](round-296-discriminating-input-ledger.md) records that R288 judged Hanson–Petridis to be "at the `√p` scale, not applicable"; what was being sought at that time was a saving at `d≍p^{1/6}`. This experiment shows that the square-order obstruction is exactly at the `√p` scale, and that subgroups of small order `d≤√T` have no visible effect at all after planting (the rows with `d/√n≤0.9`).

**Second, an input that holds for every finite field cannot complete the proof.** The Weil bound, the Katz estimate and the absolute value of Jacobi sums hold equally over `q=r²`, whereas the energy bound needed for the first gate does not hold there. The recent inputs that I have read (the Katz estimate of R306, the Jacobi interface of R309) belong to this class. This point is already a conclusion in the [square-order control](round-296-square-order-control.md); what is added here is the specific place where it fails.

## Not done

- Only subgroup-type coherent structures were tested. Other shapes (unions of cosets, near-cliques that are not subgroups, supports that vary in time) were not tested. Excluding subgroup-type obstructions is not the same as proving the first gate.
- That the comb mean does not grow when `m>√n` is only numerical. `Σ|x_t(0)|=o(b)` is only numerical.
- Partial coherence was run only with random defects, and only at the two orders `d/√n=1.4` and `2.0`.
- The horizon is fixed at `b=4T`. The sizes go up to `n≈5·10⁶`. Square orders were run only up to `1009²`; the construction of the symbol for `3167²` was too slow and was stopped partway, so there is no data.
- The Hanson–Petridis proof was not audited; what is cited is the statement of the paper. On whether a stability version already exists, only one search was run.
- The full text of R305 to R309 was not read. The subfield column `KA=A−j` of R305 is the static form of the same structure; the threshold on the orbit and its coincidence with the clique bound I did not see while browsing, and I cannot rule out that they are already there.

## Replay

~~~sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
R=coordination/drafts/round-309-localization-experiment.py
.venv/bin/python -B $R --unplant 103 317 --target-n 50000
.venv/bin/python -B $R --target-n 50000 --ratios 0.9 0.95 1.0 1.02 1.05 1.1 1.15 --sign 1 -1
.venv/bin/python -B $R --target-n 50000 --ratios 1.41 2.0 --coherence 0.5 0.7 0.85 0.95 0.99
.venv/bin/python -B $R --unplant 1009 --target-n 500000 --ratios 0.7 0.9 0.95
.venv/bin/python -B $R --target-n 500000 --ratios 1.0 1.05 1.1
.venv/bin/python -B $R --target-n 500000 --ratios 1.15 1.2 1.41
.venv/bin/python -B $R --target-n 500000 --ratios 1.41 2.0 --coherence 0.7 0.85 0.95 0.99 --skip-genuine
for ratio in 0.95 1.0 1.05 1.1; do .venv/bin/python -B $R --target-n 5000000 --ratios $ratio --skip-genuine; done
~~~

The saved output is concatenated in this order. The random signs are generated sequentially within each invocation by `--seed 309`, so the grouping of the invocations must match the above. Each run at `n≈5·10⁶` takes about 12 minutes.

[Script](round-309-localization-experiment.py) · [Output](round-309-localization-experiment.jsonl) · [R301 independent audit](round-301-reduction-audit.md) · [Square-order control](round-296-square-order-control.md) · [Input ledger](round-296-discriminating-input-ledger.md) · [Hanson–Petridis](https://arxiv.org/abs/1905.09134)
