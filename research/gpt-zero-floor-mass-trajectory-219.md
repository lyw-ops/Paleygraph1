# Round 219 · Zero-floor mass trajectory

**The 4T signed mass sum stays below 3.74 on all 20 sampled primes.** The four neighbours near 10⁷ give 3.71084–3.71274, while the largest reverse square and Walsh control give 16.17 and 16.33.

This research note measures the zero-floor orbit through 16T. The quantity under study is the fixed-threshold sum off the root at 4T in `cand:zero-floor-negative-part`. All numerical measurements and extrapolations are finite floating-point evidence.

For a prime p ≡ 1 mod 4, n = (p−1)/2, T = ⌈n^(1/3)⌉, a = ⌊√T⌋, b = 4T and d = b−a. The weights are one at the root and zero elsewhere. With z₀ = 0, φₜ(i) = √(zₜ(i)² + 4wᵢ), zₜ₊₁ = (zₜ + Kφₜ)/2, yₜ = √n zₜ and gₜ = ‖φₜ‖₁/(2√n). The root contributes to total energy and mass. Bulk statistics exclude only the root.

## Measurement and reproduction design

The prime ladder takes the first two primes at or above each of 10³, 10⁴, 10⁵, 10⁶ and 10⁷ in **each** of the classes 1 and 5 mod 8. Thus each rung contains four neighbours, selected by size and residue before computing their trajectories. The square controls have r = 31, 97, 313, 997, 3163. The Walsh control has m = 4, 8, …, 2048 and n = 2m². The CSV column `order` means p, r or m respectively. On squares the forward and reverse trajectories are negatives of each other at every time, since activation is even and the multiplier changes sign. The code uses this identity to compute both signed sets of bulk statistics from one orbit. Mass, speed and total energy therefore coincide on the two sides.

The cyclic multiplier is the character χ(1−hʲ) in square-generator order. The field indexing, integer window and Walsh five-cell matrix are reused from the round-218 **audit** program. The trajectory and cyclic kernel application here were implemented separately. The orbit is even since the root and the multiplier are even. With n = 2h let c be the first column of K and store indices 0 through h. In the update, an interior input j contributes c(i−j)+c(i+j), with indices modulo n. The endpoint terms get half weight in this two-term formula. Reflecting j about h/2 turns the second matrix into a Toeplitz matrix with column c(h−|i−j|). Both products then use one forward and one inverse real transform of smooth length at least n+1, with precomputed spectra. The program checks the compressed application on a seeded even vector against a direct length-n multiplier at every field order. Walsh computations use per-coordinate cell values weighted by the physical multiplicities (1,m−1,m,m²−m,m²−m).

The steps CSV retains **every integer time from 0 through 16T inclusive at every order**, including the step out of 16T. Each row stores g, the signed deficit D = 1−g², total energy, negative energy off the root in z units, squared step length, bulk extrema in y units, \(S_t=\sum_{s<t}D_s\) and the analogous cumulative squared step length. Both cumulative columns exclude the row's own step. The energy identity used for validation is \(E_t=2S_t-\sum_{s<t}\|z_{s+1}-z_s\|_2^2\). The bulk CSV stores all seven quantiles (1%, 10%, 25%, 50%, 75%, 90%, 99%) and four uncentered moments at t = 0, 1, 2, 4, 8, 16, 32, T, 2T, 4T, 8T, 16T, counting a duplicated time once. These use all n−1 physical bulk entries, linear interpolation between order statistics and no coordinate sampling.

The endpoints CSV stores the **unnormalized** requested left side \(Z_\eta=\sum_{i\ne0}(-y_{4T}(i)-\eta d)_+^2\) at all four thresholds. Its four `y0_` fields use exactly the round-218 conventions for comparison. In particular `y0_l2` is the bulk norm divided by √n. The saved round-218 `g` and `tail_` columns describe the positive-floor projected row and do not measure this orbit's g or Zη.

## Testing a time limit at fixed order

The four smallest primes provide a direct check of the suggestion that 4√2 ≈ 5.65685425 is a common long-time energy. An additional full-coordinate orbit uses the repository's original prime generator, direct length-n FFTs and unscaled z. It records dyadic late times through 131,072. The table gives total energy and the squared step at its last row.

| p | E at 4T | E at 16T | E at 65,536 | E at 131,072 | squared step at 131,072 |
|---:|---:|---:|---:|---:|---:|
| 1009 | 5.01895 | 5.10624 | 5.05297532 | 5.05297529 | 3.1 × 10⁻²⁶ |
| 1013 | 5.55404 | 5.46485 | 5.46965302 | 5.46965691 | 2.6 × 10⁻¹⁹ |
| 1021 | 5.04764 | 5.00987 | 5.02414010 | 5.02414010 | 1.9 × 10⁻³¹ |
| 1033 | 5.12654 | 5.15934 | 5.21882334 | 5.21882307 | 2.8 × 10⁻²⁴ |

The data favour order-dependent time plateaus. For example, the last energy at p = 1021 differs from 4√2 by 0.633, with a step at double-precision roundoff. Also, 16T alone would give a poor estimate of the late energy at p = 1009. Any interpretation of 4√2 needs to specify a growing-order regime.

## Prime trajectories and neighbouring orders

Intervals below are minima and maxima over all four primes on a rung. The negative energy is in z units.

| prime scale | T | S at 4T | S at 16T | total energy at 4T | negative energy at 4T | −min bulk y at 4T |
|---:|---:|---:|---:|---:|---:|---:|
| 10³ | 8–9 | 3.3358–3.6436 | 3.3468–3.6230 | 5.0189–5.5540 | 2.4516–2.8981 | 4.72–7.32 |
| 10⁴ | 18 | 3.6065–3.7394 | 3.6108–3.7474 | 5.4626–5.7216 | 2.7348–2.8663 | 5.98–7.21 |
| 10⁵ | 37 | 3.6827–3.7066 | 3.6847–3.7074 | 5.6015–5.6499 | 2.7935–2.8136 | 7.15–7.72 |
| 10⁶ | 80 | 3.7041–3.7157 | 3.7041–3.7162 | 5.6419–5.6654 | 2.8207–2.8319 | 7.89–8.54 |
| 10⁷ | 171 | 3.7108–3.7127 | 3.7109–3.7128 | 5.6528–5.6567 | 2.8275–2.8286 | 8.26–8.86 |

Across every prime and every time through 16T the signed partial sum stays below 3.750. Even the sum of positive deficits alone through 4T is below 3.745 on the entire ladder. At 10⁷ the mean signed sum is 3.71164 at 4T and 3.71174 at 16T. The corresponding four-prime spread at 4T decreases over the five rungs as 0.30784, 0.13288, 0.02387, 0.01159, 0.00190. At the top the two neighbours within class 1 mod 8 differ by 0.000692, and those within class 5 by 0.001293. The total-energy spread there is 0.003947. The data support bounded partial sums across the sampled orders without needing large cancellation against the step budget: at the top, half the cumulative squared step at 4T is 0.88417–0.88446.

The time scale for accumulating this mass is short. The following are means over the four primes near 10⁷ at the **same absolute iteration**.

| t | gₜ | total energy | negative energy | squared step | Sₜ |
|---:|---:|---:|---:|---:|---:|
| 1 | 0.450603 | 1.00000 | 0.50005 | 0.29716 | 1.0000 |
| 4 | 0.868370 | 3.91127 | 1.95606 | 0.04132 | 2.6947 |
| 8 | 0.962327 | 5.08683 | 2.54399 | 0.01691 | 3.3409 |
| 16 | 0.994685 | 5.57496 | 2.78788 | 0.00585 | 3.6279 |
| 32 | 0.999443 | 5.64680 | 2.82361 | 0.00155 | 3.6895 |
| 64 | 0.999904 | 5.65314 | 2.82733 | 0.000319 | 3.7046 |
| 128 | 0.999984 | 5.65429 | 2.82777 | 0.0000538 | 3.7096 |
| 256 | 0.999997 | 5.65463 | 2.82802 | 0.00000798 | 3.7112 |

**Where 4√2 fits.** Along t = 4T the rung-mean energies are 5.187, 5.570, 5.620, 5.653 and 5.65467. At the top all four energies lie a little below 4√2. Moving from 4T to 16T changes their mean by only 0.000045, while its distance from 4√2 is about 0.0022. Thus the candidate interpretation supported by these data is a **large-n plateau after the initial transient**. They resolve neither its exact value nor the existence of a limit. At fixed early time that value also depends on t, as the table shows (at t = 1 the energy is exactly 1−1/n in the model). The long-time runs at fixed small n above give direct evidence against 4√2 as a common time limit.

## The signed decay and its fluctuations

Define the dyadic average by pooling Dₜ over all four neighbouring primes and every integer u ≤ t < 2u. The logarithmic fits below are unweighted least squares over dyadic bins. At the top rung the signed average over bins starting at u = 16, 32, 64, 128 fits \(u^{-2.75}\). On the identical bins the exponents are −2.67, −2.76 and −2.79 at prime scales 10⁴, 10⁵ and 10⁶. Changing the top-rung bins to u = 32, 64, 128 gives −2.63, and using 64, 128, 256 gives −2.88. These rates describe this finite sample and prove no bound over all primes or all times. In particular, the top-rung log slope on individual times 2 through 8 is only −1.44.

| bin start u | mean signed deficit, 10⁷ | root mean square deficit, 10⁷ | share of observations with gₜ > 1 |
|---:|---:|---:|---:|
| 8 | 0.03587 | 0.04099 | 0% |
| 16 | 0.003850 | 0.004722 | 0% |
| 32 | 0.0004716 | 0.0005369 | 0% |
| 64 | 0.00007834 | 0.00009155 | 0% |
| 128 | 0.00001232 | 0.00001489 | 6.1% |
| 256 | 0.000001451 | 0.000003145 | 27.0% |
| 512 | 0.0000003456 | 0.0000007011 | 29.3% |
| 1024 | 0.00000003445 | 0.0000002978 | 47.7% |

The spread between neighbouring primes eventually exceeds the signed trend. To isolate that spread, subtract the four-prime mean separately at each integer t, then take the root mean square across primes and times in each bin. A fit of log RMS against log mean n and log u on the balanced grid of four rungs (10⁴ through 10⁷) and u = 32, 64, 128 gives exponents **−0.54 in n and −1.32 in u**. Restricting to u = 64, 128 gives −0.54 and −1.21. This is a description of between-prime variation, with four observations per time and correlated iterates. The signed trend is already obscured on smaller orders: in the bin starting at 128 the negative fraction is 52%, 41%, 29% and 6% on those four successive rungs. A positive power-law envelope for every individual Dₜ would require separate evidence.

## When the controls depart

For each control use the prime rung nearest in log n and compare to the **pointwise median at the same integer t**. To make departure reproducible, use three clocks. The first is the first t ≥ 2 beginning four consecutive deficits above twice the positive part of the prime median. The second is the first t at which the most negative bulk y is more than one unit below the median prime minimum. The third is the first t at which total energy exceeds the prime median by 0.5. These thresholds describe a comparison and carry no theoretical significance. At square orders the energy and deficit clocks apply to both sides. The extreme-entry clock in the table is for the reverse side.

| control | T | sustained excess deficit | extra negative depth > 1 | excess energy > 0.5 | energy crossing / \(n^{1/4}\) | S at 4T | energy at 4T → 16T |
|---|---:|---:|---:|---:|---:|---:|---:|
| square r=31 | 8 | 11 | 6 | 14 | 2.99 | 5.22 | 8.65 → 30.13 |
| square r=97 | 17 | 13 | 4 | 19 | 2.29 | 7.17 | 12.48 → 88.92 |
| square r=313 | 37 | 18 | 6 | 34 | 2.29 | 9.23 | 16.63 → 167.97 |
| square r=997 | 80 | 23 | 6 | 57 | 2.15 | 12.10 | 22.39 → 257.16 |
| square r=3163 | 172 | 30 | 7 | 100 | 2.11 | 16.17 | 30.53 → 385.58 |
| Walsh m=16 | 8 | 12 | 12 | 21 | 4.41 | 4.91 | 8.37 → 31.80 |
| Walsh m=128 | 32 | 20 | 15 | 60 | 4.46 | 7.81 | 14.22 → 153.21 |
| Walsh m=512 | 81 | 26 | 17 | 117 | 4.35 | 11.16 | 20.93 → 257.19 |
| Walsh m=2048 | 204 | 37 | 19 | 230 | 4.27 | 16.33 | 31.29 → 421.19 |

Walsh already has a distinct mass on its **first** step: g₁ = 0.50027 at m = 2048, compared with 0.45060 on the top prime rung. It initially accumulates *less* energy (3.97 at t = 8, versus 5.09). Its later crossing above the prime energy measures a different phenomenon. The square follows prime mass closely at first; at r = 3163 the absolute mass difference first exceeds 0.02 at t = 758, long after its excess deficit, growing negative spike and energy crossing are detectable. At both controls an order-one positive energy gap appears on a scale comparable to \(n^{1/4}\) in this sample. A block of order √n entries of size proportional to t in y units would contribute order t²/√n to z energy; this accounting explains why the clocks can differ.

## Bulk distribution on primes

Each row counts every bulk coordinate with its multiplicity. The moments Mₖ are raw moments. The complete quantile grid for each order and time is in the bulk CSV.

| p | t | Q₁% | Q₂₅% | median | Q₇₅% | Q₉₉% | M₁ | M₂ | M₃ | M₄ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1009 | 4T | −4.236 | −1.777 | 0.0098 | 1.707 | 4.660 | 0.00086 | 5.029 | 0.863 | 52.87 |
| 100049 | 4T | −4.915 | −1.833 | −0.0081 | 1.837 | 4.921 | −2.2e−5 | 5.650 | 0.162 | 73.74 |
| 1000033 | 4T | −4.889 | −1.863 | 0.0012 | 1.864 | 4.899 | −2.3e−6 | 5.645 | 0.025 | 72.12 |
| 10000121 | 1 | −1.414 | −1.000 | 0.0003 | 1.000 | 1.413 | 8.9e−11 | 1.000 | −0.0003 | 1.50 |
| 10000121 | 4 | −3.559 | −1.766 | 0.0015 | 1.766 | 3.558 | 8.6e−8 | 3.911 | −0.0033 | 27.35 |
| 10000121 | 16 | −4.848 | −1.862 | 0.0007 | 1.863 | 4.843 | 1.2e−7 | 5.574 | −0.019 | 69.61 |
| 10000121 | 4T | −4.901 | −1.864 | −0.0004 | 1.865 | 4.902 | 1.6e−7 | 5.655 | −0.011 | 72.29 |
| 10000121 | 16T | −4.903 | −1.864 | −0.0001 | 1.865 | 4.901 | 1.6e−7 | 5.655 | −0.011 | 72.30 |

The late quantiles and low moments support a common, approximately symmetric large-order empirical distribution. At 4T the top four 1% quantiles range from −4.909 to −4.895, the 99% quantiles from 4.893 to 4.905, and the 10% and 90% quantiles lie near ±3.13. At fixed p on that rung, advancing to 16T changes every one of the seven quantiles by less than 0.0013. The fourth moments span 72.18–72.40, corresponding to a standardized fourth moment near 2.26. These measurements establish stability at the reported resolution; they leave the identity, uniqueness and convergence of a limiting law open. The extremes still vary visibly between neighbours.

The controls show why central quantiles alone miss the obstruction. From r = 313 to 3163, the reverse-square 1% quantile at 4T moves from −4.12 to −4.40, while its bulk second moment grows from 16.62 to 30.53 and its fourth from 48,069 to 2.07 million. On Walsh from m = 128 to 2048 the corresponding second moment rises from 14.21 to 31.29 and the fourth from 32,766 to 3.15 million. A small exceptional population can dominate high moments while lying beyond the reported central quantiles.

## The fixed-threshold sum

The following ranges are Zη / n^(7/6) at 4T. Normalizing permits comparison across sizes. For example, at p = 10,000,121 the four raw sums are 404525.94, 0, 0 and 0. Thus the smallest threshold still detects negative mass even on the largest rung.

| family | η = 0.005 | η = 0.02 | η = 0.05 | η = 0.1 |
|---|---:|---:|---:|---:|
| primes near 10³ | 0.772–0.929 | 0.524–0.679 | 0.205–0.344 | 0.0192–0.0964 |
| primes near 10⁴ | 0.512–0.544 | 0.210–0.240 | 0.0144–0.0296 | 0–3.79e−5 |
| primes near 10⁵ | 0.266–0.270 | 0.0268–0.0286 | 1.89e−8–3.05e−6 | 0 |
| primes near 10⁶ | 0.0848–0.0859 | 1.54e−5–3.00e−5 | 0 | 0 |
| primes near 10⁷ | 0.00616–0.00620 | 0 | 0 | 0 |
| square r=3163, forward | 0.00522 | 0 | 0 | 0 |
| square r=3163, reverse | 1.910 | 1.773 | 1.517 | 1.136 |
| Walsh m=2048 | 1.900 | 1.765 | 1.511 | 1.130 |

## Cross-checks and replay

All 40 trajectories cover 0 through 16T, giving 38,968 step rows, 457 bulk-distribution rows and 40 endpoint rows. Comparing all four shared zero-floor fields (`y0_l2`, `y0_mean_abs`, `y0_neg_max_over_d`, `y0_pos_max_over_d`) against the three specified round-218 CSVs gives the following largest absolute differences in the saved units.

| family | scalar comparisons | largest absolute difference | where |
|---|---:|---:|---|
| primes | 80 | 1.55 × 10⁻¹⁵ | p = 10,000,189, mean absolute bulk entry |
| squares | 40 | **2.90 × 10⁻¹³** | r = 3163, bulk norm divided by √n |
| Walsh | 40 | 7.99 × 10⁻¹⁵ | m = 128, bulk norm divided by √n |

A second comparison with overlapping round-218 audit rows tests the specific observables in this mission. Over 23 row matches (including distinct dense-model checks of the same order), the maximum absolute discrepancies in energy, negative energy and signed sum are 5.72 × 10⁻¹³, 5.79 × 10⁻¹³ and 9.91 × 10⁻¹⁴. All 92 threshold checks agree within 5.08 × 10⁻¹⁵ in the audit's units Zη/(d²√n). The direct multiplier check at every field order gives a worst coordinate discrepancy of 6.33 × 10⁻¹⁵. The largest cumulative energy-identity residual through 16T across all families is 1.76 × 10⁻¹⁰ (r = 3163). These comparisons test implementations on rounded data.

Run the following in order from `/Users/lyuyuwei/Paley`. The first command writes the three main CSVs, the second writes the long-time CSV, and the third checks the files and prints the fitted summaries. The runs used Python 3.12.11, NumPy 2.3.5 and SciPy 1.16.3 on macOS arm64. Jobs in the main program use at most three worker threads within one Python process. Final rows are sorted independently of scheduling.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-219-mass-trajectory-run.py
.venv/bin/python -B research/paley-219-mass-trajectory-long.py
.venv/bin/python -B research/paley-219-mass-trajectory-analyse.py
shasum -a 256 research/paley-219-mass-trajectory-*
```

SHA-256 values for every round-219 program and numerical output in this lane, with the common filename prefix `research/paley-219-mass-trajectory-` omitted:

| suffix | SHA-256 |
|---|---|
| analyse.py | `ed160274958989d417e53aa397d2a02be2da573e38d7feaa70e3f89fc30e5d28` |
| bulk.csv | `a90fd0968984d46db4fe2d853db60e25cc1ab0f7a108d72db1ae4f8a0666e878` |
| endpoints.csv | `f0a6ded89d9ae77409757502543a9257ff7245ed8ed07a6a0fadc08f7a943e4b` |
| long.csv | `5e3f6ef2c4fa36d67d037db95358dcd85e41efbf5f53a22948f171841ceed419` |
| long.py | `6bf8726ddddb94169936384a199b671569fab1d98857f56d5a2f8ff46aeb0649` |
| run.py | `b0fef42e07ad4cd4044af5752bc3dc04ba0df05315fa1d56140835133e8d908c` |
| steps.csv | `f1f981aba7fc3b416d618e5ae0824fc775bd1829e626f599390855eac91d6cfc` |

The reused programs are `research/paley-218-audit-recompute.py` (SHA-256 `1b00759dbddca46bfd5573b2d4180d8406c1db9a4d3cc3b7f288becd188c0980`) and `theta.py` (`95acc41d80ca4df9a18d941040c3b98b0e673e7920a6e052f98ad79e49e4c2a2`). The comparison inputs are the saved round-218 scaling CSVs and audit JSONL files named in the analysis program.

## Verdict

**Supported in the mission's finite-evidence sense.** On 20 primes from 1,009 to 10,000,189 spanning both classes mod 8, the partial sums through 4T stayed between 3.33577 and 3.73939, with a spread of 0.00190 among the four largest neighbours. Every order reached 16T. The fitted signed decay and the small positive-part sums support pursuing an upper bound on accumulated mass deficit. At r = 3163 and Walsh m = 2048 the deficits already separate at t = 30 and 37, respectively, under the sustained doubling test. Total energy exceeds the matched prime median by 0.5 at t = 100 and 230.

| D2 sufficient form | prime evidence at 4T | what the controls distinguish |
|---|---|---|
| (a) negative z energy off the root is o(√T) | Dividing by √T gives 0.867–1.025 at 10³ and 0.2162–0.2163 at 10⁷. | The top forward square gives 0.208; the reverse square and Walsh give 2.120 and 2.056. |
| (b) largest negative depth of bulk y is o(T) | Depth/T falls from 0.590–0.915 to 0.0483–0.0518. | Top forward square 0.0527; reverse square 1.677; Walsh 1.653. |
| (c) total z energy is o(√T) | Energy/√T falls from 1.709–1.964 to 0.4323–0.4326. At 10⁷ the mean signed sum is 3.6895 by t = 32 and 3.7116 at 4T. | Both square sides give 2.328 at their top order, Walsh 2.191. The growing positive spike on the forward square costs total energy while sparing its negative tail. |

The prime data support all three sufficient forms. Form (c) has a concrete observable in the signed mass sum; forms (a) and (b) retain the sign information needed to distinguish the two square sides. The evidence leaves the all-prime estimate for `cand:zero-floor-negative-part` open. Its proposed implication to `cand:delayed-window-negative-tail` uses the round-218 D2 comparison, which drops a nonnegative credit. The separate nonzero-frequency Jacobi pairing and the original ordinary Lovász theta limit remain open.
