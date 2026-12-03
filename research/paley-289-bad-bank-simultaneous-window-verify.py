"""R289 bad-bank simultaneous window: finite checks of the joint kernel certificate.

Companion of research/native-claude-bad-bank-simultaneous-window-289.md.  Nothing
here is asymptotic and no row is a qualifying prime family.  JSON lines printed:

  kind=arb-actual   1024-bit Arb on the three inherited main timings (p=53,97,181),
                    with the actual D_f=aK(nu K f), J', w'=R_{J'}D_f and both genuine
                    endpoints.  Checks the kernel identity, the joint energy
                    certificate, every endpoint window, the signed twin certificate
                    against the actual field, the J' correction and the class-mean
                    split of the actual mask.
  kind=lp-static    float64 LP (HiGHS) of the static relaxation at exact Q_+F=0 for
                    the same actual fields; a diagnostic, not a certificate.
  kind=float-orbit  float64 diagnostics on larger genuine cold orbits.
  kind=survey / kind=joint-survey / kind=structured
                    float64 arithmetic survey of the kernels sigma_e.
  kind=static       the static obstruction for an all-negative sub-symbol.

The file name avoids the "-check.py"/"-interval.jsonl" suffixes that the inherited
checkers glob for.
"""
import json
import sys
from hashlib import sha256
from math import gcd, isqrt, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from flint import acb, arb, arb_mat, ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ZERO = arb(0)
TOL = arb(10) ** -50

BOUND = {
    "coordination/missions/round-289/bad-bank-simultaneous-window.md": None,
    "coordination/missions/round-289/bad-bank-simultaneous-window.brief.md": None,
    "coordination/checkpoints/round-288.md":
        "fe8d0bd77eac7791555374a9744039129895e1798ed6344ec4e8f49bd8874869",
    "research/round-287-acceptance.json":
        "448c256f7f07abc87bfae373afd07f7e853f79fce7219f45a128b6f51a8c18d6",
    "research/round-288-acceptance.json":
        "4e47f947c00678f1287fb54538371c8cf004ec17ae5de33f3d50181f8cd6dea6",
    "research/gpt-independent-audit-288.md":
        "07f205f1d3a457a0f0ab0e83494d0369364ac2b427297feffa7bfea130d09158",
    "research/gpt-nonperiodic-signed-payment-288.md":
        "d9633993b92685ee98562b4a2ef02bef21aa25d5e814e2712fc948a2d6b0a617",
    "research/native-claude-quotient-endpoint-price-288.md":
        "519be283808cc9fb2f1aa78ae4ca9d4d295f66395f0cc20aa1bf749f329109e4",
    "research/gpt-signed-high-component-crossings-287.md":
        "1eaf7324994f661c53023d06bf6ff7c60088831772dd4a5f67dcf1eb8ea47be4",
}


def bind():
    """The export names its sources by digest; refuse to run on other bytes."""
    export = (ROOT / "coordination/missions/round-289/bad-bank-simultaneous-window.md").read_text()
    for rel, digest in BOUND.items():
        actual = sha256((ROOT / rel).read_bytes()).hexdigest()
        if digest is None:
            continue
        assert actual == digest, rel
        if rel.startswith("research/"):
            assert digest in export, rel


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
    h, x, s = g * g % p, 1, [0] * n
    for xi in range(1, n):
        x = x * h % p
        s[xi] = chi(1 - x, p)
    assert all(s[xi] == s[n - xi] != 0 for xi in range(1, n))
    return s


def order(xi, n):
    return n // gcd(xi, n)


def fmt(z):
    return float("%.8g" % float(z.mid())) if isinstance(z, arb) else float("%.8g" % z)


# ------------------------------------------------------------------ Arb tools
def dot(x, y):
    return sum((a * b for a, b in zip(x, y)), ZERO)


def is_zero(z):
    assert z.contains(0) and abs(z) < TOL, z


def nonneg(z):
    """z >= 0 up to an enclosed tie at tolerance."""
    assert z.upper() >= 0 and z.lower() > -TOL, z
    return z


def upper_max(values):
    """An upper endpoint of max(0, max values)."""
    out = ZERO
    for v in values:
        u = v.upper()
        if u > out:
            out = u
    return out


def project(values, keep):
    freq = acb.dft(values)
    for xi, flag in enumerate(keep):
        if not flag:
            freq[xi] = acb(0)
    back = acb.dft(freq, inverse=True)
    assert all(z.imag.contains(0) and abs(z.imag) < TOL for z in back)
    return [z.real for z in back]


def gamma_arb(sd):
    """R288 invariant Gamma_d of a divisor-closed sub-symbol, outward in L_d."""
    d = len(sd)
    kap = [sum((sd[l] * (arb(2 * l * c % (2 * d)) / d).cos_pi() for l in range(d)), ZERO) / d
           for c in range(d)]
    L = upper_max(-kap[c] for c in range(1, d))
    k0 = arb(sd.count(1) - sd.count(-1)) / d
    den = 1 + k0 + L
    assert den > 0
    return ((d - 1) * L - k0) / den


def actual_rows(s, fields, timing, r285, key):
    n, T, b, K = (s[k] for k in ("n", "T", "b", "K"))
    sym, A, X = s["symbol"], s["neg"], s["x"]
    a0 = timing["prefix_time"]
    assert a0 == s["a"]
    early, _late = timing["lags"]
    mask = fields["mask"]
    f = [mask[i] * sum((X[a0 - k][i] - X[b - k][i] for k in early), ZERO) / len(early)
         for i in range(n)]
    receiver = [nu * x for nu, x in zip(fields["nu"], K(f), strict=True)]       # t = nu K f
    Kt = K(receiver)
    D = [a * x for a, x in zip(mask, Kt, strict=True)]                          # D_f
    U = [v - w for v, w in zip(A[b], A[a0], strict=True)]
    neg_keep = [xi != 0 and sym[xi] == -1 for xi in range(n)]
    pos_keep = [xi != 0 and sym[xi] == 1 for xi in range(n)]
    for u, v in zip(s["minus"](D), project(D, neg_keep), strict=True):
        is_zero(u - v)
    # J', w'=R_{J'}D_f and the Gram coefficients beta, as in the inherited checkers.
    J0 = timing["tests"]["bounded_W"]["J"]
    original = r285["compression"](s["minus"], J0, n)(D)
    Jp = sorted(set(J0) | {i for i in range(n)
                           if s["gt"](abs(original[i]), s["G"] / arb(T).sqrt())})
    wprime = r285["compression"](s["minus"], Jp, n)(D)
    QD = s["minus"](D)
    columns = [s["minus"]([arb(1) if i == site else ZERO for i in range(n)]) for site in Jp]
    if Jp:
        sol = arb_mat([[c[i] for c in columns] for i in Jp]).solve(arb_mat([[QD[i]] for i in Jp]))
        beta = [sol[k, 0] for k in range(len(Jp))]
    else:
        beta = []
    for i in range(n):
        is_zero(wprime[i] - QD[i] + sum((c[i] * beta[k] for k, c in enumerate(columns)), ZERO))
    Ibeta = [ZERO] * n
    for k, site in enumerate(Jp):
        Ibeta[site] = beta[k]
    # exact orbit facts on the stored cold orbit
    sqrt_n = arb(n).sqrt()
    mus = [sum(A[t], ZERO) / sqrt_n for t in range(b + 1)]
    for t in range(b + 1):
        assert all(v.upper() >= 0 and v.lower() > -TOL for v in A[t])
    for t in range(b):
        delta = [X[t + 1][i] - X[t][i] for i in range(n)]
        for z in project([A[t][i] - delta[i] for i in range(n)], pos_keep):
            is_zero(z)
        is_zero(mus[t] ** 2 - 1 + (dot(X[t + 1], X[t + 1]) - dot(X[t], X[t])) / 2 + dot(delta, delta) / 2)
    windows = {}
    for t in (a0, b):
        for m in range(1, t + 1):
            mean_A = [sum((A[u][i] for u in range(t - m, t)), ZERO) / m for i in range(n)]
            diff = [A[t][i] - mean_A[i] for i in range(n)]
            nonneg(arb(2 * m) - dot(diff, diff))
            plus = project(mean_A, pos_keep)
            nonneg(arb(2) / m - dot(plus, plus))
            mu_w = sum(mean_A, ZERO) / sqrt_n
            cap = 1 + dot(X[t - m], X[t - m]) / (2 * m)
            nonneg(cap - mu_w ** 2)
            windows[t, m] = (mean_A, mu_w, cap, dot(plus, plus).sqrt())
    divs = [d for d in divisors(n) if d >= 2]
    tau = len(divisors(n))
    gamma_good = [d for d in divs if d <= max(2, isqrt(T)) and
                  ((1 + gamma_arb([sym[l * (n // d)] for l in range(d)])) * tau ** 2 * s["G"] ** 4
                   <= arb(T).sqrt()) is True]
    rows = []
    banks = (("prescribed", [d for d in divs if d <= max(2, isqrt(T))]),
             ("wide-finite-only", [d for d in divs if d < n]))
    for label, bank in banks:
        families = [("bank", bank)] + ([(f"order-{e}", [e]) for e in bank] if len(bank) > 1 else [])
        for name, orders in families:
            in_fam = [xi != 0 and order(xi, n) in orders for xi in range(n)]
            km = [in_fam[xi] and sym[xi] == -1 for xi in range(n)]
            kp = [in_fam[xi] and sym[xi] == 1 for xi in range(n)]
            modes = sum(km)
            sigma = [sum((sym[xi] * (arb(2 * xi * c % (2 * n)) / n).cos_pi()
                          for xi in range(n) if in_fam[xi]), ZERO) for c in range(n)]
            M_minus = upper_max(-v for v in sigma)
            M_plus = upper_max(sigma)
            S_star = M_minus if M_minus > M_plus else M_plus
            # Parseval for the kernel: sum_c sigma(c)^2 = n * #modes
            is_zero(dot(sigma, sigma) - n * sum(in_fam))
            Dm, Dp = project(D, km), project(D, kp)
            nDm, nDp = dot(Dm, Dm).sqrt(), dot(Dp, Dp).sqrt()
            twin = [u - v for u, v in zip(Dm, Dp, strict=True)]            # = -K Pi_O D
            conv = [sum((D[i] * sigma[(i - j) % n] for i in range(n)), ZERO) / n for j in range(n)]
            for u, v in zip(twin, conv, strict=True):
                is_zero(u + v)
            c_plus = sqrt_n * upper_max(twin)
            c_minus = sqrt_n * upper_max(-v for v in twin)
            l1_pos = sum((v if v > 0 else (ZERO if v < 0 else abs(v)) for v in D), ZERO)
            l1_neg = sum((-v if v < 0 else (ZERO if v > 0 else abs(v)) for v in D), ZERO)
            l1 = sum((abs(v) for v in D), ZERO)
            nonneg((l1_pos * M_minus + l1_neg * M_plus) / sqrt_n - c_plus)
            nonneg((l1_neg * M_minus + l1_pos * M_plus) / sqrt_n - c_minus)
            nonneg(l1 * S_star / sqrt_n - c_plus)
            nonneg(l1 * S_star / sqrt_n - c_minus)
            # joint energy certificate with one mean, every time
            worst = None
            for t in range(1, b + 1):
                Am, Ap = project(A[t], km), project(A[t], kp)
                slack = dot(Ap, Ap) + M_minus * mus[t] ** 2 - dot(Am, Am)
                nonneg(slack)
                # kernel identity, bilinear and quadratic
                is_zero(dot(D, Am) - dot(D, Ap) + dot(conv, A[t]))
                rel = slack / mus[t] ** 2
                if worst is None or rel.lower() < worst[0].lower():
                    worst = (rel, t)
            # windows: energy and signed twin certificate at both endpoints
            best = {}
            for t in (a0, b):
                At_m = project(A[t], km)
                pair = dot(D, At_m)
                e_norm = dot(At_m, At_m).sqrt()
                for m in range(1, t + 1):
                    mean_A, mu_w, cap, plus_norm = windows[t, m]
                    Wm, Wp = project(mean_A, km), project(mean_A, kp)
                    nonneg(dot(Wp, Wp) + M_minus * mu_w ** 2 - dot(Wm, Wm))
                    e_cert = arb(2 * m).sqrt() + (arb(2) / m + M_minus * cap).sqrt()
                    nonneg(e_cert - e_norm)
                    # exact three-term split of the signed pairing
                    is_zero(pair - dot(Dm, [A[t][i] - mean_A[i] for i in range(n)])
                            - dot(Dp, mean_A) - dot(twin, mean_A))
                    nonneg(nDp * plus_norm - abs(dot(Dp, mean_A)))
                    nonneg(c_plus * mu_w - dot(twin, mean_A))
                    nonneg(c_minus * mu_w + dot(twin, mean_A))
                    up = nDm * arb(2 * m).sqrt() + nDp * (arb(2) / m).sqrt() + c_plus * cap.sqrt()
                    lo = nDm * arb(2 * m).sqrt() + nDp * (arb(2) / m).sqrt() + c_minus * cap.sqrt()
                    nonneg(up - pair)
                    nonneg(lo + pair)
                    for tag, val in (("up", up), ("lo", lo), ("energy", e_cert)):
                        if (t, tag) not in best or val.upper() < best[t, tag][0].upper():
                            best[t, tag] = (val, m)
            # the actual signed pairing and the J' correction
            Um, wm = project(U, km), project(wprime, km)
            S = dot(wm, Um)
            main = dot(D, Um)
            eJ = S - main
            is_zero(eJ + dot(Ibeta, Um))
            beta_norm = dot(beta, beta).sqrt() if beta else ZERO
            eJ_site = beta_norm * sum((Um[i] ** 2 for i in Jp), ZERO).sqrt()
            eJ_frob = beta_norm * (arb(modes * len(Jp)) / n).sqrt() * dot(Um, Um).sqrt()
            nonneg(eJ_site - abs(eJ))
            nonneg(eJ_frob - eJ_site)
            cert_up = best[b, "up"][0] + best[a0, "lo"][0] + eJ_site
            cert_lo = best[b, "lo"][0] + best[a0, "up"][0] + eJ_site
            nonneg(cert_up - S)
            nonneg(cert_lo + S)
            cs = dot(wm, wm).sqrt() * dot(Um, Um).sqrt()
            nonneg(cs - abs(S))
            energy_cert = dot(wprime, wprime).sqrt() * (best[b, "energy"][0] + best[a0, "energy"][0])
            nonneg(energy_cert - abs(S))
            # class-mean split of the actual mask, one exact order at a time
            mean_part = cov_part = mean_bound = ZERO
            t_l1 = sum((abs(v) for v in receiver), ZERO)
            for e in orders:
                ke = [xi != 0 and order(xi, n) == e and sym[xi] == -1 for xi in range(n)]
                Ue = project(U, ke)
                for i in range(n):
                    is_zero(Ue[i] - Ue[i % e])
                a_e = [sum((mask[j] for j in range(c, n, e)), ZERO) * e / n for c in range(e)]
                periodic = K([a_e[i % e] * Ue[i] for i in range(n)])
                for i in range(n):
                    is_zero(periodic[i] - periodic[i % e])
                part = dot(receiver, periodic)
                bound_e = t_l1 * (arb(e) / n).sqrt() * dot(Ue, Ue).sqrt()
                nonneg(bound_e - abs(part))
                mean_part += part
                mean_bound += bound_e
                cov_part += dot(Kt, [(mask[i] - a_e[i % e]) * Ue[i] for i in range(n)])
                # heavy classes on both sides: |<D,P_e^-F>| <= (e/n)|D|_1|F|_1 sqrt(col col)
                for t in (a0, b):
                    col_D = sum((sum((abs(D[j]) for j in range(c, n, e)), ZERO) ** 2
                                 for c in range(e)), ZERO) / l1 ** 2
                    mass = sum(A[t], ZERO)
                    col_A = sum((sum((A[t][j] for j in range(c, n, e)), ZERO) ** 2
                                 for c in range(e)), ZERO) / mass ** 2
                    At_e = project(A[t], ke)
                    nonneg(mus[t] ** 2 * (e * col_A - 1) - dot(At_e, At_e))
                    nonneg(arb(e) / n * l1 * mass * (col_D * col_A).sqrt() - abs(dot(D, At_e)))
            is_zero(mean_part + cov_part - main)
            rows.append({
                "kind": "arb-actual", "p": s["p"], "eta": key[1], "M": key[2], "n": n, "T": T,
                "a0": a0, "b": b, "bank": label, "family": name, "orders": orders,
                "negative_modes": modes, "positive_modes": sum(kp),
                "gamma_good_orders_at_this_size": gamma_good, "J_prime": len(Jp),
                "M_minus": fmt(M_minus), "M_plus": fmt(M_plus),
                "mu_a0": fmt(mus[a0]), "mu_b": fmt(mus[b]),
                "S": fmt(S), "main_D_pairing": fmt(main), "e_J": fmt(eJ),
                "e_J_site_bound": fmt(eJ_site), "e_J_frobenius_bound": fmt(eJ_frob),
                "cauchy_schwarz": fmt(cs),
                "twin_c_plus": fmt(c_plus), "twin_c_minus": fmt(c_minus),
                "l1_kernel_cap": fmt(l1 * S_star / sqrt_n),
                "certified_upper": fmt(cert_up), "certified_lower": fmt(-cert_lo),
                "windows_upper_b_a0": [best[b, "up"][1], best[a0, "lo"][1]],
                "energy_certified_abs": fmt(energy_cert),
                "min_relative_energy_slack": [fmt(worst[0]), worst[1]],
                "class_mean_part": fmt(mean_part), "class_mean_bound": fmt(mean_bound),
                "within_class_covariance": fmt(cov_part),
            })
            if name == "bank" and modes:
                rows.append(lp_static_row(s["p"], key, label, n, sym,
                                          [float(v.mid()) for v in Dm],
                                          float(c_plus.mid()), float(c_minus.mid()),
                                          [float(v.mid()) for v in A[b]],
                                          [float(v.mid()) for v in A[a0]]))
    return rows


def lp_static_row(p, key, label, n, sym, omega, c_plus, c_minus, Ab, Aa):
    """max <omega,F> over F>=0, j^*F=1, Q_+F=0 exactly (float LP; a restriction of the
    window constraint, hence a lower bound for the static value at any eps>=0)."""
    from scipy.optimize import linprog
    omega = np.array(omega)
    rows, rhs = [np.ones(n)], [sqrt(n)]
    idx = np.arange(n)
    for xi in range(1, n // 2 + 1):
        if sym[xi] == 1:
            rows.append(np.cos(2 * np.pi * xi * idx / n)), rhs.append(0.0)
            if 2 * xi != n:
                rows.append(np.sin(2 * np.pi * xi * idx / n)), rhs.append(0.0)
    out = {}
    for tag, sign in (("plus", 1.0), ("minus", -1.0)):
        res = linprog(-sign * omega, A_eq=np.array(rows), b_eq=np.array(rhs),
                      bounds=[(0, None)] * n, method="highs")
        assert res.status == 0, res.message
        out[tag] = -res.fun
    assert out["plus"] <= c_plus + 1e-7 and out["minus"] <= c_minus + 1e-7
    Ab, Aa = np.array(Ab), np.array(Aa)
    return {"kind": "lp-static", "p": p, "eta": key[1], "M": key[2], "bank": label,
            "retained_inputs": "F>=0, j^*F=1, Q_+F=0; omega=P^-_O D_f fixed",
            "lp_value_plus": fmt(out["plus"]), "lp_value_minus": fmt(out["minus"]),
            "twin_c_plus": fmt(c_plus), "twin_c_minus": fmt(c_minus),
            "actual_pairing_over_mean_b": fmt(float(omega @ Ab) / (Ab.sum() / sqrt(n))),
            "actual_pairing_over_mean_a0": fmt(float(omega @ Aa) / (Aa.sum() / sqrt(n)))}


def arb_actual_rows():
    ctx.prec = 1024

    def module(round_number):
        (path,) = HERE.glob(f"paley-{round_number}-*-check.py")
        return run_path(str(path))

    r279, r280, r281, r282, r283, r284, r285 = map(module, (279, 280, 281, 282, 283, 284, 285))
    r285["bind"]()
    r284["bind"]()
    build = r279["setup"]()
    (timings_path,) = HERE.glob("paley-284-*-interval.jsonl")
    timings = [json.loads(line) for line in timings_path.read_text().splitlines()]
    controls = [json.loads(line) for line in r283["bind"]().splitlines()]
    selected = {(53, "119/1000", 4), (97, "1/200", 2), (181, "119/1000", 2)}
    for control, timing in zip(controls, timings, strict=True):
        key = tuple(control[k] for k in ("p", "eta", "M"))
        assert key == tuple(timing[k] for k in ("p", "eta", "M"))
        if key not in selected:
            continue
        p = key[0]
        T = next(t for t in range(1, p) if t ** 3 >= (p - 1) // 2)
        s = build(dict(p=p, T=T, eta=key[1]))
        fields = r281["returned_fields"](r283["control"], ["mask", "nu", "charge"],
                                        s, key[2], control, r282, r281, r279["stages"], r280)
        yield from actual_rows(s, fields, timing, r285, key)
        selected.remove(key)
    assert not selected


# ---------------------------------------------------------- float orbit rows
def float_orbit_row(p):
    sym = symbol(p)
    s = np.array(sym, dtype=float)
    n = len(sym)
    T = ceil_cuberoot(n)
    a0, b = isqrt(T), 4 * T
    x, w = np.zeros(n), np.zeros(n)
    w[0] = 1
    As = []
    for _ in range(b + 1):
        phi = np.sqrt(x * x + 4 * w)
        As.append((phi - x) / 2)
        x = (x + np.fft.ifft(s * np.fft.fft(phi)).real) / 2
    orders = np.array([0] + [order(xi, n) for xi in range(1, n)])
    divs = [d for d in divisors(n) if 2 <= d < n]
    hat = {t: np.abs(np.fft.fft(As[t])) ** 2 / n for t in (a0, b)}
    mu = {t: As[t].sum() / sqrt(n) for t in (a0, b)}

    def family(sel):
        sigma = np.fft.fft(np.where(sel, s, 0.0)).real
        m_minus = max(0.0, float(np.max(-sigma)))
        out = {}
        for t in (a0, b):
            em = float(hat[t][sel & (s == -1)].sum())
            ep = float(hat[t][sel & (s == 1)].sum())
            assert em <= ep + m_minus * mu[t] ** 2 + 1e-9 * (1 + em), (p, t)
            out[t] = (em, ep)
        return m_minus, out

    per_order_sum = 0.0
    heavy = {"all_orders": None, "orders_up_to_sqrt_n": None}
    for e in divs:
        m_minus, _ = family(orders == e)
        per_order_sum += m_minus
        shares = As[b].reshape(n // e, e).sum(axis=0) / As[b].sum()
        stat = (float(e * (shares ** 2).sum()), float(e * shares.max()), e)
        for tag in heavy:
            if tag == "orders_up_to_sqrt_n" and e > isqrt(n):
                continue
            if heavy[tag] is None or stat[0] > heavy[tag][0]:
                heavy[tag] = stat
    out = {"kind": "float-orbit", "p": p, "n": n, "T": T, "a0": a0, "b": b,
           "orders_tested": len(divs), "mu_a0": fmt(mu[a0]), "mu_b": fmt(mu[b]),
           "largest_e_times_collision_at_b": {
               tag: {"e": v[2], "e_times_collision": fmt(v[0]), "e_times_max_share": fmt(v[1])}
               for tag, v in heavy.items() if v is not None}}
    for label, bank in (("prescribed", [d for d in divs if d <= max(2, isqrt(T))]), ("wide", divs)):
        sel = np.isin(orders, bank)
        m_minus, energies = family(sel)
        out[label] = {"orders": len(bank), "joint_M_minus": fmt(m_minus),
                      "negative_energy_over_mu2_b": fmt(energies[b][0] / mu[b] ** 2),
                      "positive_energy_over_mu2_b": fmt(energies[b][1] / mu[b] ** 2),
                      "negative_energy_over_mu2_a0": fmt(energies[a0][0] / mu[a0] ** 2)}
    out["wide"]["sum_of_single_order_M_minus"] = fmt(per_order_sum)
    return out


# --------------------------------------------------------- arithmetic survey
def survey(limit, dmax):
    bins = [(3, 8), (9, 16), (17, 32), (33, 64), (65, 128), (129, 256), (257, 512)]
    data = {bn: [] for bn in bins}
    all_negative, worst_large, joint = {}, None, []
    for p in range(5, limit, 4):
        if not is_prime(p):
            continue
        sym = symbol(p)
        n = len(sym)
        s = np.array(sym, dtype=float)
        orders = np.array([0] + [order(xi, n) for xi in range(1, n)])
        fam, single_sum = [], 0.0
        for d in divisors(n):
            if not 3 <= d <= dmax:
                continue
            sd = np.array([sym[l * (n // d)] for l in range(d)], dtype=float)
            prim = np.array([l != 0 and gcd(l, d) == 1 for l in range(d)])
            phi_d = int(prim.sum())
            sig = np.fft.fft(np.where(prim, sd, 0.0)).real
            closed = np.fft.fft(sd).real                       # = d * kappa_d
            m_prim = max(0.0, float(np.max(-sig)))
            s_star = float(np.max(np.abs(sig)))
            m_closed = max(0.0, float(np.max(-closed)))
            kap = closed / d
            L = max(0.0, float(np.max(-kap[1:])))
            gam = ((d - 1) * L - kap[0]) / (1 + kap[0] + L)
            assert m_prim <= phi_d + 1e-9 and m_closed <= d - 1 + 1e-9
            bn = next(bn for bn in bins if bn[0] <= d <= bn[1])
            data[bn].append((m_prim, s_star, m_closed, gam, d, phi_d))
            if int((sd[prim] == 1).sum()) == 0 and d not in all_negative:
                all_negative[d] = p
            if d >= 33 and (worst_large is None or m_prim / phi_d > worst_large[0]):
                worst_large = (m_prim / phi_d, p, d, phi_d, s_star / phi_d, gam / (d - 1))
            fam.append(d)
            single_sum += m_prim
        if len(fam) >= 2 and single_sum > 0:
            sigma = np.fft.fft(np.where(np.isin(orders, fam), s, 0.0)).real
            joint.append((max(0.0, float(np.max(-sigma))) / single_sum, len(fam)))
    for bn in bins:
        rows = data[bn]
        if not rows:
            continue
        norm = sorted(m / sqrt(ph * log(d)) for m, _, _, _, d, ph in rows)
        two = sorted(st / sqrt(ph * log(d)) for _, st, _, _, d, ph in rows)
        ratio = sorted(mc / max(g, 1e-12) for _, _, mc, g, _, _ in rows if g > 1e-9)
        yield {"kind": "survey", "prime_limit": limit, "d_range": list(bn), "pairs": len(rows),
               "median_Mminus_prim_over_sqrt_phi_logd": fmt(norm[len(norm) // 2]),
               "max_Mminus_prim_over_sqrt_phi_logd": fmt(norm[-1]),
               "max_Mminus_prim_over_phi": fmt(max(m / ph for m, _, _, _, _, ph in rows)),
               "median_sigma_star_over_sqrt_phi_logd": fmt(two[len(two) // 2]),
               "max_sigma_star_over_phi": fmt(max(st / ph for _, st, _, _, _, ph in rows)),
               "median_Mminus_closed_over_Gamma": fmt(ratio[len(ratio) // 2]),
               "share_Mminus_prim_above_phi_power_3_4":
                   fmt(sum(m > ph ** 0.75 for m, _, _, _, _, ph in rows) / len(rows))}
    ratios = sorted(r for r, _ in joint)
    yield {"kind": "joint-survey", "prime_limit": limit, "primes_with_two_or_more_orders": len(joint),
           "orders_per_family_max": max(k for _, k in joint),
           "joint_over_sum_min": fmt(ratios[0]), "joint_over_sum_median": fmt(ratios[len(ratios) // 2]),
           "joint_over_sum_max": fmt(ratios[-1])}
    yield {"kind": "structured", "prime_limit": limit,
           "first_prime_with_all_primitive_modes_negative_by_d":
               {str(d): all_negative[d] for d in sorted(all_negative)},
           "worst_d_ge_33": {"Mminus_prim_over_phi": fmt(worst_large[0]), "p": worst_large[1],
                             "d": worst_large[2], "phi": worst_large[3],
                             "sigma_star_over_phi": fmt(worst_large[4]),
                             "Gamma_over_dminus1": fmt(worst_large[5])}}


def static_row(p, e):
    """All nonzero modes of order dividing e negative: the class indicator is extremal."""
    sym = symbol(p)
    n = len(sym)
    assert n % e == 0
    closed = [xi for xi in range(1, n) if e % order(xi, n) == 0]
    assert len(closed) == e - 1 and all(sym[xi] == -1 for xi in closed)      # exact integers
    s = np.array(sym, dtype=float)
    F = np.zeros(n)
    F[::e] = 1.0
    hat = np.abs(np.fft.fft(F)) ** 2 / n
    mu2 = F.sum() ** 2 / n
    assert float(hat[s == 1].sum()) < 1e-9 * mu2                            # Q_+F=0
    e_minus = float(hat[closed].sum()) / mu2
    KF = np.fft.ifft(s * np.fft.fft(F)).real
    resid = float(np.max(np.abs(KF - (1.0 / e - F))))
    prim = [xi for xi in closed if order(xi, n) == e]
    sig0 = sum(sym[xi] for xi in prim)
    D = F / np.linalg.norm(F)
    Fm = np.fft.ifft(np.where(np.isin(np.arange(n), closed), np.fft.fft(F), 0)).real
    return {"kind": "static", "p": p, "e": e, "n": n, "class_size": n // e,
            "positive_modes_of_order_dividing_e": 0, "E_minus_over_mu2": fmt(e_minus),
            "e_minus_1": e - 1, "sigma_e_at_zero": sig0, "phi_e": len(prim),
            "pairing_over_mu_with_aligned_unit_D": fmt(float(D @ Fm) / sqrt(mu2)),
            "sqrt_form": fmt((e - 1) / sqrt(e)),
            "max_abs_K_indicator_residual": fmt(resid),
            "mask_constant_on_class_covariance": 0.0}


def main():
    bind()
    for row in arb_actual_rows():
        print(json.dumps(row, sort_keys=True), flush=True)
    for p in (1009, 5281, 10009, 20161, 30241, 55441):
        print(json.dumps(float_orbit_row(p), sort_keys=True), flush=True)
    structured = None
    for row in survey(60000, 512):
        print(json.dumps(row, sort_keys=True), flush=True)
        if row["kind"] == "structured":
            structured = row["first_prime_with_all_primitive_modes_negative_by_d"]
    for p, e in ((13, 3), (51913, 21)):
        print(json.dumps(static_row(p, e), sort_keys=True), flush=True)
    assert structured is not None


if __name__ == "__main__":
    sys.exit(main())
