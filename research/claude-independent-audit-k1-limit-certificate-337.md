# R337 independent audit: the K1 limit certificate, statement (M), level one

**Role.** R337 independent auditor, a fresh Claude Opus subagent, call `audit-337`, brief `coordination/missions/round-337/audit-337.brief.md`. I did not take part in the round. This is an agent audit. It is not human acceptance and not mathematical certification. It dispatches nothing, commits nothing and edits no other repository file.

**Audited bytes (SHA-256 at the time of reading).**

- Worker report `research/gpt-k1-limit-certificate-337.md`: `982b64d173f7c2594c0d7a3629bc494a260b04226dcc9de65c54adf2e5f309c4`
- Worker brief `coordination/missions/round-337/gpt-k1-limit-certificate-337.brief.md`: `6fb957971ded141478bbe179ce9eeb20d9bae8635dbd1ca684eede05db927267`
- Audit brief `coordination/missions/round-337/audit-337.brief.md`: `164d4be11b6a8e3bfb76c6738cb2364602d308a0482cf8b271ddbb21afbcd2cf`
- Sources checked against: `research/claude-k1-limit-energy-336.md` (`56ac7455...a6`), `research/claude-independent-audit-k1-limit-energy-336.md` (`9e62dbbc...0d`), `research/parallel-graph-shapes-23.md` (`53e5a612...36`), `research/joint-law-32.md` (`b9aae923...fd`), `research/mixed-shape-witness-23.md` (`bd10c50e...a5`), checker `research/paley-336-k1-limit-energy-check.py` (`3cac0064...ea`, used only for its `Field` class). `research/parallel-fixed-width-13.md` Sections 1 and 2 were read at their opening.

**Labels.** [P] a proof line I rechecked by hand. [R] taken from the record with its status, not rederived. [N] my own binary64 spot check (scripts in a scratch directory outside the repository, not saved here). Finite readings are evidence, not proof.

## Verdict table

| # | Worker claim | Verdict |
|---|---|---|
| 1 | (M1) decided no: no sequence in the closed projected level-one class satisfies (M); the root ceiling of that class is `1/sqrt 2`, attained by `h = (1 - 1/sqrt 2) D x`; tool: the separator lemma of 2.2 | **confirmed with corrections**, conditional on the round-23 even-mode product law [R] (exact dependence in Section 2.6); corrections C1 to C4 below |
| 2 | The span `D(alpha x + beta x^2 + gamma x y)` contains no certificate, by the support point `(sqrt 2, 1, sqrt 2)` of the round-32 law | **confirmed**, conditional on the round-32 law [R]; one addition (C5) |
| 3 | (M) and K1 remain open; a level-two support inequality is the next question | **confirmed** (open status); the named inequality is correctly derived as a necessary condition but is **not decidable with inputs on record** beyond the round-32 span (see the judgment) |

No correction changes the worker's verdict. Nothing in the round proves or refutes K1 or (M).

## 1. Formula (1), the identity for `K U_q`, the projection and the constant mode [P]

- **Normalizations.** `D = I - J - K = 2 P_-` with `P_+- = (I - J +- K)/2` (R336 Section 1). `s_q = sqrt(q/n)`, `U_q = x/s_q = lambda/sqrt q`, so `|U_q| <= 1` on `k != 0` by `|lambda_k| <= sqrt q`, and `U_q` is exactly the variable `X_k = lambda_k/sqrt q` of round 23, in which the first-kind Chebyshev polynomials and the fields `Y_m = K T_m(X)` are written. Correct.
- **Row of `K` at the root.** `K e_0 = x/sqrt n` (R336: `x = sqrt n K e_0`) and `K` is symmetric, so `K_{0k} = x_k/sqrt n`. Hence `(KF)(0)/sqrt n = (1/n) sum_k x_k F(k) = <x, F>_n`, and `(DF)(0)/sqrt n = (F(0) - mean F)/sqrt n - <x, F>_n`. Formula (1) is correct, including the `k = 0` term of the sum (it is `O(n^(-1))`).
- **`K U_q`.** `K x = sqrt n K^2 e_0 = sqrt n (e_0 - 1/n)`, so `K U_q = (sqrt n e_0 - n^(-1/2) 1)/s_q`. Correct; off the root `K U_q = -1/(s_q sqrt n)`.
- **Projection.** `I + K = J + 2 P_+`, so `||h - P_- h||^2 = ||Jh||^2 + ||P_+ h||^2 <= ||(I+K) h||^2`. `P_- K = -P_-` gives `P_-(a + K b) = P_-(a - b) = D((a - b)/2)`. Both test quantities (scaled root, bulk negative-part norm) are 1-Lipschitz in `||.||_{2,n}` (`|v(0)|/sqrt n <= ||v||_{2,n}`). Correct.
- **Constant mode.** `D 1 = 1 - 1 - K 1 = 0`. A constant `c` added to `h` has `(I + K) c = c`, so condition 2 forces `c -> 0`. The worker's correction of the coordinator's remark ("the constant is not free") is right: the projected form is `(I - K)F - JF`, not `(I - K) a + c`.
- **Reduction to `D T_m(U_q)`.** For fixed continuous `a, b`, uniform polynomial approximation on `[-sup s_q, sup s_q]` with `||D|| <= 2` gives the closure statement; the polynomial in `x` becomes a polynomial in `U_q` with coefficients converging in `q`. Correct. The worker's caveat (no identification of arbitrary field-dependent bounded sequences with this closure, for example growing degree with `q`) is accurate and should be kept.
- **Sign check for both orientations.** Under reversal `K -> -K`, `x -> -x`, `U -> -U`, `T_m(-U) = (-1)^m T_m(U)`, `Y_m -> (-1)^(m+1) Y_m`. Correct.

## 2. The separator lemma

### 2.1 What round 23 states [R, read at source]

Paragraph "Joint support and the LP" of `research/parallel-graph-shapes-23.md`: on even modes `k = 2 l`, with R23's `U = X_l`, `V = X_(l + n/2)`, the vector `(X_k, U, V, (Y_m(k))_{m=2}^M)` has independent limits; `X_k, U, V` arcsine on `[-1, 1]`; each `Y_m` the average of two independent Haar compact symplectic traces, support `[-d_m, d_m]`. "Convolution groups" gives `d_m = 2 floor(m/2)`, the two objects `N_m, N'_m` per `m` with group `Sp(d_m)`, and the full product across all `m <= M` (different generic ranks within a dimension, Goursat across dimensions). The paragraph ends "This proves the joint field-size limit, including varying prime fields."

So the record does state what the worker uses: on even-indexed frequencies, `X_k` (the worker's `U_q`) and `Y_2(k), ..., Y_M(k)` are asymptotically independent, `Y_m` symmetric with support `[-d_m, d_m]`. **Correction C1 (notation, harmless).** R23's letter `U` denotes `X_l` (the "half-frequency" variable), not `X_k`; the worker's `U_q` is R23's `X_k`. The worker marginalizes out R23's `U, V`. This should be said, since a reader matching letters will otherwise misread the cited law. The all-mode statements the worker also uses are the arcsine law of `X` (R23 opening paragraph and pass 13 Section 5 [R]) and nothing else; R23's "Classical independence" paragraph gives an all-mode product law only for `m = 2`.

### 2.2 Tilts [P]

- `p_L(cos theta) = (1/L) |sum_{j<L} e^{ij theta}|^2 = 1 + 2 sum_{m=1}^{L-1} (1 - m/L) cos(m theta)`, a nonnegative polynomial in `U = cos theta`. With `theta` uniform on `[0, pi]`, `E cos(m theta) cos(m' theta) = delta_{mm'}/2` for `m, m' >= 1`, so `E p_L = 1` and `E[p_L T_m(U)] = (1 - m/L)_+`. Correct.
- **Densities `r_m`.** Needed: a bounded continuous `r_m >= 0` with `E r_m(Y_m) = 1`, `E[Y_m r_m(Y_m)] = v_m`, for `2 <= m < L`. Since `0 < v_m < 1 < 2 <= d_m` and the law of `Y_m` has full support on `[-d_m, d_m]` (continuous image of a connected compact group with Haar measure), a normalized continuous bump `b` supported in `(v_m, d_m]` has tilted mean `mu > v_m`, and `(1 - v_m/mu) + (v_m/mu) b` works. Correct. (I used `b(y) = (y - 3/4)_+` normalized; see Section 4.)
- **Limits.** `w_q(k) = 2 * 1{k even, k != 0} p_L(U_q) prod_{2 <= m < L} r_m(Y_{m,q})`. `n` is even (`q = 1 mod 4`), so even `k` have density exactly `1/2`, `k -> -k` preserves parity, and `w_q` is an even vector in the frame. The test functions `p_L(U) prod r_m(Y_m) f(U, Y)` are continuous and, with the R23 uniform bounds on `Y_m`, the even-mode weak limit gives `<w, 1>_n -> 1`, `<w, x>_n -> sqrt 2 t`, `<w, T_m(U)>_n -> v_m`, `<w, Y_m>_n -> v_m` for `m < L`, and `<w, Y_m>_n -> E[Y_m] = 0` for `m >= L` (independence and symmetry). Correct.
- **Pairing with `D T_m(U_q)`.** `D T_m(U) = T_m(U) - mean T_m(U) - Y_m`; `mean T_m(U_q) -> 0` for `m >= 1` (all-mode arcsine). So for `m >= 2` the bulk pairing tends to `v_m - v_m = 0` (both zero for `m >= L`); the scaled root tends to `-s E[U T_m(U)] = 0`. For `m = 1`: `mean U_q = 0` exactly (`sum x = <1, sqrt n K e_0> = 0`), `K U_q = O(n^(-1/2))` off the root, so the pairing tends to `t`, and the scaled root tends to `-<x, U>_n -> -sqrt 2 E U^2 = -1/sqrt 2`. Hence `t + sqrt 2 t (-1/sqrt 2) = 0`. The cancellation at `m = 1` is correct.
- **Extension to the closure.** The functional `h -> <w, h>_n + sqrt 2 t h(0)/sqrt n` has norm at most `||w||_{2,n} + sqrt 2 t`, bounded in `q` for fixed `L`. Correct.

### 2.3 The failed inequality and the ceiling [P]

`<w, 1_{k != 0}(1 - x + h)>_n = 1 - sqrt 2 t (1 + h(0)/sqrt n) + o(1)` on the class. Condition 4 and Cauchy-Schwarz give `liminf >= 0`; condition 3 gives `limsup <= 1 - sqrt 2 t`, negative for `L = 4` (`sqrt 2 * 3/4 = 1.0607`). Correct, and the quantitative form `liminf ||(B_q)_-||_{2,n} >= (sqrt 2 t - 1)/sup ||w_q||_{2,n}` is correct.

Without condition 3, `limsup (1 + h(0)/sqrt n) <= 1/(sqrt 2 t)` for every `L`, hence `<= 1/sqrt 2`. The example `h = (1 - 1/sqrt 2) D x`: `J x = 0`, `D x = x + n^(-1/2)` off the root, bulk `1 - x/sqrt 2 + (1 - 1/sqrt 2) n^(-1/2)`, which is nonnegative for large `q` since `x <= s_q = sqrt(2q/(q-1))`; `(I + K) D = 0` exactly; root `(Dx)(0)/sqrt n = -1/sqrt n - <x, x>_n -> -1`, so `1 + h(0)/sqrt n -> 1/sqrt 2`. Through F5 this is the basic minus row. Correct.

### 2.4 Correction C2: a free corollary the worker did not state (defect floor at level one)

The lemma also bounds the defect. If `h` is in the level-one class (no projection), write `h = P_- h + r` with `||r||_{2,n} <= ||K h + h||_{2,n} = eps`; `P_- h = D((a - b)/2)` is in the projected class, so its pairing tends to zero, and `|<w, r>_n + sqrt 2 t r(0)/sqrt n| <= (||w|| + sqrt 2 t) eps`. Conditions 1, 3, 4 then force

    liminf_q ||K h_q + h_q||_{2,n} >= (sqrt 2 t - 1)/(sup ||w_q||_{2,n} + sqrt 2 t) > 0

for level-one sequences of root at least one [P given R23]. With my `L = 4` separator (`||w||_{2,n}` about 4.19 at large primes, Section 4) this is about `0.0116`. This is the level-one point of the quantitative statement in the judgment section.

### 2.5 Correction C3: antecedents the worker did not cite

- `research/parallel-graph-shapes-23.md`, "A fixed number of path columns gives no leading gain", already proves the ceiling `1/sqrt 2` for **exact** (Fourier-feasible) minus or plus rows built from the constant, opposite-point and Chebyshev path columns of any fixed degree `M`, with coefficients allowed to depend on `q`, by a corner argument on the same joint law. The ledger (pass 23) records it. The value `1/sqrt 2` and its attainment by the constant row restate that result.
- `research/mixed-shape-witness-23.md` Section 2 gives the finite LP dual `alpha_q = 1/max{t : -t v_q in C_q}` with nonnegative mode weights; the worker's `w_q` is the asymptotic, bounded-density form of exactly this dual certificate. That note also gives a conditional argument that every fixed polynomial library (including mixed level-two products `XY, Y^2, ..., XZ, YZ, Z^2` with `Z = K(XY)`) has leading constant `1/sqrt 2`, and finite certified LP values above `1/sqrt 2` that decrease with `q` (mixed library, minus sign: `0.7653, 0.7475, 0.7420` at `153649, 1000033, 4000037`).
- R336 Proposition T (v): in the toy model every cone row of mean one has root at most `1/sqrt 2`. The level-one field ceiling coincides with the toy's global ceiling.

**What is new in R337 claim 1** (agent-level, keyword search only): the extension from exact rows to rows whose negative part is small only in normalized l2 (which is the form (M) needs), and the uniformity in degree (a single bounded separator kills the whole closed level-one class, where a corner argument loses control as `sum |c_m|` grows at bounded l2 norm). Also new is the reading of the separator as a relative plus row: `u = (w + sqrt 2 t sqrt n e_0)/sqrt n` is nonnegative of mass about `sqrt n`, root `sqrt 2 t`, and `P_- u` is asymptotically orthogonal to all functions of `x`; weak duality `u(0) v(0) <= <u, v> = 1 + o(1)` against level-one minus rows `v` is the sharpness statement. A global separator (with `P_- u -> 0` on everything) of root above one is impossible by the R336 F4 addendum [P given Theorem A], so no single separator can refute (M).

### 2.6 Exact dependence and status

The proof of claim 1 uses, from round 23 [R]:

1. the all-mode arcsine law of `X_k = U_q` (means of `T_m(U_q)` and of `U_q T_m(U_q)`);
2. on even-indexed `k` only: asymptotic independence of `X_k, Y_2(k), ..., Y_M(k)` for every fixed `M`; in fact only (a) the joint law of `(X_k, Y_2, ..., Y_{L-1})` for one fixed `L` (four suffices for condition 3), and (b) the conditional centering `E[Y_m | X, Y_2, ..., Y_{L-1}] = 0` for every `m >= L`;
3. the supports: symmetry of `Y_m` and `d_m >= 2` for `m >= 2`, so that `v_m` lies strictly inside the support;
4. uniform boundedness of `Y_m` on `k != 0` for each fixed `m` (Mellin dimension bound), for passing from weak convergence to the pairings with `Y_m`.

No fourth or higher moment formula, no all-mode product law for `m >= 3`, and no rate is used. Status on record: R23 is an early-pass note; its even-mode joint law rests on `research/parallel-witness-6.md` and Katz's convolution theorems (8.1, 13.1, 18.1, 18.2 of *Convolution and Equidistribution*); the R336 audit read the statement and did not check the proof; I did not check it either. Rounds 38, 54, 64, 66 use it. The paragraph says "including varying prime fields"; it does not separately state the case of a fixed characteristic with growing degree or of square orders for this paragraph (the "Classical independence" paragraph says "The same fixed-word limits hold on prime-square orders"). **Correction C4 (labeling).** Claim 1 should read "[P given the R23 even-mode product law, items 1 to 4 above]"; the worker's "[P, using the recorded R23 law]" is right in substance but the brief asked for the parts by name, and item 2(b) is the load-bearing independence.

## 3. Section 2.3: the round-32 span [P given R32]

- **Bulk.** `J x = 0`; off the root `D x = x + n^(-1/2)`, `D(x^2) = x^2 - mean(x^2) - y` with `mean(x^2) = (n-1)/n`, `D(xy) = xy - mean(xy) - z` with `mean(xy) -> E[XY] = 0` (R32 (6), `Y` centered and independent of `(X, Z)`). Hence the bulk of `1 - x + h` is within `o(1)` uniformly of (4): `1 - X + alpha X + beta (X^2 - 1 - Y) + gamma (XY - Z)`. Correct. `D y = -D(x^2)` since `D K = -D`. Correct.
- **Root.** `(F(0) - mean F)/sqrt n -> 0` needs `F(0) = O(1)`: `x(0) = -n^(-1/2)`, `y(0) = (s^2/2) Y_2(0)` with `Y_2(0) = sqrt n <x, T_2(U)>_n`, an odd mean times `sqrt n`, bounded by the R23 mode-zero bound. Then `<x, F>_n -> alpha E X^2 + beta E X^3 + gamma E X^2 Y = alpha`. So `h(0)/sqrt n -> -alpha`, and condition 3 forces `alpha <= 0`. Correct.
- **Support point.** In R32 (4), `X = sqrt 2 Re J`, `Y = (Tr S + Tr T)/2`, `Z = (Re Tr U + Re Tr V)/sqrt 2`, `det U = J^(-1)`, `det V = J`. Take `J = 1`, `Tr S = Tr T = 1` (allowed in `SU(2)`), `U = V = diag(1, i, -i)`: determinant `1 * i * (-i) = 1 = J^(+-1)`, trace `1`. Then `(X, Y, Z) = (sqrt 2, 1, sqrt 2)`, the image of a point of the compact group, hence in the support of the pushforward of Haar measure. Both repairs vanish there and (4) equals `1 - sqrt 2 + alpha sqrt 2 < 0`. Correct.
- **Positive measure and closure.** A continuous function negative at a support point is negative on an open set of positive limit measure; R32 (6) and the portmanteau theorem give a positive proportion of frequencies there, so the l2 negative part stays bounded below. The asymptotic Gram matrix of `Dx, D(x^2), D(xy)` is nondegenerate (`X, X^2 - 1 - Y, XY - Z` are linearly independent in `L^2` of the R32 law), so bounded norm forces bounded coefficients and the finite-dimensional span is closed. Correct.
- **Addition C5.** The same point gives more than the worker states: for any coefficients with root `1 - alpha > 1/sqrt 2` the value `1 - sqrt 2 + alpha sqrt 2` is negative, so the span's ceiling is `1/sqrt 2`, the same as level one. The one level-two field on record does not lift the ceiling in this span.

## 4. Spot checks [N]

Script outside the repository; fields from the R336 checker's `Field(p, k)`; `.venv` Python. Separator with `L = 4`, `t = 3/4`, `r_m(y) = (1 - lambda_m) + lambda_m (y - 3/4)_+ / E[(Y - 3/4)_+]`, `lambda_m = v_m/mu`, with `E` and `mu` computed by quadrature on the exact law of `(Tr g_1 + Tr g_2)/2`, `g_i` Haar in `SU(2)` (checks: `E r_m = 1`, `E[Y r_m] = v_m` to `1e-16`). "Sum" is `<w, D f>_n + sqrt 2 t (D f)(0)/sqrt n`, which (2) says tends to zero.

| field | `<w,1>` | `<w,x>` (target 1.06066) | `sup w` | `||w||_{2,n}` | largest abs Sum over 10 tests | Sum for `D U` |
|---|---:|---:|---:|---:|---:|---:|
| 100801 | 0.99021 | 1.05124 | 157.8 | 4.065 | 0.0760 (`T_6`) | -0.0035 |
| 1008001 | 1.00873 | 1.07258 | 255.2 | 4.159 | 0.0195 (`exp x`) | +0.0094 |
| 10001881 | 1.00063 | 1.06090 | 305.8 | 4.190 | 0.0017 (`T_5`) | +0.0005 |
| 337^2 | 1.30629 | 1.47604 | 351.9 | 8.404 | 0.386 (`exp x`) | +0.298 |
| 1249^2 | 1.04950 | 1.12930 | 395.4 | 5.391 | 0.068 (`exp x`) | +0.049 |
| 3163^2 | 1.03019 | 1.10291 | 421.6 | 4.885 | 0.040 (`exp x`) | +0.030 |

Tests: `f = U, T_2, ..., T_6, |x|, x^2, (x - 1)_+, exp(x)`. At `10001881` every Sum is at most `1.7e-3` in absolute value, while the bulk pairings themselves are of size up to `1.35`.

- **Control (the field tilt is essential).** Without the `r_m` factors (`w_0 = 2 * 1_even p_L(U)`) the Sums at `10001881` are `0.50016 (T_2), 0.25064 (T_3), 0.30029 (|x|), 0.50016 (x^2)`, exactly `v_2`, `v_3` and their combinations. The exclusion uses the joint law of the fields, not only the arcsine law of `x`.
- **Even versus all modes.** An all-mode variant of `w` gives Sums of the same small size at primes (largest `7.7e-4` at `10001881`). Spot products (`E[U^2 Y_2^2]`, `E[Y_2^2 Y_3^2]`, `E[U^2 Y_3^2]`, `E[Y_2^2 Y_4^2]`) match the product of means to about `1e-3` at `10001881` on both mode sets. Ranges: `Y_2, Y_3` within `[-2, 2]` up to `O(q^(-1/2))`, `Y_4, Y_5` within `[-4, 4]`, means about `1e-7`, second moments `0.500`.
- **Squares converge slowly, and only through the subfield frequencies.** At `127^2, 337^2, 1249^2, 3163^2` the Sum for `D U` is `0.523, 0.298, 0.049, 0.030`. Removing the subfield frequencies `S` (multiples of `r - 1`, a fraction `1/(r+1)`) leaves `0.146, 0.076, -0.014, 0.005`. The excess times `r` is about 60 to 100: a contribution `O(sup w / r) = O(q^(-1/2))` from `S`, where the fields sit near corners and `w` is large. This is consistent with the lemma on squares (bounded `w` times vanishing density), and it is the same subfield set as R336 Lemma 1.1 and `mixed-shape-witness-23.md` (3).
- **Ceiling example.** At all six fields: `1 + h(0)/sqrt n = 0.707107` (to six digits), bulk negative part exactly `0`, `||K h + h||_{2,n}` about `2e-16 to 4e-16`, `||h||_{2,n} = 0.4142`.
- **Round-32 support point.** The fraction of `k != 0` with `(x, y, z)` within `(0.15, 0.25, 0.25)` of `(sqrt 2, 1, sqrt 2)` is `8.1e-4, 8.0e-4, 7.4e-4, 8.1e-4` at `10001881, 1008001, 1249^2, 3163^2` (stable, positive). Three random rows of the span with `alpha <= 0` have negative-part norms `0.19 to 0.39` and values on that set below the predicted `1 - sqrt 2 + alpha sqrt 2`.

These readings are consistent with (2) at primes and squares and with the R32 support point; they prove nothing asymptotic.

## 5. Field-generality

- Section 2.1 of the worker and formula (1): frame identities, valid for every `K` with `K 1 = 0`, `K^2 = I - J`, both orientations, every prime power. [P]
- The separator: valid wherever the R23 even-mode law and the all-mode arcsine law hold. Both orientations: the law is invariant under `U -> -U`, `Y_m -> (-1)^(m+1) Y_m` [P]. Squares and other prime powers: only as far as the R23 statement covers them (Section 2.6); the [N] checks on squares agree after the `O(q^(-1/2))` subfield contribution.
- Section 2.3: R32 states its law for all odd prime powers `q = 1 mod 4`; reversal maps `(x, y, z) -> -(x, y, z)` and the law is invariant by negating `J, U, V, S, T` (`det(-U) = -J^(-1) = (-J)^(-1)`). [P given R32]
- Nothing in the round is prime-specific, and nothing distinguishes primes from squares; this is expected, since K1 is field-general (R336 2.5 Remark).

## 6. Dependence on records not rechecked

- R23 even-mode product law (Section 2.6), including whatever characteristic or degree restrictions hide in the cited Katz theorems; R23 all-mode arcsine law.
- R32 group identification (3) and equidistribution (6) for `(x, K(x^2), K(x K(x^2)))`, from R31 and `astra-prime-phase-32.md` [R].
- R336 Theorem F4 and Proposition F5 (agent proof, audited) and through them R335 Theorem A, for the equivalence of (M) with K1. Claims 1 and 2 themselves do not use Theorem A.

## Judgment on the next lemma

This section is a judgment, not a proof. The coordinator decides.

**The worker's level-two support inequality.** As stated (Section 4 of the report) it is a correct necessary condition for a cylinder row `F(U, Y_2, ..., Y_M)`: bulk `1 - X + F - E F - Z_F` with `Z_F = K F`, and root sign `E[XF] <= 0`. It is decidable with inputs on record only for `F` in the span of `x, x^2, x K(x^2)`, where R337 already answers it (no, and the ceiling stays `1/sqrt 2`, C5). For any other `F` it needs the joint law of `Z_F` with `(U, Y_2, ..., Y_M)`; R32 gives one rank-three family and nothing else, and pass 13 gives only odd means and pointwise bounds. So it is not decidable now, and each new `F` would need its own sheaf-theoretic identification. A positive answer at level two is implausible: (i) the level-one ceiling equals the toy model's global ceiling, so the frame plus level one gives nothing beyond `1/sqrt 2`; (ii) the one level-two field on record does not lift it (C5); (iii) `mixed-shape-witness-23.md` records finite certified gains for a mixed level-two library that shrink with `q` (`0.7653, 0.7475, 0.7420` for the minus sign at `1.5e5, 1e6, 4e6`), with a conditional argument that every fixed polynomial library has leading constant `1/sqrt 2`. The expected answer at every fixed level is "no", and probably "ceiling exactly `1/sqrt 2`".

**What the cold orbit suggests.** The comparison with `g_1 -> 0.450`, `g_2 -> 0.679` is suggestive, not a theorem: `g_N` is not the root of an exact certificate. The orbit row `A_{-,N}/g_N` at fixed depth is a level-`N` object with root about `1/g_N >= 1`, bulk norm squared at most `E_N/g_N^2`, but defect `||P_+ v|| <= ||delta_N||/g_N` that does **not** vanish as `q -> infinity` at fixed `N` (for example `||delta_1||^2 -> E_2 - ||z_2||^2 - 1 = 0.2974`). By Theorem F4 these rows become certificates only along `N(q) -> infinity`. So the record's picture is: exact rows of fixed complexity stop at `1/sqrt 2`; rows of root one and bounded norm exist (numerically) only with complexity growing with `q`. A level-by-level search for an exact certificate therefore cannot prove (M): each fixed level is expected to fail, and a failure at a fixed level is fully consistent with K1. Nor can fixed-level separators refute (M): a separator that works on the whole space would be a bounded plus row of root above one, excluded by F4 (Section 2.5). Both directions need control uniform in the level.

**The right quantitative statement.** Let the level-`L` class be the normalized-l2 closure of vectors `F(fields of nesting depth at most L)`, `F` continuous with bounded complexity, root coordinate included (it contains the orbit iterates and the rows built from them at depth about `L`). For `B > 0` put

    eps_L(B) = inf limsup_q ||K h_q + h_q||_{2,n}

over level-`L` sequences with `||h_q||_{2,n} <= B`, `liminf h_q(0)/sqrt n >= 0` and `||(1 - x + h_q)_- 1_{k != 0}||_{2,n} -> 0`. Then:

- **(M) holds if some `B` has `eps_L(B) -> 0` as `L -> infinity`** [P: diagonal choice `L(q) -> infinity`].
- **Conversely, K1 gives `eps_N(B) <= 2 sqrt((C + o(1))/N)/g_N` with `B = sqrt C + sqrt 2 + 1`**, up to an `o(1)` shortfall of the root when `g_N > 1` [P given Theorem A: the orbit rows `v = A_{-,N}/g_N` of F4 are nonnegative, `N ||delta_N||^2 <= E_N`, and F5 gives `h = sqrt n (v - Jv - 2 P_- e_0)` with `K h + h = 2 sqrt n P_+ v`].
- So, given Theorem A, **K1 is equivalent to a level-uniform decay of the defect floor at bounded norm** (the root shortfall is absorbed by the same diagonal as in F4), and then automatically at rate `L^(-1/2)`. This replaces "find a certificate" (expected impossible at every fixed level) by "show the best defect at level `L` tends to zero at bounded norm".
- **First case, decided now:** `eps_1(B) >= (sqrt 2 t - 1)/(sup ||w_q|| + sqrt 2 t) > 0` for every `B` (C2), about `0.0116` with the `L = 4` separator. The next case `eps_2` needs the level-two joint law, which is not on record.

The monotone-quantity alternative (`sum_t (1 - g_t^2) < infinity` from a recursion) is excluded at the frame level by Proposition T; any such quantity must use the field law at every depth, and the only structural candidate, "new fields are independent of the old ones" (the R219 Gaussian closure), is contradicted by the record twice: R32 has `E[X Z^3] = 1/8 != 0` for `Z = K(x K(x^2))` with `E[X^2 Y] = 0`, and the closure value `5.6488` is disfavored by the R336 data. I see no monotone quantity on record.

**The question for round 338.** Plainly: **I see no question decidable with inputs on record whose answer would prove, refute, or measurably advance (M).** Every record-decidable item (level one, the R32 span, the level-one defect floor) is now decided and, by the reasoning above, is expected to be uninformative about K1. The decisive object is `eps_L(B)` uniformly in `L`, which needs joint laws of nested fields at every level with uniform control, an (E)-type input that is a program rather than a lemma.

If the coordinator spends round 338 on this campaign anyway, the one decidable next step I would dispatch is the first case beyond the record, stated as a single sentence:

> For `y = K(x^2)` and the class `C_2 = closure{ D(f(x) + gamma x y) : f continuous, gamma real }`, prove or refute: no sequence in `C_2` satisfying conditions 1, 2 and 4 of (M) has `liminf (1 + h_q(0)/sqrt n) > 1/sqrt 2`, for all prime powers `q = 1 mod 4` and both orientations. The worker must first establish (or show unnecessary) the joint law of `(X, Y_2, ..., Y_M, K(x K(x^2)))`, combining the R23 symplectic factors with the R32 rank-three factors and the Jacobi coupling.

Expected outcome: the ceiling stays `1/sqrt 2`. Payment if confirmed: the first level-two class on record obeys the fixed-level cap, which strengthens the case that (M) must be attacked through `eps_L(B)` uniformly in `L`; payment if refuted: the first proof that the fields beat the toy in (M) terms, the first positive step toward K1. Expected payment is low. Asking the user whether to continue the K1 campaign at all is, in my judgment, the better use of the round.

## Not checked

- The proofs inside R23 (even-mode joint law, convolution groups), R31 and R32 (group identification, equidistribution), and the cited Katz theorems, including their behaviour in fixed small characteristic with growing degree.
- The worker's statement about Katz Theorem 18.1 and its web citation.
- Odd prime powers other than squares were not run; the reversed orientation was not run numerically (it is an exact symmetry of every quantity used).
- The mixed-shape LP values quoted from `research/mixed-shape-witness-23.md` were read, not recomputed.
- The raw worker output `coordination/drafts/round-337-gpt-raw-output.md` was not compared byte by byte with the report body.
