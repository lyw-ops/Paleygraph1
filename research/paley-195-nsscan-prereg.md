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
