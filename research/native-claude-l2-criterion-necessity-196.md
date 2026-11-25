# Round 196 — is the smoothed ℓ² criterion implied by its conclusion? (call `l2-criterion-necessity`)

- **Status:** draft research report by a Claude Fable 5.2 research session. Agent work, not reviewed, not human-accepted, not committed. All background computations had finished before the Verdict was written.
- **Mission:** `coordination/missions/round-196/l2-criterion-necessity.md` (coordinator record `coordination/round-195.json`).
- **Open target, unchanged:** for primes p ≡ 1 (mod 4), θ₊/√n → 1, θ₊ = ϑ(H̄), θ₋ = ϑ(H), θ₊θ₋ = n, n = (p−1)/2. This report is not a proof attempt at either half. (U) is θ₊ ≤ (1+o(1))√n, (L) is θ₋ ≤ (1+o(1))√n.
- **Labels used below.** **[proved]**: full proof given here, elementary, checked by nobody else. **[conditional]**: proved under the hypothesis named. **[floating]**: float64 numerical evidence at the listed orders, no asymptotic content. **[archive]**: quoted from a repository note, with its own status.

## 0. Selection rules (written before the computations they govern)

All numbers produced under these rules are floating-point diagnostics (float64 FFT), stationary residual ‖KΦ(v) − v‖₂ ≤ 10⁻¹⁰.

- **R1, prime ladder for part (iii).** Targets N ∈ {10³, 10⁴, 10⁵, 10⁶, 2·10⁶, 5·10⁶, 10⁷}. At each target: the three least primes p ≡ 1 (mod 4) with p > 2N (so n = (p−1)/2 ≥ N). These are 2017, 2029, 2053; 20021, 20029, 20089; 200009, 200017, 200029; 2000029, 2000081, 2000093; 4000037, 4000081, 4000093; 10000121, 10000141, 10000169; 20000033, 20000069, 20000077. τ ∈ {0.2, 0.05, 0.01, 0.002}. No prime is dropped because of its cost; a job that does not finish is listed under "Not done".
- **R2, pipeline checks (old values used only as checks).** Primes 491417 and 1018097 (Round 195 rows), p = 9413 and 43², 97², 389² (`data/signed-drift.csv`, `research/iteration-parity.md`), 701², 1009² (Round 195 rows).
- **R3, matched primes for the non-square orders of part (ii).** For q ∈ {5⁹, 17⁵, 113³}: the three least primes p ≡ 1 (mod 4) with p > q. These are 1953157, 1953233, 1953253 (for 5⁹, n = 976 562); 1419877, 1419961, 1419973 (for 17⁵, n = 709 928); 1442921, 1442941, 1442989 (for 113³, n = 721 448). A non-square order is compared only with its own three primes. Parity quantities at τ ∈ {0.05, 0.01}, depths T ∈ {2, 8, 32, 128, 512}; norms at the four τ of R1.
- **R4, squares.** r ≡ 1 (mod 4): 41, 97, 229, 389, 701, 1009, 1409. r ≡ 3 (mod 4): 43, 103, 227, 383, 691, 1019, 1399. (1409² and 1399² have n = 992 640 and 978 600, the size of 5⁹.) Same τ and depths.
- **R5, trend of the parity quantities in n at primes.** The primes of R1 at N ∈ {10³, 10⁴, 10⁵, 10⁶} together with the nine primes of R3. Both ends of every stated trend are computed here.
- **R6, counter-models of part (i).** Families fixed before running: `cliques:h` (h ∈ {10, 30, 100, 300, 1000}), `balanced:h` (h ∈ {10, 30, 100, 300, 1000}), `twocopies:r` and `lex:r` (r ∈ {41, 97, 229, 389, 701} and {43, 103, 227, 383, 691}), sign flips, and degree-matched random even sign arrays `random:n:seed` (n ∈ {10³, 10⁴, 10⁵, 10⁶}, seeds 1, 2, 3). Definitions in §2.
- **Added after the first results (not pre-specified, exploratory):** the family `planted:h:m:seed` of §2.6. Its rows are labelled as such.
- **Sign arrays.** All Paley arrays come from `research/paley-195-nsscan-field.py` (construction A′, file unmodified, loaded by path). At 5⁹, 17⁵, 113³ the modulus search of that construction (40 min at 5⁹) is skipped: `sign_a_fast` is run with the modulus the search returned in Round 195, and the array is required to have the SHA-256 recorded in `research/paley-195-nsscan-field-checks-new.jsonl`. So these are the Round 195 arrays, rebuilt, not new ones. `L2NEC_FULL_SEARCH=1` restores the search.

## 1. Objects, and four elementary lemmas

### 1.1 Setting

G is a finite abelian group of order n and s : G → {−1, 0, 1} an **even sign array**: s(−x) = s(x), s(0) = 0, s(x) = ±1 for x ≠ 0. D_σ = {s = σ}. For the Paley localization G is the group Q of nonzero squares of F_q, written multiplicatively and identified with Z/n by a generator, and s(x) = χ(1 − x); every statement of `research/signed-drift.md` used here needs only the properties of an even sign array.

For a real even f on G write f̂(k) = Σ_x f(x)k(x) (k a character; f̂ is real and even). Put

  F_σ = { f real even on G : f(0) = 1, supp f ⊂ {0} ∪ D_σ, f̂ ≥ 0 },  θ_σ = max_{F_σ} f̂(0).

For f ∈ F₊, g ∈ F₋ the supports meet only at 0, so 1 = Σ_x f(x)g(x) = (1/n)Σ_k f̂(k)ĝ(k) ≥ f̂(0)ĝ(0)/n; hence θ₊θ₋ ≤ n (elementary). Equality θ₊θ₋ = n is LP duality (Lovász for vertex-transitive graphs); it is used below only where said.

K is the operator on real even vectors indexed by the characters that multiplies by s on the other side: if P = f̂ then KP = (s·f)^. K is symmetric, K𝟏 = 0, K² = I − J (J the projection on constants). Its eigenspaces are V₊ = {f̂ : supp f ⊂ D₊} (eigenvalue 1), V₋ (eigenvalue −1) and the constants (eigenvalue 0). This is `smoothing.kernel_action`.

Weights: w₀ = 1 at the trivial character ("the mark"), w_k = τ/n elsewhere, W = Σ w = 1 + τ(n−1)/n, c = √(W/n). Φ(x)_k = (x_k² + 4w_k)^{1/2}. The stationary point is v = KΦ(v) and A_± = (Φ(v) ± v)/2 (`research/signed-drift.md`).

Put 𝒫_σ = { P > 0 : KP = σ(P − c𝟏) }. Then 𝒫_σ = { c·f̂ : f ∈ F_σ, f̂ > 0 } (write P = c𝟏 + P′ with P′ ∈ V_σ; the mean of P is c, so f = (P/c)ˇ has f(0) = 1).

### 1.2 Lemma A (the smoothed spectra are weighted analytic centres) **[proved]**

*For every τ > 0 there is exactly one pair (A₊, A₋) ∈ 𝒫₊ × 𝒫₋ with A₊(k)A₋(k) = w_k for all k. A_σ is the unique maximiser of L(P) = Σ_k w_k log P(k) on 𝒫_σ. The vector v = A₊ − A₋ is the unique solution of v = KΦ(v), and A_± = (Φ(v) ± v)/2.*

Proof. The closure of 𝒫₊ is compact (P ≥ 0, ΣP = nc) and 𝒫₊ contains c𝟏; L is continuous on 𝒫₊ and tends to −∞ when a coordinate tends to 0, so L has a maximiser A ∈ 𝒫₊. Stationarity along V₊ says B := w/A is orthogonal to V₊, so B = b𝟏 + B′ with B′ ∈ V₋, that is KB = −(B − b𝟏). Since V₊, V₋ and 𝟏 are mutually orthogonal, W = ⟨A, B⟩ = ncb, so b = c and B ∈ 𝒫₋. Conversely let (A, B) ∈ 𝒫₊ × 𝒫₋ with AB = w. For P ∈ 𝒫₊, by concavity of the logarithm, L(P) − L(A) ≤ Σ_k w_k (P(k) − A(k))/A(k) = ⟨B, P⟩ − ⟨B, A⟩ = nc² − W = 0, with equality only for P = A. So A is the unique maximiser on 𝒫₊, and by symmetry B on 𝒫₋; the pair is unique. With v = A − B one has (A + B)² − v² = 4w, so Φ(v) = A + B and KΦ(v) = (A − c𝟏) − (B − c𝟏) = v. Conversely, if v = KΦ(v), put A = (Φ(v) + v)/2, B = (Φ(v) − v)/2; then AB = w, K(A + B) = A − B, and applying K once more K(A − B) = A + B − m𝟏 with m the mean of A + B; adding and subtracting gives KA = A − (m/2)𝟏, KB = −B + (m/2)𝟏, and ⟨A, B⟩ = W gives m/2 = c. ∎

In function terms: f_{σ,τ} := (A_σ/c)ˇ is the unique maximiser over F_σ of

  log f̂(0) + (τ/n) Σ_{k≠0} log f̂(k).  (1.1)

### 1.3 Lemma B (the value of the smoothed optimiser) **[proved]**

*f̂_{σ,τ}(0) = √(n/W)·A_σ(0) ≥ θ_σ / W.* (And f̂_{σ,τ}(0) ≤ n/θ_{−σ}, which is θ_σ when θ₊θ₋ = n.)

Proof. For g ∈ F₋, ⟨A₊, c ĝ⟩ = W (orthogonality of V₊, V₋, 𝟏), and all terms are nonnegative, so A₊(0)·c·ĝ(0) ≤ W; taking the maximum, A₊(0) ≤ √(nW)/θ₋. In the same way A₋(0) ≤ √(nW)/θ₊, and A₊(0) = 1/A₋(0). ∎

### 1.4 Lemma C (the norm is the ℓ² norm of the smoothed optimiser) **[proved]**

*‖A_σ(τ)‖₂² = W·Σ_x f_{σ,τ}(x)², and for every set S ⊂ G, Σ_x f(x)² ≥ (Σ_{x∈S} f(x))²/|S|.*

Proof. Parseval (Σ_k f̂(k)² = nΣ_x f(x)²) and c² = W/n; Cauchy–Schwarz. ∎

So the criterion `cand:smoothed-spectrum-l2-primes` for the sign σ reads: **Σ_x f_{σ,τ}(x)² = O_τ(1)**, where f_{σ,τ} is the maximiser of (1.1). The audit of Round 195 stated this reformulation; Lemma A adds which function it is.

### 1.5 Sign flip **[proved]**

Replacing s by −s exchanges D₊ and D₋, F₊ and F₋, θ₊ and θ₋, replaces K by −K and v by −v, and exchanges A₊ and A₋. So every statement below about σ = + for an array s is a statement about σ = − for −s.

### 1.6 Lemma D (first-order identity against a subgroup; where the value sits decides concentration) **[proved]**

*Let H be a subgroup of G with 1_H ∈ F_σ (H ∖ 0 ⊂ D_σ), and f = f_{σ,τ}. Then*

  |H|·( 1/f̂(0) + (τ/n)Σ_{k∈H^⊥, k≠0} 1/f̂(k) ) = W,  (1.2)

*and the mass of f on H satisfies*

  Σ_{x∈H} f(x) ≥ (|H|/n) f̂(0) + τ(1 − |H|/n)² / (W − |H|/f̂(0)).  (1.3)

Proof. For small |t| the function (1 − t)f + t·1_H is in F_σ with positive transform (f̂ > 0), so by Lemma A the derivative at t = 0 of Σ_k w_k log((1 − t)f̂(k) + t|H|·1_{H^⊥}(k)) vanishes: |H|Σ_{k∈H^⊥} w_k/f̂(k) − W = 0, which is (1.2). For (1.3): Σ_{x∈H} f(x) = (|H|/n)Σ_{k∈H^⊥} f̂(k), and by Cauchy–Schwarz Σ_{k∈H^⊥∖0} f̂(k) ≥ (n/|H| − 1)²/Σ_{k∈H^⊥∖0} 1/f̂(k); insert (1.2). ∎

Reading. By Lemma B and feasibility, f̂_{σ,τ}(0) lies in [θ_σ/W, θ_σ], and the two signs are tied by f̂_{+,τ}(0)·f̂_{−,τ}(0) = n/W (this is A₊(0)A₋(0) = 1); so, when θ₊θ₋ = n, one sign sits at the bottom of its interval exactly when the other sits at the top. If H is an **optimal** subgroup (|H| = θ_σ) and f̂(0) = θ_σ/W + η, then W − |H|/f̂(0) ≤ W²η/θ_σ and (1.3) with Lemma C gives

  Σ_{x∈H} f ≥ τθ_σ(1 − θ_σ/n)²/(W²η),  ‖A_σ(τ)‖₂² ≥ τ²θ_σ(1 − θ_σ/n)⁴/(W³η²).  (1.4)

So the smoothed optimiser concentrates on an optimal subgroup, with unbounded ℓ² norm, as soon as its value is within o(√θ_σ) of the bottom θ_σ/W; if the value is near the top θ_σ, (1.3) forces nothing. Numerical check **[floating]** of (1.2) at eight squares, four τ, for (σ, H) = (+, F_r^×), (−, N²) at r ≡ 1 and (+, N²) at r ≡ 3 (mod 4): `research/paley-196-l2nec-seesaw-check.jsonl`, identity to 7·10⁻¹².

## 2. Part (i): the criterion is not implied by its conclusion

### 2.1 Answer

**For each sign σ, the implication "θ_σ ≤ (1+o(1))√n along a family of even sign arrays ⟹ ‖A_σ(τ)‖₂ bounded at each fixed τ" is false. This is a proof, by explicit families (Propositions 1 and 2), not a numerical counter-model.** In those families θ₊ = θ₋ = √n exactly and ‖A_σ(τ)‖₂ grows like n^{1/4} for every τ > 0. Two further families built from Paley arrays of square order (Proposition 3) have θ₊ = r − 1 < √n < r + 1 = θ₋ exactly; for them the growth of the norm is reduced exactly to the growth at squares, which is **[floating]** and **[conditional]** on the archive's fixed-depth draft, not proved here.

The counter-models are not Paley arrays, and they all contain a subgroup clique (or co-clique) of order comparable to √n that carries a fixed fraction of the smoothed optimiser. What they decide and what they leave open is in §2.7.

### 2.2 Proposition 1 (unions of cliques) **[proved]**

*Let H be a subgroup of order h of G = Z/n, 1 < h < n, and s = +1 on H ∖ 0, s = −1 on G ∖ H. Then*

1. *θ₊ = h and θ₋ = n/h.*
2. *For every τ > 0, with a = 1 − τ/W and c′ = (1/h)(1 − (τ/W)/(ah + τ/W)):  f_{+,τ} = a·1_H + (1 − a)δ₀,  f_{−,τ} = δ₀ + c′·1_{G∖H}, and*

  ‖A₊(τ)‖₂² = W((h − 1)(1 − τ/W)² + 1),  ‖A₋(τ)‖₂² = W(1 + c′²(n − h)) ≤ W(1 + n/h²).

3. *For n = h²: θ₊ = θ₋ = √n, ‖A₋(τ)‖₂ ≤ √(2W), and ‖A₊(τ)‖₂ = n^{1/4}√W(1 − τ/W)(1 + o(1)) → ∞ for every τ > 0. For −s: θ₋ = θ₊ = √n and ‖A₋(τ)‖₂ → ∞.*

Proof. (1) 1_H ∈ F₊ (its transform is h·1_{H^⊥} ≥ 0), with sum h. g = δ₀ + (1/h)1_{G∖H} has ĝ(k) = 1 − 1_{H^⊥}(k) + (n/h)δ_{k,0} ≥ 0, so g ∈ F₋, with sum n/h. With θ₊θ₋ ≤ n both are optimal. (2) The transforms are f̂₊ = ah·1_{H^⊥} + (1 − a) > 0 and f̂₋ = 1 − c′h·1_{H^⊥} + c′n·δ₀ > 0 (0 < a < 1 because τ < W; 0 < c′h < 1). For k ∉ H^⊥ the product is (1 − a)·1 = τ/W. For k ∈ H^⊥ ∖ 0 it is (ah + τ/W)(1 − c′h) = τ/W by the choice of c′. At k = 0 the product is forced: Σ_k f̂₊f̂₋ = nΣ_x f₊f₋ = n, so f̂₊(0)f̂₋(0) = n − (n − 1)τ/W = n/W. Hence A₊ = c f̂₊ ∈ 𝒫₊ and A₋ = c f̂₋ ∈ 𝒫₋ satisfy A₊A₋ = w, and Lemma A identifies them. The norms follow from Lemma C: Σf₊² = (h − 1)a² + 1 and Σf₋² = 1 + c′²(n − h). (3) is (1), (2) and §1.5. ∎

Numerical check **[floating]** (`research/paley-196-l2nec-reduction-check.jsonl`, 16 rows, residual 10⁻¹²): the closed forms for ‖A₊‖², ‖A₋‖² and f̂₊(0) agree with the solver to 5·10⁻¹¹ at h ∈ {10, 30, 100, 300}, all four τ; θ₊ = θ₋ = h by floating LP at h = 10, 30 (`theta.optimize`).

| `cliques:h`, n = h² | θ₊ = θ₋ | ‖A₊‖₂ τ = 0.2 / 0.05 / 0.01 / 0.002 | ‖A₋‖₂ same τ |
|---|---|---|---|
| h = 10, n = 100 | 10 | 2.946 / 3.101 / 3.150 / 3.160 | 1.495 / 1.409 / 1.385 / 1.380 |
| h = 100, n = 10⁴ | 100 | 9.149 / 9.764 / 9.951 / 9.990 | 1.544 / 1.445 / 1.418 / 1.412 |
| h = 1000, n = 10⁶ | 1000 | 28.874 / 30.862 / 31.466 / 31.591 | 1.549 / 1.449 / 1.421 / 1.415 |

This family is cyclic but not balanced (#{s = +1} = h − 1) and its marked coordinates do not cancel at fixed depth (§2.5).

### 2.3 Proposition 2 (a balanced cyclic family) **[proved]**

*Let h ≥ 2, G = Z/4h², E = 2G the even residues, H₁ = 4hG (order h), and s = +1 on the odd residues and on H₁ ∖ 0, s = −1 on E ∖ H₁. Then #{s = +1} = n/2 + h − 1, θ₊ = θ₋ = 2h = √n, and for every τ > 0*

  ‖A₊(τ)‖₂² ≥ h/W = √n/(2W).

*For −s: θ₋ = θ₊ = √n and ‖A₋(τ)‖₂² ≥ √n/(2W).*

Proof. Let f ∈ F₊. The function f·1_E has transform (f̂(k) + f̂(k + n/2))/2 ≥ 0, is supported on E ∩ ({0} ∪ D₊) = H₁ and equals 1 at 0; a positive-definite function is bounded by its value at 0, so Σ_{x∈E} f = Σ_{x∈H₁} f ≤ h. Also f̂(n/2) = Σ_E f − Σ_odd f ≥ 0. Therefore

  f̂(0) = Σ_E f + Σ_odd f ≤ 2Σ_{x∈H₁} f(x) ≤ 2h.  (2.1)

f* = 1_{H₁} + (1/(2h))1_odd has transform h·1_{hG}(k) + h(δ_{k,0} − δ_{k,n/2}), which is ≥ 0 because n/2 = 2h² ∈ hG; so f* ∈ F₊ with sum 2h and θ₊ = 2h. g* = δ₀ + (1/h)1_{E∖H₁} has transform 1 + (1/h)[(n/2)(δ_{k,0} + δ_{k,n/2}) − h·1_{hG}(k)], equal to 1 off hG, 0 on hG ∖ {0, n/2}, 2h at 0 and n/2; so g* ∈ F₋ with sum 2h, and θ₊θ₋ ≤ n = 4h² gives θ₋ = 2h. For the norm: by Lemma B f̂_{+,τ}(0) ≥ 2h/W, by (2.1) Σ_{H₁} f_{+,τ} ≥ h/W, and by Lemma C with S = H₁, Σ_x f_{+,τ}(x)² ≥ h/W², so ‖A₊‖₂² ≥ h/W. ∎

Numerical check **[floating]**: θ₊ = θ₋ = 2h by floating LP at h = 5, 10, 20; the bound is nearly attained (ratio ‖A₊‖₂²·W/h between 1.002 and 1.19 on h ∈ {5, 10, 20, 100, 300}, four τ; `research/paley-196-l2nec-reduction-check.jsonl`).

| `balanced:h`, n = 4h² | θ₊ = θ₋ | #{s = +1} | ‖A₊‖₂ τ = 0.2 / 0.05 / 0.01 / 0.002 | ‖A₋‖₂ same τ |
|---|---|---|---|---|
| h = 10, n = 400 | 20 | 209 | 3.021 / 3.178 / 3.228 / 3.238 | 1.841 / 1.739 / 1.710 / 1.704 |
| h = 100, n = 4·10⁴ | 200 | 20 099 | 9.172 / 9.788 / 9.976 / 10.015 | 1.892 / 1.771 / 1.738 / 1.731 |
| h = 1000, n = 4·10⁶ | 2000 | 2 000 999 | 28.881 / 30.870 / 31.474 / 31.599 | 1.897 / 1.775 / 1.740 / 1.734 |

This family is cyclic and balanced. Its sign spectrum is not flat: λ_{n/2} = −n + 2h − 1 (the graph of + signs contains the complete bipartite graph between even and odd residues).

### 2.4 Proposition 3 (Paley arrays of square order, diluted)

Let r be an odd prime, s₁ the Paley sign array of F_{r²} on Z/n₁, n₁ = (r² − 1)/2, with θ₊ = r − 1 and θ₋ = (r + 1)/2 (**[archive]**, `research/square-order-control.md`; f₁ = 1_B, B = F_r^×, and g₁ = δ + 2·1_{D₋}/(r + 1) attain them).

**(a) Two copies** (`twocopies:r`): G = Z/2n₁, s(2j) = s₁(j), s(odd) = −1.
**(b) Doubling** (`lex:r`): G = Z/n₁ × Z/2 (not cyclic, since n₁ is even), s(x, y) = s₁(x) for x ≠ 0, s(0, 1) = −1.

*In both families n = r² − 1, θ₊ = r − 1 and θ₋ = r + 1, so θ₊/√n = ((r−1)/(r+1))^{1/2} < 1 and θ₋/√n → 1.* **[proved]**
*Moreover, writing f^{sq}_{+,τ} for the smoothed optimiser of the square order r²:* **[proved]**

  (a) f_{+,τ} is f^{sq}_{+,τ₁} extended by zero, τ₁ = τ/(1 + τ/(2n₁));  Σ_G f_{+,τ}² = Σ (f^{sq}_{+,τ₁})².
  (b) Σ_G f_{+,τ}² = ½(Σ (f^{sq}_{+,τ/2})² + 1).

*Consequently ‖A₊(τ)‖₂ is unbounded along either family if and only if ‖A₊(τ′)‖₂ is unbounded along the squares (τ′ = τ₁, respectively τ/2).*

Proof. (a) Every f ∈ F₊(G) is supported on E = 2G ≅ Z/n₁, and a character k of G restricts to k mod n₁, so f̂(k) = f̂₁(k mod n₁) with f₁ the restriction; f ∈ F₊(G) iff f₁ ∈ F₊(r²), with the same sum. So θ₊ = r − 1. In (1.1) every nonzero class mod n₁ occurs twice and the class 0 once more (at k = n₁), so (1.1) is (1 + τ/n)[log f̂₁(0) + (τ₁/n₁)Σ_{k≠0} log f̂₁(k)], which is the square's objective at τ₁. For θ₋: g(2j) = g₁(j), g(odd) = 1/(r − 1) has ĝ(k) = ĝ₁(k mod n₁) + (n₁/(r − 1))(δ_{k,0} − δ_{k,n₁}) ≥ 0 (at k = n₁ it is (r+1)/2 − (r+1)/2 = 0), and sum r + 1; with θ₊θ₋ ≤ n both values follow. (b) For f on G put f_±(x) = f(x, 0) ± f(x, 1); the characters of G are (k, ±) and f̂(k, ±) = f̂_±(k). Then f ∈ F₊(G) iff f₊, f₋ ∈ F₊(r²) (f(0, 1) = 0 because s(0, 1) = −1), and the two components are independent. So θ₊ = max f̂₊(0) = r − 1, and (1.1) is [log f̂₊(0) + ((τ/2)/n₁)Σ_{k≠0} log f̂₊(k)] + (τ/n)Σ_k log f̂₋(k). The first bracket is the square's objective at τ/2. The second is ≤ (τ/n)·n₁·log(mean f̂₋) = 0 by Jensen, with equality iff f̂₋ ≡ 1, i.e. f₋ = δ₀ ∈ F₊(r²). Finally Σ_{x,y} f² = ½Σ_x(f₊² + f₋²). For θ₋: g(x, y) = g₁(x) is in F₋(G) ((0, 1) ∈ D₋), with transform 2ĝ₁ on (k, +) and 0 on (k, −), and sum r + 1. ∎

The doubling (b) is asymptotically balanced (#{s = +1} = n₁ − 2 of n − 1) and has a flat sign spectrum (λ_{(k,+)} = 2λ¹_k − 1, λ_{(k,−)} = 1, so |λ| ≤ 2r + 1 ≈ 2√n).

Numerical check **[floating]**: both reductions hold to 6·10⁻¹⁰ at r ∈ {13, 41, 43, 97, 103}, four τ (`research/paley-196-l2nec-reduction-check.jsonl`); θ± by floating LP at `twocopies:13` (12 and 14).

**Growth at squares.** That ‖A₊(τ)‖₂ → ∞ along q = r² at fixed τ is
- **[floating]**: slope of log ‖A₊‖₂ against log n between 0.245 and 0.252 on r ≤ 1409, and the value is reproduced to 3–4 digits by a closed formula (§5.1);
- **[conditional]** on the fixed-depth parity draft at square orders, for τ ≤ 0.29: `research/signed-drift.md` gives log(θ₊/√n) ≤ 𝓔(τ) + H̄_T + √(2W/T)‖A₊‖₂; at squares log(θ₊/√n) → ½ log 2, and the draft gives H̄_T → 0, so lim inf ‖A₊‖₂ ≥ √(T/2W)(½ log 2 − 𝓔(τ)) for every T (this is the argument of `research/square-order-control.md`, there for ‖v*‖₂);
- **not proved here unconditionally, but reduced [proved] to one inequality:** by (1.4) with H = B = F_r^× (an optimal subgroup), ‖A₊(τ)‖₂² ≥ τ²(r − 1)(1 − 2/(r+1))⁴/(W³η²) with η = f̂_{+,τ}(0) − (r − 1)/W. So growth follows as soon as η = o(√r), equivalently as soon as the minus optimiser is within o(√r) of its optimum, f̂_{−,τ}(0) ≥ (r + 1)/2 − o(√r). Measured **[floating]**: η ∈ [0.192, 0.208], [0.047, 0.050], [0.0095, 0.0100], [0.0019, 0.0020] at τ = 0.2, 0.05, 0.01, 0.002 over the 14 squares with r from 41 to 1409, with no trend in r (§5.1). I have no proof that η is bounded. (A direct attack would need that every +-feasible function at r² with sum ≥ (r − 1)/W has a fixed fraction of its mass on B; that is an upper bound below r − 1 ≈ √(2n) for the feasible functions avoiding B, and √(2n) is the known upper constant for θ₊, so it is not elementary.)

| family, τ = 0.05 | n | θ₊ | √n | θ₋ | ‖A₊‖₂ | ‖A₋‖₂ |
|---|---|---|---|---|---|---|
| `twocopies:41` | 1 680 | 40 | 40.99 | 42 | 5.921 | 1.641 |
| `twocopies:229` | 52 440 | 228 | 229.00 | 230 | 14.012 | 1.652 |
| `twocopies:701` | 491 400 | 700 | 701.00 | 702 | 24.536 | 1.652 |
| `lex:41` | 1 680 | 40 | 40.99 | 42 | 4.439 | 2.023 |
| `lex:229` | 52 440 | 228 | 229.00 | 230 | 10.437 | 2.048 |
| `lex:389` | 151 320 | 388 | 389.00 | 390 | 13.602 | 2.048 |

(Full rows, all four τ and both residue classes of r: `research/paley-196-l2nec-tables.md`.)

### 2.5 What the counter-models have and do not have

| family | group | θ₊/√n, θ₋/√n | balanced | flat sign spectrum (max_{k≠0}\|λ_k\| = O(√n)) | fixed-depth marks z_{8,0} (τ = 0.05, largest size) | ‖A₊‖₂ → ∞ |
|---|---|---|---|---|---|---|
| `cliques:h` (Prop. 1) | Z/h² | 1, 1 | no (h − 1 plus signs) | yes (≈ 2√n) | −3.65 | **proved**, closed form |
| `balanced:h` (Prop. 2) | Z/4h² | 1, 1 | yes | no (\|λ_{n/2}\| ≈ n) | −2.38 | **proved**, lower bound √(h/W) |
| `twocopies:r` (Prop. 3a) | Z/(r²−1) | → 1⁻, → 1⁺ | no (density ¼) | no (λ_{n₁} = n₁ − 1) | −0.70 | reduction proved; growth floating / conditional |
| `lex:r` (Prop. 3b) | Z/n₁ × Z/2 | → 1⁻, → 1⁺ | yes (asymptotically) | yes (≤ 2r + 1) | −0.50 | reduction proved; growth floating / conditional |

In all four families the marked coordinate of the averaged iterate at fixed depth does **not** tend to 0 as the order grows (column 6; **[floating]**; the values are stable in the size, see the tables file). So none of them satisfies the fixed-depth parity that turns the criterion into its conclusion: they separate "conclusion" from "criterion", they do not show that the two differ inside the class of arrays with fixed-depth parity. For that class see §2.6.

### 2.6 Two comparison families **[floating]**

**Degree-matched random even sign arrays** (the mission's suggestion; `random:n:seed`, exactly n/2 − 1 plus signs, n = 10³ … 10⁶, three seeds). They are not counter-models: ‖A₊‖₂ and ‖A₋‖₂ are flat. At n = 10⁶ the six values (two signs, three seeds) lie in [1.9966, 1.9977], [2.0097, 2.0111], [2.0249, 2.0265], [2.0308, 2.0325] for τ = 0.2, 0.05, 0.01, 0.002; at n = 10³ they scatter between 1.91 and 2.05. θ₊/√n lies in [0.9983, 1.0014] at n = 10⁶ (bracket from A₊(0) at τ = 0.002, three seeds); the parity quantities are of size n^{−1/2}. The constant differs from the Paley constant (1.921, 1.931, 1.947, 1.955 at the same τ, §4), so the two models differ in this statistic. (Heuristic remark, not used: if the scaled bulk of v is replaced by a centred Gaussian whose variance σ² is fixed by the mass constraint E(σ²g² + 4τ)^{1/2} = 2(1 + τ)^{1/2}, then ‖A_±‖₂² = 1 + σ²/2 + τ, which is 1.9983, 2.0112, 2.0266, 2.0326 at the four τ and tends to (1 + π)^{1/2} = 2.0351: the random arrays follow it to three or four digits, the Paley arrays do not.)

**A planted subgroup in a random array** (`planted:h:m:seed`, added after the first results, exploratory, one seed): the random array on Z/(hm) with s set to +1 on the subgroup of order h; c = h/√n = √(h/m).

| h | c | n | θ₊/√n (bracket, τ = 0.002) | ‖A₊‖₂ τ = 0.05 / 0.002 | ‖A₋‖₂ τ = 0.05 / 0.002 | z_{512,0} (τ = 0.05) |
|---|---|---|---|---|---|---|
| 100 | 0.60 | 27 800 | [1.0020, 1.0040] | 2.013 / 2.036 | 2.000 / 2.022 | 0.0059 |
| 100 | 0.90 | 12 300 | [1.0056, 1.0076] | 2.017 / 2.036 | 1.998 / 2.025 | 0.0130 |
| 100 | 1.00 | 10 000 | [1.0141, 1.0161] | 2.024 / 2.050 | 1.984 / 2.006 | 0.0294 |
| 100 | 1.10 | 8 300 | [1.0955, 1.0977] | 7.749 / 9.907 | 1.843 / 1.801 | 0.0440 |
| 100 | 1.30 | 5 900 | [1.2993, 1.3019] | 9.051 / 9.961 | 1.620 / 1.583 | 0.4493 |
| 400 | 0.60 | 444 400 | [1.0025, 1.0045] | 2.012 / 2.033 | 2.006 / 2.028 | 0.0070 |
| 400 | 0.90 | 197 600 | [1.0049, 1.0069] | 2.013 / 2.034 | 2.003 / 2.025 | 0.0117 |
| 400 | 1.00 | 160 000 | [1.0019, 1.0039] | 2.018 / 2.053 | 2.004 / 2.026 | 0.0057 |
| 400 | 1.10 | 132 400 | [1.0971, 1.0993] | 14.654 / 19.780 | 1.863 / 1.821 | 0.0211 |
| 400 | 1.30 | 94 800 | [1.2966, 1.2991] | 18.082 / 19.921 | 1.617 / 1.580 | 0.1224 |

Reading: in this family the norm is bounded exactly when the planted clique is below the random value (c ≤ 1, θ₊ ≈ √n), and grows like √h when the clique is above it (c > 1, θ₊ ≈ h). A planted subgroup clique of order 0.9√n does not disturb the criterion. So in a generic background the criterion fails only when a clique-type function carries the optimum, and then (U) fails with it, except at the boundary c → 1⁺: at h = 400, c = 1.05 (n = 145 200) the bracket is [1.0476, 1.0497], ‖A₊‖₂ = 9.79 (τ = 0.05) and 19.58 (τ = 0.002), ‖A₋‖₂ = 1.96 and 1.91, and the fixed-depth quantities stay small (z_{512,0} = 0.007, H̄₅₁₂ = 0.002). A sequence c_j ↓ 1 slowly enough would therefore be a family with θ₊/√n → 1, unbounded ‖A₊‖₂ and, on this evidence, fixed-depth parity. I have this single point and did not pursue the sequence (two runs at h = 1600 were started and stopped unfinished; see Not done).

### 2.7 What is decided and what is not

- **Decided [proved].** For each sign, "θ_σ ≤ (1+o(1))√n" does not imply the criterion along families of even sign arrays; nor does the full conclusion "θ₊/√n → 1 and θ₋/√n → 1" (it holds exactly in Propositions 1 and 2). In the sense of the mission the criterion is stronger than its conclusion.
- **What the criterion asserts beyond its conclusion.** By Lemma C it says that the smoothed optimiser f_{σ,τ} has no ℓ²-concentration: its mass on any set S is at most ‖A_σ‖₂(|S|/W)^{1/2}, so O(n^{1/4}) on a set of size √n. The conclusion says only that its total mass, which is about √n, is at most (1+o(1))√n. The counter-models are exactly the case where a subgroup clique of order ≍ √n carries a fixed fraction of the mass.
- **Not decided.** Whether the implication holds along the primes. It cannot be decided by logic alone while (U) and (L) are open, and no argument is known that would derive the absence of ℓ²-concentration from θ_σ ≤ (1+o(1))√n using properties special to primes. Known clique bounds do not give it: the Hanson–Petridis bound ω ≤ (1+o(1))√(p/2) = (1+o(1))√n is at exactly the scale at which a clique-type function would compete with the conjectured value of θ₊.
- **The weaker drift form** (lim_T lim sup_q d_σ(T) = 0, which the criterion implies and which with parity also gives the conclusion) fails as well in the counter-models **[floating]**: d₊(512) = 1.49 at `cliques:1000`, 1.49 at `balanced:1000`, 0.35 at `twocopies:701`, against 0.005 at primes; and it grows with the size at fixed T. So passing to the drift does not repair necessity.

## 3. Part (ii): the parity input (`cand:fixed-depth-marked-cancellation`)

### 3.1 The exact statements, quoted

**(a) How the criterion becomes (U) and (L).** `research/signed-drift.md`, section "Two signed comparison inequalities". For the averaged iteration z₀ = 0, z_{t+1} = (z_t + KΦ(z_t))/2, with γ_i(x) = arsinh(x_i/(2√w_i)), H(x) = Σ_i w_i γ_i(x), H̄_T = (1/T)Σ_{t<T} H(z_t), d_σ(T) = σ⟨z_T, A_σ⟩/T and 𝓔(τ) = ½((1+τ)log(1+τ) − τ log τ), the note proves

  σ log(ϑ(H̄_p)/√n) ≤ 𝓔(τ) + σH̄_T + d_σ(T)   (σ = ±1; here H̄_p is the complement graph, so ϑ(H̄_p) = θ₊),

and continues, verbatim:

> "This estimates the upper limit with the plus spectrum and the lower limit with the minus spectrum. Fixed-depth parity gives H̄_T = o(1) for every fixed T, using the marked cancellation and the bulk odd Lipschitz logarithm. For example, if lim sup_{p→∞} ‖A₊‖₂ < ∞ at each fixed τ in a sequence decreasing to zero, then d₊(T) ≤ √(2W/T) ‖A₊‖₂ gives the upper half of Conjecture 26. The corresponding condition on A₋ gives the lower half. The norms on the two sides can be investigated independently. The arithmetic premise in this limit argument is the same fixed-depth proof draft used for the unsigned discrepancy."

So the statement that turns the criterion into (U) for σ = + and into (L) for σ = − is:

> **(P) Fixed-depth parity.** For every fixed τ > 0 and every fixed integer T ≥ 1, H̄_T → 0 as p → ∞ through primes p ≡ 1 (mod 4).

Explicitly H(z) = arsinh(z₀/2) + (τ/n)Σ_{i≠0} arsinh(√n z_i/(2√τ)): a marked part and a bulk part. The order of limits is: field first (p → ∞ at fixed τ and T), then T → ∞, then τ → 0. With (P), σ log(θ₊/√n) ≤ 𝓔(τ) + o(1) + √(2W/T)·sup_p ‖A_σ‖₂.

**(b) The marked-cancellation statement it rests on.** `research/iteration-parity.md`, first paragraph, verbatim:

> "This gives a proof draft that v^{(t)}_0 → 0 through primes p ≡ 1 (mod 4) for every fixed smoothing weight τ > 0 and every fixed number of Picard updates t. It uses the local multiplicative convolution formula at 1. The estimate needed to let the iteration depth grow with p remains open."

(v^{(t+1)} = KΦ(v^{(t)}), v^{(0)} = 0.) For the averaged iteration, same note, section "The remaining analytic limit": "use the averaged iteration z^{(t+1)} = (z^{(t)} + KΦ(z^{(t)}))/2 starting at zero. The same fixed-depth argument applies, since all new terms are linear combinations of the existing iterate and the even feedback", and section "A criterion involving only the iterates": "All the finitely many marked coordinates z^{(t)}_0 tend to zero".

**(c) The bulk half of (P).** It is not a separate displayed statement of `research/iteration-parity.md`. It follows from two statements of that note's section "Application to the Picard iterates": "For fixed t and a chosen approximation accuracy, each W_t can be approximated in normalized ℓ₂ by a bounded linear combination of negative fields", and "All odd moments of the approximating fields are O(p^{-1/2}) at fixed complexity"; the bulk part of H is the normalized mean of an odd Lipschitz function of the scaled bulk field. `research/signed-drift.md` asserts the conclusion in the sentence quoted in (a) and does not write the deduction out.

**(d) The quantitative version.** `research/vanishing-floor-38.md` §1 (the "Round 38 marked window"), boxed: sup_{0≤τ≤1} max_{0≤t≤D(q)+1} |v_{t,0}| = O_B(D(q)^{−B}), with D(q) = ⌊L − log₂*L − C_B⌋, L = log₂* q. It is stated in q, and extends in τ the window of `research/parallel-depth-window-30.md` (1), which says of itself "It applies to primes **and** square orders".

### 3.2 Corrections to the paraphrase in the mission file

1. **"Shows it failing at squares" is wrong.** The archive says the opposite: fixed-depth marked cancellation holds at squares. `research/square-order-control.md`: "The fixed-depth inertia proof draft applies to this family with field size q in place of p. … Thus the same argument gives v₀^{(t)} → 0 for every fixed depth, including the averaged updates." `research/averaged-mark-35.md` (the E9 note): "inherited fixed-depth marked cancellation gives v^{(t)}_0 → 0 through eligible primes and square orders". The pair of numbers 0.635 (97²) against 0.00081 (p = 9413) at depth 1024 are marks of iterates that have already converged to the stationary point of a fixed small field (I reproduce both: the stationary marks are 0.63503 and 0.00081, §3.5). They show that the limits "depth" and "field" do not commute at squares, which is the failure of the ℓ² criterion there, not a failure of the fixed-depth statement.
2. **The parity step needs more than the marked coordinate.** (P) is about H̄_T, whose bulk part is a second consequence of the same draft ((c) above). For rows E9 and E13 the marked coordinates alone are what is used (`research/averaged-mark-35.md` (7); `research/critical-shell-44.md`: "fixed-depth marked cancellation suffices for B_T/T → 0 in that order").
3. **Attribution.** The fixed-depth statement is that of `research/iteration-parity.md` (a "proof draft"). Round 38 (`research/vanishing-floor-38.md`) is the uniform-in-τ form of the growing-depth window of Round 30, which itself rests on the same draft.
4. **Field class.** The paraphrase says "along primes". The archive's own statements are for all field orders q ≡ 1 (mod 4) in three places: `research/parallel-fixed-width-13.md` ("Fix an odd q", "through field orders q ≡ 1 (mod 4) … includes square orders"), `research/uniform-fixed-depth.md` ("uniformly bounded over field orders q ≡ 1 (mod 4)"), and `research/vanishing-floor-38.md` §1 (stated in q). Round 195's remark that parity is "stated in the archive for primes and squares only" is true of `signed-drift.md` and `square-order-control.md`, not of the archive.

Corrected statement of `cand:fixed-depth-marked-cancellation`: *for every fixed τ > 0 and every fixed t, the marked coordinates v^{(t)}_0 of the Picard iterates and z^{(t)}_0 of the averaged iterates from 0 tend to 0 as q → ∞ through prime powers q ≡ 1 (mod 4) (in particular through primes, through squares, and through non-square prime powers). Together with the companion statement that fixed-degree odd moments of the scaled bulk iterate vanish, it gives (P).* Status: proof draft (§3.3).

### 3.3 The acceptance record

Searched: all 170 files `research/*acceptance*.json` (rounds 28–195) as JSON, and the two `research/*acceptance*.jsonl` files as text.

- **No acceptance record has `research/iteration-parity.md` among its accepted proof files.** The file appears only under `inherited_proof_dependency_sha256` (61 records, from `research/round-96-acceptance.json` on, always with the SHA-256 9b33ce2a…). There are no acceptance records for the rounds in which the draft and its audits were written (`research/parallel-fixed-width-13.md`, `research/parallel-complexity-14.md`; the earliest numbered record is `research/round-37-acceptance.json`).
- **The record that the archive attributes it to is `research/round-38-acceptance.json`.** Its `proof_and_code_sha256` contains `research/vanishing-floor-38.md` (a3d43dd4…), and its `proof_scope` says: "Main's Bernstein-polynomial replacement extends the inherited log-star marked window uniformly across 0<=tau<=1." Its `independent_review` lists the endpoint identities, the Mellin lifts, the cutoff order and the limit quantifiers; it does not list the geometric core (the local inertia and middle-convolution rules), which the record takes as inherited. `research/parallel-depth-window-30.md`, from which it is inherited, says: "The underlying local-inertia and middle-convolution statements are the geometric package audited in round 13 and round 14 … No new formal verification of that package is claimed."
- Later agent audits that mention parity statements of the same package: `research/round-126-acceptance.json` (odd-arity words of negative fields have no punctual term at 1), `research/round-129-acceptance.json` ("fixed-depth parity" among the items checked in three zero-floor notes), `research/round-134-acceptance.json` ("fixed-complexity real parity and its exact scope"). These are agent reviews of statements that use the package.
- `research/ledger.md` lists the item as "proof draft" with the open action "Independently audit the convolution argument".

**So: the proof of the fixed-depth statement at primes is a draft that the records carry as an inherited dependency. Round 38 is the record to cite for the accepted quantitative window; it is conditional on that draft. No record, and no human review, accepts the geometric core.** I did not audit the draft.

### 3.4 Does the proof use primality?

No, on my reading of `research/iteration-parity.md` (not an audit). Its ingredients and what each needs:

| ingredient | needs |
|---|---|
| Katz's middle-convolution category on G_m over the finite field; Mellin transform; good characters | a finite field |
| twist by the Kummer sheaf of χ(1 − a), tame inertia at 1 with eigenvalue −1 | odd characteristic |
| Rojas-León's local formulas for tame convolution; ranks and bad characters from the tame Euler characteristic | tameness; bounds independent of the field |
| weight bounds, error O(p^{−1/2}) | read as O(q^{−1/2}) |
| orthogonality on the cyclic group F_p^× and the two-to-one restriction to Q | F_q^× cyclic |
| evenness of s | q ≡ 1 (mod 4) |

Nothing uses that the field is prime. The archive says so for squares (`research/square-order-control.md`: "Its geometric arguments use tame inertia at 1 in odd characteristic. The rank and bad-character counts for any fixed expression come from tame conductor bounds, and the weight estimate is O(q^{−1/2})"). For non-square prime powers the same reading applies; in fixed characteristic (5^k) the sheaves are defined over the prime field and only the field of evaluation grows. This is consistent with the logic of the criterion: fixed-depth parity holds at squares (if the draft is right) and (U) is false there, so the criterion's plus form must fail at squares, and it does (§5.1).

The one place in `research/vanishing-floor-38.md` that is specific to primes is its §3 ("Prime input and the limit order": the arcsine limit of the Jacobi eigenvalues), which is not part of the marked cancellation.

### 3.5 Measurements **[floating]**

Quantities: for the averaged iteration from 0, H̄_T, its marked part, the marked coordinate z_{T,0}, max_{t≤T}|z_{t,0}|, at τ ∈ {0.05, 0.01} and T ∈ {2, 8, 32, 128, 512}; and the Picard marks v^{(t)}_0, t ≤ 8. Full rows: `research/paley-196-l2nec-tables.md`. A fixed-depth statement "→ 0 as q → ∞" is tested by the dependence on n at fixed T; since everything turns out to be of order n^{−1/2}, the tables give √n times the quantity.

**Non-square orders against their matched primes (R3), τ = 0.05.** Each non-square order is followed by its three primes. (τ = 0.01 gives the same picture: the z and H̄ columns change by less than 0.2, the Picard column by less than 0.5.)

| order | n | √n·z_{T,0}: T = 2 | 8 | 32 | 128 | 512 | √n·H̄₅₁₂ | √n·(bulk part of H̄₅₁₂) | √n·max_{t≤8}\|v^{(t)}_0\| (Picard) |
|---|---|---|---|---|---|---|---|---|---|
| **5⁹** | 976 562 | +0.06 | +1.17 | +2.78 | +3.06 | +3.06 | +1.31 | −0.19 | 2.99 |
| 1953157 | 976 578 | +0.18 | +1.13 | +0.59 | +0.66 | +0.66 | +0.36 | +0.03 | 1.67 |
| 1953233 | 976 616 | +0.12 | +0.50 | +0.41 | +0.42 | +0.42 | +0.23 | +0.02 | 0.97 |
| 1953253 | 976 626 | +0.08 | +0.73 | +0.47 | +0.42 | +0.43 | +0.22 | +0.01 | 1.36 |
| **17⁵** | 709 928 | +0.21 | −0.58 | −1.96 | −1.91 | −1.91 | −0.84 | +0.10 | 2.52 |
| 1419877 | 709 938 | +0.02 | −0.86 | −0.73 | −0.64 | −0.64 | −0.32 | +0.01 | 1.57 |
| 1419961 | 709 980 | −0.04 | −1.23 | −1.62 | −1.57 | −1.57 | −0.74 | +0.05 | 2.74 |
| 1419973 | 709 986 | −0.14 | −0.98 | −1.16 | −1.11 | −1.11 | −0.56 | −0.01 | 2.18 |
| **113³** | 721 448 | +0.11 | −0.44 | −0.10 | −0.18 | −0.18 | −0.10 | −0.01 | 1.92 |
| 1442921 | 721 460 | +0.15 | +0.53 | +1.40 | +1.31 | +1.31 | +0.60 | −0.04 | 1.33 |
| 1442941 | 721 470 | +0.19 | +0.15 | +0.17 | +0.29 | +0.29 | +0.12 | −0.02 | 0.81 |
| 1442989 | 721 494 | +0.12 | −0.91 | −1.14 | −1.24 | −1.24 | −0.56 | +0.05 | 1.78 |

Unscaled, the largest values in this table are H̄₅₁₂ = 1.3·10⁻³ and z_{512,0} = 3.1·10⁻³ (both at 5⁹); at the nine primes |H̄₅₁₂| ≤ 8.7·10⁻⁴ and |z_{512,0}| ≤ 1.9·10⁻³.

**Trend in n at primes (R5), τ = 0.05.** √n·z_{512,0} at the three primes of each rung: n ≈ 10³: −1.49, +0.91, −1.37; n ≈ 10⁴: +0.35, −1.39, +0.59; n ≈ 10⁵: +0.04, +0.73, −1.34; n ≈ 10⁶: +0.19, −0.41, +1.18. √n·H̄₅₁₂: −0.68, +0.40, −0.61; +0.16, −0.67, +0.29; +0.01, +0.34, −0.60; +0.10, −0.20, +0.53. No trend in n over three decades: the unscaled quantities fall like n^{−1/2} (|H̄₅₁₂| from 0.013–0.021 at n ≈ 10³ to 1.0–5.3·10⁻⁴ at n ≈ 10⁶), and at primes the scaled values do not grow with T beyond T ≈ 32.

Reading.
- **Primes.** On 21 primes with 10³ ≤ n ≤ 10⁶ the parity quantity and the marked coordinates are of size n^{−1/2} at every depth T ≤ 512, with a constant that is bounded in T. This is what (P) asserts, on a range; it says nothing about the limit.
- **Non-square prime powers.** 113³ lies within the range of the 21 primes at every depth. 17⁵ is slightly beyond its edge for T ≥ 32 (−1.91 against −1.57 for the most negative prime). 5⁹ is clearly outside for T ≥ 32: 3.06 against at most 1.57 in absolute value. This is not a separate effect: for T ≥ 128 the iterate has converged, z_{T,0} is the stationary mark v₀, and √n·v₀ is twice the known excess δ = θ₊ − √n of Round 195 (certified δ ≈ +1.57 at 5⁹ and −0.96 at 17⁵, giving 3.14 and −1.93, against 3.06 and −1.91 here). So the marks at 5⁹ are the Round 195 spread of δ at non-square orders seen through another quantity; they are still of order n^{−1/2}. With three matched primes per order nothing can be said about a difference in scale. At depths 2 and 8 the three non-square orders are indistinguishable from primes.
- **Bulk part.** In every class the bulk part of H̄_T is at most 0.19·n^{−1/2} (at 5⁹; at most 0.06·n^{−1/2} at the primes): H̄_T is carried by its marked part.
- **Status at the controls.** Nothing here contradicts the archive's claim that the fixed-depth statement is field-general: it holds on the range at primes, at the three non-square prime powers, and at squares in both residue classes; the classes differ in the constant (bounded in T at primes and non-squares on the range, growing linearly in T at squares).

**Squares (R4), τ = 0.05; the rows at τ = 0.01 agree to within 10%.** √n·z_{T,0} for r = 41, 97, 229, 389, 701, 1009, 1409 (r ≡ 1 mod 4) and r = 43, 103, 227, 383, 691, 1019, 1399 (r ≡ 3 mod 4):

| T | r ≡ 1 (mod 4) | r ≡ 3 (mod 4) |
|---|---|---|
| 2 | −0.25, −0.02, 0.23, −0.12, 0.13, −0.09, −0.21 | 0.12, 0.15, 0.24, 0.23, 0.18, 0.25, 0.17 |
| 8 | 0.20, 0.23, 1.19, 0.10, 1.58, 1.37, −0.36 | 2.21, 1.34, 1.49, 0.89, 1.94, 0.52, 1.37 |
| 32 | 3.01, 3.72, 4.58, 3.14, 4.99, 4.92, 3.38 | 5.12, 3.79, 6.24, 5.70, 5.59, 4.71, 5.99 |
| 128 | 15.59, 14.79, 15.61, 14.80, 16.33, 16.59, 14.86 | 14.02, 14.90, 17.01, 16.96, 16.96, 16.11, 17.52 |
| 512 | 17.59, 43.29, 62.52, 60.23, 61.27, 61.85, 60.71 | 18.52, 45.86, 61.78, 60.85, 61.64, 61.48, 62.91 |

Unscaled, at T = 512: z_{T,0} = 0.607, 0.631, 0.386, 0.219, 0.124, 0.087, 0.061 (r ≡ 1) and 0.609, 0.630, 0.385, 0.225, 0.126, 0.085, 0.064 (r ≡ 3); H̄₅₁₂ = 0.209, 0.164, 0.080, 0.047, 0.028, 0.020, 0.013 and 0.209, 0.159, 0.082, 0.050, 0.029, 0.019, 0.015. Picard marks: √n·max_{t≤8}|v^{(t)}_0| between 0.9 and 4.5 at all 14 squares.

Reading. At every fixed depth the marked coordinate at squares decreases like n^{−1/2} once r is large compared with T (the last five columns of each row are constant), in both residue classes: the fixed-depth statement holds at squares on this range, as the archive says. What distinguishes squares is the constant: √n·z_{T,0} ≈ 0.12·T (0.2, 1, 4.5, 16, 61 at T = 2, 8, 32, 128, 512), against a constant of order 1 at primes at every T (below). The first two columns of the last row (r = 41, 43, 97, 103) are fields that are too small for T = 512: there the iterate has already reached the stationary mark 0.61–0.63. That is the non-commutation of the two limits, and it is exactly the regime of the archive's numbers at 97².

## 4. Part (iii): ‖A_±(τ)‖₂ at primes up to n ≈ 10⁷ and τ = 0.002 **[floating]**

Rule R1; Picard iteration of `smoothing.py` from 0 to residual ≤ 10⁻¹⁰ (123, 246–247, 541–549, 1166–1207 steps at the four τ for n ≥ 10⁵; more at n ≈ 10³). Every value of this table is computed in this call; the Round 195 values enter only as the checks of §6.

| p | n | ‖A₊‖₂ τ = 0.2 | 0.05 | 0.01 | 0.002 | ‖A₋‖₂ τ = 0.2 | 0.05 | 0.01 | 0.002 |
|---|---|---|---|---|---|---|---|---|---|
| 2017 | 1 008 | 1.8426 | 1.8507 | 1.8686 | 1.8760 | 1.9086 | 1.9274 | 1.9451 | 1.9533 |
| 2029 | 1 014 | 1.9165 | 1.9480 | 1.9653 | 1.9727 | 1.8647 | 1.8818 | 1.8985 | 1.9082 |
| 2053 | 1 026 | 1.8403 | 1.8401 | 1.8599 | 1.8710 | 1.9202 | 1.9267 | 1.9273 | 1.9267 |
| 20021 | 10 010 | 1.9140 | 1.9256 | 1.9418 | 1.9473 | 1.9021 | 1.9158 | 1.9318 | 1.9380 |
| 20029 | 10 014 | 1.8979 | 1.9171 | 1.9364 | 1.9421 | 1.9236 | 1.9363 | 1.9562 | 1.9641 |
| 20089 | 10 044 | 1.9130 | 1.9261 | 1.9415 | 1.9487 | 1.9060 | 1.9184 | 1.9337 | 1.9387 |
| 200009 | 100 004 | 1.9168 | 1.9286 | 1.9442 | 1.9502 | 1.9170 | 1.9275 | 1.9427 | 1.9489 |
| 200017 | 100 008 | 1.9198 | 1.9314 | 1.9468 | 1.9535 | 1.9153 | 1.9271 | 1.9439 | 1.9502 |
| 200029 | 100 014 | 1.9141 | 1.9257 | 1.9423 | 1.9485 | 1.9216 | 1.9341 | 1.9497 | 1.9560 |
| 2000029 | 1 000 014 | 1.9200 | 1.9310 | 1.9471 | 1.9535 | 1.9199 | 1.9314 | 1.9475 | 1.9539 |
| 2000081 | 1 000 040 | 1.9200 | 1.9310 | 1.9466 | 1.9530 | 1.9203 | 1.9312 | 1.9470 | 1.9533 |
| 2000093 | 1 000 046 | 1.9219 | 1.9335 | 1.9494 | 1.9557 | 1.9195 | 1.9310 | 1.9475 | 1.9540 |
| 4000037 | 2 000 018 | 1.9202 | 1.9312 | 1.9470 | 1.9533 | 1.9207 | 1.9320 | 1.9478 | 1.9541 |
| 4000081 | 2 000 040 | 1.9195 | 1.9303 | 1.9462 | 1.9527 | 1.9205 | 1.9311 | 1.9468 | 1.9531 |
| 4000093 | 2 000 046 | 1.9212 | 1.9322 | 1.9478 | 1.9541 | 1.9198 | 1.9309 | 1.9470 | 1.9534 |
| 10000121 | 5 000 060 | 1.9203 | 1.9313 | 1.9471 | 1.9534 | 1.9208 | 1.9318 | 1.9478 | 1.9541 |
| 10000141 | 5 000 070 | 1.9206 | 1.9317 | 1.9477 | 1.9540 | 1.9210 | 1.9319 | 1.9478 | 1.9541 |
| 10000169 | 5 000 084 | 1.9205 | 1.9312 | 1.9468 | 1.9531 | 1.9208 | 1.9317 | 1.9476 | 1.9539 |
| 20000033 | 10 000 016 | 1.9208 | 1.9315 | 1.9472 | 1.9536 | 1.9206 | 1.9317 | 1.9476 | 1.9539 |
| 20000069 | 10 000 034 | 1.9211 | 1.9320 | 1.9478 | 1.9542 | 1.9209 | 1.9319 | 1.9476 | 1.9540 |
| 20000077 | 10 000 038 | 1.9210 | 1.9319 | 1.9477 | 1.9541 | 1.9209 | 1.9320 | 1.9479 | 1.9542 |

Mean of the two norms over the three primes of a rung (‖A₊‖₂ / ‖A₋‖₂):

| n ≈ | τ = 0.2 | τ = 0.05 | τ = 0.01 | τ = 0.002 |
|---|---|---|---|---|
| 10³ | 1.8664 / 1.8978 | 1.8796 / 1.9119 | 1.8979 / 1.9236 | 1.9066 / 1.9294 |
| 10⁴ | 1.9083 / 1.9106 | 1.9229 / 1.9235 | 1.9399 / 1.9406 | 1.9460 / 1.9469 |
| 10⁵ | 1.9169 / 1.9180 | 1.9286 / 1.9296 | 1.9444 / 1.9454 | 1.9507 / 1.9517 |
| 10⁶ | 1.9206 / 1.9199 | 1.9318 / 1.9312 | 1.9477 / 1.9473 | 1.9541 / 1.9538 |
| 2·10⁶ | 1.9203 / 1.9203 | 1.9312 / 1.9313 | 1.9470 / 1.9472 | 1.9534 / 1.9535 |
| 5·10⁶ | 1.9205 / 1.9209 | 1.9314 / 1.9318 | 1.9472 / 1.9477 | 1.9535 / 1.9540 |
| 10⁷ | 1.9209 / 1.9208 | 1.9318 / 1.9318 | 1.9476 / 1.9477 | 1.9540 / 1.9540 |

Reading.
- **In n.** From n = 10⁶ to n = 10⁷ the rung means move by at most 0.0009 (0.05%), in no fixed direction (the rungs 2·10⁶ and 5·10⁶ lie between or below); the scatter between the three primes of a rung shrinks from ±0.04 at n ≈ 10³ to ±0.001 at n ≈ 10⁶ and ±0.0003 at n ≈ 5·10⁶ and n ≈ 10⁷, roughly like n^{−1/2}. A least-squares slope of log norm against log n is +0.0003 to +0.0004 over the 15 primes with n ≥ 10⁵ (+0.001 to +0.003 over all 21, dominated by the three small primes) and reflects the small upward drift of the mean between 10⁵ and 10⁶ (1.9507 → 1.9541 at τ = 0.002), which has stopped by 10⁶: the values are consistent with convergence to a limit, 1.9205, 1.9315, 1.9474, 1.9538 (±0.0006, the spread of the rung means for n ≥ 10⁶) at τ = 0.2, 0.05, 0.01, 0.002, the same for both signs. No growth is seen on four decades of n.
- **In τ.** At fixed n the norm increases as τ decreases, by 0.011, 0.016, 0.006 over the three steps 0.2 → 0.05 → 0.01 → 0.002 (n ≈ 5·10⁶): the increments shrink, consistent with a finite limit as τ → 0 at fixed n. The criterion needs boundedness in n at each fixed τ only.
- **Non-square orders (R3).** ‖A₊‖₂ / ‖A₋‖₂ at τ = 0.2, 0.05, 0.01, 0.002: 5⁹: 1.9232, 1.9360, 1.9525, 1.9585 / 1.9177, 1.9280, 1.9443, 1.9510 (its three primes: 1.9200–1.9208, 1.9307–1.9319, 1.9462–1.9482, 1.9525–1.9547 / 1.9198–1.9204, 1.9311–1.9324, 1.9469–1.9485, 1.9532–1.9547). 17⁵: 1.9161, 1.9261, 1.9421, 1.9490 / 1.9209, 1.9312, 1.9462, 1.9519 (primes: 1.9175–1.9189, 1.9287–1.9303, 1.9449–1.9465, 1.9511–1.9529 / 1.9196–1.9204, 1.9302–1.9308, 1.9463–1.9465, 1.9525–1.9530). 113³: 1.9193, 1.9297, 1.9450, 1.9510 / 1.9196, 1.9301, 1.9460, 1.9524 (primes: 1.9187–1.9216, 1.9299–1.9325, 1.9459–1.9483, 1.9523–1.9546 / 1.9189–1.9211, 1.9301–1.9323, 1.9459–1.9484, 1.9522–1.9548). The audit's values at τ = 0.05 (5⁹: 1.9280 and 1.936; 17⁵: 1.9312 and 1.926) are reproduced. 113³ is inside the range of its primes or below it by at most 0.07%; 5⁹ and 17⁵ are outside by 0.1–0.3% in the direction of their δ (plus norm high and minus norm low at 5⁹, where δ > 0; plus norm low at 17⁵, where δ < 0). Nothing here separates the non-square orders from primes in the boundedness question.
- **What this is.** Finite floating evidence that ‖A_±(τ)‖₂ is bounded, and apparently convergent, along primes for τ ∈ {0.2, 0.05, 0.01, 0.002}; it carries no asymptotic information by itself.

## 5. Square controls

All rows of this section are **[floating]** (`research/paley-196-l2nec-norms-squares.jsonl`, the 14 squares of R4, four τ, Anderson-accelerated solver, residual ≤ 10⁻¹⁰; the plain Picard solver of `smoothing.py` gives the same values at 701², §6). The Round 195 values at 701² and 1009² are reproduced (26.06 and 31.28 for ‖A₊‖₂, 1.4560 for ‖A₋‖₂, τ = 0.01).

### 5.1 σ = +: fails, and the size

| r | r mod 4 | n | ‖A₊‖₂ τ = 0.2 | τ = 0.05 | τ = 0.01 | τ = 0.002 |
|---|---|---|---|---|---|---|
| 41 | 1 | 840 | 4.869 | 5.921 | 6.242 | 6.308 |
| 97 | 1 | 4 704 | 7.311 | 9.118 | 9.659 | 9.770 |
| 229 | 1 | 26 220 | 11.096 | 14.012 | 14.877 | 15.055 |
| 389 | 1 | 75 660 | 14.465 | 18.279 | 19.407 | 19.639 |
| 701 | 1 | 245 700 | 19.359 | 24.536 | 26.064 | 26.378 |
| 1009 | 1 | 509 040 | 23.219 | 29.441 | 31.277 | 31.654 |
| 1409 | 1 | 992 640 | 27.450 | 34.799 | 36.966 | 37.411 |
| 43 | 3 | 924 | 4.825 | 6.021 | 6.386 | 6.462 |
| 103 | 3 | 5 304 | 7.498 | 9.389 | 9.954 | 10.070 |
| 227 | 3 | 25 764 | 11.033 | 13.947 | 14.811 | 14.989 |
| 383 | 3 | 73 344 | 14.328 | 18.131 | 19.255 | 19.487 |
| 691 | 3 | 238 740 | 19.216 | 24.359 | 25.877 | 26.189 |
| 1019 | 3 | 519 180 | 23.344 | 29.589 | 31.432 | 31.811 |
| 1399 | 3 | 978 600 | 27.327 | 34.668 | 36.833 | 37.278 |

Slope of log ‖A₊‖₂ against log n: 0.245–0.252 in both residue classes at every τ. The criterion's plus form fails at squares, as it must.

**The size.** The audit's prediction √((r − 1)W) (26.59 at 701², τ = 0.01) takes the subfield function 1_B with weight 1. The smoothed optimiser carries it with weight a < 1:

- **[proved]** By Lemma D with H = B: Σ_{x∈B} f_{+,τ}(x) ≥ ((r−1)/n) f̂₊(0) + τ(1 − (r−1)/n)²/(W − (r − 1)/f̂₊(0)), and Σf₊² ≥ (Σ_B f₊)²/(r − 1). Both are nearly equalities at squares **[floating]**: at the eight squares of the Lemma D check the mass on B exceeds the bound by at most 4·10⁻⁵ in relative size (f̂₊ is nearly constant on the nontrivial characters that are trivial on B: within 0.4% at r = 41, 43, 97, τ = 0.05), and (Σ_B f₊)²/(r − 1) is below Σf₊² by at most 1.2% (τ = 0.2), 0.06% (τ = 0.05), 2·10⁻⁵ (τ = 0.01).
- **[floating]** The value sits at the bottom of its interval: η = f̂₊(0) − (r − 1)/W lies in [0.192, 0.208], [0.0475, 0.0501], [0.0095, 0.0100], [0.0019, 0.0020] for τ = 0.2, 0.05, 0.01, 0.002 over all 14 squares, i.e. η ≈ τ, with no dependence on r. Inserting η = τ in (1.4) gives Σ_B f₊ ≈ (r − 1)/W² and ‖A₊‖₂² ≈ (r − 1)/W³.
- **[floating, heuristic]** A three-parameter ansatz f = a·1_B + b·δ + c·1_{D₊} with c = 2b/(r + 1) (the largest c allowed by λ_k ≥ −r), maximising (1.1) with the bulk term replaced by τ log b, gives a = (1 − τ)/(1 + τ), b = 2τ/(1 + τ), value (r − 1)/(1 + τ) + b, and

  ‖A₊(τ)‖₂² ≈ W[(r − 2)((1 − τ)/(1 + τ))² + 1 + (2τ/(1 + τ))²].

 It reproduces the measured norm to 2·10⁻⁵ (τ = 0.002), 1.2·10⁻⁴ (τ = 0.01), 6.6·10⁻⁴ (τ = 0.05) and 3.6·10⁻³ (τ = 0.2) in relative size for r ≥ 227, and to 3.5% at the worst (r = 41, τ = 0.2). At 701², τ = 0.01: ansatz 26.0637, measured 26.0642, audit's formula 26.59. The measured mass on B, Σ_B f₊ = 686.17, against (r − 1)(1 − τ)/(1 + τ) = 686.14.

So ‖A₊(τ)‖₂ ≈ ((1 − τ)/(1 + τ))·√(W(r − 1)): the subfield function with weight (1 − τ)/(1 + τ), plus a flat part of weight 2τ/(1 + τ) that costs nothing in ℓ².

### 5.2 σ = −: holds in both residue classes of r

| τ | ‖A₋‖₂, r ≡ 1 (mod 4): r = 41, 97, 229, 389, 701, 1009, 1409 | ‖A₋‖₂, r ≡ 3 (mod 4): r = 43, 103, 227, 383, 691, 1019, 1399 |
|---|---|---|
| 0.2 | 1.5611, 1.5791, 1.5843, 1.5854, 1.5867, 1.5868, 1.5871 | 1.5573, 1.5794, 1.5825, 1.5847, 1.5865, 1.5870, 1.5871 |
| 0.05 | 1.4643, 1.4789, 1.4828, 1.4835, 1.4845, 1.4845, 1.4847 | 1.4607, 1.4791, 1.4811, 1.4828, 1.4843, 1.4847, 1.4847 |
| 0.01 | 1.4371, 1.4508, 1.4544, 1.4551, 1.4560, 1.4560, 1.4562 | 1.4335, 1.4510, 1.4528, 1.4544, 1.4558, 1.4561, 1.4562 |
| 0.002 | 1.4316, 1.4451, 1.4487, 1.4493, 1.4502, 1.4502, 1.4504 | 1.4280, 1.4453, 1.4470, 1.4486, 1.4501, 1.4504, 1.4504 |

The two classes agree to 3·10⁻⁴ at the largest orders, and the values have converged in r to four digits. Function side: Σ_x f_{−,τ}(x)² tends to 2.099–2.100 for every τ (the flat function δ + 2·1_{D₋}/(r + 1) has 2 − 2/(r + 1)), so ‖A₋(τ)‖₂ → √(2.10·W); and the value sits at the **top** of its interval, θ₋ − f̂₋(0) = 0.120–0.125, 0.026, 0.005, 0.001 at τ = 0.2, 0.05, 0.01, 0.002, again independent of r. Both orders of limits are bounded on the range: r → ∞ at fixed τ (rows) and τ → 0 at fixed r (columns; 1.5871 → 1.4504 at 1409²).

### 5.3 The audit's remark on N² at r ≡ 1 (mod 4)

**The fact, now with a proof [proved].** Let q = r², N₁ = {u : u^{r+1} = 1} and N² = {w² : w ∈ N₁}, the subgroup of Q of order (r + 1)/2. *For u ∈ N² ∖ 1, χ_q(1 − u) = −χ_r(−1): it is −1 if r ≡ 1 (mod 4) and +1 if r ≡ 3 (mod 4).*

Proof. χ_q(x) = χ_r(N(x)) with N(x) = x^{r+1}. For u = w², w ∈ N₁, u ≠ 1: 1 − u = −w(w − w^{−1}), N(−w) = 1, and t = w − w^{−1} satisfies t^r = w^{−1} − w = −t ≠ 0. So N(t) = t·t^r = −t², where t² ∈ F_r (it is fixed by Frobenius) and t ∉ F_r, so t² is a non-square of F_r. Hence χ_q(1 − u) = χ_r(−t²) = −χ_r(−1). ∎

Consequences: for r ≡ 1 (mod 4), 1_{N²} ∈ F₋ with sum (r + 1)/2 = θ₋: it is an optimal −-feasible function with Σf² = (r + 1)/2, as the audit said. For r ≡ 3 (mod 4), N² is instead a clique: 1_{N²} ∈ F₊ with sum (r + 1)/2 < θ₊ = r − 1. (The numerical rows confirm both signs at all 14 squares of R4.)

**What the smoothing does with it [floating].** At the seven squares with r ≡ 1 (mod 4) the smoothed minus optimiser has Σ_{x∈N²} f_{−,τ}(x) = 2.35, 2.40, 2.31, 2.22, 2.32, 2.33, 2.30 (r = 41 … 1409, at τ = 0.2; between 2.35 and 2.36 at r = 41 over the four τ, and as stable at the other r), out of a total mass of (r + 1)/2: one unit at the identity and about 1.3 spread over the other (r − 1)/2 elements of N², against about 1 for the flat function δ + 2·1_{D₋}/(r + 1). The contribution of N² to Σf₋² is at most (2.4)²/((r+1)/2) → 0. (At r ≡ 3 (mod 4) the same holds for the plus optimiser on the clique N²: mass 2.00–2.10.)

**Why [proved + floating].** Lemma D says exactly when a smoothed optimiser concentrates on an optimal subgroup H: when its value is within o(√|H|) of the bottom |H|/W of its interval. At a square with r ≡ 1 (mod 4) both signs have an optimal subgroup (B for +, N² for −), and the two values are tied by f̂₊(0)f̂₋(0) = n/W = θ₊θ₋/W, so they cannot both be at the bottom. Measured (§5.1, §5.2): the plus value is at the bottom ((r − 1)/W + η, η ≈ τ), the minus value at the top ((r + 1)/2 − ε, ε between 0.5τ and 0.6τ). For the minus sign, (1.3) with H = N² then gives only Σ_{N²} f₋ ≥ 1.50 (computed: 1.500–1.502 at the four squares with r ≡ 1 of the check), which is no concentration. Which side goes to the bottom is not proved; it is the same open inequality as in §2.4.

**What this means for the criterion.**
1. A criterion phrased for arbitrary optimal or near-optimal −-feasible functions fails at squares with r ≡ 1 (mod 4), where (L) holds: 1_{N²} is optimal with Σf² = (r + 1)/2. **[proved]** The audit's remark is correct.
2. The smoothed criterion does hold there on the tested range, in both residue classes and in both orders of limits (§5.2). **[floating]** So a proof of the minus criterion has to use the smoothing: it has to show that f_{−,τ} is not 1_{N²}-like, and (1.2)–(1.3) are the exact form of that statement.
3. The smoothing does not, however, make the criterion necessary. In the families of §2 the optimum is carried by a single clique-type function and there is no flat optimal alternative for the weights to select: there the smoothed optimiser itself is ℓ²-unbounded while θ_σ ≤ √n. The squares with r ≡ 1 (mod 4) for σ = − are the benign case (a flat optimiser δ + 2·1_{D₋}/(r + 1) exists next to 1_{N²}); Propositions 1–3 are the other case.

## 6. Pipeline checks (old values, used only as checks) **[floating]**

| archive value | source | this call |
|---|---|---|
| 43², τ = 0.05, T = 128: d₋ = 0.009325726942201806, d₊ = 0.24302133457953962, H̄_T = 0.10899566411673242 | `data/signed-drift.csv` | 0.00932572694259563, 0.24302133458163067, 0.10899566411673234 |
| 389², τ = 0.05: d₊(128) = 0.3736310254806851, d₋(128) = 0.012737656797462821, d₊(512) = 0.33385135057194193, d₋(512) = 0.002917132878009382, H̄₅₁₂ = 0.04690182351443129 | `data/signed-drift.csv` | 0.3736310257565196, 0.012737656787041373, 0.3338513508219395, 0.0029171328764075358, 0.04690182351443125 |
| p = 9413, τ = 0.05: H̄₁₂₈ = 0.0008601904036092818, H̄₅₁₂ = 0.0007242208937069978, d₊(512) = 0.0050972124917514116 | `data/signed-drift.csv` | 0.000860190403609281, 0.0007242208937069984, 0.005097212491693578 |
| p = 151337, τ = 0.05: H̄₅₁₂ = −0.0007549788139539741, d₊(512) = 0.005199582518756497, d₋(512) = 0.005244899669012756 | `data/signed-drift.csv` | −0.0007549788139539704, 0.005199582518740671, 0.00524489966902676 |
| τ = 0.05, depth 1024: marked coordinate 0.63503 at 97², 0.00081 at p = 9413 | `research/iteration-parity.md` | z_{1024,0} = 0.6350318 and 0.00081076; stationary v₀ = 0.6350329 and 0.00081076 |
| 491417: ‖A₋‖₂ = 1.9171, 1.9277, 1.9435 (τ = 0.2, 0.05, 0.01); 1018097: 1.9190, 1.9304, 1.9468 | Round 195 report, §4 | identical to the four decimals; ‖A₊‖₂ at τ = 0.01: 1.9478 and 1.9472 (Round 195: 1.95) |
| 701², τ = 0.01: ‖A₊‖₂ = 26.06, ‖A₋‖₂ = 1.4560; 1009²: 31.28, 1.4560 | Round 195 report | 26.0642, 1.4560; 31.2767, 1.4560 |
| 5⁹: ‖A₋‖₂ = 1.9280, ‖A₊‖₂ = 1.936 (τ = 0.05); 17⁵: 1.9312, 1.926 | Round 195 audit | 1.9280, 1.9360; 1.9312, 1.9261 (arrays with the Round 195 SHA-256) |

H̄_T does not involve the stationary point and agrees to 15–16 digits; d_± involve it and agree to the stationary residual (the square rows above use the Anderson-accelerated solver, the archive the Picard iteration). Solvers: the Picard solver of the core module reproduces `smoothing.smoothing` to 3·10⁻¹⁵ in v at p = 9413 (same number of steps); the accelerated solver, used only for squares and models, agrees with Picard to 6·10⁻⁸ in ‖A₊‖₂ at 701² (four τ), and is accepted by the same residual test. Internal identities on every stationary row: the sector identities K A₊ = A₊ − c𝟏, K A₋ = −A₋ + c𝟏 hold to 9.2·10⁻¹¹ (maximum over the 409 stationary rows of this call: primes, non-squares, squares, models); the largest stationary residual is 1.0·10⁻¹⁰.

## 7. Summary by label

| statement | label |
|---|---|
| Lemma A (smoothed spectra = weighted analytic centres), Lemma B (value ≥ θ_σ/W), Lemma C (norm = ℓ² norm of the smoothed optimiser), Lemma D (identity (1.2), mass bound (1.3), consequence (1.4)) | proved here; elementary; checked by nobody else |
| Proposition 1 (`cliques`): θ₊ = θ₋ = √n, closed form, ‖A₊(τ)‖₂ ~ n^{1/4} | proved |
| Proposition 2 (`balanced`): θ₊ = θ₋ = √n, ‖A₊(τ)‖₂² ≥ √n/(2W) | proved |
| Proposition 3: θ₊ = r − 1, θ₋ = r + 1 in `twocopies` and `lex`; exact reduction of the norm to the square order | proved (θ± at squares from the archive) |
| ‖A₊(τ)‖₂ → ∞ along squares | floating (slope 0.245–0.252 on r ≤ 1409); conditional on the fixed-depth draft for τ ≤ 0.29; reduced by Lemma D to η = o(√r), measured η ≈ τ |
| N² ∖ 1 ⊂ D₋ for r ≡ 1, ⊂ D₊ for r ≡ 3 (mod 4) | proved |
| Fixed-depth parity (P) and marked cancellation | archive proof draft, field-general on my reading; not accepted in any record's own proof files; consistent with the numerics on every class |
| ‖A_±(τ)‖₂ bounded along primes | floating, n ≤ 10⁷, τ ≥ 0.002 |
| Planted-subgroup and random families | floating, exploratory |

## Verdict

**(i) Necessity, mission sense (supported = implied by the conclusion; refuted = a counter-model shows it is not).**

| sign | verdict | basis |
|---|---|---|
| σ = − (criterion for (L), `cand:theta-minus-upper-primes`) | **refuted** | Proof, not a numerical model: for the sign-flipped arrays of Propositions 1 and 2, θ₋ = θ₊ = √n exactly and ‖A₋(τ)‖₂ ≥ (√n/(2W))^{1/2} → ∞ for every τ > 0. |
| σ = + (criterion for (U), `cand:theta-plus-upper-primes`) | **refuted** | Proof: Propositions 1 and 2, θ₊ = θ₋ = √n exactly and ‖A₊(τ)‖₂ → ∞ for every τ > 0. In addition the two families of Proposition 3 built from Paley squares (θ₊ = r − 1 < √n exactly; growth of the norm floating and conditional). |

Scope of "refuted", to be read with it:
1. What is proved is that, along families of even sign arrays, θ_σ ≤ (1+o(1))√n (indeed θ₊ = θ₋ = √n) does not imply the criterion. The criterion is therefore stronger than its conclusion in the only sense available while (U) and (L) are open, and falls under admission rule 2 as the mission states it.
2. The counter-models are not Paley arrays. Each contains a subgroup clique (for σ = −, co-clique) of order ≍ √n that carries a fixed fraction of the smoothed optimiser, and none of them has fixed-depth parity (their marked coordinates at fixed depth do not tend to 0). Whether a family with fixed-depth parity, θ_σ ≤ (1+o(1))√n and unbounded norm exists is not proved; one exploratory point (a subgroup of order 1.05√n planted in a random array) suggests it does, at the boundary where a clique-type function just overtakes the generic optimum.
3. Nothing is decided about the implication along the primes themselves. What the criterion adds to its conclusion is exact: no ℓ²-concentration of the smoothed optimiser f_{σ,τ} (Lemma C), equivalently (Lemma D, when an optimal subgroup exists) the smoothed value does not sit at the bottom θ_σ/W of its interval. That is a second statement about primes, not a consequence of the first.

**(ii) The parity input.**
- Statement that turns the criterion into (U) / (L): (P) of §3.1, H̄_T → 0 at each fixed τ and T (`research/signed-drift.md`). It rests on the fixed-depth marked cancellation v^{(t)}_0 → 0, z^{(t)}_0 → 0 of `research/iteration-parity.md` and on the vanishing of fixed-degree odd moments of the bulk iterate from the same note. The mission's paraphrase is corrected in §3.2 (four points; the main one: the archive says the statement holds at squares, it does not show it failing there).
- Accepted record: none for the proof itself. `research/iteration-parity.md` is a proof draft carried as an inherited dependency (61 records). `research/round-38-acceptance.json` accepts the quantitative window of `research/vanishing-floor-38.md`, conditionally on that draft. No human review. In the mission's terms the parity statement is **not an accepted proof at primes**.
- Primality: not used by the draft (my reading, not an audit): it needs a finite field of odd characteristic with q ≡ 1 (mod 4). The archive states the package for all field orders q ≡ 1 (mod 4).
- Status at the controls (floating, this call): at fixed depth the parity quantity and the marked coordinates are of order n^{−1/2} at primes (21 primes, n = 10³ … 10⁶), at 5⁹, 17⁵, 113³ and at squares in both residue classes (14 squares, r ≤ 1409). At primes and non-squares the constant is bounded in T on the range; at squares it grows like 0.12·T. 5⁹ is larger than every prime computed (√n·z_{512,0} = 3.06 against at most 1.57), which is the Round 195 excess of δ = θ₊ − √n seen through v₀ ≈ 2δ/√n. No control fails.

**(iii) Extension.** Along the 21 primes of R1, ‖A₊(τ)‖₂ and ‖A₋(τ)‖₂ are flat from n = 10⁶ to n = 10⁷ at τ = 0.2, 0.05, 0.01, 0.002 (1.9205, 1.9315, 1.9474, 1.9538 to ±0.0006), with prime-to-prime scatter shrinking like n^{−1/2}. Finite floating evidence, both signs.

**Square controls.** σ = + fails at all 14 squares (slope 0.245–0.252), with ‖A₊(τ)‖₂ ≈ ((1 − τ)/(1 + τ))(W(r − 1))^{1/2} (26.064 measured, 26.064 from this formula, 26.59 from the audit's, at 701², τ = 0.01). σ = − holds in both residue classes (1.4847 at τ = 0.05, converged in r to four digits). The audit's remark on N² is correct and now proved; the smoothed optimiser puts a bounded mass (2.2–2.4) on N², and Lemma D explains the mechanism.

**For the coordinator's decision table.** Part (i) is "refuted" for both signs. Independently of that, the "inconclusive" clause also applies to the route as a whole, because the parity input is a draft and not an accepted proof: the route would have had two open inputs even if the criterion had been necessary. This report proposes no proof attempt on the criterion.

One observation that the coordinator may want to weigh against a plain "set aside" (my opinion, not a finding): on all Paley-type data the criterion separates exactly as the target does (it holds for both signs at primes up to n = 10⁷ and at the three non-square prime powers near n = 10⁶, and fails exactly for the sign and at the orders where the target fails, the squares), and in the random-plus-planted family it fails only where (U) fails or at its boundary. The counter-models show that this cannot be derived from the conclusion; they do not show that the criterion is false at primes.

## Replay

From the repository root; `.venv/bin/python` (numpy 2.3.5, scipy 1.16.3), nothing installed; `theta.py`, `smoothing.py`, `square_control.py`, `research/paley-195-nsscan-field.py` are imported unmodified. Each job is one single-core process; the report ran them in parallel. Do not edit `research/paley-196-l2nec-run.sh` while a job started from it is running (the shell re-reads the file).

```sh
# self-check of the core: sign array and Picard solver against theta.py / smoothing.py at p = 9413 (2 s)
.venv/bin/python -B research/paley-196-l2nec-core.py
# pipeline checks (§6), exact-statement checks (Propositions 1-3, ansatz), Lemma D check (about 3 min)
sh research/paley-196-l2nec-run.sh pipeline checks seesaw
# counter-models, random arrays, planted subgroup (about 25 min, 10 min, 5 min, 20 min)
sh research/paley-196-l2nec-run.sh models models-random models-planted models-planted-boundary
# squares: norms and parity (about 35 min, 20 min)
sh research/paley-196-l2nec-run.sh squares-norms parity-squares
# non-square orders with matched primes, parity ladder (about 40 min, 45 min, 15 min)
sh research/paley-196-l2nec-run.sh parity-ns ns parity-ladder
# prime ladder (about 35 min; 40 min per prime at 5e6; 60 to 150 min per prime at 1e7, depending on the factorisation of n)
sh research/paley-196-l2nec-run.sh ladder-small ladder-5e6a ladder-5e6b ladder-5e6c ladder-1e7a ladder-1e7b ladder-1e7c
# tables
.venv/bin/python -B research/paley-196-l2nec-tables.py > research/paley-196-l2nec-tables.md
```

`L2NEC_FULL_SEARCH=1` rebuilds 5⁹, 17⁵, 113³ with the modulus search of construction A′ (40 min, 9 min, 1 min) instead of the recorded moduli.

Files: `research/paley-196-l2nec-core.py` (objects, solvers), `-norms.py`, `-parity.py`, `-models.py`, `-reduction-check.py`, `-seesaw-check.py`, `-tables.py`, `-run.sh`; outputs `research/paley-196-l2nec-*.jsonl` (about 1.2 MB in all, no arrays) and `research/paley-196-l2nec-tables.md`.

## Not done

- **Nothing is proved about primes.** Part (i) is decided for families of even sign arrays only. No argument is given, in either direction, for the implication along primes.
- **No counter-model with fixed-depth parity.** All four families with exact θ fail fixed-depth cancellation. The planted-subgroup family is floating, one seed, and its boundary case is a single point (h = 400, c = 1.05); two runs at h = 1600 were stopped unfinished.
- **Growth of ‖A₊‖₂ at squares is not proved unconditionally**, only reduced to η = f̂₊(0) − (r − 1)/W = o(√r) (Lemma D); so the divergence in Proposition 3 is floating / conditional. Which sign's smoothed value goes to the bottom of its interval at squares is not proved.
- **The fixed-depth draft was not audited.** §3.4 is a reading of what the argument uses. The deduction of the bulk half of (P) from the draft is written out neither in the archive nor here.
- **No certification.** Everything numerical is float64 with stationary residual ≤ 10⁻¹⁰, not enclosed. θ of the random and planted arrays is known only through the bracket from A₊(0); θ of the explicit models is exact by proof and checked by floating LP only at n ≤ 3000.
- **Ranges.** Parity quantities: τ ∈ {0.05, 0.01}, T ≤ 512, primes with n ≤ 10⁶ (not at 5·10⁶ or 10⁷), three matched primes per non-square order (no test of a difference in scale is possible). Norms: τ ≥ 0.002; squares r ≤ 1409; three primes per rung.
- **The ansatz of §5.1** is a heuristic that fits to 10⁻⁴; its next-order term and the constant ε ≈ 0.5τ–0.6τ on the minus side are not explained.
- **Drift d_σ(T)** at primes was computed only for n ≤ 10⁶ and as a by-product; no claim is made about the drift form beyond §2.7.
- The lexicographic family lives on Z/n₁ × Z/2; a cyclic family that is both balanced and has a flat sign spectrum was not found.

