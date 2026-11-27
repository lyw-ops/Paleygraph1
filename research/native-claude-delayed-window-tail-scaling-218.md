# Round 218 — scaling of the delayed-window fixed-threshold tail

Call `delayed-window-tail-scaling`. Author: native Claude research worker (agent), 2026-11-27.
This is an agent's measurement report. It is not an acceptance record, and nothing in it is a proof.
All numbers are double-precision floating point on finitely many orders. A fitted exponent
describes the sample and proves no limit.

## Result in brief

**The fixed-threshold tail decays on every prime tested, and from a threshold-dependent order on it is exactly zero.**
The sample is 78 primes p ≡ 1 mod 4 from 1,009 to 56,234,209 on a quarter-decade ladder
(39 with p ≡ 1 mod 8, 39 with p ≡ 5 mod 8), plus 11 primes whose n is 5-smooth, up to 31,492,801.

| η | largest order with a nonzero tail | tail there | orders above it in the sample (all exactly 0) |
|---:|---:|---:|---:|
| 0.005 | 5,623,421 | 8.51e-11 | 17 |
| 0.02 | 56,269 | 1.88e-07 | 47 |
| 0.05 | 5,669 | 3.47e-07 | 62 |
| 0.1 | 1,013 | 1.20e-04 | 76 |

What the data show about the mechanism (Section 4):

- The largest bulk value of `E − U` is between `1.9/d` and `3.2/d` at every prime from 10⁵ on (1.2 to 4.1 below that), so it
  falls at least like `n^(−1/3)` in this range (fitted `n^(−0.34)` to `n^(−0.38)`). A fixed threshold η is above the whole
  bulk once `d ≳ 3/η`, and the tail is then identically zero.
- Of the four quantities named in the mission, **only `‖W₋‖₂/(d·n^(1/4))` decays** on primes (fitted `n^(−0.09)`, consistent with
  `n^(−1/12)`, because `‖W₋‖₂² ≈ 2.0·n` at every size while `d²√n ∝ n^(7/6)`).
- The support ratio `|S|√p/n` **grows** like `0.44·√p`: `S` is about 44% of all frequencies.
- The compression gap `1 + λ_min(K_{S,S})` is 0.007–0.010 from 10⁵ on and equals the free-compression value
  `1 − 2√(ρ(1−ρ))`, `ρ = |S|/n`, to within 4% for p ≥ 10⁵ and within 0.3% at the top. Its product with `log(2+T)` stays below 0.06.
  The draft's sufficient criterion `log(2+T)·(1+λ_min) → ∞` is not visible in this range and cannot be at these sizes (Section 6).
- The controls separate cleanly. On the square-order reverse side and in the Walsh five-cell model the tail plateaus at
  0.11–0.12 (η = 0.005), `‖W₋‖₂/(d·n^(1/4))` stays at 0.35–0.39, and the compression gap is far below the free value
  (by a factor 450 at `r = 3167`).
  The square-order forward side behaves like the primes.

## 1. What was computed

Window, as in the mission: `n = (q−1)/2`, `T = ⌈n^(1/3)⌉`, `τ = 1/T`, `a = ⌊√T⌋`, `b = 4T`, `d = b − a`.
`K` is the Paley symbol multiplier on frequency vectors, `K v = F⁻¹(s·F v)` with `s_j = χ(1 − h^j)` on the cyclic group of
nonzero squares, `K² = I − J`. All runs use the scaled variables `y = √n·z`, `ψ = √n·φ` (bulk weight `4τ`, root weight `4n`).

- Positive-floor orbit: `ψ_t = √(y_t² + 4w)`, `y_{t+1} = (y_t + Kψ_t)/2`, `A*_{±,t} = (ψ_t ± y_t)/2`.
  `U = d⁻¹ Σ_{t=a+1}^{b} A*_{+,t}`, `E = (2d)⁻¹ (K(y_b − y_a) + ψ_b − ψ_a)`, `F = E − U`.
  Tail at η: `n^(−1/2) Σ_i (F_i − η)_+²`, sum over all `i` (the root term is negative and contributes nothing).
- Zero-floor orbit `y_t⁰` (same root weight, bulk weight 0). With `𝓛 = log(2+T)` and `B = √T/𝓛²`,
  `W₋(i) = (−y_b⁰(i) − B)_+` for `i ≠ 0`, `S = supp W₋`, as in the obstruction draft.
- `λ_min(K_{S,S})`: plain Lanczos on `ℝ^S` from a seeded random start, `K` applied by FFT; up to 600 steps, stopped when the
  Ritz residual estimate is below 2% of the gap. A second pass rebuilds the Ritz vector, and the reported `λ_min` is its explicit
  Rayleigh quotient (an upper bound for the true minimum, up to rounding); `lanczos_resid` is its true residual norm.
- `K` is applied as a cyclic convolution on `ℤ_n`. The first column of `K` comes from a Bluestein chirp transform of the sign
  vector; the convolution uses a zero-padded real FFT of 5-smooth length `N ≥ 2n`. If `n` itself is 5-smooth the length-`n` FFT is
  used directly. (The direct length-`n` FFT is 3–5 times slower and far more memory hungry when `n` has a large prime factor.)
- Prime ladder: for `k = 0,…,19`, the first two primes ≥ `10^(3+k/4)` in each class 1 and 5 mod 8 (one per class at `k = 19`).
  Reverse side for primes (replace `K` by `−K`) for `k ≤ 16`, as a supplementary check; it is not part of the stated estimate.
- Controls: `q = r²` for 21 odd primes `r` from 31 to 3167, both sides; the Walsh five-cell comparison for `m = 2²,…,2¹⁸`
  (`n = 2m²`), run on the 5×5 reduced operator and, for `m ≤ 2048`, cross-checked against the full matrix-free reflection.

Programs and saved output are listed with hashes under the Verdict, which is the last section. The per-order tables are in the appendix before it.

## 2. Checks of the identities used

Every order records the residual of each identity it relies on. Maxima over the samples:

| residual | max |
|---:|---:|
| res_UE | 3.19e-13 |
| res_terminal | 3.55e-15 |
| res_sector | 3.67e-12 |
| res_K2 | 1.71e-14 |
| res_Kpad | 1.60e-14 |
| lanczos_resid | 2.69e-04 |

- `res_UE`: `R₊ = U − E` (negative-spectrum draft), where `R₊ = √n (J + P₊)·mean_t A₊` is computed from the projection.
  Bulk entries absolute; the root entry relative to its size `≈ √n`.
- `res_terminal`: the exact terminal formula for `E − U` in the terminal-occupation draft.
- `res_sector`: identity (1) of the obstruction draft, `(K − sI)A_s = (I − sK)δ − (s/2)Jψ`, both signs, absolute
  (entries of `ψ` reach `2√n` at the root, so 10⁻¹² here is relative 10⁻¹⁵).
- `res_K2`: `K(Kv) − (v − mean v)` on a random Gaussian `v`.
- `res_Kpad`: the Bluestein column summed directly against `cos(2πjk/n)` at 8 random frequencies `k`, minus the sign `s_k`.
- `lanczos_resid`: true residual norm of the Ritz vector, to be compared with the gap (0.007–0.015); it is at most 3.7% of the gap on primes.

The same table for the square orders and the Walsh model is in Section 5.

`paley-218-tail-scaling-verify.py` repeats everything at small orders (primes 13, 101, 1009, 1013, 4993, 5021; squares 31², 59², 97²;
both sides) with a dense `K` built from the cosine sum, in the **unscaled** units of the mission statement.
630 checks, 0 outside tolerance. It confirms:

- my sign vectors equal the repository's `paley_sign` and `square_field_sign`; dense `K` is symmetric with `K² = I − J`;
  `max|K_ij| ≤ √q/n` (equality to 10 digits at square orders, within 10⁻⁷ relative at primes);
- the scaled FFT run reproduces the dense unscaled `g`, `m`, `max(E−U)` and all four tails to 10⁻¹²;
- `U ≥ 0`; the padding vector of the pinned row lies in `[0, 2]`; the pinned negative-part formula of the negative-spectrum draft;
- terminal-occupation draft: `‖δ_t‖₂` is non-increasing, `‖z_{k+h} − z_k‖² ≤ 2Wh`, and the speed bound
  `‖δ_t‖² ≤ 4W/h + 2W(h−1)/N` (largest ratio 0.065);
- transport draft: the cross-floor identity (1) at lag 0 (residual ≤ 3·10⁻¹⁵) and `‖z_t^τ − z_t⁰‖² ≤ 2tτ` (largest ratio 0.07);
- obstruction draft: (1); the two inequalities `0 ≤ ⟨W₋,(I+K)W₋⟩ ≤ ‖(I+K)W₋‖²`; the entry-bound inequality
  `−⟨W₋,KW₋⟩ ≤ (√q/n)‖W₋‖₁²`; the pairing error in (3) is within `‖v‖₂‖(I+K)W₋‖₂`;
- Lanczos against dense `eigvalsh` of `K_{S,S}` (largest difference 3·10⁻⁵, within the reported residual);
- an independent implementation: the repository's own orbit code (`iterate_majorants.averaged_targets` with
  `smoothing.kernel_action`, unscaled units, direct length-`n` FFT) gives the same `max(E−U)` and the same tails at
  p = 10009, 100049 and 1000033 to 10⁻¹⁵.

I did not re-derive or test the look-ahead construction `G_i`, (3)–(4) and (7)–(8) of the transport draft; the scaling runs do not use them.

## 3. Primes

### 3.1 The ladder

Range over the neighbouring primes at each ladder point (four per point; two at the top).

| p ≈ | # | max deficit | tail η=0 | tail 0.005 | tail 0.02 | ‖W₋‖₂/(d n^¼) | gap·log(2+T) | ‖y⁰_b‖₂/√n |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10^3.00 | 4 | 0.0397 – 0.136 | 5.03e-04 – 0.00515 | 3.12e-04 – 0.00445 | 4.48e-05 – 0.00283 | 0.197 – 0.224 | 0.0189 – 0.0358 | 2.24 – 2.36 |
| 10^3.25 | 4 | 0.0416 – 0.0759 | 8.37e-04 – 0.00167 | 5.68e-04 – 0.00126 | 1.20e-04 – 4.86e-04 | 0.197 – 0.204 | 0.0223 – 0.038 | 2.28 – 2.33 |
| 10^3.50 | 4 | 0.0481 – 0.0706 | 9.64e-04 – 0.0012 | 6.16e-04 – 8.29e-04 | 1.28e-04 – 2.92e-04 | 0.193 – 0.195 | 0.0223 – 0.033 | 2.33 – 2.37 |
| 10^3.75 | 4 | 0.0393 – 0.0603 | 7.81e-04 – 0.00135 | 4.61e-04 – 8.93e-04 | 5.92e-05 – 2.14e-04 | 0.176 – 0.18 | 0.0219 – 0.0315 | 2.34 – 2.36 |
| 10^4.00 | 4 | 0.0277 – 0.0494 | 3.91e-04 – 9.69e-04 | 1.72e-04 – 5.94e-04 | 2.79e-06 – 1.18e-04 | 0.171 – 0.177 | 0.0223 – 0.0263 | 2.34 – 2.39 |
| 10^4.25 | 4 | 0.0336 – 0.0363 | 4.46e-04 – 5.88e-04 | 1.93e-04 – 2.89e-04 | 8.79e-06 – 2.22e-05 | 0.169 – 0.172 | 0.0241 – 0.0282 | 2.35 – 2.37 |
| 10^4.50 | 4 | 0.0235 – 0.0276 | 2.65e-04 – 4.06e-04 | 7.94e-05 – 1.47e-04 | 2.00e-07 – 1.49e-06 | 0.158 – 0.161 | 0.023 – 0.0266 | 2.35 – 2.37 |
| 10^4.75 | 4 | 0.0179 – 0.0236 | 2.28e-04 – 3.18e-04 | 4.83e-05 – 8.36e-05 | 0 – 1.88e-07 | 0.152 – 0.155 | 0.0226 – 0.0276 | 2.36 – 2.38 |
| 10^5.00 | 4 | 0.0169 – 0.0197 | 1.78e-04 – 2.04e-04 | 2.85e-05 – 3.29e-05 | 0 – 0 | 0.149 – 0.149 | 0.0242 – 0.0258 | 2.37 – 2.38 |
| 10^5.25 | 4 | 0.0142 – 0.0183 | 1.55e-04 – 2.05e-04 | 1.49e-05 – 2.34e-05 | 0 – 0 | 0.14 – 0.141 | 0.026 – 0.028 | 2.37 – 2.38 |
| 10^5.50 | 4 | 0.0119 – 0.0137 | 1.05e-04 – 1.33e-04 | 4.76e-06 – 7.00e-06 | 0 – 0 | 0.132 – 0.134 | 0.0281 – 0.03 | 2.37 – 2.38 |
| 10^5.75 | 4 | 0.0089 – 0.0107 | 7.15e-05 – 7.74e-05 | 9.26e-07 – 1.16e-06 | 0 – 0 | 0.128 – 0.128 | 0.0301 – 0.0308 | 2.38 – 2.38 |
| 10^6.00 | 4 | 0.00796 – 0.0087 | 6.87e-05 – 7.49e-05 | 2.06e-07 – 3.45e-07 | 0 – 0 | 0.121 – 0.121 | 0.0318 – 0.0328 | 2.38 – 2.38 |
| 10^6.25 | 4 | 0.00615 – 0.00796 | 4.37e-05 – 4.97e-05 | 2.05e-08 – 5.36e-08 | 0 – 0 | 0.114 – 0.115 | 0.0336 – 0.0345 | 2.38 – 2.38 |
| 10^6.50 | 4 | 0.0052 – 0.00587 | 2.97e-05 – 3.12e-05 | 6.68e-11 – 2.81e-09 | 0 – 0 | 0.109 – 0.109 | 0.0362 – 0.0364 | 2.38 – 2.38 |
| 10^6.75 | 4 | 0.00403 – 0.00527 | 2.16e-05 – 2.22e-05 | 0 – 8.51e-11 | 0 – 0 | 0.103 – 0.103 | 0.0392 – 0.0398 | 2.38 – 2.38 |
| 10^7.00 | 4 | 0.00303 – 0.0034 | 1.17e-05 – 1.19e-05 | 0 – 0 | 0 – 0 | 0.0986 – 0.0987 | 0.0429 – 0.0431 | 2.38 – 2.38 |
| 10^7.25 | 4 | 0.00265 – 0.00298 | 8.29e-06 – 8.50e-06 | 0 – 0 | 0 – 0 | 0.093 – 0.093 | 0.0464 – 0.0467 | 2.38 – 2.38 |
| 10^7.50 | 4 | 0.00211 – 0.00237 | 6.24e-06 – 6.31e-06 | 0 – 0 | 0 – 0 | 0.0884 – 0.0884 | 0.0508 – 0.051 | 2.38 – 2.38 |
| 10^7.75 | 2 | 0.00154 – 0.00158 | 3.60e-06 – 3.61e-06 | 0 – 0 | 0 – 0 | 0.0834 – 0.0834 | 0.0558 – 0.0558 | 2.38 – 2.38 |

The full per-prime table is in the appendix (before the Verdict).

### 3.2 Descriptive fits

Least-squares slope of `log(quantity)` on `log n`. These describe the sample only.

| quantity | sample | points | exponent of n | prefactor | rms log-residual |
|---:|---:|---:|---:|---:|---:|
| max deficit | p ≥ 1e+03 | 78 | -0.338 ± 0.006 | 0.663 | 0.178 |
| max deficit | p ≥ 1e+05 | 46 | -0.377 ± 0.007 | 1.16 | 0.0891 |
| tail η=0 | p ≥ 1e+03 | 78 | -0.538 ± 0.012 | 0.0595 | 0.333 |
| tail η=0 | p ≥ 1e+05 | 46 | -0.631 ± 0.012 | 0.223 | 0.15 |
| tail η=0.005 (nonzero rows) | p ≥ 1e+03 | 61 | -1.601 ± 0.094 | 205 | 1.85 |
| tail η=0.005 (nonzero rows) | p ≥ 1e+05 | 29 | -3.170 ± 0.194 | 9.34e+10 | 1.26 |
| ‖W₋‖₂/(d n^¼) | p ≥ 1e+03 | 78 | -0.083 ± 0.001 | 0.353 | 0.0216 |
| ‖W₋‖₂/(d n^¼) | p ≥ 1e+05 | 46 | -0.090 ± 0.000 | 0.393 | 0.00417 |
| ‖W₋‖₁/(d √n) | p ≥ 1e+03 | 78 | +0.169 ± 0.001 | 0.191 | 0.0246 |
| ‖W₋‖₁/(d √n) | p ≥ 1e+05 | 46 | +0.158 ± 0.000 | 0.222 | 0.00434 |
| |S|√p/n | p ≥ 1e+03 | 78 | +0.501 ± 0.000 | 0.612 | 0.0116 |
| |S|√p/n | p ≥ 1e+05 | 46 | +0.496 ± 0.000 | 0.652 | 0.0023 |
| gap | p ≥ 1e+03 | 78 | -0.019 ± 0.006 | 0.0102 | 0.175 |
| gap | p ≥ 1e+05 | 46 | +0.051 ± 0.002 | 0.00382 | 0.0317 |
| gap·log(2+T) | p ≥ 1e+03 | 78 | +0.064 ± 0.005 | 0.0151 | 0.156 |
| gap·log(2+T) | p ≥ 1e+05 | 46 | +0.122 ± 0.002 | 0.00662 | 0.0264 |
| 1+RQ(W₋) | p ≥ 1e+03 | 78 | -0.001 ± 0.001 | 0.655 | 0.0234 |
| 1+RQ(W₋) | p ≥ 1e+05 | 46 | -0.003 ± 0.000 | 0.67 | 0.00357 |
| ‖y⁰_b‖₂/√n | p ≥ 1e+03 | 78 | +0.003 ± 0.000 | 2.29 | 0.00996 |
| ‖y⁰_b‖₂/√n | p ≥ 1e+05 | 46 | +0.000 ± 0.000 | 2.36 | 0.00111 |
| max(−y⁰_b)/d | p ≥ 1e+03 | 78 | -0.292 ± 0.003 | 1.19 | 0.0723 |
| max(−y⁰_b)/d | p ≥ 1e+05 | 46 | -0.302 ± 0.003 | 1.37 | 0.036 |
| ‖(I+K)W₋‖₂/(d n^¼) | p ≥ 1e+03 | 78 | -0.084 ± 0.001 | 0.357 | 0.0184 |
| ‖(I+K)W₋‖₂/(d n^¼) | p ≥ 1e+05 | 46 | -0.091 ± 0.000 | 0.397 | 0.00405 |
| ‖ρ‖₂/n^¼ | p ≥ 1e+03 | 78 | -0.232 ± 0.001 | 0.361 | 0.039 |
| ‖ρ‖₂/n^¼ | p ≥ 1e+05 | 46 | -0.240 ± 0.001 | 0.406 | 0.0139 |
| ‖ρ‖∞ | p ≥ 1e+03 | 78 | -0.419 ± 0.003 | 0.795 | 0.0907 |
| ‖ρ‖∞ | p ≥ 1e+05 | 46 | -0.444 ± 0.004 | 1.13 | 0.0547 |

The fit for the tail at η = 0.005 is not a power law: the tail drops to exactly zero. Its slope steepens with the lower cut-off
and has no meaning beyond "faster than any fixed power in this range".

### 3.3 Fluctuation between neighbouring primes

Ratio of the largest to the smallest value among the neighbours at each ladder point.

| p ≈ | max deficit | tail η=0 | ‖W₋‖₂/(d n^¼) | gap | ‖y⁰_b‖₂/√n |
|---:|---:|---:|---:|---:|---:|
| 10^3.00 | 3.43 | 10.2 | 1.14 | 1.83 | 1.05 |
| 10^3.25 | 1.82 | 1.99 | 1.03 | 1.7 | 1.03 |
| 10^3.50 | 1.47 | 1.25 | 1.01 | 1.48 | 1.02 |
| 10^3.75 | 1.53 | 1.73 | 1.03 | 1.44 | 1.01 |
| 10^4.00 | 1.78 | 2.48 | 1.03 | 1.18 | 1.02 |
| 10^4.25 | 1.08 | 1.32 | 1.01 | 1.17 | 1.01 |
| 10^4.50 | 1.18 | 1.53 | 1.02 | 1.16 | 1.01 |
| 10^4.75 | 1.31 | 1.4 | 1.02 | 1.22 | 1.01 |
| 10^5.00 | 1.16 | 1.14 | 1.01 | 1.07 | 1 |
| 10^5.25 | 1.29 | 1.32 | 1.01 | 1.08 | 1.01 |
| 10^5.50 | 1.15 | 1.27 | 1.01 | 1.07 | 1 |
| 10^5.75 | 1.21 | 1.08 | 1 | 1.02 | 1 |
| 10^6.00 | 1.09 | 1.09 | 1 | 1.03 | 1 |
| 10^6.25 | 1.29 | 1.14 | 1 | 1.03 | 1 |
| 10^6.50 | 1.13 | 1.05 | 1 | 1.01 | 1 |
| 10^6.75 | 1.31 | 1.03 | 1 | 1.01 | 1 |
| 10^7.00 | 1.12 | 1.01 | 1 | 1.01 | 1 |
| 10^7.25 | 1.12 | 1.03 | 1 | 1.01 | 1 |
| 10^7.50 | 1.12 | 1.01 | 1 | 1 | 1 |
| 10^7.75 | 1.02 | 1 | 1 | 1 | 1 |

Class 1 mod 8 against class 5 mod 8 (ratio of geometric means at each ladder point):

| p ≈ | max deficit | tail η=0 | ‖W₋‖₂/(d n^¼) |
|---:|---:|---:|---:|
| 10^3.00 | 0.858 | 0.671 | 0.93 |
| 10^3.25 | 1.07 | 1.2 | 0.997 |
| 10^3.50 | 0.852 | 0.981 | 1.01 |
| 10^3.75 | 0.743 | 0.699 | 0.98 |
| 10^4.00 | 0.776 | 0.612 | 0.987 |
| 10^4.25 | 1.01 | 0.857 | 0.993 |
| 10^4.50 | 1.09 | 1.16 | 1 |
| 10^4.75 | 0.863 | 0.768 | 0.989 |
| 10^5.00 | 1.11 | 0.994 | 0.999 |
| 10^5.25 | 0.908 | 0.866 | 0.998 |
| 10^5.50 | 0.945 | 0.922 | 0.998 |
| 10^5.75 | 0.939 | 1.02 | 1 |
| 10^6.00 | 0.977 | 0.951 | 0.998 |
| 10^6.25 | 0.902 | 0.951 | 0.999 |
| 10^6.50 | 0.892 | 1.02 | 1 |
| 10^6.75 | 0.858 | 1.01 | 1 |
| 10^7.00 | 1.07 | 1.01 | 1 |
| 10^7.25 | 0.981 | 1.01 | 1 |
| 10^7.50 | 1.07 | 1 | 1 |
| 10^7.75 | 1.02 | 0.998 | 1 |

### 3.4 Primes with 5-smooth n

Primes for which `n = (p−1)/2` has no prime factor above 5 have the richest subgroup lattice among the squares, the nearest prime
analogue of the subfield structure that makes the square-order reverse side fail. They are a special family, chosen for that
reason; the direct length-`n` FFT also makes them cheaper to run. The largest is 31,492,801. They are not neighbours on the ladder.

| p | mod 8 | T | max deficit | tail η=0 | tail 0.005 | tail 0.02 | tail 0.05 | tail 0.1 | #>0.005 | |S|/n | |S|√p/n | gap | gap·log(2+T) | free gap | ‖W₋‖₂/(d n^¼) | 1+RQ(W₋) | ‖y⁰_b‖₂/√n | max(−y⁰_b)/d |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8101 | 5 | 16 | 0.0334 | 4.62e-04 | 2.45e-04 | 2.29e-05 | 0 | 0 | 126 | 0.435 | 39.2 | 0.0087 | 0.0252 | 0.00847 | 0.183 | 0.658 | 2.35 | 0.108 |
| 9721 | 1 | 17 | 0.031 | 4.91e-04 | 2.42e-04 | 1.08e-05 | 0 | 0 | 158 | 0.441 | 43.5 | 0.00722 | 0.0213 | 0.00705 | 0.18 | 0.652 | 2.36 | 0.097 |
| 103681 | 1 | 38 | 0.0186 | 2.05e-04 | 3.56e-05 | 0 | 0 | 0 | 546 | 0.438 | 141 | 0.00776 | 0.0286 | 0.00771 | 0.147 | 0.647 | 2.38 | 0.0482 |
| 112501 | 5 | 39 | 0.0156 | 1.95e-04 | 2.99e-05 | 0 | 0 | 0 | 556 | 0.442 | 148 | 0.00675 | 0.0251 | 0.00674 | 0.145 | 0.65 | 2.37 | 0.0513 |
| 937501 | 5 | 78 | 0.00902 | 7.23e-05 | 5.06e-07 | 0 | 0 | 0 | 234 | 0.44 | 426 | 0.00717 | 0.0314 | 0.00714 | 0.122 | 0.648 | 2.38 | 0.0278 |
| 995329 | 1 | 80 | 0.009 | 7.58e-05 | 4.80e-07 | 0 | 0 | 0 | 260 | 0.44 | 439 | 0.00714 | 0.0315 | 0.0072 | 0.121 | 0.646 | 2.38 | 0.0255 |
| 5904901 | 5 | 144 | 0.00379 | 1.64e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.06e+03 | 0.00804 | 0.0401 | 0.00801 | 0.103 | 0.645 | 2.38 | 0.0145 |
| 10125001 | 1 | 172 | 0.00336 | 1.17e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.39e+03 | 0.00835 | 0.0431 | 0.00834 | 0.0984 | 0.644 | 2.38 | 0.0128 |
| 29524501 | 5 | 246 | 0.00234 | 6.27e-06 | 0 | 0 | 0 | 0 | 0 | 0.433 | 2.35e+03 | 0.00912 | 0.0503 | 0.00909 | 0.0887 | 0.641 | 2.38 | 0.00883 |
| 30000001 | 1 | 247 | 0.00231 | 6.23e-06 | 0 | 0 | 0 | 0 | 0 | 0.433 | 2.37e+03 | 0.00916 | 0.0505 | 0.00914 | 0.0887 | 0.641 | 2.38 | 0.00999 |
| 31492801 | 1 | 251 | 0.00213 | 6.24e-06 | 0 | 0 | 0 | 0 | 0 | 0.432 | 2.43e+03 | 0.00919 | 0.0508 | 0.00918 | 0.0883 | 0.641 | 2.38 | 0.00923 |

| η | largest order with a nonzero tail | tail there | orders above it in the sample (all exactly 0) |
|---:|---:|---:|---:|
| 0.005 | 995,329 | 4.80e-07 | 5 |
| 0.02 | 9,721 | 1.08e-05 | 9 |
| 0.05 | none | — | 11 |
| 0.1 | none | — | 11 |

### 3.5 Reverse side on primes (supplementary)

Same window with `K` replaced by `−K`, for the ladder up to 10⁷. This is outside the stated estimate.

| p ≈ | # | max deficit | tail η=0 | tail 0.005 | tail 0.02 | ‖W₋‖₂/(d n^¼) | gap·log(2+T) | ‖y⁰_b‖₂/√n |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 10^3.00 | 4 | 0.0508 – 0.0661 | 4.11e-04 – 9.99e-04 | 2.96e-04 – 7.17e-04 | 1.12e-04 – 2.59e-04 | 0.179 – 0.21 | 0.00528 – 0.0397 | 2.24 – 2.36 |
| 10^3.25 | 4 | 0.0306 – 0.0758 | 3.07e-04 – 0.00115 | 1.62e-04 – 8.22e-04 | 1.01e-05 – 2.98e-04 | 0.191 – 0.199 | 0.0179 – 0.0215 | 2.28 – 2.33 |
| 10^3.50 | 4 | 0.0361 – 0.0723 | 6.43e-04 – 0.00167 | 3.91e-04 – 0.0012 | 5.10e-05 – 4.17e-04 | 0.19 – 0.198 | 0.0238 – 0.0462 | 2.33 – 2.37 |
| 10^3.75 | 4 | 0.032 – 0.0563 | 5.59e-04 – 0.00141 | 3.01e-04 – 9.40e-04 | 1.92e-05 – 2.28e-04 | 0.173 – 0.18 | 0.0228 – 0.0269 | 2.34 – 2.36 |
| 10^4.00 | 4 | 0.0293 – 0.0439 | 3.84e-04 – 8.52e-04 | 1.73e-04 – 4.78e-04 | 5.23e-06 – 5.13e-05 | 0.171 – 0.177 | 0.021 – 0.0355 | 2.34 – 2.39 |
| 10^4.25 | 4 | 0.0247 – 0.0383 | 4.45e-04 – 6.38e-04 | 1.79e-04 – 2.98e-04 | 2.46e-06 – 1.76e-05 | 0.17 – 0.172 | 0.0251 – 0.0293 | 2.35 – 2.37 |
| 10^4.50 | 4 | 0.0233 – 0.03 | 2.33e-04 – 3.62e-04 | 6.97e-05 – 1.26e-04 | 3.62e-07 – 2.41e-06 | 0.158 – 0.161 | 0.023 – 0.0241 | 2.35 – 2.37 |
| 10^4.75 | 4 | 0.0213 – 0.0331 | 3.35e-04 – 3.54e-04 | 9.41e-05 – 1.00e-04 | 2.28e-08 – 2.09e-06 | 0.154 – 0.155 | 0.0239 – 0.0267 | 2.36 – 2.38 |
| 10^5.00 | 4 | 0.0184 – 0.02 | 1.85e-04 – 2.17e-04 | 2.85e-05 – 3.70e-05 | 0 – 4.95e-14 | 0.149 – 0.15 | 0.0249 – 0.0291 | 2.37 – 2.38 |
| 10^5.25 | 4 | 0.0142 – 0.0201 | 1.75e-04 – 1.99e-04 | 1.53e-05 – 2.46e-05 | 0 – 5.45e-11 | 0.14 – 0.142 | 0.0262 – 0.0297 | 2.37 – 2.38 |
| 10^5.50 | 4 | 0.0112 – 0.0142 | 1.09e-04 – 1.34e-04 | 4.13e-06 – 7.04e-06 | 0 – 0 | 0.133 – 0.133 | 0.0283 – 0.0304 | 2.37 – 2.38 |
| 10^5.75 | 4 | 0.00888 – 0.0128 | 7.24e-05 – 8.03e-05 | 9.36e-07 – 1.31e-06 | 0 – 0 | 0.128 – 0.128 | 0.0292 – 0.031 | 2.38 – 2.38 |
| 10^6.00 | 4 | 0.0086 – 0.00883 | 6.77e-05 – 7.36e-05 | 2.95e-07 – 3.34e-07 | 0 – 0 | 0.121 – 0.121 | 0.0316 – 0.0323 | 2.38 – 2.38 |
| 10^6.25 | 4 | 0.00681 – 0.0079 | 4.57e-05 – 4.91e-05 | 2.13e-08 – 4.21e-08 | 0 – 0 | 0.114 – 0.115 | 0.0341 – 0.0344 | 2.38 – 2.38 |
| 10^6.50 | 4 | 0.00507 – 0.00539 | 3.08e-05 – 3.24e-05 | 8.09e-12 – 4.17e-10 | 0 – 0 | 0.109 – 0.109 | 0.036 – 0.0369 | 2.38 – 2.38 |
| 10^6.75 | 4 | 0.00409 – 0.00451 | 2.17e-05 – 2.23e-05 | 0 – 0 | 0 – 0 | 0.103 – 0.103 | 0.0393 – 0.0401 | 2.38 – 2.38 |
| 10^7.00 | 4 | 0.00312 – 0.00336 | 1.13e-05 – 1.22e-05 | 0 – 0 | 0 – 0 | 0.0986 – 0.0987 | 0.0424 – 0.0429 | 2.38 – 2.38 |

| η | largest order with a nonzero tail | tail there | orders above it in the sample (all exactly 0) |
|---:|---:|---:|---:|
| 0.005 | 3,162,529 | 2.41e-10 | 8 |
| 0.02 | 177,841 | 5.45e-11 | 31 |
| 0.05 | 5,641 | 1.51e-06 | 55 |
| 0.1 | none | — | 68 |

## 4. Which quantity carries the decay

### 4.1 The four named quantities

| quantity | primes, 10³ → top of ladder | fitted exponent of n (p ≥ 10⁵) | square reverse side / Walsh |
|---|---|---|---|
| tail at fixed η | decays, then exactly 0 (table above) | — | plateau 0.11–0.12 at η = 0.005 |
| `‖W₋‖₂/(d·n^(1/4))` | 0.20–0.22 → 0.083 | −0.09 | plateau 0.35–0.39 |
| `|S|√p/n` | 13–19 → 3228 | +0.50 | same growth (no separation) |
| `1 + λ_min(K_{S,S})` | 0.008–0.015 → 0.0097 | +0.05 | 2.4·10⁻⁵ (squares at 10⁷), 0 (Walsh) |
| `log(2+T)·(1 + λ_min)` | 0.02–0.04 → 0.056 | +0.12 | → 0 |

So the decay is carried by the `ℓ²` mass of the negative source, not by sparsity of its support and not by a compression gap.

### 4.2 What the numbers say the mechanism is

Three measured facts on primes, each stable over the whole range:

1. **Energy saturation of the zero-floor state.** `‖y_b⁰‖₂/√n` rises from 2.24–2.36 to 2.38 and stays there
   (fitted exponent +0.000 from 10⁵ on), and the mean of `|y_b⁰|` tends to 2. The energy bound used in the drafts allows `‖y_b⁰‖₂² ≤ 8nT`.
   Consequently `‖W₋‖₂² ≈ 2.0·n`, while a failing sequence needs `‖W₋‖₂² ≫ d²√n ≍ 16·n^(7/6)`. The measured ratio
   `‖W₋‖₂²/n^(7/6)` falls from 0.56–0.71 at 10³ to 0.15 at 10⁷ and 0.11 at 5.6·10⁷.
2. **No large negative entries.** `max_i(−y_b⁰(i))` grows only from about 5 to about 9 over nearly five decades,
   so `max(−y_b⁰)/d` falls like `n^(−0.30)` (fitted). A receiver at threshold η needs `−y_b⁰(i) > (η − |ρ_i|)·d`.
   In the two failing controls the same maximum is 0.41 to 0.50 times `d` (Walsh: `(√2 − 1)·d`).
3. **`E − U` is `O(1/d)` in the bulk.** `d·max_{i≠0}(E_i − U_i)` lies between 1.2 and 4.1 over the whole sample and between
   1.9 and 3.2 from 10⁵ on. It drifts down slowly at the top: 2.4–2.8 at 10⁵, 2.0–2.3 at 10⁷, 1.86–1.89 at 5.6·10⁷
   (the fitted exponent of `max(E−U)` from 10⁵ on is −0.377 ± 0.007, against −1/3 for `1/d`).

Fact 1 bounds the tail through an elementary inequality that I checked on every saved row where it applies
(793 cases over primes, squares and Walsh; no violation; the largest ratio of the two sides is 0.98, on the Walsh model). Write `F = (x − C)/d + ρ` off the root, with
`x = (−y_b⁰)_+`, `C = |y_a⁰| + Σ_{a<t<b} A*_{+,t} ≥ 0` (the transport draft's endpoint formula, with `ρ` its total remainder).
Since `x ≤ W₋ + B`, for `B ≤ ηd` one has `(F − η)_+ ≤ W₋/d + |ρ|` pointwise, hence

    sqrt(tail(η)) ≤ ‖W₋‖₂/(d·n^(1/4)) + ‖ρ‖₂/n^(1/4)        (B ≤ η·d).

The remainder is small and decaying: `‖ρ‖₂/n^(1/4)` falls from 0.09 to 0.0065 (fitted `n^(−0.24)`) and `‖ρ‖_∞` from 0.06 to 0.0005
(fitted `n^(−0.44)`). In the controls this inequality is nearly an equality (`sqrt(0.114) = 0.34` against 0.36–0.37).
On primes it is far from sharp, because the hinge removes a spread-out source entirely; facts 2 and 3 are what make the tail vanish.

### 4.3 A sharper form of the compression criterion that does separate

The obstruction draft derives `‖W₋‖₂ = o(d·n^(1/4))` from `𝓛(1 + λ_min(K_{S,S})) → ∞` through
`(1 + λ_min)‖W₋‖² ≤ ⟨W₋,(I+K)W₋⟩ ≤ ‖(I+K)W₋‖² ≪ d²√n/𝓛`. The first step only uses the Rayleigh quotient of the one vector `W₋`:

    (1 + RQ(W₋))·‖W₋‖₂² = ⟨W₋,(I+K)W₋⟩,    RQ(W₋) = ⟨W₋,KW₋⟩/‖W₋‖₂².

So `𝓛·(1 + RQ(W₋)) → ∞` is sufficient by the same argument, and it is a weaker requirement than the gap over all of `ℝ^S`.
Because `I + K = 2P₊ + J`, there is also the lower bound `1 + RQ(W₋) ≥ ‖W₋‖₁²/(n‖W₋‖₂²)`, a flatness ratio of `W₋`.
This is my remark, not a reviewed statement. Measured:

| | `1 + RQ(W₋)` | `‖W₋‖₁²/(n‖W₋‖₂²)` | `(1+λ_min)` / free value |
|---|---|---|---|
| primes | 0.59–0.71 below 2·10³; 0.639–0.655 from 10⁵ on | 0.25–0.32; 0.30–0.31 from 10⁵ on | 0.97–1.03 from 10⁵ on |
| squares, forward side | 0.60–0.76 → 0.643 | 0.27–0.34 | 0.98 at the top (small `r` irregular) |
| squares, reverse side | 0.22 → 0.047, decreasing | 0.08 → 0.02 | 0.06 → 0.002 |
| Walsh | 0.34 → 0.004, decreasing | 0.09 → 0.002 | 0 exactly for m ≥ 16 |

The actual vector `W₋` on primes is far from the `−1` eigenspace of `K` and the distance does not shrink, while in both failing
controls it collapses onto it. An estimate `1 + RQ(W₋) ≥ c > 0` for all eligible primes, or equivalently any bound
`‖W₋‖₂² = o(n^(7/6))`, would give the first tail estimate through the draft's (2) and (4). The data put `‖W₋‖₂²` at `2.0·n`
(1.90 to 2.04 times `n` from 10⁵ on; the value moves with the cutoff `B`, which is 0.45–0.53 there). The fitted exponent of
`1 + RQ(W₋)` from 10⁵ on is −0.003, a drift from 0.655 to 0.639 over that range; the data cannot say whether it levels off.

## 5. Controls

### 5.1 Square orders

| r | q | side | T | max deficit | tail η=0 | tail 0.005 | tail 0.02 | tail 0.05 | tail 0.1 | |S|/n | |S|√q/n | gap | gap·log(2+T) | free gap | ‖W₋‖₂/(d n^¼) | 1+RQ(W₋) | ‖y⁰_b‖₂/√n | max(−y⁰_b)/d |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 31 | 961 | -1 | 8 | 0.326 | 0.0597 | 0.0577 | 0.0519 | 0.0413 | 0.0263 | 0.344 | 10.7 | 0.00262 | 0.00603 | 0.0501 | 0.376 | 0.223 | 2.94 | 0.498 |
| 37 | 1369 | -1 | 9 | 0.315 | 0.0597 | 0.0577 | 0.0519 | 0.0412 | 0.0261 | 0.38 | 14.1 | 0.00182 | 0.00436 | 0.0292 | 0.378 | 0.213 | 3.03 | 0.487 |
| 53 | 2809 | -1 | 12 | 0.348 | 0.0735 | 0.0712 | 0.0647 | 0.0527 | 0.0353 | 0.373 | 19.8 | 0.00152 | 0.00402 | 0.0327 | 0.374 | 0.172 | 3.26 | 0.466 |
| 59 | 3481 | -1 | 13 | 0.344 | 0.0726 | 0.0704 | 0.0639 | 0.0519 | 0.0347 | 0.372 | 21.9 | 0.0012 | 0.00324 | 0.0334 | 0.367 | 0.173 | 3.29 | 0.465 |
| 97 | 9409 | -1 | 17 | 0.399 | 0.094 | 0.0915 | 0.084 | 0.0701 | 0.0498 | 0.394 | 38.2 | 8.30e-04 | 0.00244 | 0.0227 | 0.394 | 0.14 | 3.53 | 0.492 |
| 101 | 10201 | -1 | 18 | 0.38 | 0.0908 | 0.0883 | 0.081 | 0.0673 | 0.0474 | 0.387 | 39.1 | 7.57e-04 | 0.00227 | 0.0258 | 0.384 | 0.139 | 3.57 | 0.478 |
| 103 | 10609 | -1 | 18 | 0.38 | 0.0931 | 0.0905 | 0.0832 | 0.0693 | 0.049 | 0.394 | 40.6 | 7.45e-04 | 0.00223 | 0.0228 | 0.387 | 0.138 | 3.56 | 0.48 |
| 179 | 32041 | -1 | 26 | 0.401 | 0.0988 | 0.0961 | 0.0885 | 0.0742 | 0.0531 | 0.411 | 73.5 | 4.16e-04 | 0.00138 | 0.0161 | 0.381 | 0.118 | 3.81 | 0.476 |
| 181 | 32761 | -1 | 26 | 0.406 | 0.104 | 0.101 | 0.0932 | 0.0785 | 0.0567 | 0.412 | 74.6 | 4.31e-04 | 0.00144 | 0.0156 | 0.388 | 0.114 | 3.85 | 0.474 |
| 311 | 96721 | -1 | 37 | 0.395 | 0.103 | 0.1 | 0.0923 | 0.0776 | 0.056 | 0.416 | 129 | 2.36e-04 | 8.63e-04 | 0.0141 | 0.375 | 0.104 | 4.03 | 0.455 |
| 313 | 97969 | -1 | 37 | 0.401 | 0.107 | 0.104 | 0.0964 | 0.0814 | 0.0592 | 0.415 | 130 | 2.45e-04 | 8.97e-04 | 0.0146 | 0.382 | 0.1 | 4.08 | 0.457 |
| 317 | 100489 | -1 | 37 | 0.408 | 0.108 | 0.106 | 0.0977 | 0.0826 | 0.0602 | 0.422 | 134 | 2.42e-04 | 8.86e-04 | 0.0124 | 0.383 | 0.0997 | 4.07 | 0.467 |
| 563 | 316969 | -1 | 55 | 0.403 | 0.109 | 0.106 | 0.0979 | 0.0828 | 0.0604 | 0.422 | 238 | 1.32e-04 | 5.34e-04 | 0.0122 | 0.372 | 0.0843 | 4.38 | 0.444 |
| 569 | 323761 | -1 | 55 | 0.408 | 0.111 | 0.108 | 0.0998 | 0.0845 | 0.0618 | 0.425 | 242 | 1.32e-04 | 5.35e-04 | 0.0112 | 0.375 | 0.0834 | 4.39 | 0.445 |
| 997 | 994009 | -1 | 80 | 0.409 | 0.114 | 0.111 | 0.102 | 0.087 | 0.064 | 0.427 | 426 | 7.56e-05 | 3.33e-04 | 0.0108 | 0.37 | 0.0693 | 4.73 | 0.441 |
| 1009 | 1018081 | -1 | 80 | 0.408 | 0.113 | 0.11 | 0.102 | 0.0866 | 0.0636 | 0.427 | 431 | 7.43e-05 | 3.27e-04 | 0.0107 | 0.37 | 0.0704 | 4.7 | 0.436 |
| 1019 | 1038361 | -1 | 81 | 0.407 | 0.113 | 0.111 | 0.102 | 0.0868 | 0.0638 | 0.427 | 435 | 7.39e-05 | 3.26e-04 | 0.0106 | 0.371 | 0.0692 | 4.73 | 0.44 |
| 1777 | 3157729 | -1 | 117 | 0.409 | 0.116 | 0.113 | 0.105 | 0.0888 | 0.0655 | 0.428 | 761 | 4.25e-05 | 2.03e-04 | 0.0104 | 0.367 | 0.0575 | 5.1 | 0.433 |
| 1783 | 3179089 | -1 | 117 | 0.409 | 0.115 | 0.112 | 0.104 | 0.0884 | 0.0652 | 0.428 | 763 | 4.22e-05 | 2.01e-04 | 0.0105 | 0.366 | 0.0579 | 5.08 | 0.433 |
| 3163 | 10004569 | -1 | 172 | 0.41 | 0.117 | 0.114 | 0.106 | 0.0898 | 0.0664 | 0.427 | 1.35e+03 | 2.38e-05 | 1.23e-04 | 0.0107 | 0.364 | 0.0471 | 5.53 | 0.427 |
| 3167 | 10029889 | -1 | 172 | 0.409 | 0.117 | 0.114 | 0.105 | 0.0896 | 0.0662 | 0.427 | 1.35e+03 | 2.38e-05 | 1.23e-04 | 0.0107 | 0.363 | 0.0472 | 5.52 | 0.428 |
| 31 | 961 | +1 | 8 | 0.0165 | 1.37e-04 | 6.05e-05 | 0 | 0 | 0 | 0.471 | 14.6 | 4.73e-14 | 1.09e-13 | 0.0017 | 0.169 | 0.76 | 2.94 | 0.128 |
| 37 | 1369 | +1 | 9 | 0.0845 | 8.78e-04 | 7.12e-04 | 3.81e-04 | 9.12e-05 | 0 | 0.431 | 16 | 0.00855 | 0.0205 | 0.00949 | 0.195 | 0.6 | 3.03 | 0.228 |
| 53 | 2809 | +1 | 12 | 0.0439 | 4.46e-04 | 2.98e-04 | 5.80e-05 | 0 | 0 | 0.433 | 23 | 0.00711 | 0.0188 | 0.00901 | 0.165 | 0.678 | 3.26 | 0.127 |
| 59 | 3481 | +1 | 13 | 0.0315 | 1.90e-04 | 9.38e-05 | 1.26e-05 | 0 | 0 | 0.454 | 26.8 | 8.17e-04 | 0.00221 | 0.00424 | 0.162 | 0.657 | 3.29 | 0.108 |
| 97 | 9409 | +1 | 17 | 0.0439 | 4.28e-04 | 2.52e-04 | 4.99e-05 | 0 | 0 | 0.439 | 42.6 | 0.00629 | 0.0185 | 0.00737 | 0.167 | 0.656 | 3.53 | 0.127 |
| 101 | 10201 | +1 | 18 | 0.0307 | 2.21e-04 | 1.04e-04 | 9.63e-06 | 0 | 0 | 0.445 | 44.9 | 0.00531 | 0.0159 | 0.00609 | 0.159 | 0.663 | 3.57 | 0.1 |
| 103 | 10609 | +1 | 18 | 0.0247 | 2.10e-04 | 8.48e-05 | 7.16e-07 | 0 | 0 | 0.442 | 45.5 | 0.00302 | 0.00905 | 0.00686 | 0.162 | 0.654 | 3.56 | 0.0802 |
| 179 | 32041 | +1 | 26 | 0.0213 | 1.99e-04 | 6.16e-05 | 4.98e-08 | 0 | 0 | 0.444 | 79.5 | 0.00408 | 0.0136 | 0.00628 | 0.149 | 0.655 | 3.81 | 0.0667 |
| 181 | 32761 | +1 | 26 | 0.0237 | 2.24e-04 | 7.70e-05 | 5.18e-07 | 0 | 0 | 0.444 | 80.4 | 0.00588 | 0.0196 | 0.00623 | 0.151 | 0.653 | 3.85 | 0.0688 |
| 311 | 96721 | +1 | 37 | 0.0146 | 1.39e-04 | 2.16e-05 | 0 | 0 | 0 | 0.441 | 137 | 0.00528 | 0.0193 | 0.00704 | 0.141 | 0.646 | 4.03 | 0.0537 |
| 313 | 97969 | +1 | 37 | 0.0183 | 9.87e-05 | 1.34e-05 | 0 | 0 | 0 | 0.44 | 138 | 0.00689 | 0.0253 | 0.00715 | 0.141 | 0.654 | 4.08 | 0.0494 |
| 317 | 100489 | +1 | 37 | 0.0177 | 1.20e-04 | 2.10e-05 | 0 | 0 | 0 | 0.44 | 140 | 0.0069 | 0.0253 | 0.0072 | 0.142 | 0.653 | 4.07 | 0.0584 |
| 563 | 316969 | +1 | 55 | 0.0111 | 7.49e-05 | 2.25e-06 | 0 | 0 | 0 | 0.441 | 248 | 0.00599 | 0.0242 | 0.00694 | 0.128 | 0.647 | 4.38 | 0.0332 |
| 569 | 323761 | +1 | 55 | 0.011 | 8.00e-05 | 2.76e-06 | 0 | 0 | 0 | 0.44 | 250 | 0.00711 | 0.0287 | 0.0073 | 0.129 | 0.646 | 4.39 | 0.0361 |
| 997 | 994009 | +1 | 80 | 0.00749 | 5.27e-05 | 2.11e-07 | 0 | 0 | 0 | 0.438 | 437 | 0.00742 | 0.0327 | 0.00766 | 0.117 | 0.645 | 4.73 | 0.027 |
| 1009 | 1018081 | +1 | 80 | 0.00826 | 5.06e-05 | 1.92e-07 | 0 | 0 | 0 | 0.438 | 442 | 0.00757 | 0.0333 | 0.00777 | 0.117 | 0.647 | 4.7 | 0.0247 |
| 1019 | 1038361 | +1 | 81 | 0.00668 | 3.13e-05 | 3.42e-08 | 0 | 0 | 0 | 0.44 | 448 | 0.00674 | 0.0298 | 0.00725 | 0.117 | 0.649 | 4.73 | 0.0234 |
| 1777 | 3157729 | +1 | 117 | 0.00496 | 2.23e-05 | 0 | 0 | 0 | 0 | 0.437 | 777 | 0.00779 | 0.0372 | 0.00791 | 0.106 | 0.645 | 5.1 | 0.019 |
| 1783 | 3179089 | +1 | 117 | 0.0051 | 2.33e-05 | 3.04e-11 | 0 | 0 | 0 | 0.437 | 779 | 0.0076 | 0.0363 | 0.00796 | 0.106 | 0.644 | 5.08 | 0.0184 |
| 3163 | 10004569 | +1 | 172 | 0.00299 | 8.66e-06 | 0 | 0 | 0 | 0 | 0.435 | 1.38e+03 | 0.0083 | 0.0428 | 0.00848 | 0.0959 | 0.643 | 5.53 | 0.0134 |
| 3167 | 10029889 | +1 | 172 | 0.00338 | 8.63e-06 | 0 | 0 | 0 | 0 | 0.435 | 1.38e+03 | 0.00832 | 0.0429 | 0.00851 | 0.0959 | 0.643 | 5.52 | 0.0131 |

Descriptive log–log fits against n, square orders:

| side | quantity | points | exponent of n | prefactor | rms log-residual |
|---:|---:|---:|---:|---:|---:|
| +1 | max deficit | 21 | -0.285 ± 0.026 | 0.315 | 0.343 |
| +1 | tail η=0 | 21 | -0.394 ± 0.038 | 0.00672 | 0.496 |
| +1 | tail η=0.005 (nonzero rows) | 18 | -1.428 ± 0.219 | 15.5 | 2.25 |
| +1 | ‖W₋‖₂/(d n^¼) | 21 | -0.068 ± 0.003 | 0.285 | 0.0405 |
| +1 | gap | 21 | +0.789 ± 0.405 | 3.35e-07 | 5.24 |
| +1 | 1+RQ(W₋) | 21 | -0.005 ± 0.003 | 0.692 | 0.0388 |
| +1 | ‖y⁰_b‖₂/√n | 21 | +0.065 ± 0.001 | 2.01 | 0.0106 |
| +1 | max(−y⁰_b)/d | 21 | -0.281 ± 0.011 | 1.03 | 0.148 |
| -1 | max deficit | 21 | +0.022 ± 0.004 | 0.304 | 0.0503 |
| -1 | tail η=0 | 21 | +0.064 ± 0.008 | 0.0485 | 0.104 |
| -1 | tail η=0.005 (nonzero rows) | 21 | +0.065 ± 0.008 | 0.0468 | 0.106 |
| -1 | ‖W₋‖₂/(d n^¼) | 21 | -0.005 ± 0.001 | 0.395 | 0.0183 |
| -1 | gap | 21 | -0.501 ± 0.003 | 0.0541 | 0.0428 |
| -1 | 1+RQ(W₋) | 21 | -0.161 ± 0.002 | 0.572 | 0.0311 |
| -1 | ‖y⁰_b‖₂/√n | 21 | +0.065 ± 0.001 | 2.01 | 0.0106 |
| -1 | max(−y⁰_b)/d | 21 | -0.016 ± 0.001 | 0.542 | 0.0179 |

Identity residuals (maximum over the square-order sample):

| residual | max |
|---:|---:|
| res_UE | 2.56e-13 |
| res_terminal | 5.68e-14 |
| res_sector | 3.44e-12 |
| res_K2 | 1.77e-14 |
| res_Kpad | 7.55e-15 |
| lanczos_resid | 2.70e-04 |

Reverse side (−1): the tail rises to a plateau (0.114 at η = 0.005 for r ≈ 3165, still creeping up), `‖W₋‖₂/(d·n^(1/4))` stays at
0.36–0.39, `max(−y_b⁰)/d` stays at 0.43–0.50, and the compression gap is 16 to 450 times smaller than the free value.
Forward side (+1): every column matches the primes of the same size, including the vanishing of the tail.
`‖y_b⁰‖₂/√n` grows on both sides (it is the same orbit up to sign); on the forward side the large entries are positive and do
not enter `W₋`. So energy saturation of the whole state is not what matters, only the negative part.

### 5.2 Walsh five-cell comparison

| m | n | T | row on A₀∖r₀ | tail η=0 | tail 0.005 | tail 0.02 | tail 0.05 | tail 0.1 | S cells | |S|/n | |S|√(2n+1)/n | gap (cells) | gap (full) | ‖W₋‖₂/(d n^¼) | 1+RQ(W₋) | ‖y⁰_b‖₂/√n | max(−y⁰_b)/d |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 32 | 4 | -0.16 | 0.0135 | 0.0127 | 0.0103 | 0.00637 | 0.00188 | `01000` | 0.0938 | 0.756 | 0.344 | 0.344 | 0.368 | 0.344 | 2.61 | 0.549 |
| 8 | 128 | 6 | -0.263 | 0.0429 | 0.0413 | 0.0367 | 0.0282 | 0.0165 | `01000` | 0.0547 | 0.877 | 0.18 | 0.18 | 0.382 | 0.18 | 2.91 | 0.512 |
| 16 | 512 | 8 | -0.319 | 0.0674 | 0.0653 | 0.0592 | 0.0479 | 0.0317 | `01001` | 0.498 | 15.9 | 0.00503 | 0 | 0.385 | 0.165 | 2.89 | 0.488 |
| 32 | 2048 | 13 | -0.354 | 0.086 | 0.0836 | 0.0765 | 0.0634 | 0.0443 | `01101` | 0.515 | 33 | 0.00138 | 2.22e-16 | 0.382 | 0.141 | 3.2 | 0.465 |
| 64 | 8192 | 21 | -0.375 | 0.0981 | 0.0955 | 0.0879 | 0.0737 | 0.0528 | `01101` | 0.508 | 65 | 6.79e-04 | 0 | 0.376 | 0.116 | 3.54 | 0.448 |
| 128 | 32768 | 32 | -0.388 | 0.106 | 0.103 | 0.095 | 0.0802 | 0.0582 | `01101` | 0.504 | 129 | 3.37e-04 | 0 | 0.373 | 0.102 | 3.77 | 0.438 |
| 256 | 131072 | 51 | -0.396 | 0.111 | 0.108 | 0.0998 | 0.0846 | 0.0619 | `01101` | 0.502 | 257 | 1.68e-04 | 0 | 0.369 | 0.0817 | 4.15 | 0.432 |
| 512 | 524288 | 81 | -0.402 | 0.114 | 0.111 | 0.103 | 0.0874 | 0.0644 | `01101` | 0.501 | 513 | 8.39e-05 | 0 | 0.365 | 0.0649 | 4.57 | 0.427 |
| 1024 | 2097152 | 128 | -0.406 | 0.116 | 0.113 | 0.105 | 0.0894 | 0.066 | `01101` | 0.5 | 1.02e+03 | 4.19e-05 | 0 | 0.361 | 0.0513 | 5.03 | 0.423 |
| 2048 | 8388608 | 204 | -0.408 | 0.118 | 0.115 | 0.106 | 0.0906 | 0.0671 | `01101` | 0.5 | 2.05e+03 | 2.10e-05 | 0 | 0.358 | 0.0393 | 5.59 | 0.42 |
| 4096 | 33554432 | 323 | -0.41 | 0.119 | 0.116 | 0.107 | 0.0915 | 0.0679 | `01101` | 0.5 | 4.1e+03 | 1.05e-05 | — | 0.356 | 0.0301 | 6.2 | 0.418 |
| 8192 | 134217728 | 512 | -0.411 | 0.119 | 0.117 | 0.108 | 0.0921 | 0.0684 | `01101` | 0.5 | 8.19e+03 | 5.24e-06 | — | 0.354 | 0.0227 | 6.88 | 0.417 |
| 16384 | 536870912 | 813 | -0.412 | 0.12 | 0.117 | 0.109 | 0.0926 | 0.0687 | `01101` | 0.5 | 1.64e+04 | 2.62e-06 | — | 0.353 | 0.0167 | 7.67 | 0.417 |
| 32768 | 2147483648 | 1291 | -0.412 | 0.12 | 0.117 | 0.109 | 0.0929 | 0.069 | `01101` | 0.5 | 3.28e+04 | 1.31e-06 | — | 0.352 | 0.012 | 8.56 | 0.416 |
| 65536 | 8589934592 | 2048 | -0.413 | 0.121 | 0.118 | 0.109 | 0.0931 | 0.0692 | `01101` | 0.5 | 6.55e+04 | 6.55e-07 | — | 0.351 | 0.00847 | 9.56 | 0.416 |
| 131072 | 34359738368 | 3251 | -0.413 | 0.121 | 0.118 | 0.109 | 0.0933 | 0.0694 | `01101` | 0.5 | 1.31e+05 | 3.27e-07 | — | 0.35 | 0.00574 | 10.7 | 0.415 |
| 262144 | 137438953472 | 5161 | -0.413 | 0.121 | 0.118 | 0.109 | 0.0934 | 0.0695 | `01001` | 0.5 | 2.62e+05 | 1.64e-07 | — | 0.35 | 0.00371 | 12 | 0.415 |

Identity residuals (maximum over the Walsh sample):

| residual | max |
|---:|---:|
| res_UE | 4.04e-11 |
| res_terminal | 3.81e-16 |
| res_sector | 5.86e-10 |
| res_K2_reduced | 4.45e-16 |
| res_K2_full | 4.12e-11 |
| res_reduced_vs_full | 3.50e-11 |
| res_orbit_vs_full | 2.51e-10 |
| max_entry_sqrt_n | 1.89 |

The row value on `A₀∖{r₀}` tends to `1 − √2` and the tail at η to `(√2 − 1 − η)²/√2` (0.1184 at η = 0.005, 0.0698 at η = 0.1),
as the draft states. `S cells` marks which of the five cells (root, `A₀∖r₀`, `A₁`, `E₊`, `E₋`) lie in `S`.
For `m = 4, 8` the support is the planted block alone and the support ratio is 0.76 and 0.88, the coherence scale.
From `m = 16` on, the cutoff `B ≈ 0.5` is below the size of `y_b⁰` on `E₋`, half the exterior joins `S`, `|S| > n/2`, and
`K_{S,S}` has the eigenvalue −1 exactly (dimension count), which the full matrix-free Lanczos confirms.
`gap (cells)` is the minimum over cell-constant vectors only.

## 6. Errors and weak points found in the drafts

No identity or inequality that I tested failed. Specific findings:

1. **Typographical, obstruction draft.** The display defining `W_s` has `,qquad` twice where `\qquad` is meant. It affects only
   how that definition renders.
2. **The compression criterion (5) and the sentence after it are not testable at any feasible order, and barely non-trivial.**
   `K` has the eigenvalue −1 with multiplicity `n/2` at primes, so `K_{S,S}` has the eigenvalue −1 exactly whenever `|S| > n/2`.
   The measured `|S|/n` is 0.42–0.445. At that density the gap is the free-compression value `1 − 2√(ρ(1−ρ)) ≈ 0.007–0.015`,
   and above 10⁵ it grows (0.0066 to 0.0097) only because `B = √T/𝓛²` creeps up from 0.45 to 0.53 and `|S|/n` falls from 0.443 to 0.430. The draft's support bound `|S| = O(n𝓛³/√T)` is larger than `n`
   until `𝓛³ < √T`, i.e. `T ≳ 2.5·10⁷`, `n ≳ 10²²`. The implication in the draft is correct as stated; the evidence
   simply cannot speak to its hypothesis. Section 4.3 gives a form that can be measured.
3. **Bounds that hold but are far from the data** (not errors; they locate the slack):
   `Σ_i|y_b⁰(i)| = O(n𝓛)` against a measured mean of 2.00; `‖y_b⁰‖_∞ = O(√n·𝓛)` against a measured 5–9 at primes;
   `‖y_b‖₂² ≤ 2nWb = 8nT` against a measured `5.66·n`; `‖(I+K)W₋‖₂²·𝓛/(d²√n)` in (2) is 0.09–0.11 at 10³ and falls to 0.039.
4. **Equation (5) of the transport draft, quantitatively.** The total remainder `ρ = (E−U) − (x−C)/d` behaves better than the stated
   orders: `‖ρ‖₂² ∝ n^(0.02…0.04)` (fitted) against the allowed `n^(1/3)`, and `‖ρ‖_∞ ∝ n^(−0.42…−0.44)` against `T^(−1/2) = n^(−1/6)`.
5. **Coverage note.** The delayed-window checker and the notes quote two primes per decade; with four neighbours per quarter
   decade the spread at 10³ is a factor 10 in the η = 0 tail (p = 1013 is an outlier, the only prime with a nonzero tail at η = 0.1),
   and it is at most 14% from 10⁶ on and at most 3% from 5.6·10⁶ on.

## 7. Limits of this evidence

- **Range.** Generic ladder up to 56,234,209; 5-smooth-`n` primes up to 31,492,801. The mission's suggested 10⁷ was passed
  by three ladder points. I stopped at 5.6·10⁷ because of time and memory: all runs together took about 8.9 CPU-hours, the cost
  per prime grows like `n^(4/3)` (4.3 minutes at 10⁷ when run alone, 35–42 minutes at 5.6·10⁷, an estimated 75–90 minutes
  at 10⁸), and the peak is 18–24 doubles per frequency (macOS does not return freed FFT workspace): 0.96 GB at 10⁷, 4.1 GB at
  5.6·10⁷, an estimated 7–8 GB at 10⁸. The last batch (two primes at 3.2·10⁷ and one at 5.6·10⁷ at a time) already used about
  9.9 GB. A ladder point at 10⁸ would have been one prime at a time for about 1.5 hours each, with no neighbours; it was not run.
- **The asymptotic regime of the draft quantities is out of reach.** `B = √T/𝓛²` is below 0.55 here; `S` becomes sparse
  only when `B` exceeds the `O(1)` bulk of `y_b⁰` (mean 2, maximum about 9 here), i.e. for `T` of order 10⁵–10⁶ (`n ≥ 10¹⁵`).
- **Finite evidence.** A decay over nearly five decades with fitted exponents is not a bound for all primes. A sparse set of
  exceptional primes would not be seen by a ladder. The 5-smooth-`n` family is one deliberate attempt to look where
  exceptions are most plausible; it showed none.
- **Floating point.** Residuals are in Section 2. The orbit map is non-expansive, so rounding does not amplify, but no interval
  arithmetic was used. A tail reported as 0 means every `F_i − η` was negative in double precision; the margins are large
  (`max F` is 0.0034 against η = 0.005 at 10⁷, and smaller above).
- The second estimate (nonzero-frequency Jacobi pairing) was not touched.

## Appendix: every order

| p | mod 8 | T | max deficit | tail η=0 | tail 0.005 | tail 0.02 | tail 0.05 | tail 0.1 | #>0.005 | |S|/n | |S|√p/n | gap | gap·log(2+T) | free gap | ‖W₋‖₂/(d n^¼) | 1+RQ(W₋) | ‖y⁰_b‖₂/√n | max(−y⁰_b)/d |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 1 | 8 | 0.0565 | 7.70e-04 | 5.68e-04 | 2.10e-04 | 3.77e-06 | 0 | 22 | 0.44 | 14 | 0.0118 | 0.0271 | 0.00711 | 0.198 | 0.714 | 2.24 | 0.166 |
| 1013 | 5 | 8 | 0.136 | 0.00515 | 0.00445 | 0.00283 | 0.00105 | 1.20e-04 | 39 | 0.421 | 13.4 | 0.015 | 0.0344 | 0.0126 | 0.224 | 0.586 | 2.36 | 0.244 |
| 1021 | 5 | 8 | 0.0397 | 5.03e-04 | 3.12e-04 | 4.48e-05 | 0 | 0 | 26 | 0.445 | 14.2 | 0.00819 | 0.0189 | 0.00605 | 0.201 | 0.709 | 2.25 | 0.157 |
| 1033 | 1 | 9 | 0.0706 | 0.00152 | 0.00123 | 6.34e-04 | 8.98e-05 | 0 | 22 | 0.422 | 13.6 | 0.0149 | 0.0358 | 0.0121 | 0.197 | 0.646 | 2.26 | 0.189 |
| 1789 | 5 | 10 | 0.0592 | 0.00117 | 8.58e-04 | 2.86e-04 | 5.67e-06 | 0 | 40 | 0.432 | 18.3 | 0.0153 | 0.038 | 0.00936 | 0.201 | 0.649 | 2.29 | 0.172 |
| 1801 | 1 | 10 | 0.0759 | 0.00167 | 0.00126 | 4.86e-04 | 4.69e-05 | 0 | 52 | 0.427 | 18.1 | 0.00958 | 0.0238 | 0.0108 | 0.204 | 0.616 | 2.33 | 0.176 |
| 1861 | 5 | 10 | 0.047 | 8.37e-04 | 5.92e-04 | 1.70e-04 | 0 | 0 | 37 | 0.431 | 18.6 | 0.00899 | 0.0223 | 0.00952 | 0.201 | 0.661 | 2.28 | 0.155 |
| 1873 | 1 | 10 | 0.0416 | 8.41e-04 | 5.68e-04 | 1.20e-04 | 0 | 0 | 41 | 0.433 | 18.7 | 0.011 | 0.0274 | 0.0091 | 0.197 | 0.67 | 2.28 | 0.134 |
| 3169 | 1 | 12 | 0.0542 | 0.0012 | 8.09e-04 | 1.95e-04 | 8.67e-07 | 0 | 84 | 0.428 | 24.1 | 0.00892 | 0.0235 | 0.0104 | 0.195 | 0.619 | 2.37 | 0.142 |
| 3181 | 5 | 12 | 0.0706 | 0.00113 | 8.29e-04 | 2.92e-04 | 2.12e-05 | 0 | 58 | 0.421 | 23.8 | 0.0125 | 0.033 | 0.0124 | 0.193 | 0.649 | 2.34 | 0.16 |
| 3209 | 1 | 12 | 0.0481 | 9.64e-04 | 6.16e-04 | 1.28e-04 | 0 | 0 | 92 | 0.431 | 24.4 | 0.0112 | 0.0295 | 0.00962 | 0.194 | 0.637 | 2.33 | 0.153 |
| 3221 | 5 | 12 | 0.0508 | 0.00106 | 7.23e-04 | 2.06e-04 | 5.07e-08 | 0 | 78 | 0.431 | 24.5 | 0.00846 | 0.0223 | 0.00955 | 0.193 | 0.645 | 2.36 | 0.139 |
| 5641 | 1 | 15 | 0.0449 | 9.61e-04 | 6.15e-04 | 1.31e-04 | 0 | 0 | 128 | 0.437 | 32.8 | 0.00772 | 0.0219 | 0.008 | 0.176 | 0.648 | 2.36 | 0.105 |
| 5653 | 5 | 15 | 0.0603 | 0.00135 | 8.93e-04 | 2.14e-04 | 4.02e-06 | 0 | 142 | 0.426 | 32 | 0.0111 | 0.0315 | 0.011 | 0.18 | 0.627 | 2.34 | 0.125 |
| 5657 | 1 | 15 | 0.0393 | 7.81e-04 | 4.61e-04 | 5.92e-05 | 0 | 0 | 116 | 0.429 | 32.2 | 0.00988 | 0.028 | 0.0103 | 0.176 | 0.648 | 2.35 | 0.101 |
| 5669 | 5 | 15 | 0.053 | 0.00114 | 7.30e-04 | 1.58e-04 | 3.47e-07 | 0 | 140 | 0.428 | 32.3 | 0.0095 | 0.0269 | 0.0103 | 0.179 | 0.64 | 2.34 | 0.121 |
| 10009 | 1 | 18 | 0.0277 | 3.91e-04 | 1.72e-04 | 2.79e-06 | 0 | 0 | 158 | 0.435 | 43.5 | 0.00878 | 0.0263 | 0.00842 | 0.171 | 0.665 | 2.34 | 0.088 |
| 10037 | 5 | 18 | 0.0494 | 9.69e-04 | 5.94e-04 | 1.18e-04 | 0 | 0 | 194 | 0.436 | 43.6 | 0.00821 | 0.0246 | 0.00832 | 0.177 | 0.618 | 2.39 | 0.106 |
| 10061 | 5 | 18 | 0.0338 | 5.55e-04 | 2.82e-04 | 1.93e-05 | 0 | 0 | 171 | 0.439 | 44.1 | 0.00832 | 0.0249 | 0.00743 | 0.171 | 0.661 | 2.34 | 0.0887 |
| 10169 | 1 | 18 | 0.0363 | 5.15e-04 | 2.72e-04 | 2.96e-05 | 0 | 0 | 158 | 0.438 | 44.1 | 0.00743 | 0.0223 | 0.00781 | 0.172 | 0.65 | 2.37 | 0.0952 |
| 17789 | 5 | 21 | 0.0363 | 5.88e-04 | 2.89e-04 | 2.22e-05 | 0 | 0 | 264 | 0.438 | 58.5 | 0.0077 | 0.0241 | 0.00759 | 0.17 | 0.644 | 2.36 | 0.0985 |
| 17837 | 5 | 21 | 0.0336 | 5.30e-04 | 2.36e-04 | 8.79e-06 | 0 | 0 | 290 | 0.433 | 57.8 | 0.009 | 0.0282 | 0.00903 | 0.172 | 0.642 | 2.37 | 0.0855 |
| 17881 | 1 | 21 | 0.0354 | 4.46e-04 | 1.93e-04 | 9.87e-06 | 0 | 0 | 254 | 0.438 | 58.5 | 0.00809 | 0.0254 | 0.00782 | 0.169 | 0.663 | 2.35 | 0.0843 |
| 17921 | 1 | 21 | 0.0351 | 5.13e-04 | 2.26e-04 | 1.03e-05 | 0 | 0 | 288 | 0.436 | 58.3 | 0.00814 | 0.0255 | 0.00833 | 0.17 | 0.653 | 2.35 | 0.0821 |
| 31649 | 1 | 26 | 0.0276 | 4.06e-04 | 1.47e-04 | 1.49e-06 | 0 | 0 | 382 | 0.435 | 77.4 | 0.00797 | 0.0266 | 0.00848 | 0.161 | 0.642 | 2.37 | 0.0731 |
| 31657 | 1 | 26 | 0.0254 | 2.90e-04 | 9.67e-05 | 6.22e-07 | 0 | 0 | 300 | 0.443 | 78.9 | 0.00689 | 0.023 | 0.00647 | 0.158 | 0.661 | 2.35 | 0.0699 |
| 31741 | 5 | 26 | 0.0235 | 3.30e-04 | 1.07e-04 | 2.00e-07 | 0 | 0 | 340 | 0.44 | 78.4 | 0.00696 | 0.0232 | 0.00716 | 0.159 | 0.647 | 2.37 | 0.0698 |
| 31957 | 5 | 26 | 0.0251 | 2.65e-04 | 7.94e-05 | 5.40e-07 | 0 | 0 | 318 | 0.441 | 78.8 | 0.00777 | 0.0259 | 0.00699 | 0.159 | 0.66 | 2.36 | 0.0766 |
| 56237 | 5 | 31 | 0.0215 | 3.16e-04 | 8.11e-05 | 2.70e-08 | 0 | 0 | 530 | 0.441 | 105 | 0.00646 | 0.0226 | 0.007 | 0.154 | 0.645 | 2.37 | 0.06 |
| 56249 | 1 | 31 | 0.021 | 2.61e-04 | 6.67e-05 | 1.17e-08 | 0 | 0 | 432 | 0.441 | 105 | 0.00693 | 0.0242 | 0.00696 | 0.153 | 0.651 | 2.37 | 0.0548 |
| 56269 | 5 | 31 | 0.0236 | 3.18e-04 | 8.36e-05 | 1.88e-07 | 0 | 0 | 520 | 0.437 | 104 | 0.00789 | 0.0276 | 0.0079 | 0.155 | 0.643 | 2.38 | 0.0562 |
| 56369 | 1 | 31 | 0.0179 | 2.28e-04 | 4.83e-05 | 0 | 0 | 0 | 450 | 0.44 | 105 | 0.00713 | 0.0249 | 0.00717 | 0.152 | 0.662 | 2.36 | 0.0541 |
| 100049 | 1 | 37 | 0.0191 | 2.04e-04 | 3.25e-05 | 0 | 0 | 0 | 560 | 0.443 | 140 | 0.0066 | 0.0242 | 0.00656 | 0.149 | 0.646 | 2.38 | 0.052 |
| 100057 | 1 | 37 | 0.0197 | 1.78e-04 | 2.85e-05 | 0 | 0 | 0 | 460 | 0.443 | 140 | 0.00662 | 0.0242 | 0.00658 | 0.149 | 0.654 | 2.37 | 0.0537 |
| 100069 | 5 | 37 | 0.018 | 1.92e-04 | 3.07e-05 | 0 | 0 | 0 | 504 | 0.442 | 140 | 0.00705 | 0.0258 | 0.00682 | 0.149 | 0.653 | 2.37 | 0.0544 |
| 100109 | 5 | 37 | 0.0169 | 1.91e-04 | 3.29e-05 | 0 | 0 | 0 | 486 | 0.442 | 140 | 0.00692 | 0.0253 | 0.00681 | 0.149 | 0.649 | 2.37 | 0.0503 |
| 177841 | 1 | 45 | 0.0142 | 1.70e-04 | 1.77e-05 | 0 | 0 | 0 | 612 | 0.441 | 186 | 0.00727 | 0.028 | 0.0071 | 0.14 | 0.653 | 2.37 | 0.0427 |
| 177889 | 1 | 45 | 0.0169 | 1.55e-04 | 1.49e-05 | 0 | 0 | 0 | 552 | 0.442 | 186 | 0.00695 | 0.0268 | 0.00686 | 0.14 | 0.654 | 2.37 | 0.0411 |
| 177893 | 5 | 45 | 0.0183 | 1.72e-04 | 1.89e-05 | 0 | 0 | 0 | 610 | 0.442 | 186 | 0.00674 | 0.026 | 0.00673 | 0.14 | 0.652 | 2.37 | 0.0438 |
| 177917 | 5 | 45 | 0.0159 | 2.05e-04 | 2.34e-05 | 0 | 0 | 0 | 764 | 0.44 | 186 | 0.00695 | 0.0268 | 0.00714 | 0.141 | 0.644 | 2.38 | 0.0486 |
| 316241 | 1 | 55 | 0.0119 | 1.10e-04 | 4.81e-06 | 0 | 0 | 0 | 446 | 0.44 | 247 | 0.0074 | 0.0299 | 0.00724 | 0.133 | 0.649 | 2.37 | 0.0364 |
| 316297 | 1 | 55 | 0.0134 | 1.08e-04 | 5.18e-06 | 0 | 0 | 0 | 484 | 0.44 | 248 | 0.00717 | 0.029 | 0.00715 | 0.133 | 0.651 | 2.38 | 0.0354 |
| 316301 | 5 | 55 | 0.0137 | 1.33e-04 | 7.00e-06 | 0 | 0 | 0 | 582 | 0.439 | 247 | 0.00741 | 0.03 | 0.00754 | 0.134 | 0.642 | 2.38 | 0.0382 |
| 316373 | 5 | 55 | 0.013 | 1.05e-04 | 4.76e-06 | 0 | 0 | 0 | 424 | 0.441 | 248 | 0.00696 | 0.0281 | 0.00697 | 0.132 | 0.652 | 2.38 | 0.036 |
| 562349 | 5 | 66 | 0.0089 | 7.72e-05 | 1.16e-06 | 0 | 0 | 0 | 298 | 0.44 | 330 | 0.00728 | 0.0307 | 0.00734 | 0.128 | 0.646 | 2.38 | 0.0307 |
| 562357 | 5 | 66 | 0.0107 | 7.15e-05 | 9.26e-07 | 0 | 0 | 0 | 248 | 0.44 | 330 | 0.00713 | 0.0301 | 0.00715 | 0.128 | 0.648 | 2.38 | 0.03 |
| 562361 | 1 | 66 | 0.00901 | 7.74e-05 | 1.09e-06 | 0 | 0 | 0 | 332 | 0.441 | 330 | 0.00713 | 0.0301 | 0.0071 | 0.128 | 0.648 | 2.38 | 0.0297 |
| 562409 | 1 | 66 | 0.00933 | 7.38e-05 | 1.09e-06 | 0 | 0 | 0 | 272 | 0.44 | 330 | 0.0073 | 0.0308 | 0.00733 | 0.128 | 0.648 | 2.38 | 0.0304 |
| 1000033 | 1 | 80 | 0.0083 | 7.21e-05 | 2.89e-07 | 0 | 0 | 0 | 218 | 0.44 | 440 | 0.00722 | 0.0318 | 0.00725 | 0.121 | 0.648 | 2.38 | 0.0255 |
| 1000037 | 5 | 80 | 0.0087 | 7.49e-05 | 3.12e-07 | 0 | 0 | 0 | 200 | 0.439 | 439 | 0.00743 | 0.0328 | 0.00754 | 0.121 | 0.645 | 2.38 | 0.0274 |
| 1000081 | 1 | 80 | 0.00796 | 6.87e-05 | 2.06e-07 | 0 | 0 | 0 | 162 | 0.44 | 440 | 0.00732 | 0.0322 | 0.00726 | 0.121 | 0.648 | 2.38 | 0.0253 |
| 1000117 | 5 | 80 | 0.00796 | 7.32e-05 | 3.45e-07 | 0 | 0 | 0 | 226 | 0.439 | 439 | 0.00735 | 0.0324 | 0.00739 | 0.121 | 0.646 | 2.38 | 0.0256 |
| 1778317 | 5 | 97 | 0.00672 | 4.37e-05 | 2.24e-08 | 0 | 0 | 0 | 34 | 0.44 | 586 | 0.00731 | 0.0336 | 0.00728 | 0.114 | 0.649 | 2.38 | 0.0219 |
| 1778321 | 1 | 97 | 0.00615 | 4.45e-05 | 2.05e-08 | 0 | 0 | 0 | 46 | 0.439 | 585 | 0.00751 | 0.0345 | 0.00748 | 0.114 | 0.649 | 2.38 | 0.0235 |
| 1778341 | 5 | 97 | 0.00796 | 4.97e-05 | 5.36e-08 | 0 | 0 | 0 | 60 | 0.439 | 585 | 0.00743 | 0.0341 | 0.00751 | 0.115 | 0.645 | 2.38 | 0.0229 |
| 1778393 | 1 | 97 | 0.00707 | 4.42e-05 | 2.53e-08 | 0 | 0 | 0 | 42 | 0.439 | 586 | 0.00745 | 0.0342 | 0.00744 | 0.114 | 0.649 | 2.38 | 0.0222 |
| 3162317 | 5 | 117 | 0.00587 | 2.97e-05 | 1.19e-09 | 0 | 0 | 0 | 2 | 0.439 | 780 | 0.00758 | 0.0362 | 0.00754 | 0.109 | 0.648 | 2.38 | 0.0185 |
| 3162373 | 5 | 117 | 0.00585 | 3.12e-05 | 2.81e-09 | 0 | 0 | 0 | 14 | 0.438 | 780 | 0.00762 | 0.0364 | 0.0076 | 0.109 | 0.647 | 2.38 | 0.0184 |
| 3162473 | 1 | 117 | 0.0052 | 3.07e-05 | 6.68e-11 | 0 | 0 | 0 | 2 | 0.438 | 780 | 0.0076 | 0.0363 | 0.0076 | 0.109 | 0.647 | 2.38 | 0.0185 |
| 3162529 | 1 | 117 | 0.00525 | 3.11e-05 | 1.13e-10 | 0 | 0 | 0 | 4 | 0.439 | 780 | 0.00762 | 0.0364 | 0.00759 | 0.109 | 0.647 | 2.38 | 0.0195 |
| 5623421 | 5 | 142 | 0.00527 | 2.17e-05 | 8.51e-11 | 0 | 0 | 0 | 2 | 0.437 | 1.04e+03 | 0.00789 | 0.0392 | 0.00791 | 0.103 | 0.646 | 2.38 | 0.0162 |
| 5623469 | 5 | 142 | 0.00493 | 2.16e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.00801 | 0.0398 | 0.008 | 0.103 | 0.645 | 2.38 | 0.016 |
| 5623537 | 1 | 142 | 0.00403 | 2.17e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.00794 | 0.0394 | 0.0079 | 0.103 | 0.646 | 2.38 | 0.0149 |
| 5623561 | 1 | 142 | 0.00475 | 2.22e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.00793 | 0.0394 | 0.00794 | 0.103 | 0.645 | 2.38 | 0.0153 |
| 10000121 | 1 | 171 | 0.0034 | 1.19e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00837 | 0.0431 | 0.00835 | 0.0987 | 0.644 | 2.38 | 0.0132 |
| 10000141 | 5 | 171 | 0.00331 | 1.18e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00835 | 0.043 | 0.00835 | 0.0987 | 0.644 | 2.38 | 0.0123 |
| 10000169 | 1 | 171 | 0.00338 | 1.18e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00832 | 0.0429 | 0.0083 | 0.0986 | 0.644 | 2.38 | 0.0132 |
| 10000189 | 5 | 171 | 0.00303 | 1.17e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00835 | 0.043 | 0.00831 | 0.0986 | 0.644 | 2.38 | 0.0132 |
| 17782801 | 1 | 208 | 0.0029 | 8.50e-06 | 0 | 0 | 0 | 0 | 0 | 0.434 | 1.83e+03 | 0.00872 | 0.0466 | 0.00873 | 0.093 | 0.642 | 2.38 | 0.0116 |
| 17782813 | 5 | 208 | 0.00298 | 8.45e-06 | 0 | 0 | 0 | 0 | 0 | 0.434 | 1.83e+03 | 0.00867 | 0.0464 | 0.00867 | 0.093 | 0.643 | 2.38 | 0.011 |
| 17782837 | 5 | 208 | 0.00268 | 8.29e-06 | 0 | 0 | 0 | 0 | 0 | 0.434 | 1.83e+03 | 0.00869 | 0.0465 | 0.00868 | 0.093 | 0.643 | 2.38 | 0.0111 |
| 17782937 | 1 | 208 | 0.00265 | 8.39e-06 | 0 | 0 | 0 | 0 | 0 | 0.434 | 1.83e+03 | 0.00873 | 0.0467 | 0.00871 | 0.093 | 0.642 | 2.38 | 0.0111 |
| 31622777 | 1 | 251 | 0.0023 | 6.25e-06 | 0 | 0 | 0 | 0 | 0 | 0.432 | 2.43e+03 | 0.00918 | 0.0508 | 0.00916 | 0.0884 | 0.641 | 2.38 | 0.00897 |
| 31622809 | 1 | 251 | 0.00237 | 6.31e-06 | 0 | 0 | 0 | 0 | 0 | 0.432 | 2.43e+03 | 0.00918 | 0.0508 | 0.00918 | 0.0884 | 0.64 | 2.38 | 0.00928 |
| 31622837 | 5 | 251 | 0.00211 | 6.24e-06 | 0 | 0 | 0 | 0 | 0 | 0.432 | 2.43e+03 | 0.00921 | 0.051 | 0.00919 | 0.0884 | 0.64 | 2.38 | 0.00915 |
| 31622893 | 5 | 251 | 0.00225 | 6.28e-06 | 0 | 0 | 0 | 0 | 0 | 0.432 | 2.43e+03 | 0.00922 | 0.051 | 0.00921 | 0.0884 | 0.64 | 2.38 | 0.00903 |
| 56234141 | 5 | 305 | 0.00154 | 3.61e-06 | 0 | 0 | 0 | 0 | 0 | 0.43 | 3.23e+03 | 0.00974 | 0.0558 | 0.00972 | 0.0834 | 0.639 | 2.38 | 0.00738 |
| 56234209 | 1 | 305 | 0.00158 | 3.60e-06 | 0 | 0 | 0 | 0 | 0 | 0.43 | 3.23e+03 | 0.00974 | 0.0558 | 0.00972 | 0.0834 | 0.639 | 2.38 | 0.00757 |

Reverse side on primes, every order:

| p | mod 8 | T | max deficit | tail η=0 | tail 0.005 | tail 0.02 | tail 0.05 | tail 0.1 | #>0.005 | |S|/n | |S|√p/n | gap | gap·log(2+T) | free gap | ‖W₋‖₂/(d n^¼) | 1+RQ(W₋) | ‖y⁰_b‖₂/√n | max(−y⁰_b)/d |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 1 | 8 | 0.0554 | 9.99e-04 | 7.17e-04 | 2.06e-04 | 2.64e-06 | 0 | 28 | 0.423 | 13.4 | 0.0173 | 0.0397 | 0.012 | 0.205 | 0.66 | 2.24 | 0.172 |
| 1013 | 5 | 8 | 0.0508 | 7.96e-04 | 5.73e-04 | 1.64e-04 | 5.65e-08 | 0 | 22 | 0.427 | 13.6 | 0.0161 | 0.037 | 0.0108 | 0.21 | 0.624 | 2.36 | 0.168 |
| 1021 | 5 | 8 | 0.0661 | 9.41e-04 | 6.81e-04 | 2.59e-04 | 2.28e-05 | 0 | 32 | 0.427 | 13.7 | 0.0155 | 0.0356 | 0.0106 | 0.205 | 0.662 | 2.25 | 0.175 |
| 1033 | 1 | 9 | 0.0556 | 4.11e-04 | 2.96e-04 | 1.12e-04 | 2.76e-06 | 0 | 14 | 0.446 | 14.3 | 0.0022 | 0.00528 | 0.00591 | 0.179 | 0.698 | 2.26 | 0.147 |
| 1789 | 5 | 10 | 0.0413 | 6.50e-04 | 4.33e-04 | 8.54e-05 | 0 | 0 | 32 | 0.449 | 19 | 0.0072 | 0.0179 | 0.00531 | 0.191 | 0.67 | 2.29 | 0.136 |
| 1801 | 1 | 10 | 0.0502 | 0.00115 | 8.22e-04 | 2.43e-04 | 3.65e-09 | 0 | 42 | 0.432 | 18.3 | 0.00864 | 0.0215 | 0.00923 | 0.199 | 0.654 | 2.33 | 0.164 |
| 1861 | 5 | 10 | 0.0306 | 3.07e-04 | 1.62e-04 | 1.01e-05 | 0 | 0 | 36 | 0.445 | 19.2 | 0.00772 | 0.0192 | 0.00603 | 0.191 | 0.696 | 2.28 | 0.128 |
| 1873 | 1 | 10 | 0.0758 | 0.00115 | 8.22e-04 | 2.98e-04 | 4.36e-05 | 0 | 54 | 0.444 | 19.2 | 0.00839 | 0.0208 | 0.00619 | 0.198 | 0.657 | 2.28 | 0.162 |
| 3169 | 1 | 12 | 0.0723 | 0.00167 | 0.0012 | 4.17e-04 | 3.81e-05 | 0 | 96 | 0.426 | 24 | 0.00902 | 0.0238 | 0.011 | 0.198 | 0.63 | 2.37 | 0.163 |
| 3181 | 5 | 12 | 0.0472 | 9.06e-04 | 5.89e-04 | 1.32e-04 | 0 | 0 | 76 | 0.416 | 23.4 | 0.0158 | 0.0416 | 0.0143 | 0.192 | 0.647 | 2.34 | 0.127 |
| 3209 | 1 | 12 | 0.0361 | 6.43e-04 | 3.91e-04 | 5.10e-05 | 0 | 0 | 62 | 0.433 | 24.5 | 0.0101 | 0.0266 | 0.00911 | 0.19 | 0.667 | 2.33 | 0.127 |
| 3221 | 5 | 12 | 0.0466 | 0.00123 | 8.06e-04 | 1.63e-04 | 0 | 0 | 98 | 0.414 | 23.5 | 0.0175 | 0.0462 | 0.015 | 0.198 | 0.619 | 2.36 | 0.133 |
| 5641 | 1 | 15 | 0.0563 | 0.00141 | 9.40e-04 | 2.28e-04 | 1.51e-06 | 0 | 148 | 0.434 | 32.6 | 0.00825 | 0.0234 | 0.00864 | 0.18 | 0.633 | 2.36 | 0.111 |
| 5653 | 5 | 15 | 0.0402 | 5.59e-04 | 3.03e-04 | 2.99e-05 | 0 | 0 | 116 | 0.433 | 32.6 | 0.00949 | 0.0269 | 0.00889 | 0.173 | 0.666 | 2.34 | 0.0984 |
| 5657 | 1 | 15 | 0.0448 | 8.21e-04 | 4.96e-04 | 8.19e-05 | 0 | 0 | 124 | 0.435 | 32.7 | 0.00878 | 0.0249 | 0.0086 | 0.178 | 0.648 | 2.35 | 0.105 |
| 5669 | 5 | 15 | 0.032 | 5.61e-04 | 3.01e-04 | 1.92e-05 | 0 | 0 | 108 | 0.439 | 33.1 | 0.00804 | 0.0228 | 0.00739 | 0.174 | 0.674 | 2.34 | 0.0995 |
| 10009 | 1 | 18 | 0.0293 | 3.84e-04 | 1.73e-04 | 5.23e-06 | 0 | 0 | 152 | 0.442 | 44.2 | 0.00718 | 0.0215 | 0.00669 | 0.171 | 0.655 | 2.34 | 0.0931 |
| 10037 | 5 | 18 | 0.0378 | 8.52e-04 | 4.78e-04 | 5.13e-05 | 0 | 0 | 202 | 0.438 | 43.9 | 0.00753 | 0.0226 | 0.00776 | 0.176 | 0.622 | 2.39 | 0.104 |
| 10061 | 5 | 18 | 0.0401 | 4.76e-04 | 2.36e-04 | 1.70e-05 | 0 | 0 | 162 | 0.441 | 44.2 | 0.00702 | 0.021 | 0.007 | 0.171 | 0.65 | 2.34 | 0.105 |
| 10169 | 1 | 18 | 0.0439 | 7.90e-04 | 4.28e-04 | 4.43e-05 | 0 | 0 | 216 | 0.428 | 43.1 | 0.0119 | 0.0355 | 0.0105 | 0.177 | 0.625 | 2.37 | 0.0981 |
| 17789 | 5 | 21 | 0.0317 | 5.63e-04 | 2.57e-04 | 1.34e-05 | 0 | 0 | 288 | 0.431 | 57.5 | 0.009 | 0.0282 | 0.00958 | 0.172 | 0.649 | 2.36 | 0.0853 |
| 17837 | 5 | 21 | 0.037 | 6.38e-04 | 2.98e-04 | 1.76e-05 | 0 | 0 | 314 | 0.438 | 58.6 | 0.008 | 0.0251 | 0.00761 | 0.171 | 0.643 | 2.37 | 0.0833 |
| 17881 | 1 | 21 | 0.0383 | 5.39e-04 | 2.50e-04 | 1.30e-05 | 0 | 0 | 276 | 0.434 | 58 | 0.00935 | 0.0293 | 0.00884 | 0.17 | 0.647 | 2.35 | 0.0885 |
| 17921 | 1 | 21 | 0.0247 | 4.45e-04 | 1.79e-04 | 2.46e-06 | 0 | 0 | 266 | 0.435 | 58.2 | 0.00874 | 0.0274 | 0.00847 | 0.17 | 0.654 | 2.35 | 0.082 |
| 31649 | 1 | 26 | 0.03 | 3.08e-04 | 1.06e-04 | 2.41e-06 | 0 | 0 | 306 | 0.441 | 78.4 | 0.00698 | 0.0233 | 0.00708 | 0.159 | 0.652 | 2.37 | 0.0727 |
| 31657 | 1 | 26 | 0.0278 | 2.33e-04 | 6.97e-05 | 1.16e-06 | 0 | 0 | 272 | 0.443 | 78.8 | 0.00694 | 0.0231 | 0.0066 | 0.158 | 0.662 | 2.35 | 0.0763 |
| 31741 | 5 | 26 | 0.0262 | 3.62e-04 | 1.26e-04 | 1.42e-06 | 0 | 0 | 376 | 0.439 | 78.2 | 0.00723 | 0.0241 | 0.00745 | 0.161 | 0.646 | 2.37 | 0.072 |
| 31957 | 5 | 26 | 0.0233 | 3.25e-04 | 1.02e-04 | 3.62e-07 | 0 | 0 | 356 | 0.443 | 79.2 | 0.0069 | 0.023 | 0.00651 | 0.159 | 0.648 | 2.36 | 0.0683 |
| 56237 | 5 | 31 | 0.0213 | 3.53e-04 | 1.00e-04 | 2.28e-08 | 0 | 0 | 545 | 0.44 | 104 | 0.00684 | 0.0239 | 0.00715 | 0.155 | 0.643 | 2.37 | 0.0674 |
| 56249 | 1 | 31 | 0.0214 | 3.54e-04 | 9.83e-05 | 2.40e-08 | 0 | 0 | 580 | 0.437 | 104 | 0.00762 | 0.0267 | 0.00785 | 0.154 | 0.647 | 2.37 | 0.0614 |
| 56269 | 5 | 31 | 0.0237 | 3.38e-04 | 9.81e-05 | 2.79e-07 | 0 | 0 | 520 | 0.44 | 104 | 0.00703 | 0.0246 | 0.00735 | 0.154 | 0.647 | 2.38 | 0.0645 |
| 56369 | 1 | 31 | 0.0331 | 3.35e-04 | 9.41e-05 | 2.09e-06 | 0 | 0 | 558 | 0.44 | 104 | 0.00733 | 0.0256 | 0.0073 | 0.154 | 0.647 | 2.36 | 0.0725 |
| 100049 | 1 | 37 | 0.02 | 2.06e-04 | 3.70e-05 | 4.95e-14 | 0 | 0 | 521 | 0.437 | 138 | 0.00793 | 0.0291 | 0.00785 | 0.15 | 0.644 | 2.38 | 0.0554 |
| 100057 | 1 | 37 | 0.0184 | 2.17e-04 | 3.67e-05 | 0 | 0 | 0 | 590 | 0.439 | 139 | 0.00751 | 0.0275 | 0.00755 | 0.15 | 0.647 | 2.37 | 0.0553 |
| 100069 | 5 | 37 | 0.0186 | 1.85e-04 | 2.85e-05 | 0 | 0 | 0 | 516 | 0.442 | 140 | 0.0068 | 0.0249 | 0.00682 | 0.149 | 0.649 | 2.37 | 0.0487 |
| 100109 | 5 | 37 | 0.0184 | 1.94e-04 | 3.05e-05 | 0 | 0 | 0 | 532 | 0.441 | 139 | 0.00723 | 0.0265 | 0.0071 | 0.149 | 0.651 | 2.37 | 0.0506 |
| 177841 | 1 | 45 | 0.0201 | 1.88e-04 | 2.46e-05 | 5.45e-11 | 0 | 0 | 676 | 0.442 | 186 | 0.00682 | 0.0262 | 0.00677 | 0.141 | 0.649 | 2.37 | 0.0488 |
| 177889 | 1 | 45 | 0.0142 | 1.75e-04 | 1.53e-05 | 0 | 0 | 0 | 694 | 0.44 | 185 | 0.00744 | 0.0286 | 0.00731 | 0.14 | 0.651 | 2.37 | 0.0431 |
| 177893 | 5 | 45 | 0.0168 | 1.99e-04 | 2.30e-05 | 0 | 0 | 0 | 754 | 0.44 | 185 | 0.00727 | 0.028 | 0.00729 | 0.141 | 0.646 | 2.37 | 0.0433 |
| 177917 | 5 | 45 | 0.015 | 1.92e-04 | 2.21e-05 | 0 | 0 | 0 | 696 | 0.438 | 185 | 0.00772 | 0.0297 | 0.00783 | 0.142 | 0.646 | 2.38 | 0.0462 |
| 316241 | 1 | 55 | 0.0112 | 1.09e-04 | 4.13e-06 | 0 | 0 | 0 | 480 | 0.441 | 248 | 0.00701 | 0.0283 | 0.00702 | 0.133 | 0.65 | 2.37 | 0.0362 |
| 316297 | 1 | 55 | 0.0116 | 1.19e-04 | 5.52e-06 | 0 | 0 | 0 | 498 | 0.44 | 248 | 0.00719 | 0.0291 | 0.00719 | 0.133 | 0.645 | 2.38 | 0.0377 |
| 316301 | 5 | 55 | 0.0123 | 1.15e-04 | 5.69e-06 | 0 | 0 | 0 | 512 | 0.439 | 247 | 0.00733 | 0.0296 | 0.00753 | 0.133 | 0.649 | 2.38 | 0.0375 |
| 316373 | 5 | 55 | 0.0142 | 1.34e-04 | 7.04e-06 | 0 | 0 | 0 | 636 | 0.439 | 247 | 0.00753 | 0.0304 | 0.00749 | 0.133 | 0.644 | 2.38 | 0.0368 |
| 562349 | 5 | 66 | 0.0105 | 8.03e-05 | 1.31e-06 | 0 | 0 | 0 | 336 | 0.441 | 331 | 0.00692 | 0.0292 | 0.007 | 0.128 | 0.646 | 2.38 | 0.0334 |
| 562357 | 5 | 66 | 0.00888 | 7.84e-05 | 1.10e-06 | 0 | 0 | 0 | 312 | 0.439 | 329 | 0.00735 | 0.031 | 0.00739 | 0.128 | 0.647 | 2.38 | 0.0319 |
| 562361 | 1 | 66 | 0.0128 | 7.24e-05 | 1.31e-06 | 0 | 0 | 0 | 284 | 0.44 | 330 | 0.00723 | 0.0305 | 0.00718 | 0.128 | 0.649 | 2.38 | 0.0328 |
| 562409 | 1 | 66 | 0.0104 | 7.64e-05 | 9.36e-07 | 0 | 0 | 0 | 270 | 0.44 | 330 | 0.00724 | 0.0306 | 0.00724 | 0.128 | 0.647 | 2.38 | 0.0317 |
| 1000033 | 1 | 80 | 0.00876 | 6.77e-05 | 2.95e-07 | 0 | 0 | 0 | 166 | 0.44 | 440 | 0.00717 | 0.0316 | 0.00725 | 0.121 | 0.648 | 2.38 | 0.0251 |
| 1000037 | 5 | 80 | 0.00883 | 7.23e-05 | 3.18e-07 | 0 | 0 | 0 | 182 | 0.439 | 439 | 0.0073 | 0.0322 | 0.00741 | 0.121 | 0.646 | 2.38 | 0.0284 |
| 1000081 | 1 | 80 | 0.0086 | 6.92e-05 | 3.26e-07 | 0 | 0 | 0 | 176 | 0.441 | 441 | 0.00717 | 0.0316 | 0.0071 | 0.121 | 0.648 | 2.38 | 0.025 |
| 1000117 | 5 | 80 | 0.00873 | 7.36e-05 | 3.34e-07 | 0 | 0 | 0 | 236 | 0.44 | 440 | 0.00734 | 0.0323 | 0.00732 | 0.121 | 0.647 | 2.38 | 0.0254 |
| 1778317 | 5 | 97 | 0.00681 | 4.68e-05 | 2.13e-08 | 0 | 0 | 0 | 48 | 0.439 | 586 | 0.00745 | 0.0342 | 0.00745 | 0.114 | 0.647 | 2.38 | 0.0225 |
| 1778321 | 1 | 97 | 0.00682 | 4.74e-05 | 2.66e-08 | 0 | 0 | 0 | 48 | 0.439 | 585 | 0.00749 | 0.0344 | 0.00747 | 0.114 | 0.647 | 2.38 | 0.0216 |
| 1778341 | 5 | 97 | 0.00761 | 4.91e-05 | 2.91e-08 | 0 | 0 | 0 | 56 | 0.439 | 585 | 0.00743 | 0.0341 | 0.00749 | 0.115 | 0.646 | 2.38 | 0.021 |
| 1778393 | 1 | 97 | 0.0079 | 4.57e-05 | 4.21e-08 | 0 | 0 | 0 | 40 | 0.439 | 586 | 0.00748 | 0.0344 | 0.00742 | 0.114 | 0.647 | 2.38 | 0.0219 |
| 3162317 | 5 | 117 | 0.00531 | 3.24e-05 | 2.39e-10 | 0 | 0 | 0 | 4 | 0.438 | 779 | 0.00767 | 0.0367 | 0.00765 | 0.109 | 0.647 | 2.38 | 0.0174 |
| 3162373 | 5 | 117 | 0.00507 | 3.12e-05 | 8.09e-12 | 0 | 0 | 0 | 2 | 0.439 | 781 | 0.00752 | 0.036 | 0.00749 | 0.109 | 0.647 | 2.38 | 0.0179 |
| 3162473 | 1 | 117 | 0.00539 | 3.08e-05 | 4.17e-10 | 0 | 0 | 0 | 8 | 0.438 | 779 | 0.00763 | 0.0364 | 0.00764 | 0.109 | 0.648 | 2.38 | 0.0189 |
| 3162529 | 1 | 117 | 0.00539 | 3.14e-05 | 2.41e-10 | 0 | 0 | 0 | 4 | 0.438 | 779 | 0.00772 | 0.0369 | 0.00768 | 0.109 | 0.647 | 2.38 | 0.0186 |
| 5623421 | 5 | 142 | 0.00421 | 2.23e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.008 | 0.0397 | 0.00802 | 0.103 | 0.645 | 2.38 | 0.0169 |
| 5623469 | 5 | 142 | 0.00409 | 2.22e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.00797 | 0.0396 | 0.00796 | 0.103 | 0.645 | 2.38 | 0.0153 |
| 5623537 | 1 | 142 | 0.00451 | 2.17e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.00792 | 0.0393 | 0.00791 | 0.103 | 0.646 | 2.38 | 0.0163 |
| 5623561 | 1 | 142 | 0.00441 | 2.22e-05 | 0 | 0 | 0 | 0 | 0 | 0.437 | 1.04e+03 | 0.00806 | 0.0401 | 0.00807 | 0.103 | 0.645 | 2.38 | 0.0148 |
| 10000121 | 1 | 171 | 0.00333 | 1.19e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00833 | 0.0429 | 0.0083 | 0.0986 | 0.644 | 2.38 | 0.013 |
| 10000141 | 5 | 171 | 0.00324 | 1.22e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00827 | 0.0426 | 0.00827 | 0.0987 | 0.644 | 2.38 | 0.0141 |
| 10000169 | 1 | 171 | 0.00336 | 1.13e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.00822 | 0.0424 | 0.00823 | 0.0986 | 0.644 | 2.38 | 0.0132 |
| 10000189 | 5 | 171 | 0.00312 | 1.17e-05 | 0 | 0 | 0 | 0 | 0 | 0.436 | 1.38e+03 | 0.0083 | 0.0428 | 0.00825 | 0.0986 | 0.644 | 2.38 | 0.0129 |

## Verdict

**Supported.** On primes the normalized fixed-threshold tail `n^(−1/2) Σ_i (E_i − U_i − η)_+²` shows a clear decay at all four
thresholds and is exactly zero beyond a threshold-dependent order (first table of this report).

- **Range reached.** 78 primes on the generic ladder, 1,009 to 56,234,209, both classes mod 8 (stopped there for time and memory, Section 7);
  11 primes with 5-smooth `n` up to 31,492,801; 68 reverse-side prime runs up to 10⁷;
  42 square-order runs (21 values of `r`, both sides) up to `r = 3167`; Walsh model `m = 4 … 262144`.
- **Fluctuation between neighbouring primes.** Largest/smallest among neighbours: a factor 3.4 in `max(E−U)` and 10 in the
  η = 0 tail at 10³; at most 1.31 and 1.14 from 10⁶ on; 1.02 and 1.002 at the top; `‖W₋‖₂/(d·n^(1/4))` agrees to 1% from 10⁵ on. No difference between the
  classes 1 and 5 mod 8 beyond that scatter.
- **Carrier of the decay.** `‖W₋‖₂/(d·n^(1/4))` (fitted `n^(−0.09)`, i.e. `‖W₋‖₂² ≈ 2.0·n`), and more sharply
  `max(−y_b⁰)/d` (fitted `n^(−0.30)`) and `max(E−U)`, which is 1.9 to 3.2 times `1/d` from 10⁵ on. The support ratio grows like `√p` and the compression gap sits at
  the free-compression value; neither carries the decay.
- **Controls.** Square reverse side and Walsh: tail plateau 0.11–0.12 at η = 0.005, `‖W₋‖₂/(d·n^(1/4))` ≈ 0.35–0.39,
  `1 + RQ(W₋) → 0`, gap far below the free value. Square forward side: indistinguishable from primes.
  Primes are separated from the failing controls by a factor of about 10⁴ in the η = 0 tail at 10⁷ and by a growing factor in
  every carrier quantity.
- **Errors in the drafts.** No identity or inequality tested failed (residuals ≤ 4·10⁻¹² absolute over all prime and square runs).
  One typographical error (`,qquad` in the obstruction draft). The compression-gap criterion is correct as an implication
  but vacuous at feasible sizes; a Rayleigh-quotient form of it is measurable and separates (Section 4.3, unreviewed).
- **What this does not show.** It is finite floating-point evidence. It proves no limit and no uniform bound over all primes.

### Replay

From the repository root, each with `OPENBLAS_NUM_THREADS=1`:

```sh
.venv/bin/python -B research/paley-218-tail-scaling-run.py --out research/paley-218-tail-scaling-primes.csv --ladder 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 --per-class 2 --sides 1 --procs 3
.venv/bin/python -B research/paley-218-tail-scaling-run.py --out research/paley-218-tail-scaling-primes-ext.csv --ladder 17 18 --per-class 2 --sides 1 --procs 2
.venv/bin/python -B research/paley-218-tail-scaling-run.py --out research/paley-218-tail-scaling-primes-ext.csv --ladder 19 --per-class 1 --sides 1 --procs 1
.venv/bin/python -B research/paley-218-tail-scaling-run.py --out research/paley-218-tail-scaling-primes-smooth.csv --primes 8101 9721 103681 112501 937501 995329 5904901 10125001 29524501 30000001 31492801 --sides 1 --procs 1
.venv/bin/python -B research/paley-218-tail-scaling-run.py --out research/paley-218-tail-scaling-primes-minus.csv --ladder 0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 --per-class 2 --sides -1 --procs 3
.venv/bin/python -B research/paley-218-tail-scaling-run.py --out research/paley-218-tail-scaling-squares.csv --square-roots 31 37 53 59 97 101 103 179 181 311 313 317 563 569 997 1009 1019 1777 1783 3163 3167 --sides 1 -1 --procs 3
.venv/bin/python -B research/paley-218-tail-scaling-walsh.py --out research/paley-218-tail-scaling-walsh.csv --log2-m 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 --full-max 2048 --orbit-full-max 256
.venv/bin/python -B research/paley-218-tail-scaling-verify.py --out research/paley-218-tail-scaling-verify.csv
.venv/bin/python -B research/paley-218-tail-scaling-summary.py
```

The run program appends to its output file and skips orders already present, so delete a CSV before replaying it.
Rows are written as orders finish; the row order in a CSV depends on scheduling. The `seconds` column varies between runs;
every other column is deterministic on one machine (the Lanczos start vector is seeded by the order).
Peak memory is 18–24 doubles per frequency (0.96 GB at 10⁷, 3.0 GB at 3.2·10⁷, 4.1 GB at 5.6·10⁷).

SHA-256 of the programs:

| file | SHA-256 |
|---|---|
| `research/paley-218-tail-scaling-run.py` | `8ce4a720ea9103f057e097d37d6352bedb936833d7b3bad8cca63001872e180c` |
| `research/paley-218-tail-scaling-walsh.py` | `6f855bda97232b6bdaec1d9cc0afeaf67e188a97f5322f369334f7f63a42723f` |
| `research/paley-218-tail-scaling-verify.py` | `a841351fc0427aee8eb7db737c9aa796b6c84a5438f3f2669d7207b1bcb36491` |
| `research/paley-218-tail-scaling-summary.py` | `1ab3d29e0f7302943356ca8d21871795f5bfc772eaf5768a5579ede2cc838192` |

SHA-256 of the saved output:

| file | SHA-256 |
|---|---|
| `research/paley-218-tail-scaling-primes.csv` | `6e7c0e89bcdb81ac3f1d769b350a52374a098acbe33d0129bda03287126e37c0` |
| `research/paley-218-tail-scaling-primes-ext.csv` | `1b498348de1598bbc35f1a9577b058570c7ca9354a1b7b532ef3354046ab52e2` |
| `research/paley-218-tail-scaling-primes-smooth.csv` | `9342fecbbfd01db103bb7a035d9d92d1cc09ede1b65da10fb5a3bf96727a8496` |
| `research/paley-218-tail-scaling-primes-minus.csv` | `2ce978364a2c9d3101b6addd6a03241b2b97bd1d9ab46feee0b3aef7462c974c` |
| `research/paley-218-tail-scaling-squares.csv` | `1a6e23fc392513fcbb6cc3d9ce7cce88a2d0049310bfea5967e1c5162dd12d2c` |
| `research/paley-218-tail-scaling-walsh.csv` | `ce03d6665a70c1752b78897b82916a25dea339ee72b595a1817b2c466e1bcff1` |
| `research/paley-218-tail-scaling-verify.csv` | `d1fe78d37b1259f67af8d22772b800610fc55c87f8e75f29be4907fca57e8cb8` |
