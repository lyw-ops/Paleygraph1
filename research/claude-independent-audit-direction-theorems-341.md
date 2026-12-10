# R341 line B: independent audit of the direction-theorem report (weighted Redei minor, C25, M1, RNC)

Auditor: Claude (Opus 5.5), independent auditor of round 341 line B, first audit, 2026-12-10. This is an agent audit. It is not a human acceptance and not a mathematical certification. I took no part in the round and did not read the second audit or its scripts.

Under audit: `research/gpt-direction-theorems-341.md` (worker GPT Astra). Brief: `coordination/missions/round-341/audit-b-341.brief.md`. Worker brief: `coordination/missions/round-341/gpt-direction-theorems-341.brief.md`.

Notation as in the report: `A` in `F_p`, `|A| = m >= 2`, `M = m^2 < p`, `g = M - m`, `R(X,Y) = prod_{a,b in A} (X - a + Y b)`, `j(u) = M - |A - uA|`, `r_z` the fibre sizes at slope `u`, `n = (p-1)/2`, `L = m(m-1)`.

## Summary of verdicts

| Claim | Verdict |
| --- | --- |
| 1. Inequality (1) | **Confirmed.** Proved for every prime `p`, every `A` with `2 <= m`, `m^2 < p`, every `k >= 0` with `2k < g`. With a sharper (optional) budget, see correction D1: `sum_u (k+1-j(u))_+ <= (k+1)(p - g + k - 1)`. |
| 2. Rank claim for `T(0)` | **Confirmed**, every step checked; two presentational points (R1, R2), no gap. |
| 3. Degree and multiplicity budget | **Confirmed.** Correction D1 (sharpening, not an error): the determinant degree is at most `(k+1)(p-g+k-1)`, and this value is attained in 25 of the 26 exact bivariate cases computed. |
| 4. C25 and M1 | **Confirmed.** Definitions of `C_A(u)`, the cap `10m = 2(k+1)`, ordered counts and the identity match R331 exactly. Arithmetic `4.801` correct. M1 follows with `c_0 = 0.01` (indeed any `c_0 < 1 - 1/sqrt 2`). |
| 5. Positive density of both signs; RNC | **Confirmed.** `0.05602` and `p/40` correct. RNC (R326 Section 0) follows with `eps_0 = 0.025`, `c_0 = 0.01` from the report's own constants; with D1, `eps_0` up to about `0.059` at `c_0 = 0.01`, and RNC holds for every `c_0 < 1 - 1/sqrt 2` with `eps_0 = eps_0(c_0) > 0`. |

I looked for an error and did not find one. The argument is short, elementary and, as far as I can check line by line and numerically, correct.

## 1. The rank claim (Section 4.1)

Setting. `R(X,0) = prod_{a in A} (X-a)^m` (every factor `X - a + 0*b`), monic of degree `M`. `E_i = (X^p - X) X^i mod R(X,0)`. `T(0)` has rows `l = g-k+1, ..., M-1` (that is `m + k - 1 >= k + 1` rows) and columns `i = 0..k`.

Step by step.

1. *Kernel vector and degree of E.* A kernel vector `d` gives `D = sum d_i X^i`, `deg D <= k`, `D != 0`, and `E = sum d_i E_i(X,0)` with zero coefficients in degrees `g-k+1..M-1`; since `deg E <= M - 1`, `deg E <= g - k` (or `E = 0`). Correct.
2. *Congruence (2).* `E = (X^p - X) D mod R(X,0)`, hence mod `(X-a)^m` for each `a in A`. In characteristic `p`, `X^p - a^p = (X-a)^p`, and `a^p = a` for `a in F_p`, so `X^p - X = (X-a)^p + a - X`. Since `p > M >= m`, `(X-a)^p = 0 mod (X-a)^m`. So `E = (a - X) D mod (X-a)^m`. Correct.
3. *Divisibility of W.* Write `E = (a-X) D + (X-a)^m F`. Then `E' = -D + (a-X) D' + (X-a)^{m-1} (m F + (X-a) F')`, and `E'D - ED' + D^2 = (X-a)^{m-1} [ (mF + (X-a)F') D - (X-a) F D' ]`. Hence `(X-a)^{m-1} | W`. The factors for distinct `a` are coprime, so `prod_a (X-a)^{m-1}`, of degree `m(m-1) = g`, divides `W`. Correct.
4. *Degree count.* `deg(E'D - ED') <= (g-k-1) + k = g - 1` (the leading terms do not need to cancel for the bound), and `deg D^2 <= 2k < g`. So `deg W < g` and `W = 0`. The case `E = 0` gives `W = D^2 != 0` of degree `<= 2k < g`, contradiction already; the case `D` constant is covered by the same count. The hypothesis `2k < g` is used exactly here (and in `k < g` at the end). Correct.
5. *From W = 0 to E = (c - X) D.* `((E + XD)/D)' = (E'D + D^2 + X D D' - E D' - X D D')/D^2 = W / D^2 = 0`. Reduce `(E + XD)/D = U/V` with `gcd(U,V) = 1`. From `U'V = U V'`: `U | U'V`, so `U | U'`, so `U' = 0`; and `V | U V'`, so `V | V'`, so `V' = 0`. `deg U <= deg(E + XD) <= max(g-k, k+1) < p` and `deg V <= k < p`; a polynomial over `F_p` of degree `< p` with zero derivative is constant. (If `U = 0` then `E = -XD`, the case `c = 0`.) Hence `E + XD = c D` with `c in F_p`. Correct. This is the only place where the degree threshold `p` is used against the characteristic, as the report says. Remark R1: the report says "if `U != 0`"; the zero case is the trivial constant `0`, as it notes.
6. *Contradiction.* `(c - X) D = (a - X) D mod (X-a)^m`, so `(c - a) D = 0 mod (X-a)^m` and `(X-a)^m | D` for every `a in A` with `a != c`. There are at least `m - 1` such `a` (exactly `m - 1` if `c in A`, `m` if not). Hence `deg D >= m(m-1) = g > k` unless `D = 0`. Contradiction. Correct in both cases.

Verdict: **proved.** Remark R2: the statement "the square check on the minor itself" is also correct: at `q = r^2`, `A` in `F_r`, `X^q - X = (X^r - X)^r + (X^r - X)` and `R(X,0) | (X^r - X)^r` because `m <= r`, so the `i = 0` remainder is `X^r - X` whenever `r < M`, which has no coefficient in the retained rows once `g - k + 1 > r`; the rational function `(E + XD)/D` in the derivative argument becomes `X^r`, of degree `r < q`, nonconstant with zero derivative. Exact computation confirms the rank loss (Section 5(c)).

## 2. The degree bound (3)

Every factor `X - a + Y b` has total degree 1, so every monomial of `R` has total degree at most `M` and `X^M - R` has total degree `<= M` and `X`-degree `< M`. One reduction step replaces `c(Y) X^s` (`s >= M`) by `c(Y) X^{s-M} (X^M - R)`, which does not raise total degree. The dividend `X^{p+i} - X^{i+1}` has total degree `p + i`; the term `-X^{i+1}` is already reduced when `i + 1 < M` and has total degree `i + 1 <= p + i` in any case. So the remainder has total degree at most `p + i` and `deg_Y T_{l,i} <= p + i - l`. Correct; exact bivariate computation found no entry exceeding this bound (Section 5(b)).

**Correction D1 (sharpening; optional).** The report bounds each entry by `p - g + 2k - 1` and multiplies by `k + 1`. Every term of the Leibniz expansion of the selected `(k+1) x (k+1)` minor has degree at most `sum_i (p + i - l_{sigma(i)}) = (k+1) p + k(k+1)/2 - sum(selected l)`, independent of `sigma`. The selected rows are `k+1` distinct integers in `[g-k+1, M-1]`, so their sum is at least `(k+1)(g-k+1) + k(k+1)/2`. Hence

    deg P <= (k+1)(p - g + k - 1),

and (1) holds in the sharper form `sum_u (k+1-j(u))_+ <= (k+1)(p - g + k - 1)` (1s). For `k = 0` both read `p - g - 1` (DSW). In 25 of the 26 exact cases of Section 5(b), `deg P` equals `(k+1)(p-g+k-1)` exactly (the exception, `p = 11`, `m = 3`, `k = 0`, has degree 3 against 4), so (1s) is generically the true degree of the minor, not merely a bound. The report's (3) is correct as stated, only weaker.

## 3. Kernel and divisibility step

- `R(X,u) = prod_z (X - z)^{r_z}` and `D_u = prod_{r_z > 0} (X - z)^{r_z - 1}` has degree `sum (r_z - 1) = M - |A - uA| = j(u)`. Since `X^p - X = prod_{z in F_p} (X - z)` has every `z` as a simple root, `R(X,u) | (X^p - X) D_u`. Correct.
- If `j(u) <= k`, for every `Q` with `deg Q <= k - j(u)`, `(X^p - X) Q D_u = 0 mod R(X,u)`, so the coefficient vector of `Q D_u` lies in the kernel of the full `T(u)` (all `M` rows), hence of the selected rows. The space has dimension `k + 1 - j(u)`. Correct.
- Specialization: `R` is monic in `X` with leading coefficient 1 independent of `Y`, so division in `F_p[Y][X]` specializes at `Y = u` to division by `R(X,u)`, of the same degree. Correct. Because the leading coefficient never vanishes, no slope in `F_p` loses degree; the slope at infinity is not a value of `Y` and plays no role (it is not counted on the left of (1)).
- Nullity `h` at `u` gives `(Y-u)^h | P`: with a constant invertible `C` whose first `h` columns span the kernel at `u`, `P(Y) det C = det(T_sel(Y) C)` and the first `h` columns of `T_sel(Y) C` vanish at `Y = u`. Correct.
- `u = 0`: `j(0) = g > k`, so the factor exponent is `0`, consistent with `P(0) != 0`. Correct.
- Distinct `u` give coprime factors, so `prod_u (Y-u)^{(k+1-j(u))_+} | P`, `P != 0`, and the degree comparison gives (1). Correct.

Exact check (Section 5(b)): in every computed case the order of vanishing of `P` at each `u` is at least `(k+1 - j(u))_+`.

## 4. The conversions

- **(4).** `sum_{u in S} min(j, k+1) = sum_{u in S} [(k+1) - (k+1-j)_+] >= (k+1)|S| - sum_{u in F_p} (k+1-j)_+`. Correct.
- **(5).** For `u != 0`, `a - ub = a' - ub'` with `(a,b) != (a',b')` forces `a != a'` and `b != b'`, so `C_A(u) = sum_z r_z (r_z - 1)` equals the R331 definition `#{(a,b,c,d): a != b, c != d, a - b = u(c - d)}` (`research/gpt-five-routes-331.md`, line 95) exactly, ordered counts on both sides. `r(r-1) >= 2(r-1)` for every integer `r >= 1`. Correct; exact equality of `sum_z r_z(r_z-1)` with the R331 count and `C >= 2j` were checked on all sets of Section 5(d).
- **Identity.** The nonsquare-slope solutions are the ordered pairs of nonzero ordered differences with opposite characters, `2B(L - B)`. Matches R331 and its audit Section 5(a). Exact on every tested set (Section 5(d)).
- **(6).** `k + 1 = 5m`, cap `10m = 2(k+1)` as in C25 (R331 line 99, cap exactly `10m`). `min(C, 10m) >= min(2j, 2(k+1)) = 2 min(j, k+1)`. Budget `p - g + 2k - 1 = p - m^2 + 11m - 3`. With `m^2/p -> 0.9801`: `10m (n - (p - m^2 + 11m - 3)) = 10m (0.5 - 0.0199 - o(1)) p = (4.801 - o(1)) m p`, and `2m^3 = (1.98 + o(1)) m p`. Correct. `2k < g` holds once `10m - 2 < m^2 - m`, i.e. `m >= 11`.
- **C25 to M1.** As in the R331 audit Section 5(a): a bad graph of maximum degree at most 1 has `B <= m` (bad sign), the capped sum is at most `2B(L-B) <= 2m(L - m) < 2m^3`, subsets keep maximum degree at most 1. M1 as stated in `research/claude-matching-near-clique-327.md` line 22 follows with `c_0 = 0.01`. Correct.
- **Section 4.4.** `k = floor(p/10)`, `2k < g` for large `p`. `2(k+1)(n - (p - g + 2k - 1)) = 2(0.1)(0.5 - 0.0199 - 0.2) p^2 (1 + o(1)) = (0.05602 - o(1)) p^2`. Then `B(L-B) >= 0.02801 p^2 (1 - o(1))` and `min(B, L-B) >= B(L-B)/max(B, L-B) >= B(L-B)/L > 0.0285 p > p/40`. Correct.
- **Sampling.** For `|A'| = N > m`, a uniform `m`-subset has expected bad (resp. good) ordered pairs `E(A') L / (N(N-1))`; each `m`-subset has at least `p/40`, so `E(A') >= (p/40) N(N-1)/L >= N(N-1)/(40 * 0.9801)`. Correct.

**Constants for RNC (R326 Section 0: E(A) counts bad ordered pairs; every `A` with `E(A) <= eps_0 n^2` has `n <= (1 - c_0) sqrt p`).** If `n > 0.99 sqrt p` then `n >= m + 1` and `E(A) >= n(n-1)/39.2 > 0.025 n^2` for large `n`. So RNC holds with **`eps_0 = 0.025`, `c_0 = 0.01`**, from the report's own constants. With (1s) and the optimal `k = floor(0.24 p)` (here `2k < g` holds), `B(L-B) >= ((gamma - 1/2)/2)^2 p^2 (1 - o(1))` with `gamma = m^2/p`, giving a bad fraction at least `(gamma - 1/2)^2/(4 gamma^2) - o(1)`, about `0.0600` at `gamma = 0.9801`: `eps_0` up to about `0.059` at `c_0 = 0.01`. More generally, for every `c_0 < 1 - 1/sqrt 2 = 0.2929` RNC holds with `eps_0 = (gamma - 1/2)^2/(4 gamma^2) - o(1)`, `gamma = (1 - c_0)^2`. This is a robust form of the Hanson-Petridis bound: sets of size `(1 + delta) sqrt(p/2)` have a positive proportion of both signs. The `k = 0` case of the same chain is the DSW proof of Hanson-Petridis (`m(m-1) <= (p-1)/2` for cliques), noted by Yip.

Both signs: the argument is symmetric, so the same bounds hold for the good sign (near-independent sets), as RNC's reversed control requires. For `p = 3 mod 4` the identity is trivial (`B = L/2`), irrelevant to the record.

## 5. Exact numerical tests (finite evidence only)

All arithmetic is exact integer or modular arithmetic; ratios are used only as search objectives. Outputs were written to the session scratchpad (not repository files); the summaries below are copied from them.

Scripts and SHA-256:

- `research/paley-341-audit-direction-ineq1.py`: `f5925d0163d62f3fc7f4b2955ecc37fe410125a4d840767ec5f216559bf926ec`
- `research/paley-341-audit-direction-climb.py`: `c1d2dabf9797dd5ea14f6c493b038113bffb49fa34cba2bcdce70ccbbf37acbf`
- `research/paley-341-audit-direction-rank.py`: `d4dacc4409483fada7bd54323a463c8b0ec7d36f586f0fe9abf7f3b711deae6c`
- `research/paley-341-audit-direction-target4001.py`: `33e10ec9917a7a2c6c2de8fa14fa54235a9a577af43ac6db9adc2108be8fb781`

(a) **Inequality (1) directly** (`paley-341-audit-direction-ineq1.py`, `paley-341-audit-direction-climb.py`).

For each set, `j(u)` for all `u in F_p` and every admissible `k` (`0 <= k`, `2k < g`), both the claimed budget (1) and the sharp budget (1s).

- Exhaustive over all `m`-sets containing `{0, 1}` (an affine normal form; `j` is invariant under `x -> s x + t`, `s != 0`): 16 primes from 5 to 61 (both residues mod 4), all `m` with `m^2 < p` up to `m = 6` (`m <= 6` at `p = 59, 61`), 1,554,759 sets.
- Random sets (400 per `(p, m)`), structured sets (arithmetic and geometric progressions, multiplicative subgroups and their cosets, unions of cosets with 0, initial segments of a larger subgroup, squares, two-dimensional progressions; 5,518 sets) and hill-climbing on the slack (238 runs), at the 74 primes from 11 to 397 and several `m` per prime including the largest `m` with `m^2 < p` and `floor(0.99 sqrt p)`: 145,356 sets.
- Adversarial climbing at moderate `k` (`paley-341-audit-direction-climb.py`): maximise `max_{k >= 1} LHS/RHS_sharp` from AP, two-dimensional AP and random starts, `p = 53, 101, 103, 197, 199, 401, 409`, three sizes each (63 runs).

Result: **no violation of (1) and no violation of the sharper (1s)** among 1,700,115 sets (all admissible `k`). The minimum slack is 0, attained only at `k = 0` (DSW equality, for example `p = 29`, `m = 5`, `A = {0, 1, 2, 13, 18}`), so the bound is sharp at `k = 0`. At `k >= 1` the largest ratio found against the sharp budget is `0.986` (`p = 53`, `m = 3`, `k = 2`: 142 against 144; claimed budget 150), and about `0.97` for progressions at `p = 101` to `409`. Finite evidence only.

(b) **Rank claim and bivariate T(Y)** (`paley-341-audit-direction-rank.py`).

- Rank of `T(0)` over `F_p` (part 1): primes 101, 197, 401, 409, 1009, 2003; `m` in {2, 3, 5, largest with `m^2 < p`} (only the largest at `p > 500`); random sets and an arithmetic progression; every admissible `k` when `M <= 400`, and about 15 values of `k` spread over `[0, (g-1)/2]` (including both ends) otherwise. **2360 cases, full column rank `k + 1` in every one.** (The numpy remainder and rank routines were cross-checked against the plain-list routines on a sample.)
- Full bivariate `T(Y)` over `F_p[Y]` (part 2): eight sets with `p = 11` to `29`, `m = 2` to `4`, every `k <= min(3, (g-1)/2)`, 26 cases. `R` has total degree exactly `M` and is monic in `X`; no entry violates `deg_Y T[l,i] <= p + i - l`; a nonzero minor at `Y = 0` exists on the retained rows; `deg P` equals `(k+1)(p - g + k - 1)` in 25 of the 26 cases and is below it in the other (the report's budget `(k+1)(p-g+2k-1)` is strictly larger for `k >= 1`); and `ord_{Y=u} P >= (k+1 - j(u))_+` at every `u in F_p` in all 26 cases. Finite evidence only; the proof is in Sections 1 to 3.

(c) **Power of the test at squares** (same script, part 3). `q = 25, 49, 121, 169`, `A = {0, ..., m-1}` in `F_r`, field arithmetic in `F_{r^2} = F_r[w]`. With `m = r - 1`: `T(0)` (computed with `X^q`) is rank deficient for **every** admissible `k` (`q = 25`: 6 of 6; `49`: 15 of 15; `121`: 45 of 45; `169`: 66 of 66), its column `i = 0` vanishes on the retained rows for small `k`, and inequality (1) fails (for example `q = 121`, `m = 10`, `k = 0`: left side 110 against 30; `q = 169`, `m = 12`, `k = 0`: 156 against 36). Violations occur at 4, 12, 40, 60 values of `k` respectively. (At `m = 3` and `q >= 49` the rank is full and (1) holds; the failure needs `m` near `r`.) So the tests can detect the failure the report predicts. Note that the failure of (1) at squares is elementary: every `u` outside `F_r` has `j(u) = 0`.

(d) **Finite target `p = 4001`, `m = 62`, `k = 309`** (`paley-341-audit-direction-target4001.py`). `g = 3782`, budget `p - g + 2k - 1 = 836` (sharp budget `p - g + k - 1 = 527`), `n = 2000`. Ten sets: two random, AP, geometric progression of the primitive root 3, first 62 elements of the subgroup of order 80, first 62 squares, `{x^2 : 1 <= x <= 62}`, an 8 x 8 two-dimensional progression, a greedy-plus-local-search near-clique and near-coclique. On every set: identity `sum_{nonsq} C_A = 2B(L-B)` exact; `C >= 2j` everywhere; left side of (1) at `k = 309` at most 69708 (AP) against 259160 (claimed) and 163370 (sharp); `sum_{nonsq} min(j, 310) >= 594240` against `(k+1)(n - 836) = 360840`; capped sum `sum_{nonsq} min(C_A, 620)` between 1188480 (AP) and 1240000 against the predicted floor `721680` and `2 m^3 = 476656`. The worker's numbers `836`, `721680`, `476656` are correct. The near-cliques found by local search have 1038 bad ordered pairs out of 3782 (about 27 percent), far from the regime the theorem excludes; at `p = 1009, 2017, 4001, 8009` greedy near-cliques of size `floor(0.99 sqrt p)` have `min(B, L-B) = 210, 480, 1010, 2250` against `p/40 = 25, 50, 100, 200`. These are not stringent tests of Section 4.4; the proof, not the data, carries it.

## 6. Literature and consistency

- `k = 0` of (1) is exactly Di Benedetto, Solymosi and White, arXiv:2001.06994, Theorem 1 (`|A||B| - min + 2` directions for `|A||B| < p`), restricted to `F_p` slopes. Yip (arXiv:2010.01784, and arXiv:2004.01175) records that this recovers the Hanson-Petridis clique bound. My exhaustive runs show (1) is attained with equality at `k = 0` (DSW tight) for small primes.
- Ghidelli, arXiv:1903.03881, counts rich and poor directions with Redei multiplicities by iterated derivatives, for sets of size above `p`; it does not state (1). Szonyi's and Fancsali-Sziklai-Takats's work concerns the number of directions, not a weighted multiplicity budget for Cartesian products. Hanson-Petridis (arXiv:1905.09134) is the exact-containment case.
- I did not find (1) for `k >= 1`, a robust Hanson-Petridis bound, or the RNC-type statement "every set of size `(1 + delta) sqrt(p/2)` in `F_p` has a positive proportion of both quadratic signs among its differences" in the sources I searched (two public web searches plus the cited papers' abstracts). This is not a priority check; a weighted Redei argument of this kind could exist in the finite-geometry literature under another name. No repository content was sent.
- Consistency: no known construction contradicts the claims. Known near-cliques at primes are far smaller (R326 greedy: `n / sqrt p` about 0.1 to 0.44 at `eps = 0.05`); the exact maxima M(p) of R327 for matching-type sets (`p <= 241`) fall to about `0.71 sqrt p` near `p = 240`, consistent with M1 at `c_0 = 0.01`; the claims fail at `q = r^2` as they must (Section 5(c)); the clique bound recovered at `k = 0` is Hanson-Petridis, which is consistent with all known lower-bound constructions for Paley clique numbers (of order `log p` to `log p log log log p`).

## 7. Effect on the record

In the sense of `docs/ROUND_REVIEW.md`:

- **C25** (`research/claude-route-status-audit-332.md`, row C25; R331 route 5): **removed** (proved, for all large primes `p = 1 mod 4`, with lower bound `(4.801 - o(1)) m p`).
- **B5, M1** (`research/claude-matching-near-clique-327.md` line 22): **removed** (proved with `c_0 = 0.01`; any `c_0 < 1 - 1/sqrt 2`). The method barriers recorded in B5 (Stepanov schemes linear in character values) stand as barriers for their method class; the statement is proved by a different method.
- **B4, RNC** (`research/claude-robust-near-clique-326.md` Section 0): **removed** (proved with `eps_0 = 0.025`, `c_0 = 0.01`; sharper constants in Section 4).
- **UNV** (`research/claude-independent-audit-matching-near-clique-327.md` Section 5.3): not proved, but no longer needed for M1; its only recorded payoff (M1 for perfect matchings) is now proved. Effect on the statement itself: unchanged; on the line: superseded.
- **U(c)** (row B3): **unchanged.** RNC is a consequence of U (R324 Proposition D), so RNC does not give U. What changes is that Proposition D is no longer a barrier ("U is at least as hard as a robust clique bound" no longer marks U as beyond reach for that reason); R324 said exactly that if a robust clique bound below `sqrt p` were known, "Proposition D is no barrier and route (a) becomes a realistic proof target". The R325 audit Section 6.3 names the next lemma: U restricted to indicator vectors of arbitrary size.
- **C24, structured half: unchanged.** As recorded, the structured half follows from U(c) through S1(K) (R324, Propositions A to C). RNC is listed in row C24 as an alternative input, but no implication RNC => S1(K) or RNC => structured half is proved on record: R324 Section 2, item 2, names the missing *inverse step* (from a law with large `g` on `D_+` to a near-clique set `E` of size comparable to `r`), and the R340 audit says RNC is "a barrier input for the structured half of C24, not a sufficient statement". The remaining obligation for the structured half is that inverse step (or S1(K), or U).
- **C24, diffuse half: unchanged.** Still needs an order-one L2 bound on `D_-` and a flatness estimate (checkpoint 324), or prime cancellation on `D_-` (R329); nothing in this round touches it.
- **(G)**, `limsup theta_+/sqrt p < 1`: not proved. The report says so correctly (Section 5 of the report).

**Two sets and other caps.** Other caps: (1) gives every cap of the form `2(k+1)` with `2k < g` at once; nothing more is needed. Two sets: the report does not claim the extension, and I agree with its own caution. For a grid `A x B` the rank argument plausibly goes through with `g = |A||B| - |A|` (the DSW form), but (not checked in full here) it controls ratios of internal differences `(A - A)/(B - B)`, hence only the mixed count `B_A (L_B - B_B) + (L_A - B_A) B_B`, not the signs of the cross differences `A - B` in the report's open lemma.

**Stop rule check.** The worker's rule (budget strictly below `(k+1)(n - m^2/5)` at `k+1 = 5m`) cannot be met by known tools alone: DSW (`k = 0`) yields only order `p` for the capped sum, as the R331 audit recorded. The new minor meets it with budget `p - m^2 + 11m - 3`, about `0.02 p`, against `n - m^2/5`, about `0.30 p`. The rule is honest and it is passed.

## 8. Judgment

The report is correct. I checked every step of the rank claim, the degree budget, the kernel and divisibility step and the conversions by hand, and tested them by exact computation; I found no error, only an optional sharpening of the degree budget (D1), which the exact computations show is generically the true degree of the minor. The prime-specific input is genuine and located exactly: a rational function of degree below `p` with zero derivative is constant, which fails at `q = r^2` through `X^r`, and the computed rank loss and violations of (1) at `q = 25, 49, 121, 169` confirm it.

Consequences, all for large primes `p = 1 mod 4`: C25 holds; M1 holds with `c_0 = 0.01`; RNC holds with `eps_0 = 0.025`, `c_0 = 0.01` (and for every `c_0 < 1 - 1/sqrt 2` with some `eps_0 > 0`). These three recorded obligations should be recorded as removed, subject to the second audit and the user's acceptance. U(c), both halves of C24 and (G) are unchanged; the structured half of C24 still needs the inverse step from a structured law to a near-clique (or U itself), and the diffuse half still needs its L2 and flatness inputs. Finite computations are evidence only; the proof stands on the argument above.
