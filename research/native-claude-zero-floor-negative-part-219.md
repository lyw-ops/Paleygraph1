# Round 219 proof lane: zero-floor negative part

Author: native Claude research worker (an agent, Claude Fable 5.2, fresh context), 2026-11-27. Call `zero-floor-negative-part-proof`, obligation `cand:zero-floor-negative-part`.

**Status.** An agent report. It is not human acceptance and not mathematical certification. "Proof" below means an argument I wrote out and checked line by line; nobody else has reviewed it. Every claim is labelled as a proof, a floating-point diagnostic or a heuristic; there is no exact or interval computation in this report. The target `cand:zero-floor-negative-part` is **not** proved and not refuted here. The theta limit remains open. I did not read `research/gpt-zero-floor-mass-trajectory-219.md` or any `research/paley-219-mass-trajectory-*` file.

**Result in brief.**

1. Proposition D2 of the round-218 audit holds as written. I rederived every step; the constant can be taken as `c = 4` for all primes `p ≥ 13`.
2. The target (Z) is left open. Two new exact statements bracket it (both proved, Sections 4 and 5):
   - **Necessary.** (Z) implies `limsup κ_p·ρ_b ≤ 1`, where `κ_p = ϑ_-/√n` is the normalized Fourier-LP value on the minus support and `ρ_b` is the time average over `[0, 4T)` of the zero-floor root activation `A_{+,t}(0)`. The inequality behind it is sharp on both comparison families: it reproduces their critical constant `8√2(√2−1)² = 1.941` in `n^(7/6)`.
   - **Sufficient.** (Z) holds along every sequence of primes on which the theta-optimal pair has `ℓ²` size `D_p² = o(n^(1/6))`, where `D_p` is the distance from 0 to the fixed-point set of the zero-floor map. In fact `‖z_t‖₂ ≤ 2D_p` for all `t`, and one identity bounds all the round's budgets by `D_p²`.
3. The least open estimate is therefore static: `D_p² = o(n^(1/6))`. The elementary bound is `D_p² ≤ 2√p`. In double precision the orbit limit has squared norm between 5.05 and 5.72 at the twelve primes computed (541 to 1000033), and at the eight of them below 10100 it equals the linear-programming optimum. At square orders the same quantity is about `√(2n)`.

## 1. Setting and notation

`p ≡ 1 mod 4` is prime, `Q` the nonzero squares, `n = |Q| = (p−1)/2`. Frequencies are the characters of `Q`, identified with `ℤ_n`; the root `0` is the trivial character. `s(a) = χ(1−a)` on `Q`, so `s(1) = 0` and `s = ±1` elsewhere, with `#{s=+1} = n/2 − 1` and `#{s=−1} = n/2`. `K = F diag(s) F⁻¹`, `K_{ij} = λ_{i−j}/n` with `λ = Fs`, `λ_0 = −1`, `|λ_k| ≤ √p`. `J` is the projection on constants. `K = Kᵀ`, `K𝟙 = 0`, `K² = I − J`. `P_σ = (I − J + σK)/2` for `σ = ±1`; `P_+ + P_- + J = I`. In positions `P_σ` is multiplication by `𝟙_{s=σ}` and `J` is multiplication by `𝟙_{a=1}`.

Window: `T = ⌈n^(1/3)⌉`, `τ = 1/T`, `a = ⌊√T⌋`, `b = 4T`, `d = b − a`.

Zero-floor orbit: `z_0 = 0`, `φ_t(0) = √(z_t(0)² + 4)`, `φ_t(i) = |z_t(i)|` for `i ≠ 0`, `z_{t+1} = (z_t + Kφ_t)/2`. `y_t = √n z_t`, `g_t = ‖φ_t‖₁/(2√n)`, `δ_t = z_{t+1} − z_t`, `A_{σ,t} = (φ_t + σz_t)/2 ≥ 0`. So `A_{σ,t}(i) = (σz_t(i))_+` off the root, `A_{+,t}(0)A_{-,t}(0) = 1`, and `A_{σ,t}(0) = e^{σγ_t}` with `γ_t = arsinh(z_t(0)/2)`. All `z_t` have mean zero. Norms are counting norms.

The target is

    (Z)   for every fixed η > 0:   S_p(η) := Σ_{i≠0} ( (−y_b(i))_+ − ηd )_+²  =  o(n^(7/6)).

## 2. Recheck of proposition D2

**Statement (audit, Section D2).** With the positive-floor orbit (`w_0 = 1`, `w_i = τ/n`), `E`, `U` as in the negative-spectrum draft, `x_i = (−y_b⁰(i))_+` and `C_i = |y_a⁰(i)| + Σ_{a<t<b} A*^τ_{+,t}(i)`: off the root `E_i − U_i = (x_i − C_i)/d + ρ_i`, `C_i ≥ 0`, `‖ρ‖₂ ≤ c·n^(1/6)·log(2+T)`; `E_0 − U_0 < 0` for large `p`; hence the tail follows from (Z); and each of (a), (b), (c) implies (Z).

**Finding: it holds as written.** I rederived each ingredient from the definitions, without using the audit's derivations.

1. `R_+ = U − E`. From `z + Kφ = (I+K)A_+ − (I−K)A_-` and `Jz_t = 0`: `z_{t+1} = P_+A_{+,t} − P_-A_{-,t}` (this is (3.1) below, valid at any floor). So `P_-(z_{t+1} − z_t) = −P_-A_{+,t}`, `(J+P_+)Ā_+ = Ā_+ + P_-Δz/d`, and shifting the average by one step gives `R_+ = U − (√n/2d)(KΔz + φ_b − φ_a)`. ✓
2. Terminal formula. `Ky_t = r_t + ψ_t − 2g_t𝟙` with `r_t := Ky_t − (I−J)ψ_t`. Substituting, `E − U = [A*_{-,b} − ψ_a − Σ_{a<t<b}A*_{+,t}]/d − (g_b−g_a)/d·𝟙 + (r_b−r_a)/(2d)`. ✓ (exact)
3. `r_t = −2√n·Kδ_t` because `Kψ_t = 2y_{t+1} − y_t` and `K² = I − J`. The map `z ↦ (z + KΦ(z))/2` is firmly nonexpansive, so `‖δ_t‖` is nonincreasing and `‖δ_t‖ ≤ ‖δ_0‖ = ‖Kφ_0‖/2 ≤ √W`. Hence `‖r_t‖₂ ≤ 2√(nW)`. ✓
4. Activation errors off the root: `0 ≤ A*^τ_{-,b} − (−y_b^τ)_+ ≤ √τ` and `0 ≤ ψ_a^τ − |y_a^τ| ≤ 2√τ` (elementary, from `ψ = √(y² + 4τ)`). ✓
5. Cross-floor bound. With `D_t = z_t^τ − z_t⁰`, `V_t = φ_t^τ − φ_t⁰`: `D_{t+1} = (D_t + KV_t)/2`, so `‖D_{t+1}‖² + ‖D_{t+1} − D_t‖² = (‖D_t‖² + ‖V_t‖² − ‖JV_t‖²)/2`, and `‖V_t‖² − ‖D_t‖² = 4τ(1−1/n) − 2Q_t` with `Q_t ≥ 0`. Hence `‖D_t‖² ≤ 2tτ(1−1/n)`: `‖y_b^τ − y_b⁰‖₂ ≤ √(8n)`, `‖y_a^τ − y_a⁰‖₂ ≤ √(2na/T)`. ✓
6. Mass bound (R8 (12)). I rechecked the two-time identity (5), the lag budget (8) and the dyadic telescope (11) of `research/astra-iterate-8.md`; `g_t ≤ √W(√2 + ⌈log₂t⌉/2)` holds for `t ≥ 1` at every weight vector. ✓
7. Assembling: off the root

       ρ = [A*^τ_{-,b} − x]/d − [ψ_a^τ − |y_a⁰|]/d − (g_b − g_a)/d·𝟙 + (r_b − r_a)/(2d),

   so `‖ρ‖₂ ≤ [3√(nτ) + √(8n) + √(2na/T) + √n|g_b−g_a| + 2√(nW)]/d`, as the audit states. With `d ≥ 3T ≥ 3n^(1/3)`, `W ≤ 2`, `T ≥ 2` this is at most `(n^(1/6)/3)(14.2 + 1.02·ln T) ≤ 3.8·n^(1/6)·log(2+T)` for every prime `p ≥ 13`. ✓
8. `C_i ≥ 0` is immediate. Root: `m = R_+(0)/√n ≥ c_p/(g + C_pε_p) − ε_p` (I rechecked `⟨L_+,R_-⟩ = ng`, `L_+ ≥ 0`, `L_+(0) = 1 + (n−2)/(√p+1)`, `‖L_+‖₂² ≈ 2n`, `ε_p ≤ √(2W/d)`), so `E_0 − U_0 = −R_+(0) < 0` for large `p`. ✓
9. Consequence: `(u + v − η)_+ ≤ (u − η)_+ + |v|` and `C ≥ 0` give `(Σ_i(E_i−U_i−η)_+²)^(1/2) ≤ (Σ_{i≠0}(x_i/d−η)_+²)^(1/2) + ‖ρ‖₂`, and `‖ρ‖₂ = o(n^(1/4))`. (a), (b), (c) each imply (Z): (a) and (c) because `S_p(η) ≤ ‖(−y_b)_+‖² ≤ n‖z_b‖²`; (b) because the hinge then vanishes for large `p`. ✓

No error found. Two remarks that change nothing: the remainder is far below its bound in the sample (`‖ρ‖₂` between 0.24 and 0.48, see below), and form (c) is a consequence of, not equivalent to, a bound on `Σ_{t<4T}(1−g_t²)` (the task wording says "i.e."; the audit's formula with `−Σ‖δ_t‖²` is the exact one).

**Floating-point check** (`d2` subcommand, own implementation, eleven primes). Columns: residual of `R_+ = U − E`; residual of the decomposition in step 7; `‖ρ‖₂`; the bound of step 7 with the proved mass bound; the largest ratios measured-over-proved for the mass bound, the cross-floor bound and `‖r_t‖`; the mark `m`; the smallest slack of the displayed tail inequality over `η ∈ {0.005, 0.02, 0.1}`.

| p | T | res `R_+=U−E` | res ρ | `‖ρ‖₂` | proved bound | R8 ratio | cross ratio | r ratio | m | min slack |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 13 | 2 | 2.2e-16 | 1.4e-16 | 0.243 | 4.13 | 0.633 | 0.083 | 0.252 | 0.881 | 0.575 |
| 101 | 4 | 8.9e-16 | 6.1e-16 | 0.328 | 5.74 | 0.508 | 0.028 | 0.217 | 0.904 | 0.674 |
| 1009 | 8 | 3.6e-15 | 8.5e-16 | 0.428 | 8.13 | 0.421 | 0.029 | 0.280 | 0.982 | 0.602 |
| 1013 | 8 | 3.6e-15 | 9.9e-16 | 0.441 | 8.15 | 0.420 | 0.033 | 0.286 | 0.981 | 0.780 |
| 10009 | 18 | 1.4e-14 | 1.5e-15 | 0.402 | 11.76 | 0.379 | 0.026 | 0.177 | 0.992 | 0.402 |
| 10037 | 18 | 1.4e-14 | 1.8e-15 | 0.402 | 11.78 | 0.379 | 0.024 | 0.176 | 0.998 | 0.415 |
| 100049 | 37 | 2.8e-14 | 2.1e-15 | 0.447 | 17.96 | 0.367 | 0.019 | 0.141 | 1.002 | 0.447 |
| 100069 | 37 | 2.8e-14 | 1.9e-15 | 0.442 | 17.97 | 0.367 | 0.019 | 0.141 | 0.997 | 0.442 |
| 1000033 | 80 | 3.4e-13 | 2.2e-15 | 0.474 | 26.23 | 0.362 | 0.014 | 0.120 | 1.001 | 0.474 |
| 1000037 | 80 | 1.1e-13 | 2.4e-15 | 0.472 | 26.23 | 0.362 | 0.014 | 0.120 | 1.001 | 0.472 |
| 3162317 | 117 | 8.9e-14 | 2.6e-15 | 0.476 | 31.48 | 0.362 | 0.012 | 0.103 | 0.999 | 0.476 |

`C_i > 1.5` off the root and `E_0 − U_0 < 0` in every row. `‖ρ‖₂/n^(1/4)` runs from 0.090 (`p = 1009`) to 0.0134 (`p = 3162317`), the range the audit reports.

## 3. Three structural facts

(3.1), Lemma 3.2 and the forward half of Lemma 3.3 hold for every real symmetric `K` with `K𝟙 = 0` and `K² = I − J`, at zero floor. Nothing in them is specific to primes. The existence of fixed points uses strong duality for the Paley Fourier LPs.

**(3.1) Projection form.** `z_{t+1} = P_+A_{+,t} − P_-A_{-,t}`.

*Proof.* `z + Kφ = (A_+ − A_-) + K(A_+ + A_-) = (I+K)A_+ − (I−K)A_-`, `(I ± K)/2 = P_± + J/2`, and `J(A_+ − A_-) = Jz_t = 0`. ∎

**Cones.** For `σ = ±1` let `𝒞_σ = {v ≥ 0 : P_{−σ}v = 0}`. In positions these are the nonnegative spectra of functions supported on `{1} ∪ {s = σ}`. Write `ϑ_σ = max{v(0)/mean(v) : v ∈ 𝒞_σ}`, the value of the Fourier LP on that support (in the repository's convention `ϑ_+ = ϑ(H̄)`, see `research/smoothing.md`), and

    κ_p := ϑ_-/√n = max{ v(0) : v ∈ 𝒞_-, Σ_i v(i) = √n }.

Two elementary facts. For `u ∈ 𝒞_+`, `v ∈ 𝒞_-`: `⟨u,v⟩ = n·mean(u)·mean(v)` (Parseval; the position supports meet only at `a = 1`), hence `ϑ_+ϑ_- ≤ n`. For `v ∈ 𝒞_-` with `Σv = √n`: `v = Jv − Kv`, so by the entry bound `v(k) ≤ (1+√p)/√n` and `Σ_{i≠0}v(i)² ≤ 1 + √p`.

**Lemma 3.2 (drift on cone directions; proof).** For every vector `v` with `P_+v = 0` (no sign condition) and every `t`,

    ⟨z_{t+1} − z_t, v⟩ = √n·mean(v)·g_t − ⟨A_{+,t}, v⟩.

For every `u` with `P_-u = 0`: `⟨z_{t+1} − z_t, u⟩ = ⟨A_{-,t}, u⟩ − √n·mean(u)·g_t`.

*Proof.* By (3.1), `⟨z_{t+1},v⟩ = −⟨A_{-,t},P_-v⟩ = −⟨A_{-,t},v − Jv⟩ = −⟨A_{-,t},v⟩ + mean(v)·ΣA_{-,t}`, and `Σ_iA_{-,t}(i) = ‖φ_t‖₁/2 = √n g_t`. Subtract `⟨z_t,v⟩ = ⟨A_{+,t},v⟩ − ⟨A_{-,t},v⟩`. The second statement is symmetric. ∎

So a direction `v ∈ 𝒞_-` is pushed down only by positive occupation of its own support, the root included, and is pushed up at the rate `g_t` otherwise.

**Lemma 3.3 (fixed points; proof given strong duality).** `z*` is a fixed point of the zero-floor map `F(z) = (z + KΦ(z))/2` if and only if `Jz* = 0`, `u* = A_+(z*) ∈ 𝒞_+` and `v* = A_-(z*) ∈ 𝒞_-`. Then `u*v* = e_0`, both means are `1/√n`, `g* = 1`, the pair is theta-optimal, and `z*(0) = 1/κ_p − κ_p`, `γ* = −log κ_p`. Conversely every optimal pair, scaled to mean `1/√n`, gives a fixed point. With `F_±` the position functions normalized by `F_±(1) = 1`,

    ‖z*‖₂² = ‖u*‖² + ‖v*‖² − 2 = Σ_{a≠1} ( F_+(a)² + F_-(a)² ).

*Proof.* `F(z) = z` forces `Jz = 0` and, by (3.1) and `z = A_+ − A_-`, `(J+P_-)A_+ = (J+P_+)A_-`; applying `P_-` and `P_+` gives `P_-A_+ = 0 = P_+A_-`; conversely these three conditions give `F(z) = (A_+ − JA_+) − (A_- − JA_-) = z − Jz = z`. Then `⟨u*,v*⟩ = 1 = n·mean²` gives the mean, and `u*(0)v*(0) = 1` gives `ϑ_+ϑ_- ≥ n`, so the pair is optimal. Conversely, for an optimal pair with `ϑ_+ϑ_- = n` (the Lovász product identity for the two complementary Cayley graphs on `Q`; the repository's "complementary product identity"), `⟨u,v⟩ = 1 = u(0)v(0)` forces `u(i)v(i) = 0` off the root, so `Φ(u−v) = u+v` and `F(u−v) = (u − v + (u − Ju) − (v − Jv))/2 = u − v`. ∎

Let `Fix` be the fixed-point set (closed, convex, nonempty) and

    D_p := min{ ‖z*‖₂ : z* ∈ Fix }.

Cauchy–Schwarz on the two supports gives `D_p² ≥ 2[(ϑ_+−1)² + (ϑ_-−1)²]/n ≥ 4 − O(n^(−1/2))`. The entry bound gives `D_p² ≤ 2√p`.

## 4. A necessary condition, sharp on both comparison families

**Theorem 4.1 (proof).** Let `K` be as in Section 3, `N ≥ 1`, `h ≥ 0`, and `v ∈ 𝒞_-` with `Σ_iv(i) = √n`, `v ≠ v(0)e_0`. Then

    ( Σ_{i≠0} ( (−y_N(i))_+ − h )_+² )^(1/2)
        ≥  (√n / ‖v‖_{2,i≠0}) · [ Σ_{t<N} ( v(0)·A_{+,t}(0) − g_t ) − h − v(0)·(−z_N(0))_+ ].

*Proof.* Sum Lemma 3.2 over `t < N` and drop the bulk occupation `Σ_{i≠0}A_{+,t}(i)v(i) ≥ 0`: `−⟨z_N,v⟩ ≥ Σ_{t<N}(v(0)A_{+,t}(0) − g_t)`. On the other side `−⟨z_N,v⟩ ≤ v(0)(−z_N(0))_+ + Σ_{i≠0}v(i)(z_N(i))_-`, and `(z_N)_- ≤ ((z_N)_- − h/√n)_+ + h/√n` with `Σ_{i≠0}v(i) ≤ √n`. Cauchy–Schwarz and multiplication by `√n` finish. ∎

**Corollary 4.2 (proof; primes, the round's window).** Put `ρ_b := (1/b)Σ_{t<b}A_{+,t}(0)`. Since `Σ_{t<b}g_t² ≤ b`, `|z_b(0)| ≤ √(2b)`, `d ≤ b` and `‖v‖²_{2,i≠0} ≤ 1+√p`, taking the optimal `v` gives for every `η ≥ 0`

    S_p(η)  ≥  ( n b² / (1+√p) ) · ( κ_p ρ_b − 1 − η − κ_p√(2/b) )_+² ,     n b²/(1+√p) = 8√2·n^(7/6)·(1+o(1)).

Hence **(Z) implies `limsup_p κ_p ρ_b ≤ 1`**. Equivalently `ϑ_+ ≥ (ρ_b − o(1))√n`.

What is known unconditionally is `κ_p ≤ √2 + o(1)` and `ρ_b ≥ 1/√2 − o(1)` (the same argument as the audit's mark bound), so the corollary is consistent with everything proved and gives no contradiction. It says what a proof of (Z) must contain: a bound on the product of the theta value on the minus support and the averaged root activation. In the sample `ρ_b` lies between 0.98 and 1.008.

**Sharpness on the comparison families.**

- *Reverse side of square orders* `q = r²` (multiplier `−K`). `A` = characters trivial on `𝔽_r^×`, `|A| = (r+1)/2`; `v = (√n/|A|)𝟙_A ∈ 𝒞_-`, `v(0) = 2√n/(r+1) → √2`, `‖v‖²_{2,i≠0} = n(|A|−1)/|A|² ≈ √(2n)`.
- *Walsh five-cell reflection.* `v = (√n/m)𝟙_{A_0} ∈ 𝒞_-` (because `KV = −V`, `K𝟙 = 0`), `v(r_0) = √2`, `‖v‖²_{2,i≠r_0} = 2(m−1) ≈ √(2n)`.

In both, Theorem 4.1 gives `S(η) ≥ 8√2·n^(7/6)·(√2·ρ_b − ḡ − η − o(1))_+²`. For the Walsh family the signed-sector draft proves `z_t(r_0) = O(√(T/m))` for `t ≤ b`, so `ρ_b → 1`, and with `ḡ ≤ 1` this is a **proof** that `liminf S(η)/n^(7/6) ≥ 8√2(√2−1−η)²` there (`1.941` at `η = 0`); it agrees with the draft's tail bound `(√2−1−η)²/√2` after division by `d²√n`. For the square orders `ρ_b → 1` is a measurement here, not a proof. Floating-point comparison (`cone` subcommand), lower bound of Theorem 4.1 against the actual `S(η)`, both divided by `n^(7/6)`:

| instance | n | `v(0)` | `ρ_b` | `ḡ` | lower, η=0 | actual, η=0 | lower, η=0.005 | actual, η=0.005 | lower, η=0.1 | actual, η=0.1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| square 31², reverse | 480 | 1.3693 | 0.9548 | 0.8971 | 2.107 | 2.373 | 2.058 | 2.281 | 1.240 | 1.293 |
| square 97², reverse | 4704 | 1.3997 | 0.9733 | 0.9363 | 2.156 | 2.451 | 2.109 | 2.317 | 1.305 | 1.324 |
| square 313², reverse | 48984 | 1.4097 | 0.9807 | 0.9636 | 2.042 | 2.322 | 1.995 | 2.135 | 1.212 | 1.218 |
| square 997², reverse | 497004 | 1.4128 | 0.9862 | 0.9787 | 1.988 | 2.214 | 1.942 | 1.987 | 1.163 | 1.164 |
| Walsh m=8 | 128 | 1.4142 | 0.9180 | 0.8705 | 3.088 | 3.112 | 3.020 | 3.039 | 1.863 | 1.999 |
| Walsh m=16 | 512 | 1.4142 | 0.9482 | 0.9034 | 2.222 | 2.363 | 2.174 | 2.275 | 1.357 | 1.405 |
| Walsh m=32 | 2048 | 1.4142 | 0.9613 | 0.9309 | 2.207 | 2.388 | 2.158 | 2.271 | 1.336 | 1.360 |
| prime 1009, LP-optimal `v` | 504 | 1.0091 | 0.9898 | 0.9275 | 0.715 | 0.869 | 0.624 | 0.772 | 0 | 0.019 |
| prime 10009, LP-optimal `v` | 5004 | 1.0072 | 0.9932 | 0.9650 | 0.562 | 0.661 | 0.420 | 0.513 | 0 | 0 |
| prime 10037, LP-optimal `v` | 5018 | 1.0003 | 0.9996 | 0.9641 | 0.561 | 0.693 | 0.423 | 0.544 | 0 | 0.00004 |

The bound captures 88% to 99.9% of the actual quantity on the failing families (at `m = 4` the two agree to all digits printed at `η = 0`). At primes both sides at small `η` are the bulk value `‖(−y_b)_+‖² ≈ 2.8n`, which is `o(n^(7/6))`; the positive bracket there comes from the initial mass deficit `Σ_{t<b}(1−g_t) ≈ 2.3`, not from `κ_p > 1`. The identity of Lemma 3.2 was checked on 37 (instance, vector) pairs, including subgroup vectors `(m/√n)𝟙_{mℤ_n}` at primes where a multiplicative subgroup of order `m` lies in `{s=−1} ∪ {1}` (`m = 9` at 541 and 757, `m = 15` at 4861, `m = 21` at 51913); the largest residual is `4.3·10⁻¹³`.

## 5. A sufficient static condition, and what it controls

**Two-point identity (proof; R8 (5) for arbitrary points).** For `x, y ∈ ℝⁿ` let `m(x) = ‖Φ(x)‖₁/(2√n)` and `Q(x,y) = Σ_i(Φ_i(x)Φ_i(y) − x_iy_i − 4w_i) ≥ 0`. Then

    ‖Fx − Fy‖² + ‖(x − Fx) − (y − Fy)‖² + Q(x,y) + 2(m(x) − m(y))² = ‖x − y‖².

*Proof.* The two vectors are `(v ± Ka)/2` with `v = x − y`, `a = Φ(x) − Φ(y)`; their squared norms add to `(‖v‖² + ‖a‖² − ⟨j,a⟩²)/2`, `‖v‖² − ‖a‖² = 2Q(x,y)`, `⟨j,a⟩ = 2(m(x) − m(y))`. ∎

**Theorem 5.1 (proof).** Let `z* ∈ Fix`, `u* = (z*)_+`, `v* = (z*)_-` off the root. Then for every `N`

    Σ_{t<N} [ ‖δ_t‖² + Q(z_t, z*) + 2(g_t − 1)² ]  =  ‖z*‖² − ‖z_N − z*‖²  ≤  ‖z*‖²,

with `Q(z_t,z*) = 4(cosh(γ_t − γ*) − 1) + 2Σ_{i≠0}[ v*(i)(z_t(i))_+ + u*(i)(z_t(i))_- ]`. Consequently, with `D = ‖z*‖`:

1. `‖z_t − z*‖` is nonincreasing and `‖z_t‖₂ ≤ 2D` for all `t`;
2. `Σ_t‖δ_t‖² ≤ D²` and `‖δ_t‖² ≤ D²/(t+1)`;
3. `Σ_t(g_t − 1)² ≤ D²/2`, and `Σ_{t<N}(1 − g_t²) = (‖z_N‖² + Σ_{t<N}‖δ_t‖²)/2 ≤ 5D²/2`;
4. `Σ_t(γ_t + log κ_p)² ≤ D²/2`: the root coordinate converges to the theta value in `ℓ²(t)`;
5. `Σ_tΣ_{i≠0}[v*(i)(z_t(i))_+ + u*(i)(z_t(i))_-] ≤ D²/2`;
6. for every `N` and `h ≥ 0`: `(Σ_{i≠0}((−y_N(i))_+ − h)_+²)^(1/2) ≤ √n(‖z_N − z*‖ + ‖(v* − h/√n)_+‖) ≤ 2√n·D`.

*Proof.* Apply the identity to `x = z_t`, `y = z*` (`Fz* = z*`, `m(z*) = 1`) and sum. At the root `Φ = 2cosh γ`, `z = 2 sinh γ`; off the root `|x||y| − xy` is twice the product when the signs differ. Items 1 to 5 follow, with `‖δ_t‖` nonincreasing and `cosh x − 1 ≥ x²/2`. Item 6: `(z_N)_- ≤ |z_N − z*| + v*` off the root, and `(α + β − c)_+ ≤ α + (β − c)_+`. ∎

**Corollary 5.2 (proof).** `S_p(η) ≤ 4n·D_p²` for every `η ≥ 0` and every prime. So (Z), and its forms (a) and (c), hold along every sequence of primes with

    (S)    D_p² = o(n^(1/6)),   D_p² = min over theta-optimal pairs of Σ_{a≠1}(F_+(a)² + F_-(a)²).

Moreover `sup_t ‖z_t‖ ≥ D_p` always (a bounded orbit of an averaged map converges to a fixed point), so (S) is **equivalent** to the all-time form of (c): `sup_t ‖z_t‖₂² = o(n^(1/6))`. (Z) at the single time `4T` is weaker.

**Two variants (proofs).**

- *Approximate fixed point.* For any `z′`, nonexpansiveness gives `‖z_t‖ ≤ 2‖z′‖ + t·‖F(z′) − z′‖`. If `z′ = u − v` with `u ∈ 𝒞_+`, `v ∈ 𝒞_-` of equal means and `u(0)v(0) = 1`, then `F(z′) − z′ = −K·min(u,v)𝟙_{i≠0}` and `‖F(z′) − z′‖² ≤ Σ_{i≠0}u_iv_i = n/(ϑ_uϑ_v) − 1`, the relative duality gap. So (c) follows from any pair with `‖u−v‖² = o(√T)` and gap `o(n^(−1/2))`.
- *Positive floor.* If the map at floor `τ′` has a fixed point `z*_{τ′}`, then `‖z_t⁰‖ ≤ 2‖z*_{τ′}‖ + √(2tτ′)` by the cross-floor bound of Section 2. So (c) follows from `‖z*_{τ′}‖² = o(√T)` at any `τ′ = o(T^(−1/2))`, in particular at the round's own `τ = 1/T`. This is the fixed-point norm of `research/iteration-parity.md` ("The remaining analytic limit"), asked there to be bounded at fixed `τ`; here growth up to `o(n^(1/6))` at one small floor suffices.

**Proposition 5.3 (Schur square; proof).** If `F` is feasible for one of the two Fourier LPs (`F(1) = 1`, nonnegative spectrum, support in `{1} ∪ {s=σ}`), so is the pointwise square `F²`, because its spectrum is `n⁻¹·F̂∗F̂ ≥ 0`. Hence `1 + Σ_{a≠1}F(a)² ≤ ϑ_σ`, with equality exactly when `F²` is optimal, and `D_p² ≤ ϑ_+ + ϑ_- − 2`. Pairing the cone element `(v∗v)/√n` with an optimal `u*` gives, for every even `v ∈ 𝒞_-` with `Σv = √n`,

    ‖v‖₂² = κ_p·( √n − Σ_{k≠0} u*(k)·(v∗v)(k) ),

and symmetrically `‖u‖₂² = κ_p⁻¹(√n − Σ_{k≠0}v*(k)(u∗u)(k))`. So (S) says: the additive autoconvolution of each optimal spectrum charges the other optimal spectrum with total weight `√n − o(n^(1/6))`. At square orders `F_+ = 𝟙_{𝔽_r^×}` equals its own square, the autoconvolution of its spectrum stays on the subgroup `A`, the sum over `k ≠ 0` vanishes and `‖u*‖² = r − 1`. A floating-point check of both identities at six primes and two square orders has residual below `3·10⁻¹⁴`; `Σ_aF_±(a)²` is 3.5 to 3.9 at the primes, and `Σ_aF_+(a)² = ϑ_+` exactly at the squares (`research/paley-219-zero-floor-proof-schur.csv`).

**Remark on the second estimate (outside this call; a consequence of item 4).** If `D_p² = o(T)`, the time-averaged root log-coordinate over any window of length `≍ T` equals `−log κ_p + o(1)`. At a fixed point the root equation reads exactly

    1/κ_p − κ_p = (1/n) Σ_{j≠0} (λ_j/√n)·|y*(j)| − (κ_p + 1/κ_p)/n,

so `κ_p → 1` is the statement that `|y*|` is asymptotically uncorrelated with the Jacobi field `λ/√n`. Under (S) the first estimate holds and the whole theta content sits in this Jacobi pairing.

## 6. Which input separates primes from the comparison families

The conditional argument of Section 5 uses one input: **(S), an `ℓ²`-spread theta-optimal pair**. It is a statement about the exact Fourier-LP optimizers of the prime Paley localization, not about `K² = I − J`, `K𝟙 = 0`, symmetry or the entry bound.

- *Where the comparison families break.* Each has a sparse cone element through the root with value above one: `𝟙_A` (subfield annihilator) and `𝟙_{A_0}` (planted block), both with `v(0) = √2` and `≈ √(n/2)` nonzero entries. By Theorem 4.1 this forces `‖z_b‖² ≥ S(0)/n ≥ (1.94 − o(1))·n^(1/6)` (proved for Walsh, measured for squares), and then item 1 of Theorem 5.1 gives `‖z*‖² ≥ ‖z_b‖²/4` for every fixed point `z*`. So (S) is false there, and the step that fails is the Fejér bound `‖z_b − z*‖ ≤ ‖z*‖`, which is empty at the scale `n^(1/6)`. Numerically the orbit limit has `‖z_∞‖² ≈ √(2n)` at square orders (table in Section 8).
- *What is known at primes.* For rank-one 0/1 cone elements `v = |𝟙̂_B|²/|B|` (`B ⊂ Q` with all ratios in `{s=σ}`, a Paley clique) the Hanson–Petridis bound `|B| ≤ (1+√(2p−1))/2` gives `v(0)√n/Σv ≤ 1 + O(n^(−1/2))`. I know of no theorem for general cone elements; `κ_p ≤ 1 + o(1)` for all of them is one half of the theta target itself. (S) is a different statement: it does not bound `κ_p`, and `κ_p → 1` does not obviously imply it.
- *Scale.* The entry bound gives `D_p² ≤ 2√p`. (S) needs `o(n^(1/6))`. The static gap is `n^(1/3)`; the dynamic gap at time `4T` is the `√T` of the mission.

I found no way to prove (S), or (Z) directly, from Burgess, Weil or Stepanov-type inputs. Every unconditional identity I derived for `‖(z_b)_-‖²` (for example `‖A_{-,b}‖² − 1 = Σ_{t<b}[⟨A_{+,t},A_{-,b}⟩ − g_tg_b] − ⟨Σ_{t<b}φ_t, P_+δ_b⟩`) reduces to the energy budget and so stays at the critical order, as it must, since the comparison families satisfy the same identities.

## 7. Heuristic: the value 5.649 (not a proof)

The audit notes `‖y_b⁰‖²/n` within 1% of `4√2 = 5.657` and asks whether that is a coincidence. A mean-field ansatz gives a different constant.

At a fixed point `z* = KΦ(z*)`, so in scaled units, off the root,

    y* = (κ + 1/κ)·y_1 + G,   y_1 := λ/√n,   G := K(|y*|𝟙_{i≠0}),

and exactly `⟨y_1, G⟩/n = O(n^(−1/2))`, `mean|y*| = 2 − O(n^(−1/2))`, `‖G‖²/n = ‖y*𝟙_{i≠0}‖²/n − 4 + O(n^(−1/2))`. The field `y_1 = √(p/n)·cos θ_k` has the arcsine law on `[−√2, √2]` (Katz). **Ansatz:** `G` is asymptotically Gaussian and independent of `y_1` over the frequencies, as if `K` acted on the diagonal vector `|y*|` like a Haar reflection. Then the law of `|y*|` is even in `y_1`, the pairing in the Remark of Section 5 vanishes, `κ = 1`, and `σ² = Var G` is fixed by `E|2√2·cos θ + σG| = 2`:

    σ² = 1.648795…,   ‖z*‖² → 4 + σ² = 5.648795…

(one-dimensional quadrature and root finding; double precision). Measured (Section 8): `‖z_end‖²` is 5.6499, 5.6038 and 5.6446 at `p = 100049, 100069, 1000033`; the round-218 range at `4T` is 5.60 to 5.67 from `10⁵` on. At `p = 1000033` the residual field `G` has variance 1.656, skewness −0.004, `corr(G, y_1) = −0.002`, `corr(G², y_1²) = 0.0005` (sampling error `n^(−1/2) = 0.0014`). Its excess kurtosis is −0.032 there and −0.041 at the two primes near `10⁵`, against a sampling error of 0.007 and 0.02. So the Gaussian closure is close but probably not exact, and the data do not separate 5.6488 from `4√2` decisively. The ansatz explains the level; it does not determine the limit.

To make this rigorous one would need asymptotic Gaussianity of `K|y*|` and its independence from `λ` at the exact optimizer, a freeness statement between `K` and the diagonal algebra generated by `y*`. That is not available: the fixed-depth trace results in the repository are field-general and hold at square orders, where the ansatz is false (`G` has excess kurtosis 22 at `q = 31²` and 304 at `q = 313²`).

## 8. Floating-point diagnostics for (S)

`fixed` subcommand. The zero-floor orbit is run for `steps` iterations; `z_end` is the last iterate. For `p ≤ 10100` the two Fourier LPs are solved independently (HiGHS) and compared. Columns: residual `‖F(z_end) − z_end‖`; `‖z_end‖²`; largest `‖z_t‖²` along the orbit; `‖z_b‖²`; `‖z_b − z_end‖²`; `Σ_{t<b}(1−g_t²)`; `κ` from the root of `z_end`; `κ` from the LP; distance from the LP pair to `z_end`.

| instance | n | b | steps | residual | `‖z_end‖²` | max `‖z_t‖²` | `‖z_b‖²` | `‖z_b−z_end‖²` | `Σ_{t<b}(1−g_t²)` | κ (root) | κ (LP) | LP distance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prime 541 | 270 | 28 | 300000 | 4.6e-16 | 5.1400 | 5.2511 | 5.1621 | 0.2364 | 3.419 | 1.000580 | 1.000580 | 2.2e-12 |
| prime 757 | 378 | 32 | 300000 | 5.4e-16 | 5.2129 | 5.3116 | 5.2184 | 0.1031 | 3.467 | 1.016408 | 1.016408 | 1.5e-11 |
| prime 1009 | 504 | 32 | 300000 | 4.4e-16 | 5.0530 | 5.1142 | 5.0189 | 0.0956 | 3.336 | 1.009144 | 1.009144 | 1.6e-12 |
| prime 1013 | 506 | 32 | 300000 | 5.1e-16 | 5.4697 | 5.6061 | 5.5540 | 0.1825 | 3.644 | 1.019174 | 1.019174 | 3.7e-11 |
| prime 4861 | 2430 | 56 | 300000 | 8.7e-07 | 5.5843 | 5.6342 | 5.5928 | 0.0780 | 3.676 | 0.992919 | 0.992920 | 6.8e-04 |
| prime 5021 | 2510 | 56 | 300000 | 1.1e-06 | 5.3884 | 5.4171 | 5.3783 | 0.0899 | 3.561 | 1.002823 | 1.002823 | 6.6e-04 |
| prime 10009 | 5004 | 72 | 300000 | 6.6e-08 | 5.4592 | 5.4839 | 5.4626 | 0.0592 | 3.607 | 1.007157 | 1.007157 | 2.2e-05 |
| prime 10037 | 5018 | 72 | 300000 | 2.3e-07 | 5.7184 | 5.7330 | 5.7216 | 0.0673 | 3.739 | 1.000294 | 1.000294 | 1.2e-04 |
| prime 51913 | 25956 | 120 | 40000 | 3.2e-06 | 5.5597 | 5.5682 | 5.5562 | 0.0228 | 3.656 | 1.005161 | – | – |
| prime 100049 | 50024 | 148 | 40000 | 1.5e-06 | 5.6499 | 5.6505 | 5.6499 | 0.0167 | 3.707 | 0.997539 | – | – |
| prime 100069 | 50034 | 148 | 40000 | 1.5e-06 | 5.6038 | 5.6113 | 5.6015 | 0.0161 | 3.683 | 1.003191 | – | – |
| prime 1000033 | 500016 | 320 | 4000 | 4.7e-05 | 5.6446 | 5.6454 | 5.6446 | 0.0047 | 3.705 | 0.999175 | – | – |
| square 31², forward | 480 | 32 | 300000 | 7.7e-16 | 30.2732 | 30.2732 | 8.6513 | 9.5566 | 5.225 | 0.730297 | – | – |
| square 31², reverse | 480 | 32 | 300000 | 7.7e-16 | 30.2732 | 30.2732 | 8.6513 | 9.5566 | 5.225 | 1.369306 | – | – |
| square 97², forward | 4704 | 68 | 300000 | 6.7e-16 | 96.5376 | 96.5376 | 12.4777 | 47.2356 | 7.168 | 0.714435 | – | – |
| square 97², reverse | 4704 | 68 | 300000 | 6.7e-16 | 96.5376 | 96.5376 | 12.4777 | 47.2356 | 7.168 | 1.399708 | – | – |
| square 313², forward | 48984 | 148 | 40000 | 3.3e-15 | 312.5654 | 312.5654 | 16.6266 | 201.2157 | 9.232 | 0.709370 | – | – |
| square 313², reverse | 48984 | 148 | 40000 | 3.3e-15 | 312.5654 | 312.5654 | 16.6266 | 201.2157 | 9.232 | 1.409703 | – | – |

Second table, same runs. The first five columns are the four terms of the identity of Theorem 5.1 summed over the run, divided by `D² = ‖z_end‖²`, and their sum (the root column uses the lower estimate `2(γ_t−γ*)²`, which is why the sum is slightly below one at square orders). `G = y_end − (κ+1/κ)y_1` off the root.

| instance | `Σ‖δ_t‖²/D²` | `2Σ(g_t−1)²/D²` | occupation`/D²` | root`/D²` | sum | mean abs y | Var G | skew G | exc. kurt. G | corr(G,y₁) | corr(G²,y₁²) | neg. part² at b | pos. part² at b | `max(−y_b)/d` | `√(2n)` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| prime 541 | 0.3387 | 0.4868 | 0.1740 | 6.1e-04 | 1.0000 | 1.8853 | 1.6180 | -0.057 | -0.491 | -0.0902 | -0.0578 | 2.6755 | 2.4865 | 0.2333 | 23.24 |
| prime 757 | 0.3341 | 0.4982 | 0.1667 | 9.4e-04 | 1.0000 | 1.9021 | 1.6163 | 0.256 | -0.277 | -0.0770 | 0.0127 | 2.5346 | 2.6827 | 0.1710 | 27.50 |
| prime 1009 | 0.3338 | 0.5157 | 0.1501 | 3.8e-04 | 1.0000 | 1.9147 | 1.4037 | -0.168 | -0.246 | -0.0720 | 0.0157 | 2.4516 | 2.5670 | 0.1664 | 31.75 |
| prime 1013 | 0.3263 | 0.4841 | 0.1871 | 2.5e-03 | 1.0000 | 1.9149 | 1.8184 | -0.331 | 0.201 | -0.0632 | 0.1272 | 2.8981 | 2.6525 | 0.2439 | 31.81 |
| prime 4861 | 0.3181 | 0.5038 | 0.1779 | 1.6e-04 | 1.0000 | 1.9602 | 1.7452 | -0.053 | -0.029 | -0.0301 | 0.0482 | 2.8079 | 2.7846 | 0.1376 | 69.71 |
| prime 5021 | 0.3264 | 0.5207 | 0.1527 | 2.0e-04 | 1.0000 | 1.9609 | 1.5471 | 0.075 | -0.215 | -0.0315 | 0.0054 | 2.6272 | 2.7511 | 0.1027 | 70.85 |
| prime 10009 | 0.3227 | 0.5224 | 0.1548 | 6.2e-05 | 1.0000 | 1.9721 | 1.5715 | 0.018 | -0.163 | -0.0222 | -0.0038 | 2.7358 | 2.7266 | 0.0880 | 100.04 |
| prime 10037 | 0.3094 | 0.4984 | 0.1922 | 1.9e-05 | 1.0000 | 1.9722 | 1.8309 | -0.024 | 0.044 | -0.0206 | 0.0703 | 2.8663 | 2.8553 | 0.1060 | 100.18 |
| prime 51913 | 0.3164 | 0.5242 | 0.1594 | 4.5e-05 | 1.0000 | 1.9877 | 1.6091 | -0.008 | 0.015 | -0.0097 | -0.0098 | 2.7936 | 2.7625 | 0.0605 | 227.84 |
| prime 100049 | 0.3126 | 0.5181 | 0.1692 | 2.1e-05 | 1.0000 | 1.9911 | 1.6856 | -0.016 | -0.041 | -0.0069 | 0.0090 | 2.8136 | 2.8362 | 0.0520 | 316.30 |
| prime 100069 | 0.3153 | 0.5224 | 0.1622 | 1.5e-05 | 1.0000 | 1.9911 | 1.6394 | 0.006 | -0.041 | -0.0070 | 0.0042 | 2.8029 | 2.7985 | 0.0544 | 316.34 |
| prime 1000033 | 0.3129 | 0.5228 | 0.1643 | 1.6e-06 | 1.0000 | 1.9972 | 1.6559 | -0.004 | -0.032 | -0.0022 | 0.0005 | 2.8207 | 2.8239 | 0.0255 | 1000.02 |
| square 31², forward | 0.0654 | 0.1236 | 0.5569 | 2.5e-01 | 0.9988 | 1.9081 | 25.8782 | 4.660 | 22.100 | -0.0169 | 0.2639 | 1.9778 | 6.6399 | 0.1283 | 30.98 |
| square 31², reverse | 0.0654 | 0.1236 | 0.5569 | 2.5e-01 | 0.9988 | 1.9081 | 25.8782 | -4.660 | 22.100 | -0.0169 | 0.2639 | 6.6399 | 1.9778 | 0.4975 | 30.98 |
| square 97², forward | 0.0217 | 0.0777 | 0.5998 | 3.0e-01 | 0.9982 | 1.9696 | 91.7395 | 9.340 | 87.797 | -0.0030 | 0.1446 | 2.4319 | 10.0328 | 0.1273 | 96.99 |
| square 97², reverse | 0.0217 | 0.0777 | 0.5998 | 3.0e-01 | 0.9982 | 1.9696 | 91.7395 | -9.340 | 87.797 | -0.0030 | 0.1446 | 10.0328 | 2.4319 | 0.4923 | 96.99 |
| square 313², forward | 0.0067 | 0.0606 | 0.6191 | 3.1e-01 | 0.9981 | 1.9905 | 307.6289 | 17.414 | 303.828 | -0.0005 | 0.0801 | 2.5763 | 14.0439 | 0.0494 | 313.00 |
| square 313², reverse | 0.0067 | 0.0606 | 0.6191 | 3.1e-01 | 0.9981 | 1.9905 | 307.6289 | -17.414 | 303.828 | -0.0005 | 0.0801 | 14.0439 | 2.5763 | 0.4570 | 313.00 |

Readings, all finite and in double precision:

- At the eight primes with an LP the orbit limit is the LP optimum: `κ` agrees to six or more digits; where the orbit has converged to machine precision the two points agree to `4·10⁻¹¹`, elsewhere to within about `10³` times the orbit's residual; `ϑ_+ϑ_-/n − 1` is below `2·10⁻¹³`. So `D_p² ≤ 5.72` there, up to rounding. At the four larger primes `z_end` is an approximate fixed point (residual `10⁻⁶` to `5·10⁻⁵`) of squared norm 5.56 to 5.65. The orbit at `4T` is within `‖z_b − z_end‖² ≤ 0.24` of `z_end` (0.005 at `p = 1000033`), and `‖z_t‖²` never exceeds 5.74.
- The budgets of Theorem 5.1 close at primes: `Σ‖δ_t‖²` is 0.31 to 0.34 of `D²`, `2Σ(g_t−1)²` is 0.48 to 0.52, the bulk occupation part of `ΣQ` is 0.15 to 0.19, the root part is below 0.003; the four add to `D²` to four digits. `Σ_{t<b}(1−g_t²)` is 3.3 to 3.7, inside the bound `5D²/2`.
- Primes carrying a multiplicative subgroup clique (541, 757, 4861, 51913) show nothing unusual.
- At square orders `‖z_end‖²` is 30.27, 96.54, 312.57 against `√(2n)` = 30.98, 96.99, 313.00, the orbit at `4T` is still far from it, and the growth is on the side of the subfield block (negative part on the reverse side, with `max(−y_b)/d` between 0.46 and 0.50).

## 9. Scope, limits and source errors

- **Errors found in the sources.** None that affects an equation. D2 holds as written. The identification "form (c), i.e. a bound on `Σ(1−g_t²)`" in the task wording is one-directional. The value `4√2` suggested in the audit for `‖y_b⁰‖²/n` is probably not the limit; the ansatz of Section 7 gives 5.6488.
- **Proved here (agent-checked only):** the D2 recheck; (3.1); Lemma 3.2; Lemma 3.3 (given `ϑ_+ϑ_- = n`); Theorem 4.1 and Corollary 4.2; the two-point identity; Theorem 5.1, Corollary 5.2 and the two variants; Proposition 5.3; the Walsh lower bound `liminf S(η)/n^(7/6) ≥ 8√2(√2−1−η)²` (using the draft's root estimate).
- **Floating-point diagnostics:** every table. No interval arithmetic was used.
- **Heuristic:** Section 7.
- **Not done.** No proof of (S) or of (Z) for any infinite set of primes. No prime counterexample. `ρ_b → 1` at square orders was measured, not proved. The Hanson–Petridis statement is quoted from memory of the literature and was not rechecked against the paper. The Lovász product identity is used as a known theorem. Orbit limits beyond `p = 1000033` were not computed; at `p ≥ 51913` the long orbit has residual `10⁻⁶` to `5·10⁻⁵`, so `z_end` is an approximate fixed point there and the statements about it are approximate.

## Commands, exit statuses and hashes

From the repository root; each command exited 0.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py d2 --primes 13 101 1009 1013 10009 10037 100049 100069 1000033 1000037 3162317 --out research/paley-219-zero-floor-proof-d2.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py cone --primes 541 757 1009 1013 4861 10009 10037 51913 100049 1000033 --squares 31 97 313 997 --walsh 4 8 16 32 --lp-max 10100 --out research/paley-219-zero-floor-proof-cone.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-checks.py fixed --primes 541 757 1009 1013 4861 5021 10009 10037 51913 100049 100069 1000033 --squares 31 97 313 --steps 300000 --lp-max 10100 --out research/paley-219-zero-floor-proof-fixed.csv
OPENBLAS_NUM_THREADS=1 .venv/bin/python -B research/paley-219-zero-floor-proof-schur.py --primes 541 757 1009 1013 4861 5021 --squares 31 47 --out research/paley-219-zero-floor-proof-schur.csv
```

Run times on this machine: 4 min (`d2`, dominated by `p = 3162317`), under 5 min (`cone`), about 25 min (`fixed`), under 1 min (`schur`); one process each, below 1 GB. In `fixed` the step count is capped at 40000 for `n > 20000` and at 4000 for `n > 200000` (the program's defaults).

| file | SHA-256 |
|---|---|
| `research/paley-219-zero-floor-proof-checks.py` | `9cf35c693bbaab60237309ca01052d4bce26c29c28c7d4171d221d53cb7ad9b6` |
| `research/paley-219-zero-floor-proof-schur.py` | `a34cc7c330ac02953db5a0861d7888212ef34eb8342301c4f13276cdc48a9486` |
| `research/paley-219-zero-floor-proof-d2.csv` | `f79f194848a74e71f10c4bbbbde88220d9c55fd4a134a9fcc03c88fa161a71d9` |
| `research/paley-219-zero-floor-proof-cone.csv` | `20065a04787ac6366f26e84cfa44e711c3034b539cf1b1d77331233e2f1b8d5e` |
| `research/paley-219-zero-floor-proof-fixed.csv` | `85f6fece4c683fadee7911f4d70add5b2dac67d6f70eaa3fb2d38037efbd6be2` |
| `research/paley-219-zero-floor-proof-schur.csv` | `473fc751551c91deeb83a30667c4dd5735ac8fb6057ccb2fe7ce9f23ac4d2df9` |

The `seconds` column of each CSV varies between runs; the other columns are deterministic on one machine. The first program imports nothing from the repository (own Paley sign, square-order sign, Walsh reflection and LP); the second loads the first. Before these runs I used two throwaway scripts outside the repository to look at long orbits and to search for primes with a subgroup clique; their output is not used above except for the choice of the primes 541, 757, 4861 and 51913.

## Verdict

**Inconclusive.** An agent assessment; not acceptance, not certification.

**Exact statements established** (proofs checked only by me). Scope: every real symmetric `K` with `K𝟙 = 0`, `K² = I − J`, zero floor; the corollaries are for all primes `p ≡ 1 mod 4` with the round's window.

1. *Necessary condition.* `S_p(η) ≥ (n b²/(1+√p))·(κ_pρ_b − 1 − η − κ_p√(2/b))_+²` for every `η ≥ 0`, with `κ_p = ϑ_-/√n` and `ρ_b` the mean of `A_{+,t}(0)` over `t < 4T` (Theorem 4.1, Corollary 4.2). So (Z) implies `limsup κ_pρ_b ≤ 1`. On the Walsh family the same theorem proves `liminf S(η)/n^(7/6) ≥ 8√2(√2−1−η)²`.
2. *Sufficient condition.* `S_p(η) ≤ 4n·D_p²` for every `η ≥ 0`, where `D_p² = min Σ_{a≠1}(F_+(a)² + F_-(a)²)` over theta-optimal pairs; also `‖z_t‖₂ ≤ 2D_p` for all `t`, `Σ_t(g_t−1)² ≤ D_p²/2`, `Σ_{t<N}(1−g_t²) ≤ 5D_p²/2`, `Σ_t(γ_t + log κ_p)² ≤ D_p²/2` (Theorem 5.1, Corollary 5.2). So (Z), in its forms (a) and (c), holds along every sequence of primes with `D_p² = o(n^(1/6))`.
3. `D_p² ≤ ϑ_+ + ϑ_- − 2`, and `‖v‖² = κ_p(√n − Σ_{k≠0}u*(k)(v∗v)(k))` for cone elements (Proposition 5.3).

None of these proves (Z) for an infinite set of primes, and none gives a prime violating it. The target `cand:zero-floor-negative-part` stays open at all primes; so do the tail estimate and the theta limit.

**D2.** Holds as written, with `c = 4` for `p ≥ 13`. No error found in it or in the steps of the drafts and of R8 that it uses.

**Least open estimate.** (S): `D_p² = o(n^(1/6))`, equivalently `sup_t ‖z_t⁰‖₂² = o(n^(1/6))`, equivalently that the autoconvolution of each optimal spectrum charges the other with weight `√n − o(n^(1/6))`. Known: `4 − o(1) ≤ D_p² ≤ 2√p`. So the static gap is a factor `n^(1/3)`; at the single time `4T` the gap is the `√T` of the mission. It serves forms (a) and (c), not (b). It separates primes from both comparison families in the sample: about 5.6 at primes up to `10⁶` (floating point), about `√(2n)` at square orders, and at least `(0.48 − o(1))n^(1/6)` for the Walsh family (proved). The prime-specific input this route needs is an `ℓ²`-spread exact optimizer of the Paley Fourier LP; `K² = I − J`, `K𝟙 = 0`, symmetry and the entry bound do not give it, and the comparison families lose it through a sparse cone element with root value `√2`, at the Fejér step `‖z_b − z*‖ ≤ ‖z*‖`. I have no proof of (S) and no prime-field theorem that reaches it.

**One deciding test.** Prove or refute (S). As a computation: obtain `D_p²` (the least squared norm of an LP-optimal pair; in the sample the limit of the zero-floor orbit is the LP optimum and bounds it from above) and `κ_pρ_b` on primes up to `10⁷` or `10⁸`, including primes chosen for large multiplicative structure inside `{s = ±1}`. If `D_p²` stays near 5.65, the route through (S) has a margin of `n^(1/6)` and the proof target is (S) itself. If `D_p²` grows like `n^(1/6)` or faster on a cofinal family, this route closes there, and Corollary 4.2 says the next quantity to evaluate on that family is `κ_pρ_b`: a value above `1 + ε` refutes (Z) on it.
