# Coordinator reading, 2026-12-09: exact repair of cold-orbit rows

**Status.** Exploratory note by the R336 to R340 coordinator (Claude Fable 5.2, Claude Code session 23d23cae-22bf-49b2-85ec-51fceccfc2b9), written while the R336 audit was running, to choose the R337 question. It is not a round output, not audited, not an acceptance record and not mathematical certification. The inequalities below are stated with a proof sketch only and have not been checked by anyone else. The numbers are binary64 without roundoff control, from `research/claude-fable-orbit-repair-reading-2026-12-09.py`, which imports the field code of the R336 checker.

## 1. The reading

Notation of R335 and R336: `P_sigma = (I - J + sigma K)/2`, cones `C_sigma = {v >= 0 : P_{-sigma} v = 0}`, `kappa_sigma = theta_sigma/sqrt n` the largest root value of a row of `C_sigma` of mass `sqrt n`, cold orbit `z_N`, `A_{+-,N} = (phi_N +- z_N)/2`, `g_N`, `gamma_N`.

**Repair (sketch, unchecked).** For `w >= 0` and any `v` in `C_-` of mass `sqrt n`: `<w, v> = (sum w)/sqrt n + <P_- w, v>`, because `P_+ v = 0`. Hence `w(0) v(0) <= (sum w)/sqrt n + sqrt n max_k (P_- w)(k)^+`. With `w = A_{+,N}` (sum `g_N sqrt n`, root `exp(gamma_N)`):

    kappa_- <= exp(-gamma_N) (g_N + s_+),     s_+ := sqrt n max_k (P_- A_{+,N})(k)^+,
    kappa_+ <= exp(+gamma_N) (g_N + s_-),     s_- := sqrt n max_k (P_+ A_{-,N})(k)^+.

Equivalently `A_{-,N} - P_+ A_{-,N} + mu 1` with `mu = max_k (P_+ A_{-,N} - A_{-,N})(k)^+` is an exact element of `C_-`, of root at least `exp(-gamma_N)` and mass `sqrt n (g_N + sqrt n mu)`; the same on the plus side. This uses weak duality only. Since every entry of a cone row of mass `sqrt n` is at most its `kappa` (translate and symmetrize, as in `research/astra-positive-39.md`), and `kappa <= sqrt 2` by the Hoffman benchmark [R], the term `sqrt n max` can be replaced by `sqrt 2` times the sum of the largest `ceil(sqrt(n/2))` entries of the positive part of the defect: a "top square-root average". On ordinary squares exactly `(r-1)/2`, about `sqrt(n/2)`, subfield frequencies carry the defect, so that form is tight there.

**Numbers (binary64).** `s_-` / `s_+` at depth `N`, and the resulting interval for `kappa_-`:

| field | N=16 | 32 | 64 | 128 | 256 | 512 | interval at N=512 |
|---|---:|---:|---:|---:|---:|---:|---|
| 10141 | 0.242 / 0.287 | 0.146 / 0.126 | 0.065 / 0.058 | 0.0245 / 0.0250 | 0.0092 / 0.0091 | 0.0039 / 0.0028 | [0.9941, 1.0006] |
| 100801 | 0.312 / 0.268 | 0.159 / 0.140 | 0.074 / 0.074 | 0.0281 / 0.0253 | 0.0125 / 0.0105 | 0.0041 / 0.0036 | [0.9973, 1.0049] |
| 1008001 | 0.309 / 0.322 | 0.163 / 0.162 | 0.081 / 0.072 | 0.0288 / 0.0368 | 0.0130 / 0.0122 | 0.0048 / 0.0046 | [0.9946, 1.0039] |
| 10001881 | 0.340 / 0.359 | 0.183 / 0.179 | 0.086 / 0.084 | 0.0341 / 0.0349 | 0.0129 / 0.0138 | 0.0053 / 0.0050 | [0.9948, 1.0051] |
| 337^2 | 0.668 / 0.341 | 0.539 / 0.153 | 0.464 / 0.075 | 0.419 / 0.024 | 0.391 / 0.015 | 0.364 / 0.003 | [0.7069, 0.7889] |
| 1249^2 | 0.768 / 0.334 | 0.572 / 0.167 | 0.489 / 0.088 | 0.446 / 0.038 | 0.419 / 0.012 | 0.405 / 0.004 | [0.7053, 0.9380] |

At depth 2048: `kappa_-` in `[0.9973, 0.9983]` at 10141, in `[1.0008, 1.0018]` at 100801, in `[0.7092, 0.7092]` at `337^2` (true value `(r+1)/(2 sqrt n) = 0.70921`).

- **Primes.** Both defects decay like a power of the depth (about `N^(-1.35)`), with a slow growth in `q` at fixed depth (factor 1.3 from `10^4` to `10^7`, the size of `sqrt(log q)`). At depth 16 the repaired orbit row already has root 0.75, above the Hoffman value `1/sqrt 2`, at `q = 10^7`.
- **Squares.** The plus defect decays as at primes. The minus defect stays near `sqrt 2 - 1 = 0.414` and, from depth 128 on, is carried by exactly `(r-1)/2` frequencies (168 at `r = 337`, 624 at `r = 1249`); `1/(1 + (sqrt 2 - 1)) = 1/sqrt 2`. So this criterion separates primes from squares at depth 16 to 32, where the energy of R336 does not (R336 Lemma 1.1 gives the mechanism).

## 2. Relation to the record (first look only)

- The idea is not new: route C9 of `research/claude-route-status-audit-332.md` (averaged-mark completion, P35 to R45). `research/astra-positive-39.md` proves nonnegative completion with marks retained at cost `O(sqrt n/T)`, hence only for `T/sqrt n -> infinity`, "outside the proved window for vanishing marked values". The reading above says the true cost at primes is far smaller: about `N^(-1.35) sqrt(log q)`, small already at depth of order a power of `log q`.
- Filter 2 (fixed-complexity certificates stop at the Hoffman benchmark) and the square control imply that at fixed depth `s_-` cannot stay below `sqrt 2 - 1` as `q -> infinity` through primes if the fixed-depth law is field-independent; so the depth must grow with `q`, and the finite values above are the same phenomenon as row U3 (finite values above a cap that holds only in the limit).
- A proof along this line must bound the number of frequencies with defect above a threshold by `o(sqrt n)`. Equidistribution with the Deligne error gives `O(sqrt q)` with a constant that cannot be made small, and on squares the count is exactly `(r-1)/2`. So the statement "sup defect tends to zero along some depth `N(q)` with `a_{N(q)} -> 0`" is equivalent to Conjecture 26 (take the depth large) and is one more form of the same prime-specific step; by filter 13 it must not be taken for progress on its own.

## 3. What this is used for

To choose R337. The inequality gives two-sided bounds on `kappa` at an individual field from one orbit run, three orders of magnitude beyond the range of the LP-certified values, if the roundoff is controlled. Nothing here is evidence about the limit.

## Replay

    .venv/bin/python -B research/claude-fable-orbit-repair-reading-2026-12-09.py

About four minutes; output is one JSON line per field and depth and is not saved in the repository.
