# R338 independent audit: the level-two joint law, (J2a), (C2) and (J2)

**Role.** R338 independent auditor, a fresh Claude Opus subagent, call `audit-338`, brief `coordination/missions/round-338/audit-338.brief.md`. I did not take part in the round. This is an agent audit. It is not human acceptance and not mathematical certification. It dispatches nothing, commits nothing and edits no other repository file.

**Audited bytes (SHA-256 at the time of reading).**

- Worker report `research/gpt-level-two-joint-law-338.md`: `57def19cedc8d22c4f54d682f866922112231cc38c3f476065e96698bb994a88`
- Raw output `coordination/drafts/round-338-gpt-raw-output.md`: `f1c5e05db38f8f23bca65cce1a6dad267e80231daa945568c80072df7f94f621` (identical to the report body below the rule, except one leading blank line)
- Worker brief `coordination/missions/round-338/gpt-level-two-joint-law-338.brief.md`: `7cff22ac0f895348a0b8dcb3d5950f3df878e0c80651b215452061a05853f634`
- Audit brief `coordination/missions/round-338/audit-338.brief.md`: `d5c2e25a716dcac3682215dcd9e1f5d90fd8b2732440090723b8c50e1e8cb58b`
- Sources checked against: `research/joint-law-32.md` (`b9aae923...fd`), `research/astra-prime-phase-32.md` Section 8, `research/astra-nested-moment-31.md` Sections 1 to 4 (`be116c08...7e`), `research/parallel-graph-shapes-23.md` (`53e5a612...36`), `research/parallel-witness-6.md` (`0e2fddc7...80`), `research/gpt-k1-limit-certificate-337.md` (`982b64d1...c4`), `research/claude-independent-audit-k1-limit-certificate-337.md` (`90613c8b...75`), checker `research/paley-336-k1-limit-energy-check.py` (`3cac0064...ea`, used only for its `Field` class).

**Labels.** [P] a proof line I rechecked by hand. [R] taken from the record with its status, not rederived. [N] my own binary64 spot check (scripts in a scratch directory outside the repository, not saved here). Finite readings are evidence, not proof.

## Verdict table

| # | Worker claim | Verdict |
|---|---|---|
| 1 | (J2a): the joint Mellin group of `(x, Y_2, ..., Y_M, z)` is `H x prod_{m=3}^M Sp(d_m)^2`; the law holds on all nonzero frequencies and on each parity class; `(Y_3, ..., Y_M)` is independent of `(x, Y_2, z)`; `E[Z | J, Y_2, ..., Y_M] = 0` | **confirmed with corrections**, conditional on the R23 symplectic product (before `[2]_*`), the R31/R32 group `H`, the witness-6 fixed-word uniformity and Katz Theorem 8.1 [R]; corrections C1 to C3 |
| 2 | (C2): the class `closure{D(f(x) + gamma x K(x^2))}` has root ceiling exactly `1/sqrt 2` under conditions 1, 2, 4 of (M), via the R337 separator times a bounded density `d(Re J, Z)` on the determinant fibers | **confirmed**, conditional on claim 1 (its even-mode part, or its all-mode part with an all-mode separator); remarks C4 (constant) and C5 (free defect-floor corollary) |
| 3 | (J2) open; exact word (1)-(3), local table (4), non-self-duality, `det C_{a,b} = L^{star (b-a)_+}` geometrically, `GL` for `a < b`, low moments of 2.5; the missing classification of Section 4 | **open status confirmed.** Word (1)-(3) and the moments of 2.5 confirmed [P, given claim 1]; the local table, the determinant formula and the `GL` claim are **not rechecked** (they rest on Katz 16.1, 16.3, 17.1 and Rojas-Leon as applied by the worker) but pass every consistency and numerical test I made (C6, C7) |

No correction changes a worker verdict. Nothing in the round proves or refutes K1 or (M).

## 1. The joining argument (worker Section 2.1)

### 1.1 Is the `m = 2` pair of R23 the R32 Legendre pair?

- **Field identity [P].** `x^2 = (s_q^2/2)(1 + T_2(U_q))` and `K 1 = 0` give `y = K(x^2) = (s_q^2/2) Y_2` exactly. [N] the difference is below `1e-14` at all fields run.
- **Affine terms match [P].** R23: `Y_2 = (m_{N_2} + m_{N'_2})/2 - t_{N_2}(1) + delta_2 lambda_k/n` with `delta_2 = T_2(-q^(-1/2)) - q^(-1) = q^(-1) - 1` and `t_{N_2}(1) = 0` (even `m`). Multiplying by `s_q^2/2 = q/(2n)` gives `(q/4n)(m_{N_2} + m_{N'_2}) - lambda_k/n`, and `lambda_k/n = x/sqrt n`. This is exactly R32 (5): `y = (q/4n)(V_alpha + V_{alpha chi}) - x/sqrt n`.
- **Objects [N].** R23 defines `N_2` from `H_2` (two trivial upstairs, two quadratic downstairs, Mellin transform `-q J(beta, chi)^2`); witness-6 and R32 use `N = TwLeg(1)[1]` with trace `chi(1 - x) t(x)/q`, `t(x) = sum_u chi(u(u-1)(u-x))`. Inverting the Mellin transform at `p = 13, 29, 37, 53` gives `H_2(x) = -q t(x)` at **every** `x != 0, 1`, squares and non-squares alike (ratio exact to `1e-11`). With the Tate twist and the shift, `N_2` and `TwLeg(1)[1]` have the same trace function over the base field. Even without this, the lift average sees only traces on `Q`, so at worst `N_2` is `N` or `N'`, and the unordered pair `{N_2, N'_2} = {N, N'}` is the same. **There is no double counting.** The worker asserts the identification without proof; this paragraph supplies it (correction C2).

### 1.2 The Goursat step [P, given the inputs]

- **Projections.** The total object is `L + R + R' + N_2 + N'_2 + sum_{m=3}^M (N_m + N'_m)`. Its group embeds in `G(L + R + R' + N_2 + N'_2) x prod_{m>=3} G(N_m + N'_m) = H x P_M` (shared `m = 2` coordinates counted once), giving the upper bound; it projects onto `H` (R32 (3)) and onto `prod_{m=2}^M Sp(d_m)^2` (R23 "Convolution groups", stated before `[2]_*`). The identity component projects onto both connected groups. Correct.
- **Centre and determinant constraint.** The object is semisimple, so the group is reductive; the radical is central and the derived algebra of `G^0` is subdirect in `sl_3^2 + sum_{m=2}^M sp_{d_m}^2`. The kernel of `H x P_M -> G_m` (Jacobi coordinate) is `SL_3^2 x SL_2^2 x P_M` because `det U = m^(-1)`, `det V = m` force `det = 1` on the kernel. Containing the kernel and projecting onto `G_m` gives equality, as in R32 Section 1. Correct.
- **Diagonals.** Across blocks: `dim sl_3 = 8`, `dim sp_{2j} = j(2j+1) = 3, 10, 21, ...`; no isomorphism, so no diagonal. Within the rank-three block: excluded by R31 (13). Within the symplectic block: excluded by R23. **The question of the brief** (a diagonal between the R32 `SL_2^2` and `Sp(2)^2` at `m = 2` or `m = 3`): at `m = 2` the factors are the same objects (1.1), so they are identified, not a diagonal; at `m = 3` (`d_3 = 2`) the R32 `SL_2` factors are the `m = 2` factors, so a diagonal would be one between `N_2` and `N_3` inside the symplectic block, which R23 excludes. The treatment is correct.
- **Correction C1 (an inherited justification).** R23 excludes within-dimension diagonals by "different generic ranks" and the singularity at `1`. For a Goursat-Kolchin-Ribet criterion this is not by itself enough: the forbidden relations are isomorphisms up to a **dimension-one convolution twist**, and convolution with `L^{star k}` changes generic rank. The exclusion still holds, by an argument R23 does not give: a diagonal `sp_{d}` between two factors would make the two representations of `G^0` differ by a character `lambda` (all automorphisms of `sp_d` are inner); both have trivial determinant, so `lambda^d = 1` on the connected `G^0`, hence `lambda = 1`; the twisting object then has finite order, which for a tame dimension-one object leaves a translation `delta_zeta`, forced to be `delta_1` by the unique singularity at `1`, and then generic rank decides. [N] `E[Y_2^2 Y_3^2] = 0.2503, 0.2499` at `1000033, 10001881` against the product value `1/4`. The worker's "excluded within each of the two displayed blocks by the known projections" is right given R23 plus this supplement.
- **Arithmetic.** `G_arith` lies in the product of the two arithmetic groups, `H` (R32, arithmetic determinant) and `Sp(d_m)` (R23, Theorem 18.1 with the symplectic sign), so `G_arith = G_geom = H x P_M`. Correct as a deduction.

### 1.3 From the group to the law; parity classes

- **All modes [P given witness-6].** Each observable is a lift-invariant function of the Frobenius at a full character `alpha` (R23 trace normalization, R32 (5); the lift involution is listed in `astra-prime-phase-32.md` after (24)). Sampling `alpha` uniformly over all `q - 1` characters gives each nonzero `k` twice, so the all-mode law is the Haar pushforward once fixed-word equidistribution holds. The uniformity is the witness-6 bullet list ("Why conditioning on the Jacobi coordinates is allowed"): bounded bad set, iterated rank bound, identity-stalk average. That note states it for its own family; its argument is generic in the inputs (tame, lisse off `1`, bounded ranks), and R31 used it for `R, R'`. I accept the extension [R].
- **Even and odd modes [P given Katz 8.1].** Even `k` in `Z_n` are the squares; `alpha -> alpha^2|_Q` hits every even `k` exactly four times; `chi` is a square because `n` is even, so both lifts of an even `k` are squares. Hence the even-mode law is the Haar law of `[2]_*` of the whole sum; its group is a finite-index subgroup of a connected group, hence equal. Odd = all minus even. Correct.
- **Correction C3 (what is new and load-bearing).** The parity-class law for `z` and for `Y_m` jointly with `z` is not on record before R338 (R32 is all-mode; R23's product including `m >= 3` is even-mode, with only `m = 2` all-mode). It rests on applying Katz 8.1 to `[2]_*` of `R + R'` and of the full sum. The worker's even-supported separator in (C2) uses this part. An all-mode separator would use only the all-mode part.
- **Conditional centering [P].** `U -> omega U` with `omega^3 = 1` preserves the coset `det U = J^(-1)` and Haar measure, so `E[Tr U | J, everything independent of U] = 0`; likewise `V`. Hence `E[Z | J, Y_2, ..., Y_M] = 0`. Correct, and the worker rightly notes that `E[X Z^3] = 1/8` persists. Reversal: `y -> -y`, `z -> -z`, `Y_m -> (-1)^(m+1) Y_m`; the model is invariant under the central translation of R32. Correct.

## 2. The separator for (C2) (worker Section 2.2) [P given claim 1]

- **Tilted means.** With `L >= 4`, `t = v_1`, `c = sqrt 2 t v_2`: under `p_L(U) prod r_m(Y_m)`, `E[X Y_2] = sqrt 2 E[U p_L] E[Y_2 r_2] = sqrt 2 t v_2 = c`, while `E[Z] = 0` by conditional centering. So the R337 functional applied to `D(xy)` tends to `c`, not `0`. [N] confirmed: without the new density the sum for `D(xy)` is `0.524` and `0.527` at `1000033` and `10001881` (target `c = 0.5303` for `L = 4`).
- **The density.** `d = (1 - lambda) + lambda (Z - sqrt 2)_+/A(J)`, `lambda = c A/B`, `A = E[(Z - sqrt 2)_+ | J]`, `B = E[Z (Z - sqrt 2)_+ | J]`. Then `E[d | J] = 1` and `E[Z d | J] = lambda B/A = c` because `E[Z | J] = 0`. Nonnegativity needs `lambda <= 1`, that is `B/A >= c`; indeed `B/A >= sqrt 2 > c`. Positivity of `A`: for `J = e^{i theta}`, `|theta| <= pi`, the scalars `e^{-+ i theta/3} I_3` lie on the cosets and give `Re Tr U = Re Tr V = 3 cos(theta/3) >= 3/2`, so `Z >= 3/sqrt 2 > sqrt 2`; full support of Haar on the coset gives `A(J) > 0`. Continuity: the section `diag(J^(-1),1,1) U_0` of `astra-prime-phase-32.md` (23) (the citation is correct). Invariance under `J -> conj J` by exchanging `U` and `V`, so `d` is a function of `(Re J, Z)`, which the field supplies as `(U_q, z_q)` without a lift choice. All correct.
- **Unchanged level-one integrals.** Every level-one test is a function of `J` and the symplectic coordinates, which are independent of `(U, V)` given `J`; `E[d | J, symplectic] = 1`. Correct, but it uses the independence of `z` from `Y_3, ..., Y_{L-1}` (claim 1); R32 alone would not suffice.
- **Cancellation on `D(xy)` [P].** Bulk: `<w', xy> - <w', z> -> c - c = 0`; `mean(xy) -> E[XY] = 0`; root: `x(0) y(0)` bounded, `<x, xy>_n -> E[X^2 Y] = 0`, so `(D(xy))(0)/sqrt n -> 0`. On `D T_m(U)` the R337 computation is unchanged. The functional has norm at most `sup ||w'_q|| + sqrt 2 t`, so it vanishes on the closure. Condition 4 and Cauchy-Schwarz give `1 - sqrt 2 t (1 + limsup h(0)/sqrt n) >= 0`; `L -> infinity` after the field limit gives `1/sqrt 2`. Attained by `(1 - 1/sqrt 2) D x` (`f = (1 - 1/sqrt 2) x`, `gamma = 0`), as in R337. Rows of the class satisfy `(I + K) D = 0` exactly, so condition 2 is automatic, as the worker says.
- **What property is used.** The worker says "a conditional range of tilted means on the rank-three fibers". Precisely: conditional centering of `Z` given `(J, Y_2, ..., Y_{L-1})`, and for every `J` conditional support of `Z` reaching above `c` with a uniform margin, plus independence of `Z` from the symplectic coordinates given `J`. Correct.
- **Comparison with R337.** R337 Section 2.3 and its audit (C5) gave the ceiling `1/sqrt 2` for the finite span `D(alpha x + beta x^2 + gamma xy)` by a support point. (C2) extends this to arbitrary continuous `f(x)` with the same nested column, which the support-point argument cannot do. New, and correct.
- **Remark C4 (constant, not validity).** The threshold `sqrt 2` makes `A(J)` tiny near `J = -1`, where the scalar point reaches only `Z = 3/sqrt 2 = 2.12`: by Monte Carlo `min A = 1.8e-4`. Consequently `sup w'` is about `3.0e3` and `||w'||_{2,n}` about `9.0` at `10001881` (R337 level one: `4.19`), and convergence on squares is slow. Any threshold `tau` with `c < tau < 3/sqrt 2` gives the same proof with a much better constant.
- **Addition C5 (free corollary).** As in the R337 audit (its C2): for unprojected rows `h = a(x) + K b(x) + gamma xy + gamma' K(xy)`, `P_- h = D((a - b)/2 + ((gamma - gamma')/2) xy)` lies in the class, so conditions 1, 3, 4 force `liminf ||K h + h||_{2,n} >= (sqrt 2 t - 1)/(sup ||w'_q|| + sqrt 2 t) > 0` [P given claim 1]. With the worker's density at `L = 4` this is about `0.006`, half the level-one figure `0.0116`; the constant is not optimized.

## 3. Sections 2.3 to 2.5

- **Exact word (1).** `Y_b = K T_b(U)` is positional multiplication by `s` of `g_b`; the eigenvalue product is a positional convolution; the outer `K` multiplies by `s` again. The structure is right; I did not check the counting normalization of `F` and `*` symbol by symbol. [N] `W_{1,2} = 2z/s_q^3` holds to `3e-15` at all fields, as follows from `y = (s_q^2/2) Y_2`. Reversal factor `(-1)^(a+b)`: `T_a(-U) = (-1)^a T_a`, `Y_b -> (-1)^(b+1) Y_b`, outer `K -> -K`. Correct.
- **Four-term word (3) [P given R23, R32 conventions].** `T_a(U) = (-1)^a (m_L^a + m_L^(-a))/2` from `m_L = -J` (R32: positive sums are minus the perverse traces); `tau L = L^vee` because `J_{alpha chi} = conj J_alpha` on the unit circle; `N_b = N_b^vee`; Kummer twisting is a convolution tensor automorphism. The four products are `B, B^vee, tau B, tau B^vee`. Twisting by `chi(1 - t)` and using `chi(1 - 1/t) = chi(t) chi(1 - t)` (`chi(-1) = 1`) sends `B^vee` to `tau C^vee`. Coefficient `(-1)^a/4`. Correct; consistent with the variance `1/4` below.
- **Local table (4) and inertia at `1`.** Not rechecked against Katz 16.1 or Rojas-Leon (no outside access). Consistency checks [P]: ranks at `0` and `infinity` both sum to `r = ad + h` for `a < b` and `a >= b`; at `(a, b) = (1, 2)` the table gives `0: [3]`, `infinity: [1]^2 + chi[1]`, `1: chi[3]`, which is R31's table for `R` with `0` and `infinity` exchanged, that is `C_{1,2} = R^vee`, matching R31's statement that the raw nested word uses the dual of its generator. Non-self-duality: the largest block at `0` is `a + b > max(a, b - a)`, the largest at `infinity`, so `C != C^vee` geometrically. `tau C` for `a < b`: no unipotent block at `0`, one unipotent block `[b - a]` at `infinity`, the mirror of R31's use of Katz 17.1 for `R'`. These hold given the table.
- **Correction C6 (labels).** Section 2.4 should carry "[C: local theorems applied here, not audited]" rather than [P]; the `GL` claim for `a < b` depends on the hypotheses of Katz 17.1, which I could not reread (in particular any lower bound on the characteristic in terms of the rank, which would matter in fixed small characteristic with growing degree).
- **Correction C7 (numerical support for the determinant and dimension claims) [N].** Under the model "`C, tau C` independent Haar on `GL`-cosets with `det = J^(-+h)`, Mellin dimension as in the table", the predictions are: `|E[U W_{1,2}^3]| = 1/32` (h = 1, dim 3); `|E[U W_{2,3}^3]| = 1/32` (h = 1, dim `r - l = 3`); `|E[T_2(U) W_{1,3}^4]| = 1/128` with `E[U W_{1,3}^4] = E[T_3(U) W_{1,3}^4] = 0` (h = 2, dim 4); `E[W_{2,2}^3] = 1/16` (h = 0, dim 3, determinant trivial). Readings at `10001881`: `0.03125`, `0.03103`, `0.00758` (with `-6e-5`, `-4e-4`), `0.06297`. At `1000033` and `3163^2` the same within `2e-3`. These support the Mellin dimensions `3, 3, 4, 3` and `det C_{a,b} = L^{star (b-a)_+}`, with arithmetic scalar `+1`, at these four pairs. They do not prove it.
- **Moments of 2.5 [P given claim 1].** `<W, 1>_n = <T_a Y_b, K 1> = 0` exactly ([N] `1e-19`). `<W, T_j(U)> = <A, Y_j> -> E[T_a(U)] E[Y_b Y_j] = 0` for `j >= 2`; for `j = 1` the spike of `K U_q` gives `(A(0) - mean A)/(s sqrt n) = O(n^(-1/2))`. `<W, Y_c> = <A, T_c - J T_c> -> E[T_a T_c] E[Y_b] = 0`. Gram: `<KA, KA'> = <A, A'> - mean A mean A' -> (delta_{aa'}/2)(delta_{bb'}/2)`. All correct. Note that these use the **all-mode** joint law of `(U, Y_b, Y_j)`, which is the all-mode part of claim 1, not R23 (whose all-mode product covers only `m = 2`); the worker brief's remark that these moments "follow from the level-one law" is right only with R338's all-mode extension.
- **The missing statement (Section 4).** Correctly stated as a group classification with representations, Frobenius cosets and determinant scalars. One concrete point it must settle, which the worker does not name: Mellin dimensions coincide across pairs (`(1,2), (2,2), (2,3)` all have dimension 3; `(1,4), (2,4)` both 7 by the table), so Goursat must exclude `C_{a,b} = C_{a',b'} star Lambda` and `C_{a,b} = C_{a',b'}^vee star Lambda` for dimension-one `Lambda` (for example `L^{star k}`). [N] I found no such coupling at second order: over ten pairs, `|E[W W' T_k(U)]|` (`k <= 6`) and `|E[W W' Y_c]|` are at most `5e-4` at `10001881`, and fourth-order cross moments `E[W^2 W'^2]` equal `1/16` within `4e-4`.

## 4. Spot checks [N]

Fields `1000033`, `10001881`, `1249^2`, `3163^2`; reversed orientation at `1000033` (`K -> -K`, `x -> -x`). `.venv` Python, `Field(p, k)` from the R336 checker. Model normalizers `A, B` by Monte Carlo with `4e5` Haar `SU(3)` pairs on a 181-point grid in `theta`; densities `r_m` as in the R337 audit (`(y - 3/4)_+` bump). "Sum" is `<w', D f>_n + sqrt 2 t (Df)(0)/sqrt n`, which (C2) says tends to zero.

**Independence of `z` from `Y_3, Y_4` (targets from the product model).**

| moment | target | 1000033 all / even / odd | 10001881 all / even / odd | 3163^2 all / even / odd |
|---|---:|---|---|---|
| `E[z^2 Y_3^2]` | 0.25 | 0.2505 / 0.2510 / 0.2500 | 0.2500 / 0.2498 / 0.2502 | 0.2519 / 0.2530 / 0.2508 |
| `E[z^2 Y_4^2]` | 0.25 | 0.2484 / 0.2485 / 0.2483 | 0.2504 / 0.2505 / 0.2502 | 0.2518 / 0.2537 / 0.2499 |
| `E[x z^3 Y_3^2]` | 0.0625 | 0.0633 / 0.0594 / 0.0671 | 0.0624 / 0.0617 / 0.0631 | 0.0677 / 0.0722 / 0.0632 |
| `E[z^2 Y_2^2 Y_3^2]` | 0.125 | 0.1249 / 0.1243 / 0.1255 | 0.1252 / 0.1255 / 0.1250 | 0.1280 / 0.1302 / 0.1257 |
| `E[z^3 Y_3]` | 0 | -0.0011 / -0.0017 / -0.0004 | 0.0010 / 0.0009 / 0.0010 | 0.0048 / 0.0068 / 0.0027 |
| `E[x z Y_3]` | 0 | 0.0010 / 0.0016 / 0.0003 | -0.0005 / -0.0006 / -0.0004 | 0.0015 / 0.0023 / 0.0008 |
| `E[x z^3]` | 0.125 | 0.1249 / 0.1229 / 0.1269 | 0.1250 / 0.1249 / 0.1252 | 0.1285 / 0.1297 / 0.1273 |

At `1249^2` the even class deviates more (`E[x z^3]` even `0.138`, odd `0.123`); on squares the excess sits on the even class, where the subfield frequencies (multiples of `r - 1`) live, and shrinks from `1249^2` to `3163^2`. This is the `O(q^(-1/2))` subfield contribution seen in the R337 audit. The reversed orientation gives the same values with the predicted signs.

**(C2) separator, `L = 4`.**

| field | `<w',1>` | `<w',x>` (1.0607) | `<w',xy>`, `<w',z>` (0.5303) | `||w'||` | largest abs Sum over 10 tests, with `d` | Sum for `D(xy)` with / without `d` |
|---|---:|---:|---|---:|---:|---|
| 1000033 | 0.968 | 1.017 | 0.476, 0.460 | 7.27 | 0.078 (`xy - 2U`) | 0.018 / 0.524 |
| 10001881 | 1.001 | 1.059 | 0.530, 0.528 | 8.99 | 0.0049 (`exp x`) | 0.0016 / 0.527 |
| 1249^2 | 1.617 | 1.927 | 1.857, 2.165 | 59.6 | 1.53 | -0.31 / 0.55 |
| 3163^2 | 1.238 | 1.396 | 1.038, 1.109 | 33.0 | 0.55 | -0.07 / 0.57 |
| 1000033 reversed | 0.968 | 1.015 | 0.481, 0.474 | 7.36 | 0.071 | 0.008 / 0.523 |

Tests: `D f` for `f = U, T_2, T_3, T_5, x^2, |x|, exp x, xy, xy + x^2, xy - 2U`. At `10001881` every Sum is below `5e-3`, while the uncorrected separator leaves `c = 0.53` on every test containing `xy`. On squares the Sums fall by a factor of about 2.8 from `1249^2` to `3163^2` (ratio of `r` is 2.53); the large `sup w'` (C4) and the subfield frequencies make squares slow, consistent with `O(sup w'/r)`.

**Level-two moments of 2.5 (`10001881`; the other fields agree within `2e-3`).** Gram matrix of `W_{a,b}` for `(a,b) in {(1,2),(1,3),(2,2),(2,3),(3,2),(1,4),(2,4)}`: diagonal `0.2498` to `0.2503`, off-diagonal at most `3e-4` in absolute value; even-mode diagonal `0.2496` to `0.2503`. `<W, Y_c>` for `c = 2, 3, 4`: at most `4e-4`. `<W, f(x)>` for `f = x, x^2, |x|, exp x`: at most `6e-4`. Mean of `W`: below `1e-18`. `sup |W_{a,b}|` lies below the table's Mellin dimension in every case (weak check).

**Pair identification.** `H_2(x) = -q t(x)` at every `x != 0, 1` for `p = 13, 29, 37, 53` (Section 1.1).

## 5. Field-generality

- Section 2.1 identities and the joining argument are fieldwise; the Lie algebra argument is over the characteristic-zero coefficient field, as the worker says. Katz 8.1 is used for `[2]`, prime to every odd `p`. [P]
- Both orientations: reversal is an exact symmetry of every quantity used (`(x, y, z) -> -(x, y, z)`, `Y_m -> (-1)^(m+1) Y_m`, `W_{a,b} -> (-1)^(a+b) W_{a,b}`), and the model is invariant. [P], [N] at `1000033`.
- Squares: covered exactly as far as R23, R31, R32 and the witness-6 uniformity cover them; R23's even-mode paragraph says "including varying prime fields" and does not itself state squares or fixed characteristic with growing degree, R32 states all odd prime powers. [N] squares converge, slowly.
- Characteristic restrictions: none visible in what I could check. Tameness needs only `p` odd (all local characters are trivial or quadratic). Whether Katz 17.1 and 18.1 carry a hypothesis bounding `p` below in terms of the rank was not checked; that is where a restriction could hide for large `a, b` in small fixed characteristic.

## 6. Dependence on records not rechecked

- R23 "Convolution groups": the symplectic product of all `N_m, N'_m` before `[2]_*`, with its arithmetic self-duality sign computation (Katz 9.1, 13.1, 18.1) [R]; supplemented by C1.
- R31 (10), (13) and R32 (3): `H` as geometric and arithmetic group of `L + R + R' + N + N'`, including the arithmetic determinant of `astra-prime-phase-32.md` [R].
- Witness-6 fixed-word uniformity, extended to the joined sum [R].
- Katz, *Convolution and Equidistribution*, Theorems 8.1, 16.1, 16.3, 17.1; Rojas-Leon, local convolution, Theorem 5.1 and corollaries, as applied in worker 2.4 [R, not reread].
- R336 Proposition F5 and Theorem F4, R335 Theorem A, for the meaning of (M) [R]. Claims 1 and 2 themselves do not use Theorem A.

## 7. Not checked

- The proofs inside R23, R31, R32 and the cited theorems; the exact counting normalization in worker (1).
- Worker Section 2.4 beyond the consistency checks of Section 3 (the table at general `(a, b)`, the inertia at `1`, the determinant recipe), and the `GL` claim beyond `(1,2)`.
- The fixed-characteristic, growing-degree regime other than squares; odd prime powers other than squares.

## Judgment

This section is a judgment, not a proof. The coordinator decides.

**What (J2a) and (C2) change for K1.** Very little. They decide the first level-two class beyond the R32 span, with the answer the R337 audit predicted: the ceiling stays at `1/sqrt 2`. That is now proved, on recorded inputs, for every fixed level checked so far: level one (R337), the R32 span (R337 C5), and `closure{D(f(x) + gamma xy)}` (R338). It does not touch K1, because K1 (through (M)) is consistent with every fixed level capping at `1/sqrt 2`; the R337 audit showed K1 is equivalent, given Theorem A, to `eps_L(B) -> 0` as `L -> infinity`, and gives `eps_N(B) <= 2 sqrt(C/N)/g_N` under K1. A fixed-level exclusion proves `eps_L(B) > 0` for one `L` and says nothing about the limit.

**Is there now a provable general statement that every fixed level caps at `1/sqrt 2`?** Not with what is on record. The R338 proof shows what one would need at a general level: (i) the joint law of all columns at that level on a positive-density set of frequencies, and (ii) for each new nested column `KF`, conditional centering given the earlier coordinates and a conditional support reaching above the required tilted mean with a uniform margin, with the tilts of different columns compatible. Item (i) is the Section 4 classification at level two, and a new one at each level. Item (ii) follows from (i) when the joint group contains, for each generator, its own scalar roots of unity, that is when the derived factors are independent (Goursat), without the arithmetic scalars. So a general fixed-level cap is a program, not a lemma, and even if completed it would not decide K1.

**Is the Section 4 classification a lemma or a program?** A program. It asks for the joint arithmetic group of an infinite family, including generators for `a >= b` whose single groups are not identified, the exclusion of dimension-one twists between generators of equal Mellin dimension (which occur: `(1,2), (2,2), (2,3)`), and arithmetic determinant scalars, which in R32 took a separate round for one pair. One round could perhaps settle a finite piece, for example derived independence of `C_{1,2}, C_{2,2}, C_{2,3}` with the symplectic factors. That piece would extend (C2) to one more column and is again expected to give `1/sqrt 2`. It does not advance (M).

**Is the campaign paying?** In my judgment, no. R337 and R338 each spent a round to prove, correctly, an expected fixed-level cap that by the campaign's own reduction cannot decide K1. The separator constants even drift the expected way (level-two floor about `0.006` against `0.0116` at level one, with unoptimized separators), which fits K1 but proves nothing. The decisive object is uniform in the level: the growth of the smallest admissible separator norm `nu_L` at level `L` (by Hahn-Banach duality the dual of `eps_L(B)`; under K1 it must grow at least like `sqrt L`). Controlling it needs joint laws at every depth with uniform constants, an (E)-type input that no round has supplied.

**Recommendation.** The fixed-level K1 campaign should stop here. Rounds 339 and 340 of the user's authorization would buy another expected `1/sqrt 2` cap at best. I see no question about (M) that a worker can prove or refute in one round with inputs on record and whose answer would move K1. If the coordinator nevertheless spends round 339 here, the one decidable question I would dispatch is:

> Prove or refute: the convolution objects `C_{1,2}`, `C_{2,2}`, `C_{2,3}` of R338 (2), with their `tau`-twists, the Jacobi object and the round-23 symplectic objects `N_b, N'_b` (`2 <= b <= 3`), have geometric group whose derived subgroup is the full product of the derived groups of the single objects; equivalently, no two of the `C`'s are isomorphic up to a dimension-one convolution twist or duality.

Payment: the (C2) ceiling for three more nested columns; expected answer "true, ceiling `1/sqrt 2`", which does not change the status of K1. I would rather put the choice between this and stopping to the user.
