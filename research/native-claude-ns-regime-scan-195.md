# Round 195, call ns-regime-scan: theta at non-square prime powers up to 2·10⁶

Status: research-session report (agent work by a Claude Code research session, Round 195; not reviewed, not accepted, not human-certified). Finite computation only; no asymptotic claim is made in any class of orders. The original prime-order target (ϑ(H̄)/√n → 1 for primes p ≡ 1 mod 4) is untouched by anything here.

Mission: `coordination/missions/round-195/ns-regime-scan.md` (exported from `coordination/round-194.json`, SHA-256 `0b783421…bac9`).

## 0. Pre-registration (written before any new value was computed)

This section was written and saved before any θ value at a new order (the 11 mission orders or the square controls 7⁴, 3⁸, 5⁶, 19²) was computed. At the time of writing I had seen: the 8 non-square values and the comparison primes of Round 194 (`research/paley-194-nsuniv-table.csv`), the summary statistics of the prime benchmark published in `research/native-claude-prime-fluctuation-scan-194.md` (mean −0.135, sd 0.358, quantiles, range [−0.984, 0.925] on the primary set p ≥ 101, N = 438), the audit's figures (RMS 0.49 vs 0.38, Mann–Whitney p = 0.08), and the column layout and row counts of `research/paley-194-pscan-paley.csv` (449 rows, 5 ≤ p ≤ 19993, all `highs-ipm` floating values, 369 rows with p ≥ 1000). A frozen byte copy of this section is saved as `research/paley-195-nsscan-prereg.md`; its SHA-256 and file times are quoted in §7. Nothing in §0 is edited after computation starts; later remarks go to later sections and are marked as such.

### 0.1 Objects

- q = p^k, p odd prime, q ≡ 1 (mod 4), n = (q−1)/2. H = Paley graph of F_q induced on the nonzero squares Q; θ₊ = ϑ(H̄), θ₋ = ϑ(H), θ₊θ₋ = n. Sign array s(j) = χ(1 − g^{2j}) on Z/n for a generator g of F_q^×; θ₊ is the circulant LP with support {0} ∪ {s = +1} (exactly as in `research/native-claude-ns-universality-certified-194.md` §1; `theta.optimize(sign, +1)`).
- δ = θ₊ − √n. Enclosure of δ: [L₊ − ⌈√n⌉₂₀, n/L₋ − ⌊√n⌋₂₀] with L± certified rational lower bounds and √n bounded by ⌊10²⁰√n⌋/10²⁰ and that plus 10⁻²⁰. δ_mid = midpoint of that enclosure.
- **New orders (11):** 53³, 61³, 73³, 89³, 97³, 101³, 109³, 113³, 13⁵, 17⁵, 5⁹. These are all non-square prime powers p^k ≡ 1 (mod 4), k ≥ 3, in 8·10⁴ < q ≤ 2·10⁶ (I re-check this list by enumeration and report the result).
- **Old orders (8):** 5³, 13³, 5⁵, 17³, 29³, 37³, 41³, 5⁷, with the enclosures of `research/paley-194-nsuniv-table.csv` (if this session re-certifies one of them, the intersection is used).
- **NS sample:** the 19 orders above, or those of them that end up certified.

### 0.2 Certification standard (unchanged from Round 194)

Every θ value used in a test is a rational enclosure: L± from an explicit integer row (a_0 = 10¹², symmetric, zero off the support) whose DFT is bounded below by interval arithmetic (python-flint `acb.dft`), repaired by a diagonal term m, value (Σa + m)/(10¹² + m); upper bounds n/L∓. Candidate rows come from the complementary smoothing fixed point of `smoothing.py` at τ = 10⁻⁴ (all new orders and controls); where time permits also τ = 10⁻⁵, and the table uses the intersection of all certified enclosures for an order. No dense LP above n ≈ 3·10³. If an order cannot be certified within the session it is reported as not reached, with the reason; the standard is not lowered. Every certified row is saved as integers so the bound can be re-verified without re-solving.

### 0.3 Controls (must pass before any test is evaluated)

- Squares in the same smoothing pipeline: 7⁴ (r = 49), 3⁸ (r = 81), 5⁶ (r = 125), all with r ≡ 1 (mod 4), and 19² (r = 19 ≡ 3 mod 4); also 3⁶ (r = 27 ≡ 3 mod 4) if cheap. Pass: the θ₊ enclosure contains r − 1 and the θ₋ enclosure contains (r+1)/2.
- One old non-square order re-run in this pipeline (37³; also 5⁷ if time permits). Pass: the new enclosure intersects the Round 194 enclosure.
- Field construction: the new sign arrays are built by a second implementation of construction A; at the old orders it must reproduce `paley-194-nsuniv-field.py`'s `sign_a` exactly, and at every new order an independent construction (construction B, Euler's criterion) must agree up to a unit multiplier; exact identities s(−j) = s(j), s(0) = 0, #{s=+1} = (n−2)/2, #{s=−1} = n/2, Σs = −1 must hold.
- If a control fails, no test is evaluated until the cause is found; the failure is reported.

### 0.4 Prime benchmark (cand:prime-delta-scale), read only

Read from `research/paley-194-pscan-paley.csv`, column `delta`, not recomputed. These are floating values (HiGHS IPM, accuracy ~10⁻⁸, which is negligible here).

- **P438 (primary benchmark):** all rows with p ≥ 101 (the primary set of the prime-fluctuation scan, n from 50 to 9996).
- **P120 (sensitivity benchmark):** rows with `range == gt5000` (5000 < p ≤ 20000, n > 2500).

**Matching rule.** The benchmark covers n ≤ 9996 only, while the NS sample has n up to about 10⁶. The primary tests pool over n, which assumes that the prime distribution of δ does not change between n ≈ 10⁴ and n ≈ 10⁶. The prime scan found no trend in |δ_p| (Spearman −0.03) and a weak upward drift of the signed δ_p (Spearman 0.11, p = 0.017, bin means −0.24 to −0.09), so this assumption is untested above n = 10⁴ and is stated as such. The sensitivity test S1 matches as well as the benchmark allows: NS orders with n > 2500 against P120 (primes with n > 2500).

### 0.5 Test 1: is δ over the NS sample distinguishable from the prime benchmark?

- **T1a (scale):** Mann–Whitney U, two-sided, on |δ_mid| (NS sample vs P438), `scipy.stats.mannwhitneyu(method="asymptotic", use_continuity=True)`, scipy 1.16.3.
- **T1b (offset):** the same test on δ_mid.
- Level: α = 0.025 for each (Bonferroni over the two).
- **Interval robustness.** Each test is also run with the NS values at the extremes of their enclosures: for δ, all lower ends and all upper ends; for |δ|, the minimum and the maximum of |·| over each enclosure. A test counts as *significant* only if p < 0.025 in all three versions (midpoint and both extremes), as *not significant* only if p ≥ 0.025 in all three, otherwise *mixed*.
- **S1 (sensitivity):** T1a and T1b with NS orders of n > 2500 against P120, same level and robustness rule.
- **Power (design property; computed after this section is saved, from the benchmark only).** Simulation with 10⁴ replicates, seed 1950: draw n₁ values (n₁ = number of certified NS orders) with replacement from P438 and transform them; compare with P438 by the same test at α = 0.025. Alternatives: for T1a, |δ| multiplied by s = 2 (also reported: 1.3, 1.5); for T1b, δ shifted by +0.36 ≈ one prime sd (also reported: 0.18). **Adequate** if power ≥ 0.8 at s = 2 for T1a and at shift 0.36 for T1b.
- Secondary, descriptive only (no role in the decision): RMS ratio NS/P438 with a bootstrap 95% interval (10⁴ resamples of both samples, seed 195); two-sample KS on δ_mid; number of NS orders with δ_mid outside the P438 5–95% band (binomial expectation 10%); Spearman of δ_mid and of |δ_mid| against log n over the NS sample.

### 0.6 Test 2: is there a trend in k at fixed p?

- **Data:** δ_mid at 5³, 5⁵, 5⁷, 5⁹ (four points — the 5^k series has four points and is labelled so everywhere), 13³, 13⁵ and 17³, 17⁵ (two points each).
- **Model:** δ = a_p + b·k + ε with a separate intercept a_p for each p ∈ {5, 13, 17} and a common slope b; under the null ε are independent with the prime sd σ_δ = sd(P438 δ). OLS: b̂ = Σ_p Σ_k (k − k̄_p) δ / S_xx, S_xx = Σ_p Σ_k (k − k̄_p)² (= 20 + 2 + 2 = 24 when all eight points exist). Statistic z_b = b̂ √S_xx / σ_δ. Same for |δ|: slope c, σ_|δ| = sd(P438 |δ|), z_c.
- Significant: |z| > 2.241 (two-sided α = 0.025 for each of the two slopes). Interval robustness: b̂ is linear in the data, so its extreme values over the enclosures are computed exactly (upper ends where k > k̄_p, lower ends where k < k̄_p, and conversely); same for |δ| using the min/max of |·| over each enclosure. Significant only if significant at the midpoint and at both extremes; not significant only if not significant at all three; otherwise mixed.
- Descriptive only: δ and |δ| at 5^k listed against k; Spearman over the four 5^k points (its smallest attainable two-sided p is 1/12, so it cannot reach significance and is reported as description).
- **Power (design property):** minimum detectable slope at 80% power, MDE_b = (2.241 + 0.842) σ_δ / √S_xx (with σ_δ ≈ 0.358 and S_xx = 24 this is ≈ 0.225 per unit k, i.e. ≈ 1.35 across k = 3 → 9). **Adequate** if MDE_b · 6 ≤ the full range of δ in P438 (max − min, ≈ 1.91), i.e. the test can see a drift that would carry the 5^k series across the whole prime range. This threshold was chosen knowing σ_δ and S_xx (both fixed before any new value); it makes the test adequate only for large drifts, and the verdict must quote the MDE.

### 0.7 Decision rule (mission's sense)

0. If any control of §0.3 fails: no verdict until resolved.
1. If fewer than 15 of the 19 NS orders are certified: **inconclusive**.
2. **Refuted** if T1a or T1b (primary) is significant, or z_b or z_c is significant (robust sense of §0.5, §0.6).
3. Otherwise **inconclusive** if any primary test or slope test is mixed, or T1 power is not adequate, or MDE_b is not adequate, or S1 has a significant result.
4. Otherwise **supported**: no distinguishable offset or scale at the stated power and no trend in k larger than MDE_b. A supported verdict is a statement about the detectable effect sizes only; it does not exclude a smaller offset (in particular a scale ratio of about 1.3, the audit's point estimate, is below the resolution of any test with 19 orders) and it says nothing asymptotic.

---

*Everything below §0 was written after §0 was saved (frozen copy `research/paley-195-nsscan-prereg.md`).*

## 1. What was run (added after the pre-registration)

### 1.1 Scripts (all new, `research/paley-195-nsscan-*`)

- `paley-195-nsscan-field.py` — construction A′: the same modulus choice as construction A of `research/paley-194-nsuniv-field.py` (first monic f in `itertools.product` order with f(0) ≠ 0 for which x is primitive), but tested by the order test x^{q−1} = 1, x^{(q−1)/r} ≠ 1 for all primes r | q−1 (which also certifies irreducibility: a reducible f gives fewer than q−1 units), and with the power table built by vectorised doubling. The table is then checked to be a permutation of the q−1 nonzero residues (construction A's certificate, re-done). Cross-checks: `--compare-a` runs the Round 194 construction A and requires the identical array and modulus; `--b` runs the Round 194 construction B (last irreducible modulus, Euler's criterion, no log table) unchanged and searches for the unit multiplier with a vectorised filter.
- `paley-195-nsscan-theta.py` — calls `smoothing.smoothing` (shared tool, unmodified) at the given τ, rebuilds the two candidate rows with the formula of `smoothing.certify_spectrum` (scale 10¹²), saves them as integer half rows in a witness file, and certifies each with an interval DFT (python-flint `acb.dft`, 128 bits). It also runs the shared tool's own certificate `smoothing.certify` (96 bits) on the same rows and keeps the larger lower bound (in every run so far they were equal).
- `paley-195-nsscan-verify.py` — re-verifies a witness file without re-solving: rebuilds the sign array and checks its SHA-256 against the witness, checks a₀ = 10¹² and the support, redoes the interval DFT at 160 bits, and checks that the stored lower bounds are ≤ the recomputed ones.
- `paley-195-nsscan-analysis.py` — the tests of §0.5–0.6. `--design` reads only the prime benchmark.

`theta.py` and `smoothing.py` were not modified; `research/paley-194-nsuniv-field.py` is imported read-only for the cross-checks.

### 1.2 Design quantities (benchmark only; `research/paley-195-nsscan-design.json`)

Computed after §0 was saved. (The 53³ run at τ = 10⁻⁴ had already finished in the background when the design script ran; I had not looked at its output, and the design script reads no non-square value.)

- P438: N = 438, mean −0.1352, sd σ_δ = 0.3584, RMS 0.3827, median |δ| 0.2663, sd of |δ| σ_|δ| = 0.2254, 5%/95% quantiles −0.742/0.463, range [−0.984, 0.925] (full range 1.909). P120: N = 120, mean −0.101, sd 0.368, RMS 0.380, median |δ| 0.259.
- Power of T1 (10⁴ replicates, seed 1950, α = 0.025; Monte Carlo standard error ≈ 0.004):

| n₁ | T1a ×1.3 | T1a ×1.5 | T1a ×2 | T1b +0.18 | T1b +0.36 | T1a size under null |
|---|---|---|---|---|---|---|
| 19 | 0.171 | 0.384 | **0.800** | 0.426 | **0.973** | 0.021 |
| 18 | 0.166 | 0.360 | 0.779 | 0.401 | 0.966 | 0.020 |
| 17 | 0.161 | 0.346 | 0.756 | 0.387 | 0.955 | 0.022 |
| 15 | 0.138 | 0.309 | 0.701 | 0.339 | 0.928 | 0.022 |

  So by the rule of §0.5 T1 is adequate only if all 19 orders are certified, and then exactly at the boundary (0.8000, within one Monte Carlo standard error of failing). A scale factor of 1.3 (the audit's point estimate) is detected with probability 0.17, of 1.5 with 0.38.
- T2 design: S_xx = 24, MDE_b = 0.2256 per unit of k (1.353 over k = 3 → 9), below the P438 full range 1.909, so adequate by §0.6; MDE_c (slope of |δ|) = 0.1419 per unit of k (0.851 over the span).

### 1.3 Field construction checks (`research/paley-195-nsscan-field-checks-old.jsonl`, `-new.jsonl`)

At the 8 old orders and at 19², 3⁶, 7⁴, 3⁸, 5⁶, construction A′ returns exactly the array and modulus of Round 194's construction A, and construction B agrees up to a unit multiplier (29³: u = 3645, 41³: u = 2409, 5⁷: u = 1491, the values reported in Round 194). The exact identities s(−j) = s(j), s(0) = 0, #{+1} = (n−2)/2, #{−1} = n/2, Σs = −1 hold at every order. The enumeration of non-square prime powers p^k ≡ 1 (mod 4), k ≥ 3 odd, 8·10⁴ < q ≤ 2·10⁶ returns exactly the 11 mission orders (k odd forces p ≡ 1 mod 4; 11⁵ ≡ 3 mod 4 and powers of 3 are excluded).

### 1.4 Controls (`research/paley-195-nsscan-run-controls.csv`, τ = 10⁻⁴, same pipeline)

| order | r mod 4 | n | θ₊ enclosure | θ₋ enclosure | exact | pass |
|---|---|---|---|---|---|---|
| 19² | 3 | 180 | [17.998300, 18.000091] | [9.999949, 10.000945] | 18, 10 | yes |
| 3⁶ | 3 | 364 | [25.997500, 26.000093] | [13.999949, 14.001347] | 26, 14 | yes |
| 7⁴ | 1 | 1200 | [47.995300, 48.000097] | [24.999949, 25.002448] | 48, 25 | yes |
| 3⁸ | 1 | 3280 | [79.992101, 80.000098] | [40.999949, 41.004050] | 80, 41 | yes |
| 5⁶ | 1 | 7812 | [123.987701, 124.000099] | [62.999949, 63.006250] | 124, 63 | yes |
| 37³ (old) | — | 25326 | [158.297823, 158.313654] | [159.973568, 159.989566] | R194: θ₊ ∈ [158.3049, 158.3066] | intersects |

(Decimals rounded outward; exact fractions in the CSV.) At the squares the smoothing iteration did not reach the residual tolerance within 2·10⁵ steps for 7⁴, 3⁸, 5⁶ (residual ≤ 2.1·10⁻⁸); this affects only the width, not validity. Every enclosure contains r − 1 and (r+1)/2. All controls pass, so the tests were evaluated.

## 2. Certified table

Run files: `research/paley-195-nsscan-run-<order>-tau1e-4.csv` and `-tau1e-5.csv` (one per order and τ; both τ = 10⁻⁴ and τ = 10⁻⁵ for all 11 new orders), witness files `research/paley-195-nsscan-witness-<order>-tau<τ>.npz`. For each order the table intersects all certified enclosures (the 8 old orders: `research/paley-194-nsuniv-table.csv`, exact fractions; 37³ also the control run above). Assembled by `paley-195-nsscan-analysis.py`, output `research/paley-195-nsscan-analysis.json` (exact fractions of θ₊ there).

**Labels.** θ₊, θ₋, δ and θ₊/√n columns are **certified rational enclosures** (decimals rounded outward to 4 places; δ uses ⌊10²⁰√n⌋). No floating value is used for any table entry. In every run the 128-bit interval DFT of this session and the 96-bit `smoothing.certify` of the shared tool returned the same fraction, and the repair m was 0 on both sides.

| q | n | k | θ₊ | θ₋ | δ = θ₊ − √n | θ₊/√n | source |
|---|---|---|---|---|---|---|---|
| 5³ | 62 | 3 | [7.5699, 7.5700] | [8.1902, 8.1903] | [−0.3041, −0.3040] | [0.9613, 0.9614] | R194 LP |
| 13³ | 1098 | 3 | [33.2643, 33.2644] | [33.0083, 33.0084] | [0.1282, 0.1283] | [1.0038, 1.0039] | R194 LP |
| 5⁵ | 1562 | 5 | [40.0595, 40.0596] | [38.9919, 38.9920] | [0.5374, 0.5375] | [1.0135, 1.0136] | R194 LP |
| 17³ | 2456 | 3 | [49.8890, 49.8891] | [49.2292, 49.2293] | [0.3309, 0.3310] | [1.0066, 1.0067] | R194 LP |
| 29³ | 12194 | 3 | [111.0258, 111.0259] | [109.8302, 109.8303] | [0.5994, 0.5995] | [1.0054, 1.0055] | R194 LP |
| 37³ | 25326 | 3 | [158.3049, 158.3066] | [159.9807, 159.9824] | [−0.8366, −0.8349] | [0.9947, 0.9948] | R194 smooth ∩ R195 |
| 41³ | 34460 | 3 | [185.3758, 185.3778] | [185.8907, 185.8926] | [−0.2582, −0.2563] | [0.9986, 0.9987] | R194 smooth |
| 5⁷ | 39062 | 7 | [197.0732, 197.0753] | [198.2085, 198.2106] | [−0.5679, −0.5658] | [0.9971, 0.9972] | R194 smooth |
| 53³ | 74438 | 3 | [272.3102, 272.3130] | [273.3546, 273.3574] | [−0.5231, −0.5203] | [0.9980, 0.9981] | R195 τ=10⁻⁴,10⁻⁵ |
| 61³ | 113490 | 3 | [337.5670, 337.5704] | [336.1965, 336.2000] | [0.6842, 0.6877] | [1.0020, 1.0021] | R195 |
| 13⁵ | 185646 | 5 | [430.6449, 430.6493] | [431.0839, 431.0883] | [−0.2216, −0.2172] | [0.9994, 0.9995] | R195 |
| 73³ | 194508 | 3 | [442.2407, 442.2453] | [439.8193, 439.8238] | [1.2101, 1.2146] | [1.0027, 1.0028] | R195 |
| 89³ | 352484 | 3 | [594.7564, 594.7624] | [592.6467, 592.6527] | [1.0528, 1.0588] | [1.0017, 1.0018] | R195 |
| 97³ | 456336 | 3 | [675.1359, 675.1428] | [675.9104, 675.9172] | [−0.3905, −0.3837] | [0.9994, 0.9995] | R195 |
| 101³ | 515150 | 3 | [717.5984, 717.6057] | [717.8733, 717.8806] | [−0.1411, −0.1338] | [0.9998, 0.9999] | R195 |
| 109³ | 647514 | 3 | [804.0566, 804.0648] | [805.3008, 805.3089] | [−0.6259, −0.6178] | [0.9992, 0.9993] | R195 |
| 17⁵ | 709928 | 5 | [841.6036, 841.6121] | [843.5335, 843.5421] | [−0.9687, −0.9602] | [0.9988, 0.9989] | R195 |
| 113³ | 721448 | 3 | [849.2768, 849.2854] | [849.4765, 849.4851] | [−0.1041, −0.0955] | [0.9998, 0.9999] | R195 |
| 5⁹ | 976562 | 9 | [989.7787, 989.7887] | [986.6369, 986.6468] | [1.5672, 1.5772] | [1.0015, 1.0016] | R195 |

All 19 orders are certified. Enclosure widths of δ at the new orders: 0.0027 (53³) to 0.0099 (5⁹), from the τ = 10⁻⁵ runs (the τ = 10⁻⁴ enclosures contain them and are about ten times wider). Round 194's θ₋ values for the old orders are in its table.

Three new values lie above the largest δ in the prime benchmark P438 (0.925): 73³ (1.21), 89³ (1.06) and 5⁹ (1.57). 17⁵ (−0.96) lies inside the benchmark range (minimum −0.984). Every ratio is in [0.9613, 1.0136]; at the 11 new orders it is in [0.9980, 1.0028]. These are finite values and say nothing about a limit.

## 3. Test results (pre-registered tests of §0.5–0.6; `research/paley-195-nsscan-analysis.json`)

Count: 19 of 19 orders certified, so step 1 of the rule does not apply and T1 is at the boundary of adequacy (power 0.800 at scale ×2, §1.2).

**Test 1** (NS n₁ = 19 against P438 n₂ = 438; Mann–Whitney two-sided, α = 0.025; p-values at midpoint / NS lower ends or min|·| / NS upper ends or max|·|):

| test | p (mid) | p (extreme 1) | p (extreme 2) | class |
|---|---|---|---|---|
| T1a, scale, on \|δ\| | 0.00136 | 0.00153 | 0.00127 | **significant** |
| T1b, offset, on δ | 0.503 | 0.512 | 0.486 | not significant |
| S1 T1a (n > 2500: 15 NS vs P120) | 0.00117 | 0.00136 | 0.00099 | **significant** |
| S1 T1b | 0.815 | 0.793 | 0.836 | not significant |

**Test 2** (common slope in k with separate intercepts for p = 5, 13, 17; 8 points, S_xx = 24; z with σ from P438; |z| > 2.241):

| quantity | slope per unit k (mid; min, max over enclosures) | z (mid; min, max) | MDE (80%) | class |
|---|---|---|---|---|
| δ | 0.120 (0.119, 0.121) | 1.64 (1.63, 1.65) | 0.226 | not significant |
| \|δ\| | 0.190 (0.189, 0.191) | 4.13 (4.11, 4.15) | 0.142 | **significant** |

The data behind test 2 (δ midpoints): p = 5: k = 3, 5, 7, 9 → −0.304, +0.537, −0.567, +1.572 (**four points**); p = 13: k = 3, 5 → +0.128, −0.219; p = 17: k = 3, 5 → +0.331, −0.964. |δ| increases with k in all three series. The |δ| slope is carried mostly by 5⁹ and 17⁵; δ itself alternates in sign at p = 5, so the signed slope is not significant. Spearman over the four 5^k points (descriptive; smallest attainable p is 1/12): ρ = 0.4 for δ, ρ = 1.0 for |δ| (p = 0 as reported by scipy for n = 4, which is not a valid significance level and is not used).

**Descriptive (no role in the decision).** NS: mean δ +0.064, sd 0.716, RMS 0.699, median |δ| 0.537, range [−0.964, +1.572]. P438: mean −0.135, RMS 0.383, median |δ| 0.266. RMS ratio 1.83, bootstrap 95% interval [1.28, 2.34]. KS on δ: D = 0.28, p = 0.091. 8 of 19 NS values lie outside the P438 5–95% band [−0.742, 0.463] (expected 1.9; binomial p = 0.0003). Spearman over the 19 orders against log n: δ: ρ = −0.002 (p = 0.99); |δ|: ρ = 0.28 (p = 0.25).

## 4. Interpretation (added after the results; not part of the pre-registered rule)

The pre-registered rule gives **refuted**: the scale test T1a is significant at every interval extreme, and so is the slope of |δ| in k. The signed offset (T1b) and the signed slope are not significant. So the finding is a larger **spread** of δ at non-square orders, not a shift. It is not specific to fixed characteristic, and it may be a large-n effect that the benchmark cannot test:

1. **The excess is in the k = 3 class too.** Post hoc split at n = 4·10⁴: the 8 orders with n ≤ 4·10⁴ have RMS 0.49 (the Round 194 figure); the 11 with n > 4·10⁴ have RMS 0.82. The 8 of those that are cubes (p = 53, …, 113, i.e. the class {k odd fixed, p → ∞}) have RMS 0.70 by themselves, with 73³ and 89³ above the prime maximum. Restricting to k = 3 therefore does not remove the effect.
2. **The k-trend is confounded with n.** At fixed p a larger k means a larger n (5³ has n = 62, 5⁹ has n ≈ 10⁶). Among the 14 cube orders, |δ| shows no trend in n (Spearman 0.07, p = 0.81, post hoc). At comparable n, 17⁵ (|δ| = 0.96) and 5⁹ (1.57) are larger than the nearby cubes 109³ (0.62) and 113³ (0.10), but 73³ (1.21) shows that cubes reach this size too. Two points at k ≥ 5 above n = 7·10⁵ cannot separate a k-effect from scatter.
3. **The benchmark stops at n = 9996.** 15 of the 19 NS orders have n > 9996, the 11 new ones n ≥ 74438. The matching assumption of §0.4 (the prime distribution of δ does not change from n ≈ 10⁴ to 10⁶) is untested. The prime scan found no |δ| trend up to n ≈ 10⁴. Round 194's 28 ad hoc comparison primes at n ≤ 39170 had |δ| ≤ 0.91, RMS 0.39. Nothing is known for primes at n ≈ 10⁵–10⁶. The mission forbade recomputing primes as the benchmark, and I did not.

So "distinguishable from the P438 prime distribution" is established for this sample. "Fixed characteristic drifts away from primes" is not separated from two alternatives: (a) non-square prime powers in general (including k = 3) fluctuate more than primes, or (b) δ fluctuates more at n ≈ 10⁵–10⁶ for primes as well. The mission's refuted consequence ("restrict the working class to k odd fixed and p → ∞") is not supported by the data as a remedy, since the k = 3 orders at large n show the same spread.

The size of the effect matters for the target: |δ| ≤ 1.62 everywhere, against √n ≈ 270–990 at the new orders. θ₊/√n stays within 0.3% of 1 at every new order. Whatever the spread is, these values give no sign of order-√n behaviour at any non-square order; squares of comparable n would have δ ≈ (√2 − 1)√n ≈ 110–410.

## 5. Can the pre-registration order be verified?

What can be checked:

- §0 of this report is byte-identical to `research/paley-195-nsscan-prereg.md` (checked by script before the final save). The frozen copy is the first file of this call.
- macOS file birth times (APFS, local clock UTC+8, 2026-11-24): `paley-195-nsscan-prereg.md` 21:04:35. Later files: `paley-195-nsscan-field.py` 21:05:33, the field-check outputs 21:05:45, `paley-195-nsscan-theta.py` 21:06:24, the first witness (19², a pipeline test) 21:06:34, `run-53_3-tau1e-4.csv` (the first new mission order) 21:06:45, `run-controls.csv` 21:07:25, `paley-195-nsscan-analysis.py` 21:08:19, `design.json` 21:08:22. The report file itself was created at 21:04:31 with §0 as its only content.
- The design file (power, MDE) was computed from the benchmark alone; its script reads no non-square value in `--design` mode.

What cannot be checked: nothing is committed and no external timestamp exists. File times are set by the local clock and could have been altered, and a reader has to trust them and this account. The 8 old non-square values and the benchmark summary statistics were known before §0 was written (§0 says so). The choice of the T2 adequacy threshold was made with σ_δ and S_xx known, and §0.6 says so. After the results were in, one pre-registered element turned out to be unhelpful: the matching rule of §0.4 pools over n while the benchmark stops at n = 9996. That is discussed in §4 and not repaired after the fact.

## 6. Replay

Repository root, project interpreter, no network; this machine has 14 cores, each run is single-threaded. Dependencies: `smoothing.py` (`smoothing`, `certify`, unmodified), `research/paley-194-nsuniv-field.py` (cross-checks only, unmodified), numpy 2.3.5, scipy 1.16.3, python-flint 0.9.0. Floating iterates (and therefore the certified fractions) may differ on another numpy/FFT build; any such replay gives equally valid but possibly different enclosures. The saved witnesses make that irrelevant for checking: the verifier re-proves the saved bounds from the saved integer rows.

Re-verify every saved bracket without re-solving (rebuilds the sign arrays; about 10 min for the orders up to 113³, plus about 45 min for 5⁹, which is dominated by the search for its modulus):

```bash
.venv/bin/python -B research/paley-195-nsscan-verify.py research/paley-195-nsscan-witness-*.npz
```

Outputs of my verification runs: `research/paley-195-nsscan-verify-batch1.jsonl` (controls, 37³, 53³, 61³ at τ = 10⁻⁴), `-batch2.jsonl` (10 new orders at τ = 10⁻⁴, five at τ = 10⁻⁵), `-batch3.jsonl` (five at τ = 10⁻⁵), `-batch4.jsonl` (5⁹ at τ = 10⁻⁴), `-batch5.jsonl` (5⁹ at τ = 10⁻⁵). Every line has `"pass": true` and the recomputed 160-bit fractions equal the stored ones.

Field checks (about 4.5 min and 54 min; 5⁹'s modulus is found after scanning the 5⁸ candidates with constant term 1):

```bash
.venv/bin/python -B research/paley-195-nsscan-field.py --compare-a --b 5^3 13^3 5^5 17^3 29^3 37^3 41^3 5^7 19^2 3^6 7^4 3^8 5^6 > research/paley-195-nsscan-field-checks-old.jsonl
```

```bash
.venv/bin/python -B research/paley-195-nsscan-field.py --b 53^3 61^3 13^5 73^3 89^3 97^3 101^3 109^3 17^5 113^3 5^9 > research/paley-195-nsscan-field-checks-new.jsonl
```

Controls (about 1 min):

```bash
.venv/bin/python -B research/paley-195-nsscan-theta.py --header 19^2 3^6 7^4 3^8 5^6 37^3 --tau 1e-4 > research/paley-195-nsscan-run-controls.csv
```

Each new order, each τ (one process each; e.g. 53³ at τ = 10⁻⁴: 38 s; 17⁵ at τ = 10⁻⁵: about 25 min; 5⁹ at τ = 10⁻⁴: 57 min, of which 46 min building the sign array; 5⁹ at τ = 10⁻⁵: 64 min, 17006 smoothing steps):

```bash
for o in 53^3 61^3 13^5 73^3 89^3 97^3 101^3 109^3 17^5 113^3 5^9; do for t in 1e-4 1e-5; do .venv/bin/python -B research/paley-195-nsscan-theta.py --header $o --tau $t > research/paley-195-nsscan-run-${o/^/_}-tau$t.csv; done; done
```

Tests:

```bash
.venv/bin/python -B research/paley-195-nsscan-analysis.py --design > research/paley-195-nsscan-design.json
```

```bash
.venv/bin/python -B research/paley-195-nsscan-analysis.py research/paley-195-nsscan-run-controls.csv research/paley-195-nsscan-run-*-tau1e-4.csv research/paley-195-nsscan-run-*-tau1e-5.csv > research/paley-195-nsscan-analysis.json
```

(The design simulation takes about 1 min. The analysis reads the Round 194 table and `research/paley-194-pscan-paley.csv` directly.)

Witness files: 2 per order and τ (half rows, int64, `np.savez_compressed`), 28 MB in total; each also stores the SHA-256 of its sign array, n, p, k, τ and the stored lower bounds.

## 7. Files and hashes

All files written by this call are `research/native-claude-ns-regime-scan-195.md` and `research/paley-195-nsscan-*`. Nothing else was modified and nothing was committed. SHA-256 of the frozen pre-registration `research/paley-195-nsscan-prereg.md`: `2f1828b0b138168154821e763f98d5b35048eedd954ccec6fa99ecfc0ebd1c3a`. Mission sources read: the files listed in the mission, `AGENTS.md`, `docs/WORKFLOW.md`, `coordination/checkpoints/round-194.md`, the roadmap corrections and the C1 section of `research/native-claude-audit-194.md`. The two corrections the audit asked of Round 194's C1 are addressed here: witness rows are saved, and no comparison primes were selected (the benchmark is the full pre-defined P438 / P120).
All 12 source hashes listed in the mission, and the coordinator record `coordination/round-194.json` (`0b783421…`), matched on 2026-11-24 when this report was finished. `theta.py` (`95acc41d…`) and `smoothing.py` (`39c7a64f…`) are unmodified.

## Not done

- **No prime benchmark at n > 9996.** This is the main open point (§4.3). Without primes at n ≈ 10⁵–10⁶ the data cannot say whether the excess spread is a non-square effect or a large-n effect. The mission forbade recomputing primes as the benchmark, so I computed none, not even descriptively.
- **No dense LP at the new orders** (n ≥ 74438; mission scope). Every new value is a smoothing bracket. Widths of δ are 0.0027–0.0099 at τ = 10⁻⁵.
- **No independent sign-array construction sharing no code with Round 194.** Construction A′ is new code, but it follows construction A's recipe and was checked to equal it exactly where A runs (old orders, up to 5⁷). At the new orders the independent check is Round 194's construction B (Euler's criterion) via the unit multiplier. Both constructions, and the reduction to the circulant LP, are trusted as in Round 194; nothing was formally verified. python-flint/Arb and the identity θ₊θ₋ = n (Lovász) are trusted.
- The T1 power is exactly at the pre-registered boundary (0.800, Monte Carlo standard error 0.004). Since T1a came out significant, adequacy does not enter the verdict.
- **Post hoc analyses (§4) are not tests.** The n-split at 4·10⁴, the cube-only Spearman and the comparison of 17⁵ and 5⁹ with nearby cubes were chosen after seeing the data.
- No k ≥ 11, no q > 2·10⁶, no q ≡ 3 (mod 4), no further square controls (19², 3⁶, 7⁴, 3⁸, 5⁶ only). The 5^k series has four points.
- The near-coincidence 41³ / 68917 of Round 194 and the pure Gauss sum at 37³ were not revisited. Orders p³ with p ≡ 9, 11 (mod 14) (pure Gauss sums of order 14 exist there according to the Round 194 literature note; among the new orders: 53³, 109³) show nothing special: δ = −0.52 and −0.62.

## Verdict

**Refuted, in the mission's sense, by the pre-registered rule, as finite evidence only. The refutation concerns the spread of δ, not its location. It is not shown to be specific to fixed characteristic: the k = 3 orders at large n show the same spread, and the prime benchmark does not reach these n.**

Numbers behind it (all 19 non-square orders certified as rational enclosures; all controls pass):

- **T1a (scale):** Mann–Whitney on |δ|, 19 non-square orders vs 438 primes (P438): p = 0.0014 (0.0015 and 0.0013 at the interval extremes), below 0.025, so **significant**. The sensitivity test S1 (15 orders with n > 2500 vs the 120 primes with p > 5000) gives p = 0.0012, also significant. RMS of δ: 0.70 vs 0.38, ratio 1.83 (bootstrap 95% interval [1.28, 2.34]); median |δ| 0.54 vs 0.27; 8 of 19 orders lie outside the prime 5–95% band.
- **T1b (offset):** Mann–Whitney on δ: p = 0.50, not significant. Mean δ +0.06 vs −0.14.
- **Trend in k** (p = 5: k = 3, 5, 7, 9, four points; p = 13, 17: k = 3, 5): the slope of δ is 0.120 per unit k, z = 1.64, not significant (MDE 0.226). The slope of |δ| is 0.190 per unit k, z = 4.13 (4.11 to 4.15 over the enclosures), **significant**. |δ| at 5^k: 0.30, 0.54, 0.57, 1.57; at 13^k: 0.13, 0.22; at 17^k: 0.33, 0.96.
- Largest values: δ(5⁹) ∈ [1.5672, 1.5772], δ(73³) ∈ [1.2101, 1.2146], δ(89³) ∈ [1.0528, 1.0588], all above the largest of the 438 benchmark primes (0.925). δ(17⁵) ∈ [−0.9687, −0.9602].
- On the scale of the target: |δ| ≤ 1.58 and θ₊/√n ∈ [0.9980, 1.0028] at all 11 new orders (n from 74438 to 976562, √n from 273 to 988). At squares of these sizes δ would be 110 to 410.

**What this decides, and what it does not.** By the mission's rule the outcome is "refuted": fixed characteristic should not stay in the descriptive hypothesis as "distributed like primes", and 5^k should be treated as a control, not as evidence. But the mission's refuted consequence, "restrict the working class to k odd fixed and p → ∞", is not supported by these data as a remedy. The 8 cube orders with n > 4·10⁴ (p = 53 … 113, exactly that class) have RMS 0.70, and two of them are above the prime maximum. The k-trend in |δ| is confounded with n. The benchmark covers n ≤ 9996, while 15 of the 19 orders lie above it. The data separate the non-square sample from the P438 primes; they do not separate fixed characteristic from {k = 3, p → ∞}, nor non-square prime powers from primes at matched n ≈ 10⁵–10⁶. The test that would decide this is a prime benchmark at n ≈ 10⁵–10⁶ (certified smoothing brackets at primes matched in n to the 11 new orders, with a selection rule fixed in advance). Its outcomes: if primes there show RMS ≈ 0.4, the excess is a non-square effect in every class tested, including k = 3; if they show RMS ≈ 0.7–0.8, it is a large-n effect common to primes, and the non-square/prime comparison returns to "same distribution". Either way the result is finite evidence; nothing here bears on whether θ₊/√n → 1 in any class, and the prime-order target is open.
