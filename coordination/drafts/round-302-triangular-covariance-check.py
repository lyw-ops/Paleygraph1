"""Finite binary64 checks for the overlapping triangular covariance criterion."""
import math
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "python"))
from square_control import square_field_sign
from theta import paley_sign


def centered(x):
    return x - x.mean()


def check(field, symbol, side, comb_step=None):
    n = len(symbol)
    r = round(n ** (1 / 3))
    r += r**3 < n
    assert (r - 1) ** 3 < n <= r**3
    b = 4 * r
    root_n = math.sqrt(n)
    multiplier = side * symbol[: n // 2 + 1]

    def K(x):
        return irfft(multiplier * rfft(x), n=n)

    x = np.zeros(n)
    x_tri = np.zeros_like(x)
    phi_tri = np.zeros_like(x)
    d_tri = np.zeros_like(x)
    x_sum = np.zeros_like(x)
    phi_sum = np.zeros_like(x)
    filtered = np.zeros_like(x)
    u = kinetic = energy_max = 0.0
    mus = []
    for t in range(b):
        phi = np.abs(x)
        phi[0] = np.hypot(2, x[0])
        mu = phi.sum() / (2 * root_n)
        delta = (K(phi) - x) / 2
        x_sum += x
        if t < r:
            weight = 2 * (r - t) / (r * (r + 1))
            x_tri += weight * x
            phi_tri += weight * phi
            d_tri += weight * delta
            u += weight * mu
            filtered = (filtered + phi) / 2
        phi_sum += phi
        mus.append(mu)
        kinetic += np.dot(delta, delta)
        x += delta
        energy = np.dot(x, x)
        energy_max = max(energy_max, energy)
        if t + 1 == r:
            short = phi_sum / r
            x_short = x_sum / r
            endpoint_short = x.copy()

    full = phi_sum / b
    m = np.mean(mus)
    x_mean = x_sum / b
    filtered_short = centered(short - filtered / r)
    c_tilde = np.dot(filtered_short, centered(full))
    c_off = np.dot(centered(short[1:]), centered(full[1:]))
    contact = (np.dot(phi_tri, full) - np.dot(x_tri, x_mean)) / 2 - 2
    y = r * (1 - u**2)
    endpoint_difference = np.dot(x - x_tri, x - x_tri) - np.dot(x_tri, x_tri)
    rhs = (y + r / (2 * b) * (endpoint_difference + kinetic)
           + r * (np.var(mus) + (u - m)**2 + contact))
    kappa = 2 * r / (r + 1)
    identity_error = abs(kappa * c_tilde - rhs)
    filter_error = np.max(np.abs(K(d_tri) - 2 * filtered_short / (r + 1)))
    assert identity_error < 2e-9
    assert filter_error < 2e-12
    assert c_tilde * kappa >= (1 - r / b) * y - 2e-9
    assert np.dot(x_tri, x_tri) <= 2 * y + 2e-9 and contact >= -2e-9

    threshold = 2 * r**0.25 / root_n
    high = (short[1:] > threshold) & (full[1:] > threshold)
    high_work = np.dot(short[1:][high], full[1:][high])
    if comb_step is not None:
        comb = high & (np.arange(1, n) % comb_step == 0)
        comb_work = np.dot(short[1:][comb], full[1:][comb])
    else:
        comb_work = 0.0
    raw_work = np.dot(short[1:], full[1:])
    assert -2e-9 <= raw_work - high_work <= threshold * (short.sum() + full.sum()) + 2e-9
    minus_short, plus_short = (short - x_short) / 2, (short + x_short) / 2
    minus_full, plus_full = (full - x_mean) / 2, (full + x_mean) / 2
    opposite = minus_short * plus_full + plus_short * minus_full
    same_high = np.dot(minus_short[1:][high], minus_full[1:][high])
    same_high += np.dot(plus_short[1:][high], plus_full[1:][high])
    short_delta = endpoint_short / r
    full_delta = x / b
    u_rect = short.sum() / (2 * root_n)
    opposite_rhs = 2 * u_rect * m + np.dot(short_delta, K(full)) + np.dot(x_short, full_delta)
    sector_error = max(abs(opposite.sum() - opposite_rhs),
                       abs(high_work - same_high - opposite[1:][high].sum()))
    assert sector_error < 2e-9 and opposite.min() >= -2e-12
    plus_leak = (centered(minus_short) + K(minus_short)) / 2
    minus_leak = (centered(plus_full) - K(plus_full)) / 2
    assert np.linalg.norm(plus_leak) <= np.linalg.norm(short_delta) + 2e-12
    assert np.linalg.norm(minus_leak) <= np.linalg.norm(full_delta) + 2e-12
    early_stats = []
    for mask in (high, short[1:] > threshold):
        removed = short[0]**2 + np.dot(short[1:][~mask], short[1:][~mask])
        assert removed <= short[0]**2 + 4 * threshold * short[1:].sum() + 2e-9
        sector_stats = []
        for sign, row in ((1, plus_short), (-1, minus_short)):
            f = np.zeros_like(row)
            f[1:] = np.where(mask, row[1:], 0)
            image = K(f)
            wrong = (centered(f) - sign * image) / 2
            energy_f = np.dot(f, f)
            leakage = np.dot(wrong, wrong)
            assert np.sqrt(leakage) <= np.linalg.norm(short_delta) + np.sqrt(removed) + 2e-12
            assert abs(sign * np.dot(f, image) - (energy_f - f.sum()**2 / n - 2 * leakage)) < 2e-9
            sector_stats.append((energy_f, leakage))
        early_stats.append(sector_stats)
    scale = math.sqrt(r)
    early_stats = np.asarray(early_stats)
    energy_f, leakage = early_stats[0, early_stats[0, :, 0].argmax()]
    leakage_share = leakage / energy_f if energy_f else float('nan')
    print(f"{field:>8} side={side:+d} T={r:2d} C/sqrtT={c_off / scale:.9f} "
          f"mark/sqrtT={b*x_tri[0]**2 / scale:.9f} E_b/sqrtT={energy / scale:.9f} "
          f"maxE/sqrtT={energy_max / scale:.9f} high/sqrtT={high_work / scale:.9f} "
          f"high_sites={np.count_nonzero(high)} comb/sqrtT={comb_work / scale:.9f} "
          f"contact_err={identity_error:.2e} "
          f"filter_err={filter_error:.2e} sector_err={sector_error:.2e} "
          f"early_f/sqrtT={energy_f / scale:.9f} wrong_share={leakage_share:.9f}", flush=True)
    diagnostics = np.array([c_off, b * x_tri[0]**2, energy, energy_max, high_work, comb_work])
    return diagnostics, early_stats


if __name__ == "__main__":
    for order, label, square in ((5, "5", False), (9, "3^2", True),
                                 (10009, "10009", False), (10609, "103^2", True),
                                 (100049, "100049", False), (100489, "317^2", True),
                                 (1032193, "1032193", False), (1018081, "1009^2", True)):
        base = math.isqrt(order) if square else None
        field_symbol = square_field_sign(base) if square else paley_sign(order)
        comb_step = base - 1 if square else None
        ordinary, ordinary_stats = check(label, field_symbol, 1, comb_step)
        reversed_side, reversed_stats = check(label, field_symbol, -1, comb_step)
        np.testing.assert_allclose(ordinary, reversed_side, rtol=0, atol=2e-11)
        np.testing.assert_allclose(ordinary_stats, reversed_stats[:, ::-1, :], rtol=0, atol=2e-11)
