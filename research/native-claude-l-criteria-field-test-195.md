# Round 195 — field test of the archived (L)-side criteria (call `l-criteria-field-test`)

- **Status:** draft research report by a Claude Opus 5.5 research session (agent work, not reviewed, not human-accepted). Computation only; every number below is a **floating-point diagnostic** (numpy float64 FFT) unless it is a quoted θ benchmark. Finite evidence. No new criterion, no proof, no asymptotic claim.
- **Mission:** `coordination/missions/round-195/l-criteria-field-test.md` (coordinator record `coordination/round-194.json`, SHA-256 0b78342…).
- **Open target, unchanged:** for primes p ≡ 1 mod 4, θ₊/√n → 1, θ₊ = ϑ(H̄), θ₋ = ϑ(H), θ₊θ₋ = n. (L) is θ₋ ≤ (1+o(1))√n; it is true at squares q = r² (θ₋ = (r+1)/2, θ₋/√n → 1/√2).
- **Question:** for the (L)-side criteria ‖A₋(τ)‖₂ bounded (E1), the drift d₋(T) (E1) and c₋(t,M,q) → 0 (E15), with definitions exactly as in the cited notes, does any criterion fail at squares (either residue class of r), where (L) is true?


## 1. Definitions used (quoted) and adaptation to F_q

### 1.1 Common objects

`research/signed-drift.md` (first section) uses the complementary spectra at weights w₀ = 1, wᵢ = τ/n, W = Σwᵢ, the real circulant multiplier K, and Φ(x)ᵢ = (xᵢ² + 4wᵢ)^{1/2}; the stationary point is v = KΦ(v) and "Write A₊ = A and A₋ = B", where A = (Φ(v)+v)/2, B = (Φ(v)−v)/2 (equivalently Aᵢ = √wᵢ e^{γᵢ(v)}, Bᵢ = √wᵢ e^{−γᵢ(v)}, γᵢ(x) = arsinh(xᵢ/(2√wᵢ))). This is exactly what `smoothing.smoothing` and `signed_drift.drift_rows` compute (weights 4τ/n and 4 inside `smoothing`, i.e. 4wᵢ).

**Adaptation to F_q (none of substance).** K is the circulant on Z/n whose Fourier multiplier is the sign s(j) = χ_q(1 − g^{2j}), g a generator of F_q^× (`smoothing.kernel_action`, unmodified). For every q ≡ 1 mod 4 one has s(0) = 0 and s(j) = ±1 otherwise, so K² = I − J₀ and K𝟏 = 0 hold verbatim, and the Jacobi entry bound |K_ij| ≤ √q/n holds by the Weil bound |λ_k| ≤ √q (used in exactly this form at squares in `research/square-order-control.md`). The sign vectors come from `research/paley-194-nsuniv-field.py` (construction A, unmodified), which is the same object as `theta.paley_sign` at primes and `square_control.square_field_sign` at squares up to a unit multiplier of Z/n; a multiplier is an automorphism of the circulant and leaves every quantity below unchanged (checked numerically in §3). The *quantities* are therefore the same objects over F_q. What is prime-specific in the notes is only the *implication* from the criterion to (L) (fixed-depth parity for H̄_T and for the capped mark limit), which this report does not use or test.

### 1.2 E1 — bounded ‖A₋‖₂ at fixed τ

`research/signed-drift.md`, section "Two signed comparison inequalities", last paragraph: "if lim sup_{p→∞} ‖A₊‖₂ < ∞ at each fixed τ in a sequence decreasing to zero, then d₊(T) ≤ √(2W/T) ‖A₊‖₂ gives the upper half of Conjecture 26. The corresponding condition on A₋ gives the lower half."

Computed: ‖A₋‖₂ = ‖B‖₂ (Euclidean norm of the n-vector, the norm in the quoted inequality), at τ ∈ {0.2, 0.05, 0.01}; ‖A₊‖₂ as the (U)-side control. Stationary residual ≤ 1.0·10⁻¹⁰ (ℓ²) everywhere.

### 1.3 E1 — the drift d₋(T)

Same note, same section: "Put S_t = Σᵢ Φᵢ(z_t)/√n, M_T = √W Σ_{t<T} S_t/(2T), and d_σ(T) = σ⟨z_T, A_σ⟩/T", for the averaged iteration "z₀ = 0, z_{t+1} = (z_t + KΦ(z_t))/2", and the one-sided estimate

  σ log(ϑ(H̄_p)/√n) ≤ 𝓔(τ) + σ H̄_T + d_σ(T),  𝓔(τ) = ½((1+τ)log(1+τ) − τ log τ).

The note does not state a separate "d₋ → 0" criterion; d₋(T) is the term of this estimate for σ = −1, and the reading used here (the inventory's row E1 reading) is: (L) follows if, for τ in a sequence decreasing to 0, lim_{T→∞} lim sup_q d₋(T) = 0, given H̄_T = o(1) at fixed T (the fixed-depth parity proof draft). Because d₋(T) ≤ √(2W/T)‖A₋‖₂ (quoted above), the E1-norm criterion implies this one. Computed with the archive's own `signed_drift.drift_rows` (unmodified) at T ∈ {32, 128, 512}, with the LP upper bound d₋^LP(T) of the same section at orders ≤ 2500.

### 1.4 E15 — c₋(t, M, q) → 0

`research/projected-cap-completion-108.md`, opening section, with the notation of `research/mark-oriented-overflow-107.md` and `research/real-amplitude-cap-102.md`: fixed t > 0, M ≥ 2, t₀ = n, tᵢ = t, Φ_t(x)ᵢ = (4tᵢ + xᵢ²)^{1/2}, C_M(x)ᵢ = max(−M, min(M, xᵢ)), U the unique fixed point of U = KΦ_t(C_M(U)) (a contraction), a = Φ_t(C_M(U)), μ = E_n a, ν = 2(1+t−t/n)^{1/2}, A = (M²+4t)^{1/2}, α = ν² − μ². For ε ∈ {+1, −1}: "z = a − εU, T_{ε,i} = (εUᵢ − A)₊ (i ≠ 0), T_{ε,0} = 0", d_ε = z₀/√n, and

  c_ε = maxᵢ (ε(KT_ε)ᵢ − (zᵢ)₊)₊,  ℓ_ε = (ε(KT_ε)₀)₊/√n,

with bound (2) θ_ε/√n ≤ (ν + c_ε)/(d_ε − ℓ_ε) (θ₋ = ϑ(H)), and the criterion "lim_{j→∞} lim sup_{p→∞} c_ε(t_j, M_j, p) = 0 for each sign ε" along t_j ↓ 0, M_j ≥ 2, M_j → ∞; or, at the single fixed cap M = 10 (section "A fixed cap that pays the entire potential marked loss"), vanishing of c_ε alone gives lim sup θ_ε/√n ≤ √(1+t). For (L) the sign is ε = −1.

Adaptation: none in the definition of c_ε. In the condition for bound (3), A ≥ ν + (ν²/2)√(p/n), p is read as q (the Jacobi entry bound); at M = 10 it holds at every tested order. Computed at (t, M) ∈ {(0.2, 10), (0.05, 10), (0.01, 10)} (the note's fixed cap) and, because c₋ turned out to be identically 0 at M = 10 on the whole range (§4.3), additionally at t = 0.05 with M ∈ {3, 4, 6}. Capped fixed point iterated from 0 to a step of ≤ 10⁻¹¹ in ‖·‖_{2,n}; the fixed-point residual is reported (≤ 1·10⁻¹¹). As internal checks the script recomputes α directly as E_n(U²−M²)₊ (identity (2) of the 102 note), verifies that row (1) of the 108 note is nonnegative and that its centred part lies in the −ε sector, and compares bound (2) with the θ benchmark.

### 1.5 Rows E9 and E13

The mission names rows E9 and E13 of the inventory but lists only the three quantities above as the criteria to compute. E9 (`research/averaged-mark-35.md` §1) is the existence of a feasible positive plus row with mark ≥ (1−o(1))√n, a construction rather than a scalar of the stationary data; E13 (`research/critical-shell-44.md`) needs the critical-slice LP score S_{σ,T} per order and depth. Neither was computed (see "Not done").

## 2. Orders

| class | orders (q) | n range |
|---|---|---|
| Sq1: squares r ≡ 1 mod 4 | 41², 73², 157², 229², 281², 389², 557², 701² (+ 853², 1009², E1 norm and E15 only) | 840 – 245 700 (509 040) |
| Sq3: squares r ≡ 3 mod 4 | 43², 71², 151², 227², 283², 383², 547², 691² (+ 859², 1019², E1 norm and E15 only) | 924 – 238 740 (519 180) |
| NS: non-square prime powers | 13³, 5⁵, 17³, 29³, 37³, 41³, 5⁷, 53³, 61³, 13⁵, 73³ (5⁹ attempted, stopped: see Not done) | 1 098 – 194 508 |
| P: primes ≡ 1 mod 4 | the least prime ≡ 1 mod 4 above each square and NS order: 1693, 1861, 2213, 3137, 4933, 5077, 5333, 22817, 24413, 24677, 50741, 51577, 52453, 68993, 78137, 78977, 80141, 146701, 148913, 151337, 227053, 299213, 310273, 371321, 389029, 477497, 491417 (+ 727613, 1018097, E1 norm and E15 only) | 846 – 245 708 (509 048) |

θ benchmarks (not recomputed): exact at squares; `research/paley-194-nsuniv-table.csv` (midpoints of certified enclosures) at the eight NS orders up to 5⁷ and at its primes; `research/paley-194-pscan-paley.csv` / `data/theta-certified.csv` elsewhere where available.

## 3. Pipeline check

- **43² (archive sign `square_control.square_field_sign`), τ = 0.05, T = 128:** d₋ = 0.009325726942201806, d₊ = 0.24302133457953962, d₋^LP = 0.011959528747206974, identical to all printed digits with `data/signed-drift.csv` (row `1849,square,0.05,128`), and to the table in `research/signed-drift.md` (0.00933, 0.24302, 0.01196).
- **389² (field module construction A, a different generator), τ = 0.05:** d₋(128) = 0.012737656797462818, d₋(512) = 0.0029171328780093816, d₊(128) = 0.37363102548068505, against `data/signed-drift.csv` 0.012737656797462821, 0.002917132878009382, 0.37363102548068505 (agreement to 15–16 digits; the archive's note quotes 0.01274, 0.00292, 0.37363).

Further internal checks on every row of the grid (maxima over all rows): stationary residual 1.0·10⁻¹⁰ (ℓ²); sector identities K A₊ = A₊ − √(W/n)𝟏 and K A₋ = −A₋ + √(W/n)𝟏, 6.5·10⁻¹⁰; the two mixed-product identities of the note, 6.3·10⁻¹⁰; capped fixed-point residual 9.8·10⁻¹² (‖·‖_{2,n}); |α − E_n(U²−M²)₊| ≤ 4.3·10⁻¹²; completed row (1) of the 108 note has minimum ≥ 0 and its centred part lies in the −ε sector to 1.9·10⁻¹¹; bound (2) of the 108 note is at least the benchmark θ_ε/√n at every row where a benchmark exists (no violation in either sign). The (U)-side controls behave as the archive says they must: at squares ‖A₊‖₂ grows like n^{0.25} (log-log slope 0.24–0.25), d₊(512) grows to 0.35, and c₊ ≈ 0.6–0.85 at M = 10, whereas at primes and NS orders ‖A₊‖₂ ≈ 1.9, d₊(512) ≈ 0.005 and c₊ = 0.

## 4. Results

All values are floating diagnostics. Full tables (all three τ, all depths, all (t, M), with α, supports and benchmarks): `research/paley-195-lcrit-tables.md`; per-class series and descriptive log-log slopes: `research/paley-195-lcrit-summary.json`; raw rows: `research/paley-195-lcrit-raw-*.jsonl`. Condensed table (d at τ = 0.05; c at the stated (t, M)):

| class | q | n | ‖A₋‖ τ=.2 | τ=.05 | τ=.01 | ‖A₊‖ τ=.01 | d₋(32) | d₋(128) | d₋(512) | d₊(512) | c₋ (t,M)=(.05,10) | min U (.01,10) | c₋ (.05,6) | c₋ (.05,4) | c₊ (.05,10) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sq1 | 41^2 | 840 | 1.5611 | 1.4643 | 1.4371 | 6.24 | 0.04686 | 0.00905 | 0.00214 | 0.0664 | 0 | -6.28 | 0.009 | 0.414 | 0.786 |
| Sq1 | 73^2 | 2664 | 1.5729 | 1.4737 | 1.4459 | 8.36 | 0.04883 | 0.01091 | 0.00219 | 0.1197 | 0 | -7.14 | 0.029 | 0.434 | 0.766 |
| Sq1 | 157^2 | 12324 | 1.5805 | 1.4795 | 1.4513 | 12.31 | 0.05067 | 0.01201 | 0.00234 | 0.2467 | 0 | -6.63 | 0.003 | 0.391 | 0.784 |
| Sq1 | 229^2 | 26220 | 1.5843 | 1.4828 | 1.4544 | 14.88 | 0.05151 | 0.01243 | 0.00264 | 0.2982 | 0 | -7.95 | 0.077 | 0.446 | 0.775 |
| Sq1 | 281^2 | 39480 | 1.5836 | 1.4820 | 1.4536 | 16.49 | 0.05146 | 0.01248 | 0.00276 | 0.3147 | 0 | -8.72 | 0.064 | 0.525 | 0.777 |
| Sq1 | 389^2 | 75660 | 1.5854 | 1.4835 | 1.4551 | 19.41 | 0.05210 | 0.01274 | 0.00292 | 0.3339 | 0 | -6.87 | 0.029 | 0.440 | 0.786 |
| Sq1 | 557^2 | 155124 | 1.5855 | 1.4835 | 1.4550 | 23.23 | 0.05213 | 0.01284 | 0.00302 | 0.3448 | 0 | -7.67 | 0.047 | 0.493 | 0.788 |
| Sq1 | 701^2 | 245700 | 1.5867 | 1.4845 | 1.4560 | 26.06 | 0.05225 | 0.01290 | 0.00308 | 0.3474 | 0 | -9.33 | 0.059 | 0.547 | 0.780 |
| Sq3 | 43^2 | 924 | 1.5573 | 1.4607 | 1.4335 | 6.39 | 0.04387 | 0.00933 | 0.00212 | 0.0687 | 0 | -3.88 | 0.000 | 0.000 | 0.644 |
| Sq3 | 71^2 | 2520 | 1.5735 | 1.4743 | 1.4465 | 8.25 | 0.04868 | 0.01088 | 0.00220 | 0.1161 | 0 | -6.42 | 0.007 | 0.324 | 0.745 |
| Sq3 | 151^2 | 11400 | 1.5788 | 1.4780 | 1.4498 | 12.06 | 0.04947 | 0.01178 | 0.00234 | 0.2351 | 0 | -6.38 | 0.001 | 0.253 | 0.737 |
| Sq3 | 227^2 | 25764 | 1.5825 | 1.4811 | 1.4528 | 14.81 | 0.05088 | 0.01227 | 0.00263 | 0.2933 | 0 | -6.34 | 0.004 | 0.362 | 0.758 |
| Sq3 | 283^2 | 40044 | 1.5838 | 1.4822 | 1.4538 | 16.55 | 0.05148 | 0.01249 | 0.00276 | 0.3146 | 0 | -7.15 | 0.007 | 0.345 | 0.776 |
| Sq3 | 383^2 | 73344 | 1.5847 | 1.4828 | 1.4544 | 19.26 | 0.05157 | 0.01261 | 0.00289 | 0.3283 | 0 | -6.38 | 0.000 | 0.365 | 0.772 |
| Sq3 | 547^2 | 149604 | 1.5860 | 1.4839 | 1.4555 | 23.02 | 0.05205 | 0.01281 | 0.00302 | 0.3413 | 0 | -7.61 | 0.018 | 0.355 | 0.779 |
| Sq3 | 691^2 | 238740 | 1.5865 | 1.4843 | 1.4558 | 25.88 | 0.05218 | 0.01289 | 0.00307 | 0.3463 | 0 | -7.72 | 0.043 | 0.491 | 0.779 |
| NS | 13^3 | 1098 | 1.8910 | 1.8991 | 1.9161 | 1.96 | 0.07923 | 0.01997 | 0.00499 | 0.0054 | 0 | -6.24 | 0.046 | 0.528 | 0.000 |
| NS | 5^5 | 1562 | 1.8970 | 1.9294 | 1.9604 | 1.98 | 0.08433 | 0.02088 | 0.00522 | 0.0056 | 0 | -5.22 | 0.000 | 0.098 | 0.000 |
| NS | 17^3 | 2456 | 1.9000 | 1.9221 | 1.9372 | 1.92 | 0.08255 | 0.02066 | 0.00516 | 0.0050 | 0 | -5.76 | 0.000 | 0.224 | 0.000 |
| NS | 29^3 | 12194 | 1.9023 | 1.9139 | 1.9340 | 1.95 | 0.08145 | 0.02041 | 0.00510 | 0.0053 | 0 | -6.24 | 0.001 | 0.273 | 0.000 |
| NS | 37^3 | 25326 | 1.9231 | 1.9375 | 1.9560 | 1.94 | 0.08418 | 0.02112 | 0.00528 | 0.0052 | 0 | -6.70 | 0.018 | 0.385 | 0.000 |
| NS | 41^3 | 34460 | 1.9135 | 1.9228 | 1.9426 | 1.94 | 0.08248 | 0.02068 | 0.00517 | 0.0052 | 0 | -6.47 | 0.005 | 0.366 | 0.000 |
| NS | 5^7 | 39062 | 1.9203 | 1.9307 | 1.9472 | 1.94 | 0.08351 | 0.02092 | 0.00523 | 0.0052 | 0 | -6.29 | 0.005 | 0.312 | 0.000 |
| NS | 53^3 | 74438 | 1.9228 | 1.9328 | 1.9484 | 1.94 | 0.08391 | 0.02098 | 0.00525 | 0.0052 | 0 | -7.92 | 0.037 | 0.437 | 0.000 |
| NS | 61^3 | 113490 | 1.9179 | 1.9284 | 1.9439 | 1.95 | 0.08317 | 0.02085 | 0.00521 | 0.0053 | 0 | -7.67 | 0.043 | 0.360 | 0.000 |
| NS | 13^5 | 185646 | 1.9193 | 1.9311 | 1.9463 | 1.94 | 0.08356 | 0.02093 | 0.00523 | 0.0052 | 0 | -7.00 | 0.013 | 0.407 | 0.000 |
| NS | 73^3 | 194508 | 1.9149 | 1.9288 | 1.9463 | 1.95 | 0.08313 | 0.02086 | 0.00522 | 0.0053 | 0 | -7.34 | 0.021 | 0.474 | 0.000 |
| P | 1693 | 846 | 1.9174 | 1.9412 | 1.9607 | 1.89 | 0.08517 | 0.02124 | 0.00531 | 0.0048 | 0 | -6.46 | 0.011 | 0.486 | 0.000 |
| P | 1861 | 930 | 1.8945 | 1.9034 | 1.9135 | 1.87 | 0.08036 | 0.02010 | 0.00503 | 0.0047 | 0 | -5.52 | 0.000 | 0.217 | 0.000 |
| P | 2213 | 1106 | 1.8592 | 1.8778 | 1.8972 | 1.94 | 0.07673 | 0.01935 | 0.00484 | 0.0052 | 0 | -5.83 | 0.000 | 0.186 | 0.000 |
| P | 3137 | 1568 | 1.8769 | 1.8756 | 1.8826 | 1.87 | 0.07693 | 0.01928 | 0.00482 | 0.0047 | 0 | -5.19 | 0.000 | 0.140 | 0.000 |
| P | 4933 | 2466 | 1.8922 | 1.9126 | 1.9427 | 1.92 | 0.08084 | 0.02038 | 0.00509 | 0.0051 | 0 | -6.51 | 0.000 | 0.339 | 0.000 |
| P | 5077 | 2538 | 1.9006 | 1.9281 | 1.9514 | 1.93 | 0.08290 | 0.02084 | 0.00521 | 0.0051 | 0 | -7.76 | 0.043 | 0.334 | 0.000 |
| P | 5333 | 2666 | 1.8940 | 1.9111 | 1.9321 | 1.92 | 0.08080 | 0.02033 | 0.00508 | 0.0050 | 0 | -5.88 | 0.000 | 0.259 | 0.000 |
| P | 22817 | 11408 | 1.9140 | 1.9300 | 1.9472 | 1.95 | 0.08346 | 0.02090 | 0.00522 | 0.0052 | 0 | -6.92 | 0.020 | 0.324 | 0.000 |
| P | 24413 | 12206 | 1.9133 | 1.9296 | 1.9462 | 1.94 | 0.08336 | 0.02089 | 0.00522 | 0.0052 | 0 | -8.00 | 0.030 | 0.333 | 0.000 |
| P | 24677 | 12338 | 1.9099 | 1.9215 | 1.9401 | 1.93 | 0.08230 | 0.02064 | 0.00516 | 0.0051 | 0 | -7.06 | 0.016 | 0.346 | 0.000 |
| P | 50741 | 25370 | 1.9059 | 1.9216 | 1.9406 | 1.95 | 0.08216 | 0.02064 | 0.00516 | 0.0052 | 0 | -6.73 | 0.008 | 0.355 | 0.000 |
| P | 51577 | 25788 | 1.9171 | 1.9288 | 1.9429 | 1.94 | 0.08331 | 0.02086 | 0.00522 | 0.0052 | 0 | -6.98 | 0.015 | 0.360 | 0.000 |
| P | 52453 | 26226 | 1.9128 | 1.9231 | 1.9395 | 1.93 | 0.08246 | 0.02069 | 0.00517 | 0.0051 | 0 | -6.66 | 0.002 | 0.339 | 0.000 |
| P | 68993 | 34496 | 1.9143 | 1.9269 | 1.9442 | 1.94 | 0.08303 | 0.02080 | 0.00520 | 0.0052 | 0 | -7.08 | 0.005 | 0.349 | 0.000 |
| P | 78137 | 39068 | 1.9150 | 1.9261 | 1.9435 | 1.94 | 0.08284 | 0.02078 | 0.00520 | 0.0052 | 0 | -7.00 | 0.019 | 0.359 | 0.000 |
| P | 78977 | 39488 | 1.9198 | 1.9309 | 1.9451 | 1.94 | 0.08356 | 0.02092 | 0.00523 | 0.0052 | 0 | -6.77 | 0.006 | 0.379 | 0.000 |
| P | 80141 | 40070 | 1.9101 | 1.9189 | 1.9346 | 1.95 | 0.08203 | 0.02057 | 0.00514 | 0.0052 | 0 | -7.02 | 0.026 | 0.349 | 0.000 |
| P | 146701 | 73350 | 1.9195 | 1.9314 | 1.9480 | 1.94 | 0.08351 | 0.02094 | 0.00523 | 0.0052 | 0 | -7.91 | 0.030 | 0.380 | 0.000 |
| P | 148913 | 74456 | 1.9146 | 1.9264 | 1.9418 | 1.95 | 0.08296 | 0.02079 | 0.00520 | 0.0052 | 0 | -7.75 | 0.027 | 0.387 | 0.000 |
| P | 151337 | 75668 | 1.9200 | 1.9327 | 1.9484 | 1.94 | 0.08371 | 0.02098 | 0.00524 | 0.0052 | 0 | -7.71 | 0.030 | 0.434 | 0.000 |
| P | 227053 | 113526 | 1.9152 | 1.9266 | 1.9425 | 1.94 | 0.08289 | 0.02080 | 0.00520 | 0.0052 | 0 | -7.15 | 0.017 | 0.381 | 0.000 |
| P | 299213 | 149606 | 1.9198 | 1.9306 | 1.9464 | 1.95 | 0.08344 | 0.02091 | 0.00523 | 0.0052 | 0 | -7.60 | 0.032 | 0.413 | 0.000 |
| P | 310273 | 155136 | 1.9184 | 1.9306 | 1.9470 | 1.95 | 0.08339 | 0.02092 | 0.00523 | 0.0052 | 0 | -8.28 | 0.046 | 0.423 | 0.000 |
| P | 371321 | 185660 | 1.9183 | 1.9292 | 1.9451 | 1.94 | 0.08327 | 0.02087 | 0.00522 | 0.0052 | 0 | -7.94 | 0.019 | 0.383 | 0.000 |
| P | 389029 | 194514 | 1.9173 | 1.9286 | 1.9441 | 1.95 | 0.08324 | 0.02086 | 0.00521 | 0.0052 | 0 | -8.14 | 0.029 | 0.442 | 0.000 |
| P | 477497 | 238748 | 1.9188 | 1.9310 | 1.9478 | 1.95 | 0.08347 | 0.02093 | 0.00523 | 0.0052 | 0 | -8.11 | 0.030 | 0.428 | 0.000 |
| P | 491417 | 245708 | 1.9171 | 1.9277 | 1.9435 | 1.95 | 0.08309 | 0.02083 | 0.00521 | 0.0052 | 0 | -7.45 | 0.026 | 0.389 | 0.000 |

### 4.1 E1: ‖A₋‖₂ at fixed τ

| class | orders | ‖A₋‖₂ range τ = 0.2 / 0.05 / 0.01 | log-log slope vs n (τ = 0.2 / 0.05 / 0.01) | control ‖A₊‖₂ slope |
|---|---|---|---|---|
| Sq1 | 8, n 840–245 700 | 1.561–1.587 / 1.464–1.485 / 1.437–1.456 | 0.0027 / 0.0022 / 0.0021 | 0.24–0.25 |
| Sq3 | 8, n 924–238 740 | 1.557–1.587 / 1.461–1.484 / 1.434–1.456 | 0.0030 / 0.0025 / 0.0024 | 0.25 |
| NS | 11, n 1 098–194 508 | 1.891–1.923 / 1.899–1.938 / 1.916–1.960 | 0.0028 / 0.0018 / 0.0012 | ≈ 0 |
| P | 27, n 846–245 708 | 1.859–1.920 / 1.876–1.941 / 1.883–1.961 | 0.0030 / 0.0025 / 0.0022 | ≈ 0.005 |

Reading: in every class ‖A₋‖₂ is flat on the range (a slope of 0.002–0.003 is a change of about 1% over a factor 300 in n, and is the same in all four classes; at squares the values for 389², 557², 701² agree to three decimals). At squares ‖A₋‖₂ is *smaller* than at primes (≈ 1.46 against ≈ 1.93 at τ = 0.05), consistent with the archive's record that the minus side is tame at squares (inventory row E8). The two residue classes of r are indistinguishable (281² against 283²: 1.4820 against 1.4822 at τ = 0.05). The control ‖A₊‖₂ grows like n^{1/4} at squares and only there. Extension at r ≈ 850–1020 and primes near 7·10⁵, 10⁶: §4.4.

**E1 at squares: holds on the range, both residue classes. At NS and P: holds on the range.**

### 4.2 E1: the drift d₋(T)

At primes and NS orders T·d₋(T) is constant in T (2.26–2.84 over all τ and T; d₋ ∝ 1/T because z_T converges), and constant in n (slopes ≤ 0.01). At squares d₋(T) is smaller than at primes at every T and τ (d₋(512) = 0.0021–0.0031 against 0.0048–0.0055), and T·d₋(512) rises slowly with n (1.06 → 1.58 over n = 840 → 245 700; slope about 0.07). This rise is bounded by the inequality d₋(T) ≤ √(2W/T)‖A₋‖₂ quoted in §1.2 together with the flat ‖A₋‖₂ of §4.1: at T = 512 that bound is about 0.095, so T·d₋(512) ≤ 49 whatever n is. d₋^LP(128) at the orders ≤ 2500: 0.0128 (41²), 0.0120 (43²), 0.0213 (13³), 0.0208–0.0227 (primes 1693, 1861, 2213), at τ = 0.05, i.e. the LP upper bound is within 30% of d₋ itself and smaller at squares than at primes. Residue classes indistinguishable (the two columns agree to 2–3 digits at matched n).

**d₋ at squares: holds on the range, both residue classes (and it is implied by E1). At NS and P: holds on the range.**

### 4.3 E15: c₋(t, M, q)

- **At the note's fixed cap M = 10, t ∈ {0.2, 0.05, 0.01}: c₋ = 0 exactly at all 54 orders of the grid, in every class.** The reason is elementary: c₋ > 0 requires a bulk site with −Uᵢ > A ≈ 10, and min_i Uᵢ stays between −3.9 and −9.3 on the range. So on the tested range the M = 10 criterion is satisfied trivially, and bound (2) for θ₋/√n reduces to ν/(d₋−ℓ₋) ∈ [0.95, 1.11]. By contrast c₊ ≈ 0.48–0.85 at every square (the (U) failure the note predicts) and c₊ = 0 at every prime and NS order.
- **The only class-specific feature: squares with r ≡ 1 mod 4.** At these orders the spectrum λ of the sign has a set Z of frequencies with λ_k = −√q exactly (|Z| = 28, 36, 78, 118, 148, 198, 282, 362 at r = 41, 73, 157, 229, 281, 389, 557, 701; about (r−1)/2 or slightly more), the frequency-side form of Remark 1 of the inventory (audit item O5). Squares with r ≡ 3 mod 4 have no such frequency (and about r frequencies with λ = +√q instead of about (r−1)/2: 45, 71, 149 at r = 43, 71, 151), and NS orders have neither (consistent with Proposition A of the purity note). On Z the capped row has mean ≈ −2.7 to −3.4 (the bulk mean of U is ≈ 0), and the overall min_i Uᵢ is attained on Z at 73², 157², 557², 701² for (t, M) = (0.05, 6) and at 701² for (0.01, 10) (`research/paley-195-lcrit-squares-minus-set-*.jsonl`). At t = 0.01 the most negative entry of the whole grid is −9.33 at 701² (on Z), against −8.28 for the most negative prime and −7.92 for NS; A = 10.002. So the M = 10 criterion comes closest to switching on at Sq1 squares and through the set Z. It has not switched on at any tested order (see §4.4 for r up to about 1000). (Uncapped, the stationary row at squares is less negative: min over bulk of √n·v is −3.0 to −4.2 at squares against about −6 at primes and NS; the cap on the plus overflow is what pushes U down at squares.)
- **Smaller fixed caps (t = 0.05).** M = 6: c₋ ∈ [0.003, 0.077] at Sq1, [0, 0.043] at Sq3, [0, 0.046] at NS, [0, 0.046] at P. M = 4: [0.39, 0.55], [0, 0.49], [0.10, 0.53], [0.14, 0.49]. M = 3: [0.63, 1.12], [0.23, 0.84], [0.34, 1.41], [0.44, 0.97]. At these caps c₋ is nonzero in every class and creeps up slowly with n in every class (e.g. M = 4, primes: median 0.34 over the 17 primes with n ≤ 4·10⁴, range 0.38–0.44 over the 10 primes with n ≥ 7·10⁴); the note's criterion does not ask for c₋ → 0 at fixed M < 10, only along M_j → ∞, and on the range c₋ decreases with M at the same rate in all classes. Sq1 is at the top of the range at M = 4 and M = 6 (by roughly 0.03–0.1), which matches the Z effect above; it is not a separation in kind.

**c₋ at squares: holds on the range (exactly 0 at M = 10), both residue classes; at NS and P: holds on the range. Whether c₋(t, 10, q) stays 0 or small as q → ∞ is an extreme-value question about min U, which this range does not settle; Sq1 squares are the class nearest to the threshold.**

### 4.4 Extension to r ≈ 850–1020 (E1 norm and E15 only)

Orders: 853² (Sq1, construction A), 1009² (Sq1), 859² and 1019² (Sq3) with the archive's `square_control.square_field_sign`, and primes 727613 and 1018097. Construction A of the field module had not finished 1009² after about 10 minutes, so the archive sign was used instead. It is the same object up to a unit multiplier (§1.1); the 389² check of §3 compares the two constructions through `data/signed-drift.csv` to 15 digits. Raw rows: `research/paley-195-lcrit-raw-ext-*.jsonl`.

| order | class | n | ‖A₋‖₂ τ = 0.2 / 0.05 / 0.01 | ‖A₊‖₂ τ = 0.01 | min U at (t, M) = (0.2,10) / (0.05,10) / (0.01,10) | c₋ at M = 10 | c₋ (0.05, 6) / (0.05, 4) / (0.05, 3) | c₊ (0.05, 10) |
|---|---|---|---|---|---|---|---|---|
| 853² | Sq1 | 363 804 | 1.5863 / 1.4841 / 1.4556 | 28.76 | −6.52 / −7.29 / −8.23 | 0 | 0.040 / 0.590 / 1.113 | 0.787 |
| 1009² | Sq1 | 509 040 | 1.5868 / 1.4845 / 1.4560 | 31.28 | −7.25 / −8.01 / −8.14 | 0 | 0.048 / 0.588 / 1.099 | 0.781 |
| 859² | Sq3 | 368 940 | 1.5864 / 1.4841 / 1.4556 | 28.86 | −6.53 / −6.98 / −7.24 | 0 | 0.013 / 0.405 / 0.839 | 0.781 |
| 1019² | Sq3 | 519 180 | 1.5870 / 1.4847 / 1.4561 | 31.43 | −6.43 / −7.30 / −7.64 | 0 | 0.022 / 0.492 / 0.830 | 0.782 |
| 727613 | P | 363 806 | 1.9187 / 1.9303 / 1.9468 | 1.95 | −7.57 / −8.39 / −8.76 | 0 | 0.044 / 0.477 / 0.790 | 0 |
| 1018097 | P | 509 048 | 1.9190 / 1.9304 / 1.9468 | 1.95 | −6.80 / −7.28 / −7.50 | 0 | 0.032 / 0.465 / 0.888 | 0 |

At 853² and 1009², |Z| = 442 and 512, the mean of U on Z is −3.23 and −3.40, and min U on Z is −7.34 and −7.76 at (0.01, 10). The overall minimum is now off Z and no more negative than at the two primes. So the −9.33 at 701² looks like a fluctuation of an extreme value, not the start of a trend; this rests on two further Sq1 points. ‖A₋‖₂ continues flat (Sq1 τ = 0.05: 1.4835, 1.4835, 1.4845, 1.4841, 1.4845 at r = 389, 557, 701, 853, 1009), and so does the prime value (1.930).

## 5. What this does and does not show

- The mission's premise is that an (L)-side criterion which fails at squares, where (L) holds, is stronger than its conclusion and not field-general. **None of the three quantities shows that behaviour on the tested range.** At squares, in both residue classes of r, the minus-side quantities are as small as or smaller than at primes of the same size: ‖A₋‖₂ ≈ 1.46 against ≈ 1.93, d₋(512) ≈ 0.003 against ≈ 0.005, c₋ = 0 at M = 10 in both.
- What makes the squares different is entirely on the plus side, as recorded: ‖A₊‖₂ ~ n^{1/4}, d₊(T) not decaying, c₊ ≈ 0.8. In each framework the square control is one-sided, as inventory §6.1 states. These numbers measure that for E1, d and E15 in the minus direction, which was not done before.
- Remark 1 of the inventory (the r ≡ 1 mod 4 co-clique N² and its constant minus run) has a visible spectral trace: the set Z with λ = −√q. It does not change ‖A₋‖₂ or d₋: the A₋² mass on Z falls from 0.20 at 41² to 0.009 at 701², at τ = 0.05. It does move the extreme negative entries of the *capped* row U, so E15 at a fixed cap is the criterion whose margin is smallest at Sq1 squares. This is the one place where the two residue classes differ in the data, by a margin and not in kind.
- "Holds on the range" is a statement about up to 11–29 orders per class with n ≤ 2.5·10⁵ (5.1·10⁵ for E1 norm and E15 in §4.4). It is not an asymptotic statement. In particular:
  - bounded ‖A₋‖₂ cannot be proved from positivity, mass, support and reciprocity alone (Fejér caps P1–P3 of the inventory, field-general);
  - the passage from any of these criteria to (L) uses fixed-depth parity (H̄_T = o(1), the capped mark limit d_ε → 2). The archive states that parity for primes and, in `research/square-order-control.md`, for squares. It is not stated anywhere for non-square prime powers, and this report did not check it.
- The theta benchmarks used to check bound (2) are archive values, not recomputed. The bound is a valid upper bound at every order where a benchmark exists, which is a consistency check on the pipeline, not new evidence about θ.

## Verdict

Mission sense: **supported** = some criterion fails at squares; **refuted** = a criterion holds in all four classes on the tested range; **inconclusive** otherwise. Finite floating evidence only.

| criterion (source) | Sq1 (r ≡ 1 mod 4) | Sq3 (r ≡ 3 mod 4) | NS | P | mission verdict |
|---|---|---|---|---|---|
| E1: ‖A₋‖₂ bounded at fixed τ (`signed-drift.md`, "Two signed comparison inequalities") | holds on range (1.44–1.59, flat) | holds on range (1.43–1.59, flat) | holds on range (1.89–1.96, flat) | holds on range (1.86–1.96, flat) | **refuted** (holds in all four classes) |
| E1: d₋(T) (same section; implied by the row above) | holds on range (d₋(512) 0.0021–0.0031; T·d₋ ≤ 1.66) | holds on range (same, to 2–3 digits) | holds on range (T·d₋ 2.38–2.83) | holds on range (T·d₋ 2.26–2.84) | **refuted** (holds in all four classes) |
| E15: c₋(t, M, q) → 0 (`projected-cap-completion-108.md`, eq. (1)–(3)) | holds on range: c₋ = 0 at M = 10 (min U down to −9.33 at 701², the nearest to the threshold −10.00 of any order; −8.23 and −8.14 at 853², 1009²) | holds on range: c₋ = 0 at M = 10 | holds on range: c₋ = 0 at M = 10 | holds on range: c₋ = 0 at M = 10 | **refuted on the range**, with the caveat that it is satisfied trivially (no minus overflow), so the data test only how far min U is from −A; the order of limits (q → ∞ at fixed M) is **inconclusive** |

**Overall: not supported.** No archived (L)-side criterion fails at squares in either residue class on the tested range. The mission's "refuted" branch applies to E1 (‖A₋‖₂) and, since it is implied by it, to d₋. Per the mission's decision rule, ‖A₋(τ)‖₂ bounded at fixed τ becomes the candidate statement for a later (L)-only call. That call must state the exact hypotheses: the τ-sequence, the order of limits, and the fixed-depth parity input, which the archive has only for primes and squares. It should test larger orders first. Two points to carry over:

1. ‖A₋‖₂ is lower at squares than at primes. So holding at squares is a weak filter for this criterion, and the hard case is the primes and NS orders themselves.
2. For E15 at the fixed cap M = 10, the smallest margin on the range was at an Sq1 square (701², through the λ = −√q frequencies Z, where U averages about −3). At 853² and 1009² the margin is back at the prime level. Any larger-order test of E15 should still include r ≡ 1 mod 4 squares.

## Replay

From the repository root (`.venv/bin/python`, numpy 2.3.5, scipy 1.16.3; nothing installed; `theta.py`, `smoothing.py`, `signed_drift.py`, `square_control.py`, `research/paley-194-nsuniv-field.py` imported unmodified):

```sh
# pipeline check against data/signed-drift.csv (43^2, archive sign), about 1 s
.venv/bin/python -B research/paley-195-lcrit-compute.py 43^2 --tau 0.05 --depths 128 --square-archive --cap 0.05:10
# full grid (six parallel jobs, about 35 min wall time on 14 cores; the 5^9 job did not finish and was stopped) + extension
sh research/paley-195-lcrit-run.sh
# tables and per-class summary
.venv/bin/python -B research/paley-195-lcrit-analyze.py > research/paley-195-lcrit-tables.md
# the lambda = -sqrt(q) set Z at squares and NS orders
.venv/bin/python -B research/paley-195-lcrit-squares-minus-set.py 41 73 157 229 281 389 557 701 43 71 151 227 283 383 --M 6
.venv/bin/python -B research/paley-195-lcrit-squares-minus-set.py 13 17 29 37 41 53 --k 3 --M 6
.venv/bin/python -B research/paley-195-lcrit-squares-minus-set.py 557 701 853 1009 --tau 0.01 --M 10
```

Files: `research/paley-195-lcrit-compute.py` (quantities), `research/paley-195-lcrit-run.sh` (grid), `research/paley-195-lcrit-analyze.py` (tables), `research/paley-195-lcrit-squares-minus-set.py` (set Z), outputs `research/paley-195-lcrit-raw-*.jsonl`, `research/paley-195-lcrit-tables.md`, `research/paley-195-lcrit-summary.json`, `research/paley-195-lcrit-condensed.md`, `research/paley-195-lcrit-squares-minus-set-M6.jsonl`, `research/paley-195-lcrit-ns-minus-set-M6.jsonl`, `research/paley-195-lcrit-squares-minus-set-M10-t001.jsonl`.

## Not done

- **Rows E9 and E13** of the inventory: not computed. E9 is a construction rather than a scalar. E13, the critical-slice score S_{−,T}, needs one LP per order and depth; it is feasible at n ≤ a few thousand with `theta.optimize`-type LPs and would be the natural fourth quantity.
- **5⁹** (n = 976 562): construction A of `research/paley-194-nsuniv-field.py` had not finished after 34 min and the job was stopped. The NS class has 11 orders, the largest 73³, with no fixed-characteristic order beyond 5⁷.
- **No certification.** All quantities are float64; the stationary and capped fixed points are converged to 10⁻¹⁰ and 10⁻¹¹ but not enclosed. c₋ = 0 at M = 10 rests on min U being 0.7 or more away from −A, which is far above the residual.
- **No d₋ beyond n = 2.5·10⁵** (the extension computed E1 norm and E15 only; its squares 1009², 859², 1019² use the archive sign, not construction A), and no d₋^LP above q = 2500.
- **Parameters:** three τ and three depths for E1/d; at E15 the note's fixed cap at three t, and a cap sweep M ∈ {3, 4, 6} at t = 0.05 only. No sequence M_j → ∞ beyond 10, and no t below 0.01.
- **Not checked:** whether fixed-depth parity, needed to turn any of these criteria into (L), holds at non-square prime powers. No theory of the set Z beyond the counts observed: the "about (r−1)/2" count and its link to Remark 1 / audit item O5 are an observation, not a proof.
- The descriptive log-log slopes are least-squares fits on 8–27 points; no significance test was run and none is claimed.
