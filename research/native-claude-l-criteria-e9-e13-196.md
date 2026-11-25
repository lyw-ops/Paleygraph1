# Round 196 — inventory rows E9 and E13 on the (L) side (call `l-criteria-e9-e13`)

- **Status:** draft research report by a Claude Opus 5.5 research session (agent work, not reviewed, not human-accepted). Computation only; every computed number is a **floating-point diagnostic** (numpy float64 FFT, scipy 1.16.3 / HiGHS LP in float64, no outward rounding) unless it is a quoted θ benchmark. Finite evidence. No new criterion, no proof, no asymptotic claim.
- **Mission:** `coordination/missions/round-196/l-criteria-e9-e13.md` (coordinator record `coordination/round-195.json`, SHA-256 ed7bb377…).
- **Open target, unchanged:** for primes p ≡ 1 mod 4, θ₊/√n → 1, θ₊ = ϑ(H̄), θ₋ = ϑ(H), θ₊θ₋ = n. (L) is θ₋ ≤ (1+o(1))√n, equivalently θ₊ ≥ (1−o(1))√n. At squares q = r²: θ₊ = r−1, θ₋ = (r+1)/2, so (L) holds there with room (θ₋/√n → 1/√2).
- **Question (mission):** evaluate inventory rows E9 and E13 for the (L) side, with the notes' definitions, in four classes of orders; does either fail at squares, where (L) holds?

## 1. Definitions (quoted) and what is computed

Common objects (both notes use them): n = (q−1)/2; the real circulant multiplier K on ℤ/n whose Fourier multiplier is the sign s(j) = χ_q(1 − g^{2j}) (g a generator of F_q^×), s(0) = 0, s(j) = ±1 otherwise, so K² = I − J (J = averaging onto constants) and K𝟏 = 0; weights w₀ = 1, wᵢ = τ/n, W = 1 + (n−1)τ/n; the **zero-start undamped Picard path** v^{(0)} = 0, φ_t = √((v^{(t)})² + 4w), v^{(t+1)} = Kφ_t. V_σ is the span of the cosines at the frequencies j with s(j) = σ; R𝟏 + V_σ is the sector of the σ theta LP.

**Adaptation to F_q.** None of substance, as in Round 195 (§1.1 of `research/native-claude-l-criteria-field-test-195.md`, audit item 2.1): every object above uses only the sign array s, and for each q ≡ 1 mod 4 the identities K² = I − J, K𝟏 = 0, evenness of s, and the Fourier description of the theta LP (θ_σ = max mark of a nonnegative even mean-one row in 𝟏 + V_σ, `research/fourier.md` convention, θ₊θ₋ = n) hold verbatim. Signs: primes `theta.paley_sign`, squares `square_control.square_field_sign`, non-square prime powers `research/paley-194-nsuniv-field.py` construction A (all imported, none modified). Different generators give the same objects up to a unit multiplier of ℤ/n (checked in Round 195 and its audit). What is prime-specific in the notes is the passage to (L) through the shared input, not the quantities.

### 1.1 E9 — `research/averaged-mark-35.md`

**§1, eq. (1) (quoted):** "If p∈1+V₊ and q∈1+V₋ are real, nonnegative, even rows of mean one, then p₀ ≤ θ₊, q₀ ≤ θ₋, p₀/√n ≤ θ₊/√n ≤ √n/q₀. The upper bound assumes q₀ > 0."

**Which row is the (L) side.** θ₋ = n/θ₊ ≤ n/p₀: the (L) half comes from the **plus** row p (a lower bound on θ₊); the minus row q gives θ₊ ≤ n/q₀, the (U) half. This is how the inventory reads E9 (`research/native-claude-obstruction-inventory-lu-194.md` §6.1, row "Averaged completion (W13, E9)": the (U)-side object is the "prescribed minus mark", the (L)-side object is "the plus row", "nothing recorded against" it; §6.4: "a positive plus completion with mark ≥ (1−o(1))√n (E9)"). So "E9 for the minus sign", i.e. for θ₋ = ϑ(H), means the plus row of the note. The minus row is computed as the (U)-side control, where §5 of the note already proves failure at squares.

**Reading 1 — §1 literally.** "There is a feasible plus row with p₀ ≥ (1−o(1))√n" is *equivalent* to θ₊ ≥ (1−o(1))√n, i.e. to (L), because θ₊ is by definition the maximum of p₀ over such rows. As a criterion it is a restatement of (L); it cannot fail where (L) holds and no computation can test it. **Vacuous as a test** (mission sense: inconclusive). Nothing is computed for it.

**Reading 2 — the note's prescribed proposals (§3–§4), which is what gives §1 content.** §3, eq. (4) (quoted): "For P_σ = (I−J+σK)/2, define raw positive rows A_{σ,t} = (φ_t+σv^{(t)})/2 and projected averages X_{σ,T} = M_T𝟏 + (1/T)Σ_{t=1}^T P_σA_{σ,t}, z_{σ,T} = X_{σ,T}/M_T ∈ 1+V_σ", with μ_t = (1/2n)Σᵢφ_t(i) and M_T = T⁻¹Σ_{t=1}^T μ_t (§2). §4 (quoted): "Suppose an operation makes both z_{σ,T} nonnegative while preserving means, sectors and marked coordinates … Equations (1), (3), and p₀ = X_{+,T}(0)/M_T, q₀ = X_{−,T}(0)/M_T give X_{+,T}(0)/√B_{n,T} ≤ θ₊/√n ≤ √B_{n,T}/X_{−,T}(0)" (eq. (9)), with B_{n,T} = W + (1−√c)²(1−1/n)/T, c = τ/n (eq. (3)); and (10): "If completion exists for all sufficiently large primes at fixed τ,T, (7) yields (1+τ+1/T)^{−1/2} ≤ liminf θ₊/√n ≤ limsup θ₊/√n ≤ (1+τ+1/T)^{1/2}." For the (L) half alone only the plus completion and the left inequality of (9) are needed.

*The computable per-order quantity.* A nonnegative, even, mean-one row in 1+V₊ with mark exactly m exists **iff 1 ≤ m ≤ θ₊** (necessity: eq. (1); sufficiency: mix an even optimal plus row, mark θ₊, with the uniform row 𝟏, mark 1 — this is the same mixing argument the note uses in §5 and `critical-shell-44.md` uses for its slice). An operation "preserving means, sectors and marked coordinates" may output any such row, so the prescribed plus completion exists iff **z_{+,T}(0) ≤ θ₊** (z ≥ 1 holds at every computed row). §5 of the note applies exactly this test to the minus row ("q₀ = 267.604… > 195 = θ₋ … No operation preserving mean one, the minus sector, and that mark can make the row nonnegative"). So the (L)-side E9 test at an order and (τ, T) is
  **pass ⇔ z_{+,T}(0)/θ₊ ≤ 1, fail ⇔ z_{+,T}(0)/θ₊ > 1,**
and the (U)-side control is z_{−,T}(0)/θ₋. The criterion (10) asks for "pass" at all sufficiently large orders at fixed (τ, T), field first, then τ ↓ 0, T → ∞.

**Where `cand:fixed-depth-marked-cancellation` enters E9.** Only in the step (9) → (10): §3 (quoted) "For fixed τ,T, inherited fixed-depth marked cancellation gives v^{(t)}_0 → 0 through eligible primes and square orders. Since μ_t = O_{τ,T}(n^{−1/2}), it follows that X_{+,T}(0) → 1, X_{−,T}(0) → 1 (7)"; for growing T_n the note uses (8), T_n⁻¹Σ_{t=0}^{T_n+1}|v^{(t)}_0|² → 0. Eq. (9) itself is exact at each order with the actual X_{+,T}(0) and needs no input; the completion test z_{+,T}(0) ≤ θ₊ needs no input either. I record v^{(T)}_0 and the eq. (8) average as descriptive columns and draw no conclusion about the input's status (examined by the call `l2-criterion-necessity`).

### 1.2 E13 — `research/critical-shell-44.md`

**Definitions (quoted from the first section):** "A_σ = max_{μ≥0, μ∈ℝ𝟏+V_σ, Σᵢμᵢ=1} √n μ₀ be the ordinary theta optimum divided by √n for sign σ. The critical slice imposes √n μ₀ = a, and its upper score is S_{σ,T} = max_{μ in the critical slice} σ⟨μ, Y_T⟩", with "W = 1+(1−1/n)τ, a = √W, a₀ = n^{−1/2}", "Y_T = √n v_T" on "the actual zero-start undamped Picard path", "B_T = Σ_{j<T}(2−b_j), F_T = 2Σ_{j<T}(a−g_j) ≥ 0, C = a−a₀ > 0", b_j = √(4+v_j(0)²) − √(4τ/n+v_j(0)²). "**The slice is nonempty exactly when A_σ ≥ a**." Bound (3): with D = U + aB_T for a certified upper score U, "Whenever D < 2CT, A_σ ≤ a + C(D−F_T)/(2CT−D)". "An empty slice gives A_σ < a directly."

**Criterion (section "Sufficient prime estimate", quoted):** "suppose along the primes with a nonempty slice we can choose an increasing depth in the window and show S_{σ,T} ≤ o(T) for both signs. Then (3) gives limsup A_σ ≤ √(1+τ)." For (L) the sign is σ = −, since A₋ = θ₋/√n. (In the checker, σ = +1 is the sign whose square optimum is the subfield row of mark r−1 = θ₊; my mark LP reproduces A₋ = (r+1)/(2√n) at squares, §3.)

**LP (note's section "Verifying the true slice LP", quoted):** "The even mean-one row nμ is therefore 1+Σ_{j:s_j=σ} c_j cos(2πij/n) … Setting Σ_j c_j = √(nW)−1 enforces the exact critical root. The score is linear in the coefficients and nonnegativity is tested at every coordinate." I solve exactly this primal LP in float64 (HiGHS), with the nonnegativity constraints at i = 0 … n/2 (rows i and n−i coincide for an even row), no Arb enclosure, no dual certificate. Emptiness is decided as the archive's checker does it, by comparing the maximum mark with a (here by the same even-row LP without the mark constraint — a consistency computation, not a θ benchmark; §3 compares it with the benchmarks); at the squares the slice LP is also solved directly.

**Where `cand:fixed-depth-marked-cancellation` enters E13.** Only through the correction aB_T in (3): the note needs B_T/T → 0 ("In the round-38 marked window, B_T/T = o(1) uniformly over 0 < τ ≤ 1. Indeed 0 ≤ 2−b_j ≤ |v_j(0)| + 2√(τ/n)" and "fixed-depth marked cancellation suffices for B_T/T → 0 in that order"). The row's own quantity is S_{−,T} (and S_{−,T}/T); aB_T is reported alongside as computed, without conclusion about the input.

**Exact consequence at squares (from the quoted definitions and the exact square value; no computation).** At q = r², A₋ = θ₋/√n = ((r+1)/2)/√((r²−1)/2) = √((r+1)/(2(r−1))) ≤ 1 (equality only at r = 3), while a = √(1+(1−1/n)τ) > 1 for every τ > 0. By the note's own statement the **minus critical slice is empty at every square, for every τ > 0 and every T**, S_{−,T} is a maximum over the empty set, and the criterion's conclusion A₋ < a holds "directly". The E13 (L)-side test **cannot fail at any square**: it is vacuous there (mission sense: inconclusive). This does not depend on the residue class of r.

## 2. Orders, benchmarks and parameters

Fixed before computing.

| class | orders q (n) | θ benchmark (range of the file) |
|---|---|---|
| Sq1: r ≡ 1 mod 4 | 5², 13², 17², 29², 37², 41², 53², 61² (n 12 – 1860) | exact: θ₊ = r−1, θ₋ = (r+1)/2 |
| Sq3: r ≡ 3 mod 4 | 7², 11², 19², 23², 31², 43², 47², 59², 67² (n 24 – 2244) | exact |
| NS: non-square prime powers | 5³, 13³, 5⁵, 17³ (n 62, 1098, 1562, 2456) | `research/paley-194-nsuniv-table.csv`, certified enclosures (all four orders are rows of the file) |
| P: matched primes | **Rule 1:** for each Sq1, Sq3, NS order q (all < 5000), the least prime p ≡ 1 mod 4 with p > q: 29, 173, 293, 853, 1373, 1693, 2833, 3733 (Sq1); 53, 137, 373, 541, 977, 1861, 2213, 3517, 4493 (Sq3); 137, 2213, 3137, 4933 (NS); 19 distinct primes, n 14 – 2466 | `research/paley-194-pscan-paley.csv`, rows "le5000" only (floating; every prime p ≡ 1 mod 4 up to 5000; all 19 primes are inside) |
| Pc: certified primes | **Rule 2:** the 20 primes of `data/theta-certified.csv` (5 … 1997; 29 also in rule 1) | `data/theta-certified.csv` rational brackets (p ≤ 1997) |
| E9 extension (no LP) | Sq1: 73², 97², 157², 229², 389², 701²; Sq3: 71², 79², 103², 151², 227², 383², 691²; NS: 29³, 37³, 41³, 5⁷ (n up to 245 700) | exact; nsuniv table. No primes: no benchmark file covers matched primes above 5000 within its stated range |

Parameters: τ ∈ {1/4, 1/20, 1/100, 1/1000}. E9 depths T ∈ {4, 16, 48, 64, 256, 1024, 4096} and the single-time row at t = 48. E13 depths T ∈ {7, 16, 32, 64, 128, 256}, both signs (σ = + as the (U)-side control). No benchmark is used outside its file's range; no θ is recomputed as a benchmark.

## 3. Pipeline checks (archived values reproduced)

**E13** (`research/critical-shell-44-checks.jsonl`, Arb enclosures; mine are float64 LP optima on the same orbit):

| order, floor, sign, T | archive score enclosure | this pipeline | archive aB_T ("R") | this pipeline |
|---|---|---|---|---|
| 101, 1/4, −, 7 | [2.08838104516 ± 7.8e-12] | 2.08838104516504 | 1.58114589668… | 1.5811458966824938 |
| 101, 1/4, −, 16 / 32 / 64 | 2.11328412263 / 2.11475067945 / 2.11464909177 | 2.11328412263 / 2.11475067946 / 2.11464909177 | 3.90061789858… / 8.04514… / 16.33614… | 3.9006178985871 / 8.0451429595 / 16.336140597 |
| 101, 1/20, −, 7 / 16 / 32 / 64 | 2.07722476826 / 2.15354872693 / 2.14471395082 / 2.14170932661 | 2.07722476827 / 2.15354872693 / 2.14471395082 / 2.14170932661 | …, 14.24323954 at T = 64 | 14.243239545 |
| 401, 1/100, −, 7 / 64 | [2.4031106485 ± 8.3e-11] / [2.611676 ± 7.3e-7] | 2.40311064851 / 2.61167570429 | 0.224884833 / 2.13060449 | 0.2248848339 / 2.1306044892 |
| 101 (+, 1/4 and 1/20), 401 (± at 1/20; + at 1/100) | empty_critical_slice | slice empty (mark LP below a; HiGHS "infeasible") | | |

F_T at 101, τ = 1/4, T = 7: 0.93824770246719 (archive [0.93824770246718…]).

**E9.** (i) `research/averaged-mark-35-certified.jsonl`, "validated_actual_picard_mean_budget", q = 13, τ = 1/20: n·M_T² = 1.2653578786498951, 1.0768388139836378, 1.0645088954363753, 1.0528860624728607, 1.0472477320212228 at T = 1, 2, 4, 8, 16 against the Arb intervals [1.26535787864989536…], [1.07683881398363814…], [1.06450889543637549…], [1.05288606247286065…], [1.04724773202122258…]; the budget W + E₁/(4T) agrees to 16 digits with "budget_upper". (ii) The note's §5 square input (round 34, single-time row z = 1 + P₋A_{−,48}/μ₄₈ at 389², τ = 1/20): **267.60440179976484** against the exact 157965757215948832140631/2⁹⁰ = 267.6044017997648…; the plus mark of the same input is 278.609 < θ₊ = 388. Internal checks over all E9 rows: eq. (6) difference identity ≤ 1.2·10⁻¹³, sector residual of z ≤ 6.8·10⁻¹³, |mean z − 1| ≤ 4·10⁻¹⁶, E₁ = 4(1−√c)²(1−1/n) to 3·10⁻¹⁵.

Consistency (not a benchmark): the even-row mark LP of §1.2 agrees with the benchmark θ_σ/√n at every order to ≤ 3.1·10⁻⁶ (both signs; squares, NS table, pscan, certified file).

## 4. E9 results (L side: plus completion test; U control: minus row)

Full per-order rows and per-(class, τ, T) summaries: `research/paley-196-e9e13-tables.md`; raw rows `research/paley-196-e9e13-raw-e9.jsonl`, `-raw-e9-ext.jsonl`. "fail" means z_{+,T}(0) > upper end of the θ₊ benchmark (no completion preserving the mark exists); "pass" means below the lower end.

### 4.1 Number of orders at which the (L)-side plus completion fails, main grid

| τ | T = 4 | 16 | 48 | 64 | 256 | 1024 | 4096 |
|---|---|---|---|---|---|---|---|
| **Sq1** (8 squares), any τ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| **Sq3** (9 squares), any τ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NS (4) τ = 1/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| NS τ = 1/20 | 4 | 1 | 0 | 0 | 0 | 0 | 0 |
| NS τ = 1/100 | 4 | 4 | 1 | 1 | 0 | 0 | 0 |
| NS τ = 1/1000 | 4 | 4 | 4 | 4 | 4 | 1 | 0 |
| P (19, rule 1) τ = 1/4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P τ = 1/20 | 18 | 3 | 0 | 0 | 0 | 0 | 0 |
| P τ = 1/100 | 19 | 19 | 9 | 4 | 0 | 0 | 0 |
| P τ = 1/1000 | 19 | 19 | 19 | 19 | 19 | 3 | 0 |
| Pc (20, certified) τ = 1/4 / 1/20 / 1/100 / 1/1000 | 1 / 13 / 17 / 17 | 0 / 1 / 13 / 16 | 0 / 0 / 3 / 16 | 0 / 0 / 3 / 16 | 0 / 0 / 0 / 11 | 0 / 0 / 0 / 2 | 0 |

(The Pc failure at τ = 1/4, T = 4 is p = 13, n = 6: z₊(0) = 2.0013 > θ₊ = 2. p = 5, n = 2 is an exact tie z₊(0) = θ₊ = 1 at every parameter.) The E9 extension adds 13 squares (n to 245 700) with **0 failures** at every (τ, T), and NS orders 29³, 37³, 41³, 5⁷ with failures at 4/4 orders for τ = 1/20, T = 4; τ = 1/100, T ≤ 16; τ = 1/1000, T ≤ 256; and none elsewhere (none at T ≥ 1024).

### 4.2 Margins and their size dependence

- **Squares, both residue classes.** Largest z₊(0)/θ₊ over all squares and parameters: 0.9992 (Sq1) and 0.9990 (Sq3), both at τ = 1/1000, T = 4096 and at the smallest squares (5², 7², where θ₊/√n is only 1.155, 1.225). At fixed depth the ratio *decreases* with r: τ = 1/20, T = 16: 0.734 (73²) → 0.702 (701²) in Sq1 and 0.739 (71²) → 0.702 (691²) in Sq3; T = 64: 0.794 → 0.704 and 0.799 → 0.704; τ = 1/1000, T = 64: 0.827 → 0.722 and 0.831 → 0.723. Meanwhile v₀^{(T)} → 0 at fixed T as r grows (T = 16: 0.011 at 701², 691²; T = 64: 0.033, 0.035), z₊(0)/√n → about 1, and θ₊/√n → √2, so the ratio tends to about 1/√2. The two residue classes agree to 2–3 digits at matched r (e.g. 389² against 383²: 0.711 against 0.714 at τ = 1/20, T = 64).
- **U-side control at squares (minus row, §5 of the note).** Fails at every square with r ≥ 29 at T ≤ 64 in every τ, and at every extension square for every T ≤ 4096; z₋(0)/θ₋ up to 1.48, tending to about √2 at fixed T (1.39–1.43 at r ≈ 700). This reproduces the note's §5 obstruction with the same pipeline, so the test does detect failure when it occurs.
- **Primes and NS orders.** The ratio z₊(0)/θ₊ is set by √n·M_T, which on the range depends on (τ, T) and not on n or class: at n ≥ 400, √n M_T ≈ 0.955–0.97 at T = 4, 0.985–0.995 at T = 16, 0.997–1.003 at T = 64 and 1.000–1.004 at T = 256 (τ = 1/1000 … 1/100), and tends to √(1+τ) as T grows (1.0247 at τ = 1/20, the stationary value). Since X₊(0) ≈ 1 at primes and NS orders (|v₀| ≤ 0.082 for n ≥ 400), z₊(0)/√n ≈ 1/(√n M_T), which exceeds 1 at short depth, while θ₊/√n is within a few percent of 1. Hence the failures of §4.1: e.g. τ = 1/1000, T = 4: z₊(0)/θ₊ = 1.029–1.077 at all 15 rule-1 primes with n ≥ 146, not shrinking with n; T = 64: 1.002–1.004; T = 256: 1.000–1.002 (all 19 primes "fail" by ≤ 0.2%; NS 29³ … 5⁷: 1.0003–1.0004).

### 4.3 Can the E9 test fail? (vacuity)

- **Not formally vacuous.** No inequality forces z_{+,T}(0) ≤ θ₊ at finite depth: the plus test does fail at primes and NS orders (§4.1), and the same construction fails for the minus row at squares (§4.2).
- **At squares it is a weak filter.** In the note's order of limits (order first at fixed τ, T) the plus mark is about √n while θ₊ ≈ √2·√n, so the margin is about 1/√2 by the exact square value, whatever the residue class of r. At the other end, as T → ∞ at a fixed order, the undamped path converges (steps of 10⁻¹⁶ by t = 1000 at n ≈ 900 in a separate check) and z_{+,T} tends to A₊/mean(A₊), where A₊ = (Φ(v)+v)/2 is the stationary plus row, which is positive and lies in ℝ𝟏 + V₊ (KA₊ = A₊ − √(W/n)𝟏). So its mark is ≤ θ₊ automatically and the test passes automatically in that limit, for every order (numerically: at 43², τ = 1/20, the stationary mark is 1.3175·√n against θ₊ = 1.3817·√n). The square test could only fail in the intermediate regime, and it does not on the range.
- **Admissible depths.** At fixed (τ, T) with lim √n M_T < 1 (short depth), the plus hypothesis of (10), "completion at all sufficiently large primes", would require θ₊ ≥ √n/(√n M_T) > √n, so it would fail exactly where the target is true. The criterion is therefore usable only along pairs (τ_j, T_j) with √n M_{T_j} > 1, i.e. T ≥ T₀(τ) with T₀ ≈ 16–48 at τ = 1/20, ≈ 64–256 at τ = 1/100, ≈ 1024–4096 at τ = 1/1000 on this range (primes). The note's own (10) uses T_j → ∞, which is compatible with this. This is a numerical observation on n ≤ 2466 (primes) and n ≤ 976 562 (NS), not a statement about the limit.
- **Observation (unproved; floating evidence only).** If √n M_T has a limit m_T(τ) along primes (it is n-independent on the range) and X_{+,T}(0) → 1 (the shared input), then at admissible pairs (m_T > 1) the E9 plus hypothesis reads θ₊/√n ≥ 1/m_T(τ) + o(1), which (L) itself implies. Together with (10) this would make E9 on the (L) side a restatement of (L) up to the factors (1+τ+1/T)^{±1/2} and 1/m_T, given the shared input. This is my reading of the numbers, not a theorem; it is the necessity question the roadmap asks for every candidate, and it is left for the coordinator's audit.

### 4.4 Where the shared input enters, measured but not judged

The input enters only in (9) → (10) through X_{+,T}(0) → 1 (eq. (7)) or the averaged condition (8). On the range: at primes and NS orders with n ≥ 400, |v₀^{(T)}| ≤ 0.082 for every (τ, T) and the eq. (8) average stays ≤ 0.003 (all P, Pc and NS orders with n ≥ 400; larger only at the tiny primes); at squares, at fixed T, v₀^{(T)} decreases with r (above), while at large T at a fixed square it grows to the stationary value 0.62–0.70 and the eq. (8) average grows to 0.38–0.45 at T = 4096. No conclusion is drawn about the input at non-square prime powers.

## 5. E13 results

Raw rows: `research/paley-196-e9e13-raw-e13.jsonl` (2 832 rows: 61 orders × 4 floors × 6 depths × 2 signs), `-raw-e13-forcelp.jsonl`.

### 5.1 Squares: the minus slice is empty (exact, and confirmed)

At all 17 squares and all four floors the mark LP gives A₋ = (r+1)/(2√n) (0.8660 at 5² down to 0.7177 at 67²) against a = 1.0005 … 1.118, so the minus slice is empty, as §1.2 derives exactly. Solving the slice LP itself at τ = 1/20, T = 16: HiGHS reports "infeasible" at 14 squares and "numerical difficulties" (status 4) at 53², 59², 67², where the exact margin a − A₋ ≈ 0.30 leaves no doubt. **The E13 (L)-side test is vacuous at every square, in both residue classes, at every τ > 0 and every T.**

The plus slice (U-side control) is nonempty at every square and floor, and S₊,T/T at fixed T rises with r toward the eq. (4) constant 2√(1+τ)(1 − √((1+τ)/2)) (0.5645 at τ = 1/20, 0.5854 at τ = 1/1000): at T = 64, 0.04 (5²) → 0.575 (61²) in Sq1 and 0.064 (7²) → 0.555 (67²) in Sq3 at τ = 1/20; 0.647 (61²) and 0.609 (67²) at τ = 1/1000. So the same LP pipeline does see the (U)-side square failure the note proves.

### 5.2 Non-square prime powers and primes

- **Slice status.** The minus slice is nonempty exactly where θ₋ ≥ a√n: among NS orders only at 5³ (n = 62, A₋ = 1.040; τ ≤ 1/20); at 13³, 5⁵, 17³ (A₋ = 0.9961, 0.9866, 0.9934) it is empty at every floor, so E13 is vacuous there too on this range. Among rule-1 primes it is nonempty at 12 of 19 (29, 53, 137, 373 at τ ≤ 1/20; 977, 1693, 1861, 2833, 3137 at τ ≤ 1/100; 541, 853, 4933 at τ = 1/1000 only); among certified primes at 16 of 20 (empty at 41, where θ₊ = θ₋ = √20, at 97 and 613).
- **Scores.** All 462 nonempty minus LPs solved to "optimal". At n ≥ 200 (144 rows): S₋,T ∈ [2.40, 3.01] at every depth; per depth T = 7: 2.40–2.84; 16: 2.44–3.01; 64: 2.58–2.97; 256: 2.57–2.96. S₋,T saturates by T ≈ 32–64 and does not grow with n at fixed T, so S₋,T/T = 0.0101–0.0116 at T = 256. Plus scores at the P/NS orders where the plus slice is nonempty are of the same size (2.55–3.22).
- **Bound (3)** is above the benchmark A₋ in every row (0 violations), e.g. 4933, τ = 1/1000, T = 256: 1.00270 against 1.00051; it is dominated by aB_T and F_T, not by S, at n ≤ 2466 (aB_T = 0.59 … 7.1 against S ≈ 2.8 at T = 256).

### 5.3 Can the E13 test fail?

At squares, no (empty slice, exact). At NS orders of the range only 5³ is testable. At primes the slice is nonempty only where θ₋ exceeds a√n, i.e. only where (L) is under pressure at that floor; there S₋,T stays bounded on the range. A bounded score at fixed order as T → ∞ "does not contradict (2)" (note); the criterion is about growing depth after the field limit, which a fixed finite range cannot reach.

## 6. What this shows and what it does not

- **Neither row fails at squares, in either residue class of r.** E13 cannot fail there: its minus slice is empty at every square by the exact value of θ₋. E9's plus completion passes at all 30 squares (n up to 245 700) at every tested (τ, T), with a margin that tends to about 1/√2 at fixed depth. That margin comes from θ₊/√n → √2 at squares, not from anything in the construction.
- **The (U)-side controls fail at squares as the notes prove** (E9 minus row: z₋(0)/θ₋ → about √2; E13 plus score: S₊/T toward the eq. (4) constant). Both rows are one-sided in the way inventory §6.1 records, and the pipelines detect failure where it is known.
- **E9 fails at primes and NS orders at short depth and small floor**, by up to 7.7% at n ≥ 146 (τ = 1/1000, T = 4; 12.6% at n = 26). The cause is the mean budget √n M_T < 1 at short depth, the same at every prime and NS order. This is not a square failure. It says the criterion must be used along depths with √n M_T > 1, which (10) with T_j → ∞ permits. At those depths the test passes in all four classes on the range, with small margins at primes (z₊(0)/θ₊ up to 0.9985 at τ = 1/100, T = 256; 0.992 at τ = 1/20, T = 48; 0.987 at τ = 1/20, T = 256) and large margins at squares.
- **Residue classes of r.** No difference for either row: E13 is empty at both; the E9 plus ratios and the minus control agree to 2–3 digits at matched r. The Remark-1 set (λ = −√q frequencies at r ≡ 1 mod 4) left no visible trace in these two quantities.
- Squares remain a weak filter for (L)-side criteria: E9 passes them with the √2 room of θ₊, E13 by emptiness. As in Round 195, the informative class is primes and non-square orders themselves, and there E9 is close to its own boundary.
- Everything is float64 on n ≤ 2466 (LP) and n ≤ 976 562 (E9 extension, squares and NS only). No asymptotic statement is made, and nothing here bears on whether the passage to (L) through `cand:fixed-depth-marked-cancellation` is valid at non-square prime powers.

## Verdict

Mission sense: **supported** = the row fails at squares (where (L) holds); **refuted** = the row holds in all four classes on the range and the test is not vacuous; **inconclusive** = not computable as stated, or vacuous on the range. Finite floating evidence only.

| row (L side) | Sq1 (r ≡ 1 mod 4) | Sq3 (r ≡ 3 mod 4) | NS | P (rule 1 and certified) | mission verdict |
|---|---|---|---|---|---|
| **E9, reading 1** (§1 literally: a feasible plus row with p₀ ≥ (1−o(1))√n) | — | — | — | — | **inconclusive**: equivalent to (L) by the definition of θ₊; no test possible |
| **E9, reading 2** (the note's plus proposal: z_{+,T}(0) ≤ θ₊ at fixed τ, T) | holds on range: 0 failures at 14 squares (n ≤ 245 700) at all 28 (τ, T); ratio ≤ 0.9992, → about 0.70 at fixed T as r grows | holds on range: 0 failures at 16 squares; same numbers to 2–3 digits | fails on range at short depth (τ = 1/1000, T ≤ 256: 8/8 orders; τ = 1/100, T ≤ 16: 8/8; τ = 1/20, T = 4: 8/8); holds for T ≥ 48 (τ = 1/20), T ≥ 256 (τ = 1/100), T = 4096 (τ = 1/1000; at T = 1024 one main-grid order still fails, no extension order) | fails on range at short depth (τ = 1/1000, T ≤ 256: 19/19; τ = 1/100, T ≤ 16: 19/19); holds for T ≥ 48 (τ = 1/20), T ≥ 256 (τ = 1/100), T = 4096 only (τ = 1/1000; 3/19 still fail at T = 1024) | **not supported** (no square failure). **Refuted in the qualified sense** (holds in all four classes, test not vacuous at P and NS) only along admissible depths: τ = 1/4 at every T, τ = 1/20 at T ≥ 48, τ = 1/100 at T ≥ 256. At τ = 1/1000 the classes pass together only at T = 4096, where the path is essentially stationary and the pass is automatic: **inconclusive** at that floor. At squares the test is a weak filter (margin ≈ 1/√2 at fixed depth, automatic in the stationary limit). |
| **E13** (S_{−,T} = o(T), critical-shell-44) | **vacuous**: minus slice empty at all 8 squares, all τ, T (exact: A₋ ≤ 1 < a) | **vacuous**: empty at all 9 squares | testable only at 5³; empty at 13³, 5⁵, 17³ | slice nonempty at 12/19 and 16/20 primes; S₋,T ∈ [2.40, 3.01] at n ≥ 200, saturating in T, flat in n; S/T ≈ 0.011 at T = 256 | **inconclusive** (vacuous at squares by an exact argument; holds on range where testable) |

**Overall: not supported.** Neither E9 nor E13 fails at squares in either residue class of r. E13 cannot fail there at all. E9's (L)-side plus test passes at squares because θ₊/√n → √2 there; at primes and non-square orders it fails at short depth and passes, with small margins, once T is past T₀(τ) on the range. Following the mission's decision rule:
- E9 is recorded with the exact statement "for τ_j ↓ 0 and T_j → ∞ with lim inf √n M_{T_j}(τ_j) > 1, for each j and all sufficiently large primes p ≡ 1 mod 4, z_{+,T_j}(0) ≤ θ₊ at floor τ_j (equivalently, a nonnegative even mean-one row in 1+V₊ with mark z_{+,T_j}(0) exists)", with three flags for the necessity question. (i) Admissibility of the depth sequence is part of the statement. (ii) On the numbers, given the shared input, it looks implied by (L) itself (§4.3, unproved). It would then be a reformulation, not a new route. (iii) The square test says little about it.
- E13 stays unclassified: the square test is vacuous for the minus sign.

## Replay

From the repository root (`.venv/bin/python`, numpy 2.3.5, scipy 1.16.3; nothing installed; `theta.py`, `smoothing.py`, `square_control.py`, `research/paley-194-nsuniv-field.py` imported unmodified):

```sh
# pipeline checks (seconds each)
.venv/bin/python -B research/paley-196-e9e13-compute.py 101 --tau 0.25 0.05 --e13-depths 7 16 32 64
.venv/bin/python -B research/paley-196-e9e13-compute.py 401 --tau 0.01 --e13-depths 7 64 --e13-signs -1
.venv/bin/python -B research/paley-196-e9e13-compute.py 13 --tau 0.05 --e9-depths 1 2 4 8 16
.venv/bin/python -B research/paley-196-e9e13-compute.py 389^2 --tau 0.05 --single-times 48 --e9-depths 48
# full grid (about 50 min wall on 10 workers; the 5^7 field build dominates the tail)
OUT=/tmp/paley-196-e9e13 sh research/paley-196-e9e13-run.sh
#   then, if any job failed (set -e stops before the final cat), concatenate by hand:
cat $OUT/e9-*.jsonl > research/paley-196-e9e13-raw-e9.jsonl
cat $OUT/e13-*.jsonl > research/paley-196-e9e13-raw-e13.jsonl
cat $OUT/force-*.jsonl > research/paley-196-e9e13-raw-e13-forcelp.jsonl
cat $OUT/x9-*.jsonl > research/paley-196-e9e13-raw-e9-ext.jsonl
# tables
.venv/bin/python -B research/paley-196-e9e13-analyze.py > research/paley-196-e9e13-tables.md
```

In this session the job for p = 5 (n = 2) first failed: one sign has no frequencies. After a two-line fix in `max_mark` (only the uniform row) it was re-run alone with `sh research/paley-196-e9e13-job.sh main Pc 5`, so the run script exited 1 and the concatenation was done by hand as above. Files: `research/paley-196-e9e13-compute.py`, `-run.sh`, `-job.sh`, `-analyze.py`, `-tables.md`, `-raw-e9.jsonl`, `-raw-e9-ext.jsonl`, `-raw-e13.jsonl`, `-raw-e13-forcelp.jsonl`.

## Not done

- **No certification.** All E9 marks and all E13 scores are float64. E13 has no dual certificate and no Arb enclosure. Agreement with the archive's Arb enclosures at 101 and 401 is to 10–11 digits, and the reported decisions have margins far above that, except the E9 prime "fails" at τ = 1/1000, T = 256, which are by ≤ 0.2% against the floating pscan benchmark (and 11/20 also against the certified brackets).
- **E13 range.** Depths ≤ 256 and n ≤ 2466 only. No growing-depth-in-the-window sequence, which is what the criterion is about. Minus scores at NS orders only at 5³ (n = 62), because the minus slice is empty at the other three NS orders.
- **E9 at primes above p = 5000:** not tested, because no benchmark file covers matched primes there within its stated range. The E9 extension is squares and NS orders only.
- **The limit of √n M_T** (m_T(τ)) and the near-equivalence of E9 with (L) in §4.3 are numerical observations, not proved. They are also not checked against the Round 38 marked window.
- **Not examined:** the status of `cand:fixed-depth-marked-cancellation` (call `l2-criterion-necessity`); any growing-τ_j/T_j schedule; the round-34 clipped reflection as the completing operation (only existence of some completion is tested); depths between the listed ones; τ below 1/1000.
- Not committed (per instructions).
