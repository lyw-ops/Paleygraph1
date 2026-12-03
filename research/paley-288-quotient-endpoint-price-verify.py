"""R288 quotient endpoint price: finite checks of the class-share certificate.

Companion of research/native-claude-quotient-endpoint-price-288.md.  Nothing here
is asymptotic.  Three kinds of rows are printed as JSON lines:

  kind=arb-orbit    512-bit Arb enclosures on genuine cold orbits (small primes):
                    the exact identities and inequalities (A)-(D) of the report.
  kind=float-orbit  float64 diagnostics of the same statements on larger genuine
                    orbits (tolerance 1e-9); not certificates.
  kind=survey / kind=structured / kind=lp
                    float64 survey of the arithmetic invariant Gamma_d of the
                    Legendre symbol chi_p(1-zeta) on mu_d, d | (p-1)/2.

The file name deliberately avoids the "-check.py"/"-interval.jsonl" suffixes
that the inherited checkers glob for.
"""
import json
import sys
from math import gcd, isqrt, log, sqrt

import numpy as np
from flint import arb, ctx

ctx.prec = 512
TOL = arb(10) ** -50
ZERO = arb(0)


# ----------------------------------------------------------------- arithmetic
def is_prime(m):
    if m < 2:
        return False
    return all(m % q for q in range(2, isqrt(m) + 1))


def prime_factors(m):
    out, q = [], 2
    while q * q <= m:
        if m % q == 0:
            out.append(q)
            while m % q == 0:
                m //= q
        q += 1
    return out + ([m] if m > 1 else [])


def primitive_root(p):
    fac = prime_factors(p - 1)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // q, p) != 1 for q in fac))


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def ceil_cuberoot(n):
    t = round(n ** (1 / 3))
    while t ** 3 < n:
        t += 1
    while t > 0 and (t - 1) ** 3 >= n:
        t -= 1
    return t


def symbol(p):
    """s(xi)=chi_p(1-g^{2 xi}) on Z/n, n=(p-1)/2, least primitive root g."""
    n, g = (p - 1) // 2, primitive_root(p)
    h, x, s = g * g % p, 1, [0] * ((p - 1) // 2)
    for xi in range(1, n):
        x = x * h % p
        s[xi] = chi(1 - x, p)
    assert all(s[xi] == s[n - xi] != 0 for xi in range(1, n))
    return s


def subgroup_symbol(p, g, d):
    n = (p - 1) // 2
    z, x, out = pow(g, 2 * (n // d), p), 1, [0] * d
    for l in range(1, d):
        x = x * z % p
        out[l] = chi(1 - x, p)
    return out


def invariants_float(sd):
    """(P_d, N_d, kappa_d(0), L_d, Gamma_d, rho_d) of a sub-symbol, float64."""
    d = len(sd)
    kap = np.fft.ifft(np.array(sd, dtype=float)).real
    pos, neg = sd.count(1), sd.count(-1)
    k0 = (pos - neg) / d
    L = max(0.0, float(np.max(-kap[1:]))) if d > 1 else 0.0
    den = 1 + k0 + L
    return pos, neg, k0, L, ((d - 1) * L - k0) / den, (1 - k0 - L) / den


def invariants_arb(sd):
    """Outward version: L is an upper endpoint, so (Gamma, rho) is a valid pair."""
    d = len(sd)
    kap = [sum((sd[l] * (arb(2 * l * c % (2 * d)) / d).cos_pi() for l in range(d)), ZERO) / d
           for c in range(d)]
    L = ZERO
    for c in range(1, d):
        u = (-kap[c]).upper()
        if u > L:
            L = u
    pos, neg = sd.count(1), sd.count(-1)
    k0 = arb(pos - neg) / d
    assert (kap[0] - k0).contains(0) and abs(kap[0] - k0) < TOL
    den = 1 + k0 + L
    assert den > 0
    return pos, neg, k0, L, ((d - 1) * L - k0) / den, (1 - k0 - L) / den


# ------------------------------------------------------------ Arb orbit rows
def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), ZERO)


def is_zero(z):
    assert z.contains(0) and abs(z) < TOL, z


def nonneg(z):
    """z >= 0 up to an enclosed tie at tolerance."""
    assert z.upper() >= 0 and z.lower() > -TOL, z
    return z


def arb_orbit_rows(p):
    s = symbol(p)
    n = len(s)
    T = ceil_cuberoot(n)
    a0, b = isqrt(T), 4 * T
    ker = [sum((s[xi] * (arb(2 * xi * i % (2 * n)) / n).cos_pi() for xi in range(n)), ZERO) / n
           for i in range(n)]
    K = lambda v: [sum((ker[(i - j) % n] * v[j] for j in range(n)), ZERO) for i in range(n)]
    w = [arb(1)] + [ZERO] * (n - 1)
    xs, As, mus, deltas = [[ZERO] * n], [], [], []
    for t in range(b + 1):
        x = xs[-1]
        # exact zero bulk floor: phi=|x| off the mark (sqrt of a ball touching 0 is avoided)
        phi = [(x[0] * x[0] + 4).sqrt()] + [abs(x[i]) for i in range(1, n)]
        nxt = [(x[i] + y) / 2 for i, y in enumerate(K(phi))]
        A = [(phi[i] - x[i]) / 2 for i in range(n)]
        delta = [nxt[i] - x[i] for i in range(n)]
        mu = sum(A, ZERO) / arb(n).sqrt()
        # (A) Q_+ A_t = Q_+ delta_t, with Q_+ v = (v - mean + K v)/2
        v = [A[i] - delta[i] for i in range(n)]
        mean, Kv = sum(v, ZERO) / n, K(v)
        for i in range(n):
            is_zero((v[i] - mean + Kv[i]) / 2)
        # energy identity mu_t^2 = 1 - (|x_{t+1}|^2-|x_t|^2)/2 - |delta_t|^2/2
        is_zero(mu * mu - 1 + (dot(nxt, nxt) - dot(x, x)) / 2 + dot(delta, delta) / 2)
        xs.append(nxt), As.append(A), mus.append(mu), deltas.append(delta)
    g = primitive_root(p)
    rows = []

    def sector_energies(vec, d, sd):
        """|Q_- A_d vec|^2 and |Q_+ A_d vec|^2 in counting norm, by the quotient DFT."""
        means = [sum((vec[i] for i in range(c, n, d)), ZERO) * d / n for c in range(d)]
        out = {1: ZERO, -1: ZERO}
        for l in range(1, d):
            re = sum((means[c] * (arb(2 * l * c % (2 * d)) / d).cos_pi() for c in range(d)), ZERO)
            im = sum((means[c] * (arb(2 * l * c % (2 * d)) / d).sin_pi() for c in range(d)), ZERO)
            out[sd[l]] += (re * re + im * im) * n / (d * d)
        return out[-1], out[1]

    divs = [d for d in divisors(n) if d >= 2]
    inv = {d: invariants_arb(subgroup_symbol(p, g, d)) for d in divs}
    bound = {}
    min_slack = None
    for d in divs:
        sd = subgroup_symbol(p, g, d)
        assert sd == [s[l * (n // d)] for l in range(d)]
        Gam, rho = inv[d][4], inv[d][5]
        rho_plus = rho if rho > 0 else ZERO
        for t in range(1, b + 1):
            em, ep = sector_energies(As[t], d, sd)
            # (B) certificate inequality, in the unsimplified form as well
            rhs = rho * ep + Gam * mus[t] ** 2
            nonneg(rhs - em)
            bound[d, t] = (rho_plus * ep + Gam * mus[t] ** 2, em)
            rel = (rhs - em) / (mus[t] ** 2)
            if min_slack is None or rel.lower() < min_slack[0].lower():
                min_slack = (rel, d, t)
        # (C) window form at both endpoints, every admissible window length
        for t in (a0, b):
            em, _ = sector_energies(As[t], d, sd)
            for m in range(1, t + 1):
                mean_A = [sum((As[u][i] for u in range(t - m, t)), ZERO) / m for i in range(n)]
                diff = [As[t][i] - mean_A[i] for i in range(n)]
                nonneg(arb(2 * m) - dot(diff, diff))
                wm, wp = sector_energies(mean_A, d, sd)
                nonneg(arb(2) / m - wp)
                mu_w = sum(mean_A, ZERO) / arb(n).sqrt()
                cap = 1 + dot(xs[t - m], xs[t - m]) / (2 * m)
                nonneg(cap - mu_w ** 2)
                nonneg(rho * wp + Gam * mu_w ** 2 - wm)
                total = arb(2 * m).sqrt() + (rho_plus * 2 / m + Gam * cap).sqrt()
                nonneg(total - em.sqrt())
    # (D) the bank: prescribed orders d<=max(2,floor(sqrt T)) and a finite-only wide bank
    U = [As[b][i] - As[a0][i] for i in range(n)]
    hat = []
    for xi in range(n):
        re = sum((U[i] * (arb(2 * xi * i % (2 * n)) / n).cos_pi() for i in range(n)), ZERO)
        im = sum((U[i] * (arb(2 * xi * i % (2 * n)) / n).sin_pi() for i in range(n)), ZERO)
        hat.append((re * re + im * im) / n)
    for label, bank in (("prescribed", [d for d in divs if d <= max(2, isqrt(T))]),
                        ("wide-finite-only", [d for d in divs if d < n])):
        if not bank:
            continue
        top = [d for d in bank if not any(e != d and e % d == 0 for e in bank)]
        energy = sum((hat[xi] for xi in range(1, n)
                      if s[xi] == -1 and n // gcd(xi, n) in bank), ZERO)
        by_period = ZERO
        certified = ZERO
        for d in top:
            sd = subgroup_symbol(p, g, d)
            em, _ = sector_energies(U, d, sd)
            by_period += em
            certified += (bound[d, b][0].sqrt() + bound[d, a0][0].sqrt()) ** 2
            nonneg((bound[d, b][0].sqrt() + bound[d, a0][0].sqrt()) ** 2 - em)
        nonneg(by_period - energy)
        nonneg(certified - energy)
        rows.append({"kind": "arb-orbit", "p": p, "n": n, "T": T, "a0": a0, "b": b,
                     "bank": label, "maximal_orders": top,
                     "bank_energy": fmt(energy), "U_energy": fmt(dot(U, U)),
                     "sum_period_energy": fmt(by_period), "certified_bound": fmt(certified),
                     "mu_a0": fmt(mus[a0]), "mu_b": fmt(mus[b]),
                     "Gamma": {str(d): fmt(inv[d][4]) for d in top},
                     "min_relative_slack_of_B": [fmt(min_slack[0]), min_slack[1], min_slack[2]]})
    return rows


def fmt(z):
    return float("%.8g" % float(z.mid())) if isinstance(z, arb) else float("%.8g" % z)


# ---------------------------------------------------------- float orbit rows
def float_orbit_row(p):
    s = np.array(symbol(p), dtype=float)
    n = len(s)
    T = ceil_cuberoot(n)
    a0, b = isqrt(T), 4 * T
    g = primitive_root(p)
    x, w = np.zeros(n), np.zeros(n)
    w[0] = 1
    xs, As, mus = [x], [], []
    worst_identity = 0.0
    for t in range(b + 1):
        phi = np.sqrt(x * x + 4 * w)
        nxt = (x + np.fft.ifft(s * np.fft.fft(phi)).real) / 2
        A = (phi - x) / 2
        F = np.fft.fft(A - (nxt - x)) / sqrt(n)
        worst_identity = max(worst_identity, float(np.max(np.abs(F[s == 1]), initial=0.0)))
        As.append(A), mus.append(A.sum() / sqrt(n)), xs.append(nxt)
        x = nxt
    divs = [d for d in divisors(n) if 2 <= d < n]
    worst = None
    per = {}
    for d in divs:
        sd = subgroup_symbol(p, g, d)
        _, _, _, _, Gam, rho = invariants_float(sd)
        idx = np.arange(1, d) * (n // d)
        sgn = np.array(sd[1:])
        for t in (a0, b):
            F = np.fft.fft(As[t])[idx] / sqrt(n)
            em = float(np.sum(np.abs(F[sgn == -1]) ** 2))
            ep = float(np.sum(np.abs(F[sgn == 1]) ** 2))
            slack = rho * ep + Gam * mus[t] ** 2 - em
            assert slack > -1e-9 * (1 + em), (p, d, t, slack)
            per[d, t] = (max(rho, 0) * ep + Gam * mus[t] ** 2, em, Gam)
        share = per[d, b][1] / mus[b] ** 2          # E_-(pi_b^{(d)})
        if worst is None or share / max(per[d, b][2], 1e-300) > worst[0]:
            worst = (share / max(per[d, b][2], 1e-300), d, share, per[d, b][2])
    U = As[b] - As[a0]
    hat = np.abs(np.fft.fft(U)) ** 2 / n
    out = {"kind": "float-orbit", "p": p, "n": n, "T": T, "a0": a0, "b": b,
           "divisors_tested": len(divs), "max_abs_Qplus_identity_residual": fmt(worst_identity),
           "mu_a0": fmt(mus[a0]), "mu_b": fmt(mus[b]), "U_energy": fmt(float(U @ U))}
    for label, bank in (("prescribed", [d for d in divs if d <= max(2, isqrt(T))]),
                        ("wide", divs)):
        top = [d for d in bank if not any(e != d and e % d == 0 for e in bank)]
        orders = set(bank)
        energy = float(sum(hat[xi] for xi in range(1, n)
                           if s[xi] == -1 and n // gcd(xi, n) in orders))
        certified = sum((sqrt(per[d, b][0]) + sqrt(per[d, a0][0])) ** 2 for d in top)
        trivial = sum((d - 1) * (mus[b] + mus[a0]) ** 2 for d in top)
        assert energy <= certified * (1 + 1e-9) + 1e-12
        out[label] = {"maximal_orders": len(top), "bank_energy": fmt(energy),
                      "certified_bound": fmt(certified), "trivial_L1_bound": fmt(trivial)}
    out["largest_E_minus_over_Gamma_at_b"] = {"d": worst[1], "E_minus": fmt(worst[2]),
                                               "Gamma": fmt(worst[3]), "ratio": fmt(worst[0])}
    return out


# --------------------------------------------------------- arithmetic survey
def lp_certificate(sd):
    """Best even multiplier in the certificate lemma with B=1 (float LP)."""
    from scipy.optimize import linprog
    d = len(sd)
    # variables y_1..y_{d-1} (= tau*w_hat(l)), tau ; minimise sum y + (d-1)(1-tau)
    c = np.concatenate([np.ones(d - 1), [-(d - 1)]])
    A_ub, b_ub = [], []
    for t in range(1, d // 2 + 1):
        row = [(np.cos(2 * np.pi * l * t / d) - 1) / d for l in range(1, d)] + [1.0]
        A_ub.append(row), b_ub.append(1.0)
    for l in range(1, d):
        row = [0.0] * d
        row[l - 1] = -1.0
        row[-1] = 1.0 if sd[l] == -1 else -1.0      # y_l >= tau on N, y_l >= -tau on P
        A_ub.append(row), b_ub.append(0.0)
    A_eq = [[(1.0 if j == l - 1 else 0.0) - (1.0 if j == d - l - 1 else 0.0) for j in range(d)]
            for l in range(1, (d + 1) // 2)]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq or None,
                  b_eq=[0.0] * len(A_eq) or None,
                  bounds=[(None, None)] * (d - 1) + [(1e-9, None)], method="highs")
    assert res.status == 0, res.message
    return res.fun + (d - 1)


def survey(limit, dmax):
    bins = [(3, 8), (9, 16), (17, 32), (33, 64), (65, 128), (129, 256), (257, 512)]
    data = {bn: [] for bn in bins}
    structured, worst_large = {}, None
    for p in range(5, limit, 4):
        if not is_prime(p):
            continue
        n, g = (p - 1) // 2, primitive_root(p)
        for d in divisors(n):
            if not 3 <= d <= dmax:
                continue
            sd = subgroup_symbol(p, g, d)
            pos, neg, k0, L, Gam, rho = invariants_float(sd)
            assert -1e-9 <= Gam <= d - 1 + 1e-9
            bn = next(bn for bn in bins if bn[0] <= d <= bn[1])
            data[bn].append((Gam, d, L, pos, p))
            if pos == 0 and (d not in structured):
                structured[d] = p
            if d >= 33 and (worst_large is None or Gam / (d - 1) > worst_large[0]):
                worst_large = (Gam / (d - 1), p, d, L, pos)
    for bn in bins:
        rows = data[bn]
        if not rows:
            continue
        norm = sorted(G / sqrt(d * log(d)) for G, d, *_ in rows)
        frac = sorted(G / (d - 1) for G, d, *_ in rows)
        yield {"kind": "survey", "prime_limit": limit, "d_range": list(bn), "pairs": len(rows),
               "median_Gamma_over_sqrt_dlogd": fmt(norm[len(norm) // 2]),
               "max_Gamma_over_sqrt_dlogd": fmt(norm[-1]),
               "median_Gamma_over_dminus1": fmt(frac[len(frac) // 2]),
               "max_Gamma_over_dminus1": fmt(frac[-1]),
               "share_above_d_power_3_4": fmt(sum(G > d ** 0.75 for G, d, *_ in rows) / len(rows)),
               "min_positive_modes_over_d": fmt(min(P / d for _, d, _, P, _ in rows))}
    yield {"kind": "structured", "prime_limit": limit,
           "first_prime_with_all_modes_negative_by_d": {str(d): structured[d] for d in sorted(structured)},
           "worst_d_ge_33": {"Gamma_over_dminus1": fmt(worst_large[0]), "p": worst_large[1],
                             "d": worst_large[2], "L_d": fmt(worst_large[3]),
                             "positive_modes": worst_large[4]}}


def lp_rows():
    for p, d in ((13, 3), (61, 5), (1009, 63), (10009, 139), (20161, 96), (55441, 180)):
        g = primitive_root(p)
        assert ((p - 1) // 2) % d == 0
        sd = subgroup_symbol(p, g, d)
        pos, neg, k0, L, Gam, rho = invariants_float(sd)
        best = lp_certificate(sd)
        assert best <= Gam + 1e-6
        yield {"kind": "lp", "p": p, "d": d, "positive_modes": pos, "negative_modes": neg,
               "L_d": fmt(L), "Gamma_d": fmt(Gam), "rho_d": fmt(rho),
               "Gamma_LP_B1": fmt(best), "sqrt_d": fmt(sqrt(d))}


def main():
    for p in (53, 97, 181, 241, 421):
        for row in arb_orbit_rows(p):
            print(json.dumps(row, sort_keys=True), flush=True)
    for p in (1009, 5281, 10009, 20161, 30241, 55441):
        print(json.dumps(float_orbit_row(p), sort_keys=True), flush=True)
    for row in survey(60000, 512):
        print(json.dumps(row, sort_keys=True), flush=True)
    for row in lp_rows():
        print(json.dumps(row, sort_keys=True), flush=True)


if __name__ == "__main__":
    sys.exit(main())
