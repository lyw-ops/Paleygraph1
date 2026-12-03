"""R290 bad-order signed covariance: finite checks of the class-load form of the bank debit.

Companion of research/native-claude-bad-order-signed-covariance-290.md.  Nothing here is
asymptotic and no row is a qualifying prime family.  JSON lines printed:

  kind=arb-actual     1024-bit Arb on the three inherited main timings (p=53,97,181) with the
                      actual mask a, receiver t=nu K f, D_f=aKt, J', w'=R_{J'}D_f and both
                      genuine endpoints.  Checks the class-load identity, the tri-local bound,
                      the two-shift (Weil) bound for every class load of the actual receiver,
                      the sum over exact orders and the linear split over receivers.
  kind=arb-closure    same fields, one divisor-closed bank O_d at a time: the signed class-mean
                      certificate on every endpoint window, next to the R289 twin certificate.
  kind=float-weil     float64 survey of the complete two-shift sums J_x(kappa).
  kind=static-model   float64 check of the static product-pattern model on Z/L with a
                      SYNTHETIC symbol (a model; not a prime).
  kind=genuine-pattern integer search for genuine primes carrying that sub-symbol pattern with
                      (d,l)=(3,13), and a float64 check of the static identities on the genuine
                      K of the smallest one.  A static configuration, not an orbit.

The file name avoids the "-check.py"/"-interval.jsonl" suffixes that the inherited checkers
glob for.
"""
import json
import sys
from hashlib import sha256
from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from flint import acb, arb, arb_mat, ctx

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
R289 = run_path(str(HERE / "paley-289-bad-bank-simultaneous-window-verify.py"))
ZERO, TOL = R289["ZERO"], R289["TOL"]
dot, is_zero, nonneg, upper_max, project, fmt = (
    R289[k] for k in ("dot", "is_zero", "nonneg", "upper_max", "project", "fmt"))
divisors, order, symbol = (R289[k] for k in ("divisors", "order", "symbol"))

BOUND = {
    "coordination/missions/round-290/bad-order-signed-covariance.md": None,
    "coordination/missions/round-290/bad-order-signed-covariance.brief.md": None,
    "coordination/checkpoints/round-289.md":
        "bdc46ed6081c9695d1f02923539533781b5c9a6e0ccc6000d828e50a9ba20e4a",
    "research/round-288-acceptance.json":
        "4e47f947c00678f1287fb54538371c8cf004ec17ae5de33f3d50181f8cd6dea6",
    "research/round-289-acceptance.json":
        "8794a6cb6b05bd790ffcfb6878a7540954da2bc11a140a932fde579ccb5972f7",
    "research/gpt-independent-audit-289.md":
        "8a22f0f0fc50d1b312d0ed17d69da984b2d512be51829740d3e3964dd58d27c4",
    "research/native-claude-bad-bank-simultaneous-window-289.md":
        "2ee96a22987289958fdf0a9ae0284e5ba271af57685a6d2a4ac3c88798144854",
    "research/gpt-independent-audit-288.md":
        "07f205f1d3a457a0f0ab0e83494d0369364ac2b427297feffa7bfea130d09158",
    "research/paley-289-bad-bank-simultaneous-window-verify.py":
        "64e9d5541f9026f84a4582c5cc3d1e7b039d8297ee07753dc8f5ad3b11a536fd",
}


def bind():
    """The export names its sources by digest; refuse to run on other bytes."""
    export = (ROOT / "coordination/missions/round-290/bad-order-signed-covariance.md").read_text()
    brief = (ROOT / "coordination/missions/round-290/bad-order-signed-covariance.brief.md").read_text()
    for rel, digest in BOUND.items():
        actual = sha256((ROOT / rel).read_bytes()).hexdigest()
        if digest is None:
            continue
        assert actual == digest, rel
        if rel.startswith("research/") and rel.endswith((".md", ".json")):
            assert digest in export, rel
        if rel.startswith("coordination/checkpoints/"):
            assert digest in brief, rel


# ------------------------------------------------------------------ Arb tools
def sqrt_up(z):
    """An upper endpoint of sqrt(max(z,0)); safe when the ball touches zero."""
    u = z.upper()
    return u.sqrt() if u > 0 else ZERO


def root(m, n):
    """e_n(m) = exp(2 pi i m/n)."""
    x = arb(2 * (m % n)) / n
    return acb(x.cos_pi(), x.sin_pi())


def norm(x):
    return sqrt_up(dot(x, x))


def sq(x):
    """x*x; arb's ** is indeterminate on a ball that straddles zero."""
    return x * x


def actual_rows(s, fields, timing, r285, key):
    n, T, b, K, p = (s[k] for k in ("n", "T", "b", "K", "p"))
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
    sqrt_n = arb(n).sqrt()
    weil = 2 * arb(p).sqrt() / n
    support = [i for i in range(n) if not (receiver[i] == 0)]
    depth = {i: -X[b][i] for i in support}
    for i in support:
        assert depth[i] > 0
    E_count = sum(1 for v in mask if not (v == 0))
    for v in mask:
        assert v.upper() <= 1 + TOL and v.lower() >= -TOL
    t_l1 = sum((abs(v) for v in receiver), ZERO)
    t_sq = dot(receiver, receiver)

    # --- G1: K is the convolution with k(x)=K_{x,0}
    ker = K([arb(1)] + [ZERO] * (n - 1))
    for i in range(n):
        is_zero(Kt[i] - sum((ker[(i - r) % n] * receiver[r] for r in support), ZERO))
    # --- G2: complete two-shift sums J_x(kappa) = n^{-1} sum_xi s(xi)s(xi+kappa)e_n(-xi x)
    J, worst_J = {}, ZERO
    for kap in range(n):
        Jk = [z / n for z in acb.dft([acb(sym[xi] * sym[(xi + kap) % n]) for xi in range(n)])]
        if kap == 0:
            for x in range(n):
                z = Jk[x] - (1 if x == 0 else 0) + arb(1) / n
                is_zero(z.real), is_zero(z.imag)
        else:
            for x in range(n):
                size = abs(Jk[x])
                nonneg(weil - size)
                ratio = (size / weil).upper()
                if ratio > worst_J:
                    worst_J = ratio
        J[kap] = Jk
    # --- G3: rho_t(kappa)=sum_i e_n(kappa i)(Kt)_i^2 is the receiver two-shift form
    sq_hat = acb.dft([acb(v * v) for v in Kt])                 # = conj rho(kappa)
    rho = [z.conjugate() for z in sq_hat]
    for kap in range(n):
        form = sum((receiver[r] * receiver[q] * root(kap * q, n) * J[kap][(r - q) % n]
                    for r in support for q in support), acb(0))
        z = rho[kap] - form
        is_zero(z.real), is_zero(z.imag)
        if kap:
            nonneg(weil * sq(t_l1) - abs(rho[kap]))
    is_zero(rho[0].real - dot(Kt, Kt))

    # --- J', w'=R_{J'}D_f and the Gram coefficients, as in the inherited checkers
    J0 = timing["tests"]["bounded_W"]["J"]
    compress0 = r285["compression"](s["minus"], J0, n)
    original = compress0(D)
    Jp = sorted(set(J0) | {i for i in range(n)
                           if s["gt"](abs(original[i]), s["G"] / arb(T).sqrt())})
    compress = r285["compression"](s["minus"], Jp, n)
    wprime = compress(D)
    QD = s["minus"](D)
    columns = [s["minus"]([arb(1) if i == site else ZERO for i in range(n)]) for site in Jp]
    if Jp:
        sol = arb_mat([[c[i] for c in columns] for i in Jp]).solve(arb_mat([[QD[i]] for i in Jp]))
        beta = [sol[k, 0] for k in range(len(Jp))]
    else:
        beta = []
    Ibeta = [ZERO] * n
    for k, site in enumerate(Jp):
        Ibeta[site] = beta[k]
    for i in range(n):
        is_zero(wprime[i] - QD[i] + sum((c[i] * beta[k] for k, c in enumerate(columns)), ZERO))
    beta_norm = norm(beta) if beta else ZERO

    # --- endpoint windows (W), recomputed as in R289
    pos_keep = [xi != 0 and sym[xi] == 1 for xi in range(n)]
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
            nonneg(cap - sq(mu_w))
            windows[t, m] = (mean_A, diff, mu_w, cap)

    # --- class statistics, one modulus at a time
    def class_data(d):
        cls = [range(c, n, d) for c in range(d)]
        lam2 = [sum((sq(Kt[i]) for i in cl), ZERO) for cl in cls]          # receiver class loads
        for c in range(d):
            val = (rho[0] + sum((root(-k * c, d) * rho[k * (n // d)] for k in range(1, d)),
                                acb(0))) / d
            is_zero(val.imag), is_zero(lam2[c] - val.real)
            nonneg(t_sq / d + weil * sq(t_l1) - lam2[c])
        abar = [sum((mask[i] for i in cl), ZERO) * d / n for cl in cls]
        V = [sum((sq(mask[i] - abar[c]) for i in cl), ZERO) * d / n for c, cl in enumerate(cls)]
        nonneg(arb(d * E_count) / n - sum(V, ZERO))
        sD = [sum((D[i] for i in cl), ZERO) for cl in cls]
        kappa = [sum((Kt[i] for i in cl), ZERO) for cl in cls]
        omega = [sD[c] - abar[c] * kappa[c] for c in range(d)]
        for c, cl in enumerate(cls):
            is_zero(omega[c] - sum(((mask[i] - abar[c]) * Kt[i] for i in cl), ZERO))
            nonneg(t_l1 - abs(kappa[c]))
            nonneg(sqrt_up(arb(n) / d * V[c] * lam2[c]) - abs(omega[c]))
        return {"lam2": lam2, "abar": abar, "V": V, "sD": sD, "omega": omega,
                "calV": sum((V[c] * lam2[c] for c in range(d)), ZERO),
                "sumV": sum(V, ZERO)}

    divs = [d for d in divisors(n) if d >= 2]
    rows = []
    banks = (("prescribed", [d for d in divs if d <= max(2, isqrt(T))]),
             ("wide-finite-only", [d for d in divs if d < n]))
    cache = {}
    for label, bank in banks:
        for d in bank:
            if d not in cache:
                cache[d] = class_data(d)
        # ---- exact orders: class-load identity and tri-local bound
        per_order = {}
        for e in bank:
            cd = cache[e]
            ke = [xi != 0 and order(xi, n) == e and sym[xi] == -1 for xi in range(n)]
            Ue = project(U, ke)
            for i in range(n):
                is_zero(Ue[i] - Ue[i % e])
            pair = dot(D, Ue)
            is_zero(pair - sum((Ue[c] * cd["sD"][c] for c in range(e)), ZERO))
            nUe = norm(Ue)
            mean_term = t_l1 * (arb(e) / n).sqrt() * nUe
            tri = sum((abs(Ue[c]) * sqrt_up(arb(n) / e * cd["V"][c] * cd["lam2"][c])
                       for c in range(e)), ZERO) + mean_term
            nonneg(tri - abs(pair))
            b2a = nUe * sqrt_up(cd["calV"]) + mean_term
            nonneg(b2a - tri)
            b2b = (norm(Kt) * sqrt_up(arb(n) / e * sum((sq(Ue[c]) * cd["V"][c] for c in range(e)), ZERO))
                   + mean_term)
            nonneg(b2b - tri)
            per_order[e] = (pair, tri, nUe)
        families = [("bank", bank)] + ([(f"order-{e}", [e]) for e in bank] if len(bank) > 1 else [])
        for name, orders in families:
            in_fam = [xi != 0 and order(xi, n) in orders for xi in range(n)]
            km = [in_fam[xi] and sym[xi] == -1 for xi in range(n)]
            Um, wm, Dm = project(U, km), project(wprime, km), project(D, km)
            nUm = norm(Um)
            S, main = dot(wm, Um), dot(D, Um)
            eJ = S - main
            is_zero(eJ + dot(Ibeta, Um))
            is_zero(main - sum((per_order[e][0] for e in orders), ZERO))
            tri_sum = sum((per_order[e][1] for e in orders), ZERO)
            nonneg(tri_sum - abs(main))
            sum_calV = sum((cache[e]["calV"] for e in orders), ZERO)
            joint = nUm * (sqrt_up(sum_calV) + t_l1 * (arb(sum(orders)) / n).sqrt())
            nonneg(joint - tri_sum)
            exact_cs = norm(Dm) * nUm
            nonneg(exact_cs - abs(main))
            # two-shift cap for the variance-weighted load, summed over the orders
            weil_calV = sum((cache[e]["sumV"] * (t_sq / e + weil * sq(t_l1)) for e in orders), ZERO)
            nonneg(weil_calV - sum_calV)
            # ---- linear split over receivers (first receiver against the rest), J' frozen
            split = []
            if len(support) >= 2:
                parts = ([support[0]], support[1:])
                total = ZERO
                for part in parts:
                    tj = [receiver[i] if i in part else ZERO for i in range(n)]
                    Dj = [a * x for a, x in zip(mask, K(tj), strict=True)]
                    Sj = dot(project(compress(Dj), km), Um)
                    mainj = dot(Dj, Um)
                    total += Sj
                    l1j = sum((abs(v) for v in tj), ZERO)
                    sqj = dot(tj, tj)
                    light = nUm * (sqrt_up(sum((cache[e]["sumV"] * (sqj / e + weil * sq(l1j))
                                                for e in orders), ZERO))
                                   + l1j * (arb(sum(orders)) / n).sqrt())
                    nonneg(light - abs(mainj))
                    split.append({"receivers": len(part), "S_part": fmt(Sj),
                                  "main_part": fmt(mainj), "light_bound": fmt(light),
                                  "max_depth": fmt(max((depth[i] for i in part),
                                                       key=lambda z: float(z.mid())))})
                is_zero(total - S)
            rows.append({
                "kind": "arb-actual", "p": p, "eta": key[1], "M": key[2], "n": n, "T": T,
                "a0": a0, "b": b, "bank": label, "family": name, "orders": orders,
                "negative_modes": sum(km), "J_prime": len(Jp), "E_sites": E_count,
                "receiver_sites": len(support), "receiver_l1": fmt(t_l1),
                "receiver_l2": fmt(t_sq.sqrt()),
                "two_shift_term_over_t2": fmt(weil * sq(t_l1) / t_sq),
                "max_abs_J_over_weil": fmt(worst_J),
                "S": fmt(S), "main_D_pairing": fmt(main), "e_J": fmt(eJ),
                "exact_projection_cs": fmt(exact_cs),
                "trilocal_sum": fmt(tri_sum), "variance_load_bound": fmt(joint),
                "sum_calV": fmt(sum_calV), "sum_calV_two_shift_cap": fmt(weil_calV),
                "max_class_load_share": fmt(max((cache[e]["lam2"][c] / t_sq
                                                 for e in orders for c in range(e)),
                                                key=lambda z: float(z.mid()))),
                "max_class_variance": fmt(max((cache[e]["V"][c] for e in orders for c in range(e)),
                                              key=lambda z: float(z.mid()))),
                "receiver_split": split,
            })
        # ---- divisor-closed banks: the signed class-mean certificate on endpoint windows
        for d in bank:
            cd = cache[d]
            kcm = [xi != 0 and d % order(xi, n) == 0 and sym[xi] == -1 for xi in range(n)]
            kcp = [xi != 0 and d % order(xi, n) == 0 and sym[xi] == 1 for xi in range(n)]
            Dm, Dp = project(D, kcm), project(D, kcp)
            nDm, nDp = norm(Dm), norm(Dp)
            mean_D = sum(D, ZERO) / n
            centred = [cd["sD"][c] * d / n - mean_D for c in range(d)]       # (A_d - jj^*)D by class
            for i in range(n):
                is_zero(Dm[i] + Dp[i] - centred[i % d])
            c_plus = sqrt_n * upper_max(centred)
            c_minus = sqrt_n * upper_max(-v for v in centred)
            cap_c = (upper_max(sqrt_up(arb(d) * cd["V"][c] * cd["lam2"][c]) for c in range(d))
                     + arb(d) * t_l1 / sqrt_n + abs(sum(D, ZERO)) / sqrt_n)
            nonneg(cap_c - c_plus), nonneg(cap_c - c_minus)
            twin = [u - v for u, v in zip(Dm, Dp, strict=True)]
            tw_plus = sqrt_n * upper_max(twin)
            tw_minus = sqrt_n * upper_max(-v for v in twin)
            best = {}
            for t in (a0, b):
                pair = dot(D, project(A[t], kcm))
                for m in range(1, t + 1):
                    mean_A, diff, mu_w, cap = windows[t, m]
                    mid = sum((centred[i % d] * mean_A[i] for i in range(n)), ZERO)
                    plus = dot(Dp, mean_A)
                    is_zero(pair - dot(Dm, diff) - mid + plus)
                    nonneg(c_plus * mu_w - mid), nonneg(c_minus * mu_w + mid)
                    tw_mid = dot(twin, mean_A)
                    is_zero(pair - dot(Dm, diff) - tw_mid - plus)
                    nonneg(tw_plus * mu_w - tw_mid), nonneg(tw_minus * mu_w + tw_mid)
                    common = nDm * arb(2 * m).sqrt() + nDp * (arb(2) / m).sqrt()
                    vals = {"up": common + c_plus * cap.sqrt(), "lo": common + c_minus * cap.sqrt(),
                            "tw_up": common + tw_plus * cap.sqrt(),
                            "tw_lo": common + tw_minus * cap.sqrt()}
                    nonneg(vals["up"] - pair), nonneg(vals["lo"] + pair)
                    nonneg(vals["tw_up"] - pair), nonneg(vals["tw_lo"] + pair)
                    for tag, val in vals.items():
                        if (t, tag) not in best or val.upper() < best[t, tag][0].upper():
                            best[t, tag] = (val, m)
            Um = project(U, kcm)
            S = dot(project(wprime, kcm), Um)
            eJ_site = beta_norm * sqrt_up(sum((sq(Um[i]) for i in Jp), ZERO))
            nonneg(eJ_site - abs(S - dot(D, Um)))
            cert_up = best[b, "up"][0] + best[a0, "lo"][0] + eJ_site
            cert_lo = best[b, "lo"][0] + best[a0, "up"][0] + eJ_site
            tw_up = best[b, "tw_up"][0] + best[a0, "tw_lo"][0] + eJ_site
            tw_lo = best[b, "tw_lo"][0] + best[a0, "tw_up"][0] + eJ_site
            nonneg(cert_up - S), nonneg(cert_lo + S), nonneg(tw_up - S), nonneg(tw_lo + S)
            rows.append({
                "kind": "arb-closure", "p": p, "eta": key[1], "M": key[2], "bank": label, "d": d,
                "negative_modes": sum(kcm), "positive_modes": sum(kcp), "S_closure": fmt(S),
                "class_mean_c_plus": fmt(c_plus), "class_mean_c_minus": fmt(c_minus),
                "class_mean_c_cap": fmt(cap_c),
                "twin_c_plus": fmt(tw_plus), "twin_c_minus": fmt(tw_minus),
                "class_mean_certified": [fmt(-cert_lo), fmt(cert_up)],
                "twin_certified": [fmt(-tw_lo), fmt(tw_up)],
                "windows_class_mean_b_a0": [best[b, "up"][1], best[a0, "lo"][1]],
            })
    return rows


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


# ------------------------------------------------------------- float: Weil
def float_weil_row(p):
    """max over x and kappa != 0 of n|J_x(kappa)|/sqrt(p); the inherited bound is 2."""
    s = np.array(symbol(p), dtype=float)
    n = len(s)
    worst, where = 0.0, None
    for kap in range(1, n // 2 + 1):
        size = np.abs(np.fft.fft(s * np.roll(s, -kap))).max()
        if size > worst:
            worst, where = float(size), kap
    assert worst <= 2 * sqrt(p) * (1 + 1e-12)
    return {"kind": "float-weil", "p": p, "n": n, "max_n_abs_J_over_sqrt_p": fmt(worst / sqrt(p)),
            "at_kappa": where, "inherited_bound": 2}


# ------------------------------------------------------- static model rows
RESIDUAL = 1e-9          # float64 tolerance for the identities of the static model


def legendre(a, q):
    a = int(a) % q
    return 0 if a == 0 else (1 if pow(a, (q - 1) // 2, q) == 1 else -1)


def product_pattern(d, l, eps=1):
    """s=-1 on the frequencies of order dividing d, s(k)=eps*(k/l) on the others (Z/L, L=dl)."""
    L = d * l
    return [0] + [(-1 if k % l == 0 else eps * legendre(k, l)) for k in range(1, L)]


def norm_relations_hold(s):
    """prod_{j mod m}(1-zeta w^j)=1-zeta^m forces s(mk)=prod_j s(k+jL/m) whenever mk != 0."""
    L = len(s)
    for m in (m for m in range(2, L + 1) if L % m == 0):
        for k in range(1, L):
            if (m * k) % L:
                prod = 1
                for j in range(m):
                    prod *= s[(k + j * (L // m)) % L]
                if prod != s[(m * k) % L]:
                    return False
    return True


def static_fields(sym, n, d, l, eps, lam):
    """The static triple on Z/n for a symbol whose restriction to (n/L)Z is the product pattern.

    F = (1+lam/sqrt l) 1_{dZ} - lam*eps*eta + lam*sqrt(l) 1_{LZ}   (endpoint, Q_+F=0, F>=0)
    a = level set of F on the heavy class,  t = -1_{LZ}/|1_{LZ}|,  D = a K t.
    """
    L = d * l
    assert n % L == 0
    s = np.array(sym, dtype=float)
    K = lambda v: np.fft.ifft(s * np.fft.fft(v)).real                          # noqa: E731
    idx = np.arange(n)
    cls = (idx % d == 0).astype(float)
    eta = np.where(idx % d == 0, np.array([legendre(i // d, l) for i in range(n)]), 0).astype(float)
    rho = (idx % L == 0).astype(float)
    res_class = float(np.max(np.abs(K(cls) - (1 / d - cls))))
    res_point = float(np.max(np.abs(K(rho) - (eps * eta / sqrt(l) - cls / l + 1 / L))))
    F = (1 + lam / sqrt(l)) * cls - lam * eps * eta + lam * sqrt(l) * rho
    assert F.min() >= 0
    res_plus = float(np.max(np.abs(K(F) + F - F.mean())))                     # Q_+F = 0
    assert max(res_class, res_point, res_plus) < RESIDUAL
    mu = F.sum() / sqrt(n)
    q0, q1 = 1 + lam / sqrt(l), (1 + lam / sqrt(l) + lam) * (1 + 1e-9)
    a = ((F > q0) & (F <= q1)).astype(float)
    assert np.array_equal(a, (eps * eta == -1).astype(float))                 # half of the class
    t = -rho / np.linalg.norm(rho)
    Kt = K(t)
    D = a * Kt
    assert D.min() >= -1e-15
    hat = np.fft.fft(F)
    step = n // d
    keep = np.zeros(n, dtype=bool)
    keep[step::step] = True
    assert np.all(s[keep] == -1)                                              # closure is all negative
    PF = np.fft.ifft(np.where(keep, hat, 0)).real
    assert float((np.abs(hat[s == 1]) ** 2).sum() / n) < RESIDUAL ** 2 * float(F @ F)
    S = float(D @ PF)
    closed = ((1 + 2 * lam / sqrt(l)) * (1 - 1 / d) * (l - 1) / 2
              * (1 / sqrt(l) + 1 / l - 1 / L) * sqrt(n / L))
    abar = a.reshape(n // d, d).mean(axis=0)
    V = (a.reshape(n // d, d) ** 2).mean(axis=0) - abar ** 2
    load = (Kt.reshape(n // d, d) ** 2).sum(axis=0)
    omega = ((a.reshape(n // d, d) - abar) * Kt.reshape(n // d, d)).sum(axis=0)
    class_mean_part = float(D @ PF) - float(PF[:d] @ omega)
    t_l1 = np.abs(t).sum()
    nPF = float(np.linalg.norm(PF))
    tri = float(np.abs(PF[:d]) @ np.sqrt(n / d * V * load)) + t_l1 * sqrt(d / n) * nPF
    assert tri >= abs(S) - 1e-9
    centred = D.reshape(n // d, d).mean(axis=0) - D.mean()
    c_plus = sqrt(n) * centred.max()
    assert abs(S - float(D @ ((F.reshape(n // d, d).mean(axis=0) - F.mean())[idx % d]))) < 1e-9 * (1 + abs(S))
    assert S <= mu * c_plus * (1 + 1e-9)
    return {
        "identity_residuals_below": RESIDUAL, "F_nonnegative_and_Q_plus_F_zero": True,
        "mu": fmt(mu),
        "energy_over_mu2": fmt(float(F @ F) / mu ** 2),
        "bank_energy_over_mu2": fmt(nPF ** 2 / mu ** 2), "d_minus_1": d - 1,
        "receiver_sites": int(rho.sum()), "sqrt_n": fmt(sqrt(n)),
        "receiver_depth_over_class_level": fmt(float(F[0] / (1 + lam / sqrt(l)))),
        "mask_density_on_heavy_class": fmt(float(abar[0])),
        "mask_variance_on_heavy_class": fmt(float(V[0])),
        "mask_density_elsewhere_max": fmt(float(abar[1:].max())),
        "receiver_class_load_share": fmt(float(load[0] / (Kt @ Kt))),
        "norm_D": fmt(float(np.linalg.norm(D))), "D_nonnegative": True,
        "S_static": fmt(S), "S_closed_form": fmt(closed),
        "S_over_mu_sqrt_d": fmt(S / (mu * sqrt(d))),
        "cosine_D_bank_endpoint": fmt(S / (float(np.linalg.norm(D)) * nPF)),
        "class_mean_part": fmt(class_mean_part), "trilocal_bound": fmt(tri),
        "class_mean_certificate_mu_c_plus": fmt(mu * c_plus),
    }


def static_model_row(d, l, lam=0.5):
    L = d * l
    sym = product_pattern(d, l)
    assert all(sym[k] == sym[L - k] for k in range(1, L))
    assert norm_relations_hold(sym)
    s = np.array(sym, dtype=float)
    corr = min(float(np.sum(s * np.roll(s, -k * l))) for k in range(1, d))
    assert corr == L - 2
    out = {"kind": "static-model", "symbol": "synthetic product pattern on Z/L", "d": d, "l": l,
           "L": L, "lam": lam, "norm_relations": True,
           "rotation_correlation_sum": int(corr),
           "two_shift_bound_requires_L_minus_2_at_most": "2*sqrt(p)"}
    out.update(static_fields(sym, L, d, l, 1, lam))
    return out


# ----------------------------------------------------- genuine pattern rows
def is_prime_mr(m):
    """Deterministic Miller-Rabin for m < 3.2e9."""
    if m < 2:
        return False
    for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if m % q == 0:
            return m == q
    dd, r = m - 1, 0
    while dd % 2 == 0:
        dd //= 2
        r += 1
    for a in (2, 3, 5, 7):
        x = pow(a, dd, m)
        if x in (1, m - 1):
            continue
        for _ in range(r - 1):
            x = x * x % m
            if x == m - 1:
                break
        else:
            return False
    return True


def pattern_sign(p, d, l, z):
    """eps if chi_p(1-z^k) is the product pattern for the element z of order dl, else 0."""
    half, eps, zk = (p - 1) // 2, 0, 1
    for k in range(1, d * l // 2 + 1):
        zk = zk * z % p
        sgn = 1 if pow((1 - zk) % p, half, p) == 1 else -1
        if k % l == 0:
            if sgn != -1:
                return 0
        elif eps == 0:
            eps = sgn * legendre(k, l)
        elif sgn != eps * legendre(k, l):
            return 0
    return eps


def genuine_pattern_row(d, l, limit, lam=0.5):
    L, hits, primes = d * l, [], 0
    assert limit < 3_200_000_000
    for p in range(4 * L + 1, limit, 4 * L):
        if not is_prime_mr(p):
            continue
        primes += 1
        x = 2
        while True:
            z = pow(x, (p - 1) // L, p)
            if pow(z, d, p) != 1 and pow(z, l, p) != 1:
                break
            x += 1
        if pattern_sign(p, d, l, z):
            hits.append(p)
    p = hits[0]
    # exact integers, in the repository's own labelling of frequencies
    sym = symbol(p)
    n = len(sym)
    step = n // L
    sub = [sym[k * step] for k in range(L)]
    eps = sub[1] * legendre(1, l)
    assert sub == product_pattern(d, l, eps)
    assert norm_relations_hold(sub)
    T = R289["ceil_cuberoot"](n)
    out = {"kind": "genuine-pattern", "d": d, "l": l, "L": L, "search_limit": limit,
           "primes_1_mod_4L_tested": primes, "primes_with_pattern": len(hits),
           "first_ten": hits[:10], "p": p, "n": n, "T": T, "sqrt_T": fmt(sqrt(T)),
           "pattern_sign_eps": eps, "d_is_a_tested_order": bool(2 <= d <= max(2, isqrt(T))),
           "lam": lam,
           "scale_note": "l << T and n/L >> sqrt(n): pattern instance only, not the decision scaling"}
    out.update(static_fields(sym, n, d, l, eps, lam))
    return out


def main():
    bind()
    for row in arb_actual_rows():
        print(json.dumps(row, sort_keys=True), flush=True)
    for p in (13, 53, 97, 181, 401, 1009, 2017, 5281):
        print(json.dumps(float_weil_row(p), sort_keys=True), flush=True)
    for d, l in ((3, 13), (7, 29), (15, 61), (27, 13), (33, 37), (3, 1009), (45, 181)):
        print(json.dumps(static_model_row(d, l), sort_keys=True), flush=True)
    print(json.dumps(genuine_pattern_row(3, 13, 300_000_000), sort_keys=True), flush=True)


if __name__ == "__main__":
    sys.exit(main())
