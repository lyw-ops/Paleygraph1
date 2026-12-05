"""Binary64 control: the R296 physical row statistic at prime-square orders.

Adapted from research/paley-296-physical-sender-squared-receiver-mass-orbit.py.
The orbit, hinge, price and sender formulas are imported from that file or
copied with only the hard-coded prime, window and assertions generalized.
Additions: an arbitrary field sign with a side, subfield and bank energy
shares, and direct checks of the complete-sum inputs. Floating point only.
"""
import argparse
import json
import sys
from math import ceil, gcd, isqrt, log, log2, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))
R296 = run_path(str(ROOT / "research/paley-296-physical-sender-squared-receiver-mass-orbit.py"))
endpoints, debit, water = R296["endpoints"], R296["debit"], R296["water"]


def prime_symbol(p):
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p) + 1))
    n = (p - 1) // 2
    factors = [l for l in range(2, isqrt(2 * n) + 1) if (2 * n) % l == 0 and all(l % k for k in range(2, isqrt(l) + 1))]
    rest = 2 * n
    for l in factors:
        while rest % l == 0:
            rest //= l
    if rest > 1:
        factors.append(rest)
    gen = next(g for g in range(2, p) if all(pow(g, 2 * n // l, p) != 1 for l in factors))
    powers = np.empty(n, dtype=np.int64)
    z, step = 1, gen * gen % p
    for j in range(n):
        powers[j] = z
        z = z * step % p
    assert z == 1
    residues = np.zeros(p, dtype=bool)
    residues[powers] = True
    symbol = np.where(residues[(1 - powers) % p], 1.0, -1.0)
    symbol[0] = 0
    return symbol


def square_symbol(r):
    from square_control import square_field_sign
    symbol = square_field_sign(r).astype(float)
    assert symbol[0] == 0
    return symbol


def window(n):
    T = round(n ** (1 / 3))
    while T ** 3 < n:
        T += 1
    while (T - 1) ** 3 >= n:
        T -= 1
    return T


def share(vector, keep_frequency):
    """Share of the centered squared norm carried by the selected nonzero frequencies."""
    power = np.abs(np.fft.fft(vector)) ** 2
    power[0] = 0
    total = power.sum()
    return float(power[keep_frequency].sum() / total) if total > 0 else 0.0


def complete_sum_checks(n, q, symbol, K, vectors, rng):
    """Finite readings of the inputs classed as complete character sums."""
    impulse = np.zeros(n)
    impulse[0] = 1
    column = K(impulse)
    out = {"flatness_sqrt_n_max_entry": sqrt(n) * float(np.max(np.abs(column))),
           "entry_over_sqrt_q_over_n": float(np.max(np.abs(column)) * n / sqrt(q))}
    # Two-shift sums J_d(t) = sum_x k(x) k(x-d) e(tx), normalized by 2 sqrt(q)/n.
    worst = 0.0
    for d in [1, 2, 3, n // 2] + list(rng.integers(1, n, 12)):
        values = np.abs(np.fft.fft(column * np.roll(column, int(d))))
        worst = max(worst, float(values.max() * n / (2 * sqrt(q))))
    out["two_shift_max_over_2sqrt_q_over_n"] = worst
    # Fourth moment: ||Kf||_4 against n^(-1/4) (||f||_2 + q^(-1/8) ||f||_1).
    ratios = {}
    for name, f in vectors.items():
        if not np.any(f):
            continue
        g = f - f.mean()
        bound = n ** -0.25 * (np.linalg.norm(g) + q ** -0.125 * np.abs(g).sum())
        ratios[name] = float(np.sum(K(g) ** 4) ** 0.25 / bound)
    out["fourth_moment_ratio"] = ratios
    # Positive runs of the multiplier along unit multiples, against phi(n) 2^(-L).
    units = np.array([k for k in range(1, n) if gcd(k, n) == 1])
    alive = np.ones(len(units), dtype=bool)
    runs = {}
    for h in range(1, int(0.45 * log2(q)) + 1):
        alive &= symbol[(units * h) % n] > 0
        runs[h] = float(alive.sum() / (len(units) * 2.0 ** -h))
    out["positive_run_count_over_main_term"] = runs
    return out


def analyse(kind, base, side, eta, delta):
    q = base if kind == "prime" else base * base
    n = (q - 1) // 2
    symbol = side * (prime_symbol(base) if kind == "prime" else square_symbol(base))
    assert n % 2 == 0 and np.array_equal(symbol[1:], symbol[:0:-1])
    half = symbol[:n // 2 + 1]

    def K(row):
        return irfft(half * rfft(row), n=n)

    T = window(n)
    a, b, G, N = isqrt(T), 4 * T, log(T + 2), T ** 0.25
    lag, L = int(a / G), int(T ** 0.15)
    assert max(1, int(sqrt(T) / G ** 3)) == 1
    theta = eta * (b - a) / sqrt(n)
    last, first, A, A0, omega, W, envelope, visited, margin = endpoints(n, T, a, b, lag, L, K)
    r, U = -last, A - A0
    g = np.maximum(0, r - abs(first) - omega - theta)
    g[0] = 0
    H = float(np.linalg.norm(g))
    S = g > 0
    row = {"kind": kind, "base": base, "q": q, "side": side, "n": n, "T": T, "eta": eta,
           "energy_over_sqrt_T": float(last @ last / sqrt(T)), "H_over_N": H / N,
           "receivers": int(S.sum())}
    frequencies = np.arange(n)
    order = n // np.gcd(frequencies, n)
    bank = (order <= max(2, isqrt(T))) & (frequencies != 0)
    row["bank_frequencies"] = int(bank.sum())
    vectors = {"terminal_x_b": last, "terminal_negative_factor": A}
    if kind == "square":
        m = (base + 1) // 2
        subfield = (frequencies % m == 0) & (frequencies != 0)
        row["subfield_frequencies"] = int(subfield.sum())
        row["subfield_symbol_values"] = sorted(set(symbol[subfield].tolist()))
        comb = frequencies % (base - 1) == 0
        comb[0] = False
        row["comb_sites"] = int(comb.sum())
        row["x_b_share_subfield"] = share(last, subfield)
        vectors["comb_indicator"] = comb.astype(float)
    row["x_b_share_bank"] = share(last, bank)
    if H > 0:
        v = g / H
        vectors["hinge_g"] = g
        row["cold_positive_visits_on_S"] = int(visited[S].sum())
        row["max_interior_cold_on_S"] = float(margin[S].max())
        row["g_share_bank"] = share(g, bank)
        if kind == "square":
            row["g_share_subfield"] = share(g, subfield)
            row["g_mass_on_comb"] = float(v[comb] @ v[comb])
            row["receivers_on_comb"] = int((S & comb).sum())
        beta = debit(n, T, a, b, G, S, r, K)
        impulse = np.zeros(n)
        impulse[0] = 1
        flat = sqrt(n) * np.max(abs(K(impulse)))
        t0 = 1 / (T * G ** 2)
        t1 = max(t0, 2 * flat * (A @ A) / (eta * (b - a)))
        u2 = np.where(A > t1, A, 0)
        diff = np.where((A > t0) & (A <= t1), A, 0) - A0
        B = water(np.maximum(-diff, 0), eta * (b - a) / (4 * flat))
        F = diff + B
        kb = K(B)
        blocks = np.full(n, -1)
        blocks[S] = np.floor(np.log2(r[S] / theta)).astype(int)
        row["deep_mass"] = float(v[r > t1] @ v[r > t1])
        u0 = np.where(A <= t0, A, 0)
        KU = K(U)
        row["by_M"] = {}
        for M in (4, 16, 64):
            q0, q1 = M ** -3 / T, M / (4 * sqrt(T))
            m0 = np.divide(F, diff, out=np.zeros(n), where=abs(F) > q0)
            pool = W <= M ** 3 * abs(U)
            height = np.where(S, r, abs(U))
            a_mask = np.where(pool & (q0 < height) & (height <= q1), m0, 0)
            keep = envelope <= T ** (-3 / 40) * abs(U)
            keep[0] = False
            mask = a_mask * keep
            psi = mask * U
            Y = -K(psi)
            reject = W > G ** 3 * abs(F)
            X = (pool & reject & (m0 > 1 / G) & (U > 0) & (u2 > 0) &
                 (u2 <= M * t1) & (A0 <= M ** 3 * u2 / G ** 2))
            rectangle = K(np.where(X, m0 * u2, 0))
            remainder = -U - KU + K((1 - m0) * u0 + np.where(abs(F) <= q0, F, 0) + m0 * U - psi)
            pi = np.zeros(n)
            identity_error = 0.0
            for k in np.unique(blocks[S]):
                rows = blocks == k
                R = 2.0 ** k * theta
                gate = np.where(~reject & (abs(F) <= max(q0, M ** 2 * T ** -1.5 / R ** 2)), m0, 0)
                deep = K((1 - gate) * u2)
                signed_rectangle = np.where(r <= M * theta, rectangle, 0)
                pi[rows] = (theta - kb + beta + deep - signed_rectangle)[rows]
                residual_deep = K((m0 - gate) * u2) - signed_rectangle
                rebuilt = omega - beta + np.maximum(first, 0) - residual_deep + remainder
                identity_error = max(identity_error, float(np.max(abs((Y - g - pi - rebuilt)[rows]))))
            bad = S & (Y - pi - (1 - delta) * g <= 0)
            pieces = {"occupation_minus_debit": omega - beta, "prefix_positive": np.maximum(first, 0),
                      "endpoint_I_plus_K_U": -(U + KU)}
            row["by_M"][M] = {
                "b_delta": float(v[bad] @ v[bad]), "bad_rows": int(bad.sum()),
                "row_l2_over_N": float(np.linalg.norm((Y - g - pi)[S]) / N),
                "row_l2_over_H": float(np.linalg.norm((Y - g - pi)[S]) / H),
                "weighted_row_l1_over_N": float(v[S] @ abs(Y - g - pi)[S] / N),
                "Y_l2_on_S_over_H": float(np.linalg.norm(Y[S]) / H),
                "price_l2_on_S_over_H": float(np.linalg.norm(pi[S]) / H),
                "min_price_over_theta": float(pi[S].min() / theta),
                "kept_sender_sites": int(np.count_nonzero(psi)),
                "full_sender_on_S": int((mask[S] == 1).sum()),
                "deep_donors": int(np.count_nonzero(u2)), "rectangle": int(X.sum()),
                "row_identity_error": identity_error,
                "pieces_l2_on_S_over_N": {key: float(np.linalg.norm(val[S]) / N) for key, val in pieces.items()},
            }
    row["complete_sums"] = complete_sum_checks(n, q, symbol, K, vectors, np.random.default_rng(296))
    return row


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--prime", type=int, nargs="*", default=[])
    parser.add_argument("--square", type=int, nargs="*", default=[])
    parser.add_argument("--side", type=int, nargs="*", default=[1, -1])
    parser.add_argument("--eta", type=float, default=1 / 200)
    parser.add_argument("--delta", type=float, default=1 / 2)
    args = parser.parse_args()
    for kind, bases in (("prime", args.prime), ("square", args.square)):
        for base in bases:
            for side in args.side:
                print(json.dumps(analyse(kind, base, side, args.eta, args.delta)), flush=True)


if __name__ == "__main__":
    main()
