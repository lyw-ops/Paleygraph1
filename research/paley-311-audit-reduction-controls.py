"""Round 311 audit: abstract counterexamples of part (b) and the R308 cap input.

Block 'abstract': cold orbits for K = I - J, K = -(I - J) and K = S - J
(S = translation by n/2) at the square-field sizes n = (r^2-1)/2, d = r-1,
m = (r+1)/2, with the hypotheses of question (b) checked on the symbol.

Block 'katz': for q = r^2 the unit phases z_a = Phat(a)/r, a outside {0, n},
where Phat is the DFT on Z/(q-1) of P[a] = chi(1 - g^a).  Tests the two-lift
moment bound |mean z^k| <= k/r + 4/(q-1) used in R308 (4) and the resulting
explicit Fejer cap bound, in prime and in prime-power r.

Block 'arb31': an Arb ball recomputation of the r = 31 controls with a dense
matrix K (no DFT), to compare with the candidate's interval rows.

All floating output is a binary64 diagnostic; the Arb block is an outward
enclosure of the exact orbit for the integer symbol built here.
"""

import json
import sys
from math import pi, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np

FIELD = run_path(str(Path(__file__).resolve().parent / "paley-311-audit-reduction-field.py"))


def cold_orbit(symbol, steps):
    n = len(symbol)
    x = np.zeros(n)
    for _ in range(steps):
        phi = np.abs(x)
        phi[0] = sqrt(4.0 + x[0] * x[0])
        x = (x + np.fft.ifft(symbol * np.fft.fft(phi)).real) / 2
    return x


def abstract(r, multiple=1):
    n = (r * r - 1) // 2
    d = r - 1
    m = (r + 1) // 2
    T = FIELD["window"](n)
    b = 4 * T * multiple
    rows = []
    h = np.arange(n)
    examples = {"I-J": np.where(h == 0, 0.0, 1.0), "-(I-J)": np.where(h == 0, 0.0, -1.0)}
    if n % 2 == 0 and m % 2 == 0:
        examples["S-J"] = np.where(h == 0, 0.0, (-1.0) ** h)
    for name, symbol in examples.items():
        nonzero_multiples = symbol[m::m]
        eps = int(nonzero_multiples[0])
        x = cold_orbit(symbol, b)
        bulk = x[1:]
        row = dict(
            block="abstract", K=name, r=r, n=n, d=d, m=m, T=T, b=b,
            symbol_values_off_zero=sorted(set(int(v) for v in symbol[1:])),
            symbol_even=bool(np.array_equal(symbol[1:], symbol[:0:-1])),
            coherent_sign_on_multiples_of_m=eps,
            coherent=bool(np.all(nonzero_multiples == eps)),
            m_over_sqrt_n=m / sqrt(n),
            m_le_three_quarters_sqrt_n=bool(m <= 0.75 * sqrt(n)),
            plus_rank=int(np.sum(symbol == 1)), minus_rank=int(np.sum(symbol == -1)),
            K00=float(symbol.sum() / n),
            comb_sum=float(x[::d].sum()),
            comb_sum_over_b=float(x[::d].sum()) / b,
            sqrt_2b=sqrt(2 * b), two_sqrt_b=2 * sqrt(b),
            mark=float(x[0]),
            P_b=float(np.sum(np.maximum(bulk, 0.0) ** 2)),
            N_b=float(np.sum(np.maximum(-bulk, 0.0) ** 2)),
            E_b=float(np.dot(x, x)),
            b2_over_m=b * b / m,
        )
        if name == "S-J":
            row["pair_sum"] = float(x[0] + x[n // 2])
            row["comb_sum_formula_residual"] = float(x[::d].sum() - (x[0] + x[n // 2]) * (n - m) / (n - 2))
            others = np.delete(x, [0, n // 2])
            row["spread_outside_marked_pair"] = float(others.max() - others.min())
        else:
            row["comb_sum_formula_residual"] = float(x[::d].sum() - x[0] * (n - m) / (n - 1))
            row["spread_of_bulk"] = float(bulk.max() - bulk.min())
        rows.append(row)
    return rows


def katz(r, degrees=12):
    q = r * r
    n = (q - 1) // 2
    s, P, _tables = FIELD["paley_symbol"](q)
    Phat = np.fft.fft(np.array(P, dtype=float))
    good = np.ones(q - 1, dtype=bool)
    good[0] = False
    good[n] = False
    z = Phat[good] / r
    worst = 0.0
    for k in range(1, degrees + 1):
        worst = max(worst, abs(np.mean(z ** k)) / (k / r + 4 / (q - 1)))
    lam = (n * np.fft.ifft(np.array(s, dtype=float)).real / r)[1:]
    caps = []
    for eps in (0.25, 1 / 16, 1 / 64, 1 / 256):
        N = int(np.floor(eps ** -0.5 + 1e-12))
        count = int(np.sum(lam >= 1 - eps - 1e-12))
        # mean of the Fejer kernel f_N over good lifts is at most
        # 1/N + sum_{0<|k|<N} (N-|k|)/N^2 * (|k|/r + 4/(q-1)); f_N >= (2/pi)^2 on the cap
        mean_bound = 1 / N + sum(2 * (N - k) / N ** 2 * (k / r + 4 / (q - 1)) for k in range(1, N))
        caps.append(dict(eps=eps, N=N, cap_fraction=count / (n - 1),
                         explicit_bound=(pi / 2) ** 2 * mean_bound,
                         cap_fraction_over_sqrt_eps=count / (n - 1) / sqrt(eps)))
    return dict(block="katz", r=r, q=q, char=FIELD["factor_prime_power"](q)[0],
                max_modulus_error=float(np.abs(np.abs(z) - 1).max()),
                worst_ratio_moment_to_bound=float(worst), degrees=degrees, caps=caps)


def arb31(r=31):
    from flint import arb, arb_mat, ctx

    ctx.prec = 300
    q = r * r
    s, _P, _tables = FIELD["paley_symbol"](q)
    n = len(s)
    T = FIELD["window"](n)
    b = 4 * T
    cosines = [(arb(2 * t) / n).cos_pi() for t in range(n)]
    col = [sum((s[h] * cosines[(i * h) % n] for h in range(1, n)), arb(0)) / n for i in range(n)]
    K = arb_mat(n, n, [col[(i - j) % n] for i in range(n) for j in range(n)])
    zero = arb(0)
    out = []
    for side in (1, -1):
        x = [zero] * n
        work = zero
        for _ in range(b):
            phi = [abs(v) for v in x]
            phi[0] = (4 + x[0] * x[0]).sqrt()
            Hm = K * arb_mat(n, 1, phi)
            H = [side * Hm[i, 0] for i in range(n)]
            y = [(x[i] + H[i]) / 2 for i in range(n)]
            amount = zero
            for i in range(1, n):
                amount += (-y[i]).max(zero) * (x[i] - H[i])
            work += amount.max(zero)
            x = y
        N = sum(((-v).max(zero) ** 2 for v in x[1:]), zero)
        root = arb(T).sqrt()

        def ends(value):
            scaled = value * 10 ** 6
            return [int(scaled.lower().floor().unique_fmpz()), int(scaled.upper().ceil().unique_fmpz())]

        out.append(dict(block="arb31", base=r, T=T, side=side, precision=300,
                        work_scaled_millionths=ends(work / root),
                        N_scaled_millionths=ends(N / root),
                        work_radius=float((work / root).rad()), N_radius=float((N / root).rad())))
    return out


def sign_search(n, m, trials=3000, steps=200, seed=1):
    """Random even +-1 symbols equal to +1 on the nonzero multiples of m.

    Reports the least comb sum with and without the mark over 1 <= h <= steps.
    Question (b) asks about the sign of the comb mean in this abstract class.
    """
    rng = np.random.default_rng(seed)
    d = n // m
    least_with = least_without = None
    for _ in range(trials):
        half = rng.choice([-1.0, 1.0], size=n // 2 + 1)
        symbol = np.zeros(n)
        for h in range(1, n // 2 + 1):
            symbol[h] = half[h]
            symbol[n - h] = half[h]
        symbol[m::m] = 1.0
        symbol[0] = 0.0
        x = np.zeros(n)
        for _step in range(steps):
            phi = np.abs(x)
            phi[0] = sqrt(4.0 + x[0] * x[0])
            x = (x + np.fft.ifft(symbol * np.fft.fft(phi)).real) / 2
            total = float(x[::d].sum())
            least_with = total if least_with is None else min(least_with, total)
            least_without = total - x[0] if least_without is None else min(least_without, total - x[0])
    return dict(block="sign_search", n=n, m=m, d=d, m_over_sqrt_n=m / sqrt(n), trials=trials,
                steps=steps, seed=seed, least_comb_sum_with_mark=least_with,
                least_comb_sum_without_mark=float(least_without))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    if mode in ("all", "abstract"):
        for r in (27, 243):
            for row in abstract(r):
                print(json.dumps(row), flush=True)
        for row in abstract(27, multiple=50):
            print(json.dumps(row), flush=True)
        for row in abstract(31):
            print(json.dumps(row), flush=True)
    if mode in ("all", "katz"):
        for r in (9, 25, 27, 49, 81, 121, 125, 31, 103):
            print(json.dumps(katz(r)), flush=True)
    if mode in ("all", "sign"):
        for n, m in ((60, 5), (84, 6), (120, 8), (180, 10), (144, 8), (312, 13)):
            print(json.dumps(sign_search(n, m)), flush=True)
    if mode in ("all", "arb31"):
        for row in arb31():
            print(json.dumps(row), flush=True)
