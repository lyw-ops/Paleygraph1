"""Round 218 audit: independent recomputation of the delayed-window diagnostics.

Agent audit program (native Claude auditor).  It imports no repository module
and no round-218 worker program.  Differences from paley-218-tail-scaling-run.py:

* unscaled variables z, phi with weights w_0 = 1, w_i = tau/n (the mission's
  own normalization); scaled quantities are formed only when reporting;
* the multiplier is applied with a direct length-n real transform
  (scipy.fft.rfft of length n), never the zero-padded convolution column;
  for small orders a dense matrix K_ik = n^-1 sum_j s_j cos(2 pi j (i-k)/n)
  can be used instead (--dense), which involves no FFT at all;
* the squares are enumerated with the SECOND smallest primitive root, so the
  frequency vectors are a permutation (an automorphism of Z_n) of the
  worker's; every reported statistic is invariant under it;
* square orders use an independent F_{r^2} construction; the Walsh family is
  built as a dense matrix from the definition in the obstruction draft.

Extra diagnostics for the audit (prime orders): the objects (G), (H), (I)
and the left side of (J) of the proof-lane report, and the zero-floor
sufficient condition stated in the audit report.

Floating point only.  Nothing here is a proof.
"""

import argparse
import json
from math import isqrt, log, sqrt, ceil
import sys
import time

import numpy as np
import scipy.fft as sf

ETAS = (0.0, 0.005, 0.02, 0.05, 0.1)


# ------------------------------------------------------------------ fields

def factorize(m):
    out, f = [], 2
    while f * f <= m:
        if m % f == 0:
            out.append(f)
            while m % f == 0:
                m //= f
        f += 1
    if m > 1:
        out.append(m)
    return out


def prime_setup(p, which_root=1):
    """Positions x_j = h^j of the squares and s_j = chi(1 - x_j)."""
    assert p % 4 == 1 and factorize(p) == [p]
    fac = factorize(p - 1)
    roots = []
    c = 2
    while len(roots) <= which_root:
        if all(pow(c, (p - 1) // f, p) != 1 for f in fac):
            roots.append(c)
        c += 1
    g = roots[which_root]
    h = g * g % p
    n = (p - 1) // 2
    pos = np.ones(n, dtype=np.int64)
    filled = 1
    while filled < n:
        take = min(filled, n - filled)
        pos[filled:filled + take] = pos[:take] * pow(h, filled, p) % p
        filled += take
    chi = np.full(p, -1, dtype=np.int8)
    chi[0] = 0
    chi[pos] = 1
    assert int((chi == 1).sum()) == n
    sign = chi[(1 - pos) % p].astype(np.int8)
    assert sign[0] == 0 and np.all(sign[1:] != 0)
    assert np.array_equal(sign[1:], sign[:0:-1])
    return pos, chi, sign


def square_setup(r):
    """s_j = chi_q(1 - h^j) on the squares of F_{r^2}, elements a + b*theta."""
    assert factorize(r) == [r] and r % 2 == 1
    chi = np.full(r, -1, dtype=np.int64)
    chi[0] = 0
    chi[(np.arange(1, r) ** 2) % r] = 1
    ns = int(np.flatnonzero(chi == -1)[-1])  # largest non-residue (worker: smallest)
    order = r * r - 1
    fac = factorize(order)

    def mul(x, y):
        return ((x[0] * y[0] + ns * x[1] * y[1]) % r, (x[0] * y[1] + x[1] * y[0]) % r)

    def power(x, e):
        res = (1, 0)
        while e:
            if e & 1:
                res = mul(res, x)
            x = mul(x, x)
            e >>= 1
        return res

    gen = None
    for a in range(r - 1, -1, -1):  # search from the other end
        for b in range(r - 1, 0, -1):
            if all(power((a, b), order // f) != (1, 0) for f in fac):
                gen = (a, b)
                break
        if gen:
            break
    h = mul(gen, gen)
    n = order // 2
    xa = np.empty(n, dtype=np.int64)
    xb = np.empty(n, dtype=np.int64)
    cur = (1, 0)
    for j in range(n):
        xa[j], xb[j] = cur
        cur = mul(cur, h)
    assert cur == (1, 0) and len(np.unique(xa * r + xb)) == n
    norm = ((1 - xa) ** 2 - ns * xb * xb) % r
    sign = chi[norm].astype(np.int8)
    assert sign[0] == 0 and np.all(sign[1:] != 0)
    assert np.array_equal(sign[1:], sign[:0:-1])
    return sign


def window(n):
    T = max(1, int(round(n ** (1 / 3))))
    while T ** 3 < n:
        T += 1
    while (T - 1) ** 3 >= n:
        T -= 1
    return T, isqrt(T), 4 * T


# ------------------------------------------------------------------ models

class Model:
    """A symmetric K with K^2 = I - J on n coordinates, possibly cell-reduced.

    mult[k] is the number of coordinates represented by entry k (all ones for
    a full model).  Entry 0 is the marked root and has multiplicity one.
    """

    def __init__(self, n, apply, mult=None):
        self.n = n
        self.apply = apply
        self.mult = np.ones(n) if mult is None else np.asarray(mult, dtype=float)
        assert self.mult[0] == 1 and abs(self.mult.sum() - n) < 1e-6

    def dot(self, x, y):
        return float(np.sum(self.mult * x * y))

    def norm(self, x):
        return sqrt(self.dot(x, x))

    def mean(self, x):
        return float(np.sum(self.mult * x) / self.n)


def fft_model(sign, side):
    n = len(sign)
    half = side * sign[: n // 2 + 1].astype(float)

    def apply(v):
        return sf.irfft(half * sf.rfft(v), n)

    return Model(n, apply)


def dense_cyclic_model(sign, side):
    n = len(sign)
    j = np.arange(n)
    col = np.array([np.sum(sign * np.cos(2 * np.pi * ((j * k) % n) / n)) for k in range(n)]) / n
    idx = (j[:, None] - j[None, :]) % n
    mat = side * col[idx]
    return Model(n, lambda v: mat @ v), mat


def walsh_dense(m):
    """The comparison reflection of the obstruction draft as a dense matrix."""
    n = 2 * m * m
    idx = np.arange(n)
    u, v, sheet = idx % m, (idx // m) % m, idx // (m * m)

    def par(x):
        x = x.copy()
        out = np.zeros_like(x)
        while np.any(x):
            out ^= x & 1
            x >>= 1
        return out

    expo = par(u[:, None] & v[None, :]) ^ par(v[:, None] & u[None, :]) ^ (sheet[:, None] & sheet[None, :])
    H = (1.0 - 2.0 * expo) / sqrt(n)
    del expo
    cpar = par(u & v)
    axis = v == 0
    cell = np.where(axis & (u == 0), 0, np.where(axis, 1, np.where(cpar == 0, 2, 3))) + 4 * sheet
    ind = np.zeros((8, n))
    ind[cell, idx] = 1.0
    counts = ind.sum(axis=1)
    PD = (ind.T / counts) @ ind
    one = np.ones(n)
    jstar = one / sqrt(n)
    alpha = m / n
    A = [((sheet == s) & axis).astype(float) for s in (0, 1)]
    root = [((sheet == s) & axis & (u == 0)).astype(float) for s in (0, 1)]
    ext = (~axis).astype(float)
    csign = 1.0 - 2.0 * cpar
    V = (A[0] - alpha) / sqrt(m * (1 - alpha))
    U = [(root[s] - A[s] / m) / sqrt(1 - 1 / m) for s in (0, 1)]
    W = [csign * ext / sqrt(ext.sum()), csign * ext * (1 - 2 * sheet) / sqrt(ext.sum())]
    used = np.column_stack([jstar, V, U[0], U[1], W[0], W[1]])
    gram = float(np.max(np.abs(used.T @ used - np.eye(6))))
    rest = PD - used @ used.T
    KD = -np.outer(V, V) + rest
    for s in (0, 1):
        KD += np.outer(U[s], W[s]) + np.outer(W[s], U[s])
    K = H - PD @ H @ PD + KD
    info = {
        "gram_resid": gram,
        "D_invariant_resid": float(np.max(np.abs(H @ PD - PD @ H))),
        "sym_resid": float(np.max(np.abs(K - K.T))),
        "K1_resid": float(np.max(np.abs(K @ one))),
        "K2_resid": float(np.max(np.abs(K @ K - np.eye(n) + np.outer(jstar, jstar)))),
        "max_entry_sqrt_n": float(np.max(np.abs(K)) * sqrt(n)),
        "paley_cap_sqrt_n": sqrt(2 * n + 1) / sqrt(n),
    }
    ax = axis
    info["max_axis_axis_times_m"] = float(np.max(np.abs(K[np.ix_(ax, ax)])) * m)
    off = np.abs(K).copy()
    off[np.ix_(ax, ax)] = 0
    info["max_off_axis_axis_sqrt_n"] = float(off.max() * sqrt(n))
    del off
    # coordinate 0 is (u, v, sheet) = (0, 0, 0) = r_0
    return Model(n, lambda x: K @ x), info, cell


def walsh_cells(m):
    """Five-cell reduction: root, A_0 minus root, A_1, E_+, E_- (values per coordinate)."""
    n = 2 * m * m
    mult = np.array([1.0, m - 1.0, float(m), (n - 2 * m) / 2, (n - 2 * m) / 2])
    sq = np.sqrt(mult)
    a0 = np.array([1, 1, 0, 0, 0.0])
    a1 = np.array([0, 0, 1, 0, 0.0])
    alpha = m / n
    # unit vectors written in the orthonormal cell basis (value * sqrt(mult))
    V = (a0 - alpha) * sq / sqrt(m * (1 - alpha))
    U0 = (np.array([1, 0, 0, 0, 0.0]) - a0 / m) * sq / sqrt(1 - 1 / m)
    W0 = np.array([0, 0, 0, 1, -1.0]) * sq / sqrt(n - 2 * m)
    V1 = (a1 - m / (n - m) * (1 - a0)) * sq
    V1 /= np.linalg.norm(V1)
    Kn = -np.outer(V, V) + np.outer(U0, W0) + np.outer(W0, U0) + np.outer(V1, V1)
    M = (Kn * sq[None, :]) / sq[:, None]
    return Model(n, lambda x: M @ x, mult)


# ------------------------------------------------------------------- orbit

def run_orbit(model, tau, a, b, keep_signs=False):
    n = model.n
    w = np.full(len(model.mult), tau / n)
    w[0] = 1.0
    z = np.zeros(len(model.mult))
    usum = np.zeros_like(z)
    abar = np.zeros_like(z)
    signs = [] if keep_signs else None
    phi0, gt, z0 = [], [], []
    for t in range(b + 1):
        phi = np.sqrt(z * z + 4 * w)
        ap = (phi + z) / 2
        phi0.append(float(phi[0]))
        z0.append(float(z[0]))
        gt.append(model.mean(phi) * sqrt(n) / 2)
        if t == a:
            za, phia = z.copy(), phi.copy()
        if a <= t < b:
            abar += ap
        if a < t <= b:
            usum += ap
        if t == b:
            break
        if keep_signs:
            sg = np.sign(z).astype(np.int8)
            sg[0] = 0
            signs.append(sg)
        z = (z + model.apply(phi)) / 2
    return {"za": za, "phia": phia, "zb": z, "phib": phi, "usum": usum, "abar": abar,
            "signs": signs, "phi0": np.array(phi0), "z0": np.array(z0), "g": np.array(gt)}


def analyse(model, label, extra=None):
    n = model.n
    mult = model.mult
    K = model.apply
    T, a, b = window(n)
    d = b - a
    tau = 1.0 / T
    rt = sqrt(n)
    out = dict(label)
    out.update({"n": n, "T": T, "a": a, "b": b, "d": d})
    bulk = np.ones(len(mult), dtype=bool)
    bulk[0] = False

    def bnorm(x):
        return sqrt(float(np.sum(mult[bulk] * x[bulk] ** 2)))

    probe = np.random.default_rng(12345).standard_normal(len(mult))
    k2 = K(K(probe)) - probe + model.mean(probe)
    out["res_K2"] = float(np.max(np.abs(k2)))

    # ---- positive floor
    P = run_orbit(model, tau, a, b)
    dz = P["zb"] - P["za"]
    E = rt / (2 * d) * (K(dz) + P["phib"] - P["phia"])
    U = rt / d * P["usum"]
    F = E - U
    ab = P["abar"] / d
    Rp = rt * (ab + K(ab) + model.mean(ab)) / 2
    diff = np.abs(Rp - (U - E))
    out["res_UE"] = max(float(diff[bulk].max()), float(diff[0]) / max(1.0, abs(float(F[0]))))
    out["g"] = model.mean(Rp)
    out["m"] = float(Rp[0] / rt)
    out["F_root"] = float(F[0])
    out["max_deficit"] = float(F[bulk].max())
    for eta in ETAS:
        hinge = np.maximum(F - eta, 0)
        out[f"tail_{eta}"] = model.dot(hinge, hinge) / rt
    # scaled endpoint objects
    ya, yb = rt * P["za"], rt * P["zb"]
    psia, psib = rt * P["phia"], rt * P["phib"]
    occ = rt * (P["usum"] - (P["phib"] + P["zb"]) / 2)  # sum_{a<t<b} A*_+
    ga, gb = model.mean(psia) / 2, model.mean(psib) / 2
    r_a = K(ya) - (psia - 2 * ga)
    r_b = K(yb) - (psib - 2 * gb)
    term = ((psib - yb) / 2 - psia - occ) / d - (gb - ga) / d + (r_b - r_a) / (2 * d)
    diff = np.abs(term - F)
    out["res_terminal"] = max(float(diff[bulk].max()), float(diff[0]) / max(1.0, abs(float(F[0]))))
    out["e_term_l2_over_n16"] = model.norm((r_b - r_a) / (2 * d)) / n ** (1 / 6)
    out["g_shift_over_d"] = abs(gb - ga) / d
    Wsum = 1 + tau * (n - 1) / n
    tt = np.arange(1, b + 1)
    out["g_log_bound_ratio_tau"] = float(np.max(P["g"][1:] / (sqrt(Wsum) * (sqrt(2) + np.ceil(np.log2(tt)) / 2))))

    # ---- zero floor
    Z = run_orbit(model, 0.0, a, b, keep_signs=extra is not None)
    y0a, y0b = rt * Z["za"], rt * Z["zb"]
    psi0b = rt * Z["phib"]
    out["g_log_bound_ratio_0"] = float(np.max(Z["g"][1:] / (sqrt(2) + np.ceil(np.log2(tt)) / 2)))
    out["cross_floor_ratio"] = model.dot(yb - y0b, yb - y0b) / (2 * n * b * tau)
    out["z0b_sq"] = model.dot(Z["zb"], Z["zb"])
    out["z0b_sq_bulk"] = bnorm(Z["zb"]) ** 2
    out["sum_1_minus_g2_zero"] = float(np.sum(1 - Z["g"][:b] ** 2))
    x = np.maximum(-y0b, 0)
    x[0] = 0
    C = np.abs(y0a) + occ
    C[0] = 0
    xc = (x - C) / d
    rho = F - xc
    rho[0] = 0
    out["rho_l2_ratio"] = model.norm(rho) / n ** 0.25
    out["rho_l2_over_n16_log"] = model.norm(rho) / (n ** (1 / 6) * log(2 + T))
    out["rho_linf"] = float(np.max(np.abs(rho)))
    out["C_min"] = float(C[bulk].min())
    for eta in ETAS[1:]:
        hinge = np.maximum(xc - eta, 0)
        hinge[0] = 0
        out[f"xc_tail_{eta}"] = model.dot(hinge, hinge) / rt
        hz = np.maximum(x / d - eta, 0)
        out[f"zcond_{eta}"] = model.dot(hz, hz) / rt  # sum((x-eta d)_+^2)/(d^2 sqrt n)
        # audit inequality: sqrt(tail) <= ||(x/d-eta)_+||/n^(1/4) + ||rho||/n^(1/4)
        out[f"audit_ineq_slack_{eta}"] = sqrt(out[f"zcond_{eta}"]) + out["rho_l2_ratio"] - sqrt(out[f"tail_{eta}"])
    out["y0_l2"] = bnorm(y0b) / rt
    out["y0_mean_abs"] = float(np.sum(mult[bulk] * np.abs(y0b[bulk])) / (n - 1))
    out["y0_neg_max"] = float(max(0.0, -y0b[bulk].min()))
    out["y0_neg_max_over_d"] = out["y0_neg_max"] / d
    out["x_l2sq_over_n"] = model.dot(x, x) / n
    out["x_l2sq_over_n76"] = model.dot(x, x) / n ** (7 / 6)
    Lg = log(2 + T)
    B = sqrt(T) / Lg ** 2
    out["B"] = B
    Wm = np.maximum(-y0b - B, 0)
    Wm[0] = 0
    wn2 = model.dot(Wm, Wm)
    out["S_frac"] = float(np.sum(mult[Wm > 0]) / n)
    out["W_l2_ratio"] = sqrt(wn2) / (d * n ** 0.25)
    out["W_l2sq_over_n"] = wn2 / n
    KW = K(Wm)
    out["rq_W"] = model.dot(Wm, KW) / wn2 if wn2 > 0 else float("nan")
    out["flatness"] = (n * model.mean(Wm)) ** 2 / (n * wn2) if wn2 > 0 else float("nan")
    out["eq2_ratio"] = model.dot(Wm + KW, Wm + KW) * Lg / (d * d * rt)
    for eta in ETAS[1:]:
        if B <= eta * d:
            out[f"sec42_slack_{eta}"] = out["W_l2_ratio"] + out["rho_l2_ratio"] - sqrt(out[f"tail_{eta}"])
    # sector identity (1)
    delta = (K(psi0b) - y0b) / 2
    kd = K(delta)
    res = 0.0
    for s in (-1, 1):
        As = (psi0b + s * y0b) / 2
        lhs = K(As) - s * As - (delta - s * kd) + s * model.mean(psi0b) / 2
        res = max(res, float(np.max(np.abs(lhs))))
    out["res_sector"] = res
    X = (psi0b - y0b) / 2
    out["X_l2_over_dn14"] = model.norm(X) / (d * n ** 0.25)
    out["X0_over_sqrt_n"] = float(X[0] / rt)
    pd = (delta - model.mean(delta) + kd) / 2  # P_+ Delta_b
    out["Pplus_Delta_over_X"] = model.norm(pd) / model.norm(X)
    out["Delta_l2_over_sqrt_n"] = model.norm(delta) / rt
    if extra is not None:
        extra(out, model, Z, X, x, C, y0b, d, T, n)
    return out


# -------------------------------------------- proof-lane objects (primes)

def block_ends(p, T):
    cnt = p // T
    return np.arange(cnt + 1) * p // cnt


def prime_extra(p, pos, chi, sign, jtest_eta):
    def extra(out, model, Z, X, x, C, y0b, d, T, n):
        rt = sqrt(n)
        c = chi[(1 - np.arange(p)) % p].astype(np.int64)
        inQ = chi == 1
        plus = inQ & (c == 1)
        u = sf.ifft(X.astype(complex), norm="ortho")  # u[j] = (U X)(x_j)
        out["u_imag_max"] = float(np.max(np.abs(u.imag)))
        out["H_check"] = abs(sqrt(float(np.sum(np.abs(u[sign == 1]) ** 2))) / model.norm(X) - out["Pplus_Delta_over_X"])
        uabs = np.zeros(p)
        uabs[pos] = np.abs(u)
        ends = block_ends(p, T)
        lens = np.diff(ends).astype(float)
        prod = (chi.astype(np.int64) * c)
        best = None
        table = []
        for h in range(1, 33):
            order = (h * np.arange(p, dtype=np.int64)) % p
            nq = np.add.reduceat(inQ[order].astype(float), ends[:-1])
            npl = np.add.reduceat(plus[order].astype(float), ends[:-1])
            pavg = np.add.reduceat(prod[order].astype(float), ends[:-1]) / lens
            rec = {"h": h, "max_prod_avg": float(np.max(np.abs(pavg))),
                   "disc_Q": float(np.max(np.abs(nq / lens - 0.5))),
                   "disc_plus": float(np.max(np.abs(npl / lens - 0.25))),
                   "min_plus": float(npl.min()),
                   "max_one_minus_ratio": float(np.max(1 - npl / np.maximum(nq, 1)))}
            ua = uabs[order]
            s1 = np.add.reduceat(ua * inQ[order], ends[:-1])
            s2 = float(np.sum(ua ** 2))
            within = s2 - float(np.sum(s1 ** 2 / np.maximum(nq, 1)))
            rec["var_frac"] = within / s2
            rec["var_lower_bound"] = 1 - (sqrt(rec["max_one_minus_ratio"]) + out["Pplus_Delta_over_X"]) ** 2
            table.append(rec)
            if rec["min_plus"] > 0 and (best is None or rec["max_prod_avg"] < best["max_prod_avg"]):
                best = rec
        out["G_h1"] = table[0]
        out["G_best"] = best
        out["G_var_frac_range"] = [min(r["var_frac"] for r in table), max(r["var_frac"] for r in table)]
        out["G_count_usable_h"] = sum(r["min_plus"] > 0 for r in table)
        if jtest_eta is None or best is None:
            return
        # ---- left side of (J)
        eta = jtest_eta
        K = model.apply
        hinge = np.maximum((x - C) / d - eta, 0)
        hinge[0] = 0
        A_val = float(np.linalg.norm(hinge))
        J = {"eta": eta, "A_value_over_n14": A_val / n ** 0.25, "h": best["h"]}
        out["J"] = J
        if A_val == 0:
            J["J_left_over_n14"] = 0.0
            J["note"] = "receiver v_eta is zero"
            return
        v = hinge / A_val
        credit = float(np.dot(eta + C / d, v))
        J["A_check"] = abs(-float(np.dot(y0b, v)) / d - credit - A_val)
        h = best["h"]
        order = (h * np.arange(p, dtype=np.int64)) % p
        blk = np.repeat(np.arange(len(ends) - 1), np.diff(ends))
        blk_of = np.empty(p, dtype=np.int64)
        blk_of[order] = blk
        nplus = np.bincount(blk_of[plus], minlength=len(ends) - 1).astype(float)
        vpos = sf.ifft(v.astype(complex), norm="ortho")
        bq = blk_of[pos]
        isplus = sign == 1
        sums = np.bincount(bq, weights=vpos.real, minlength=len(ends) - 1) + 1j * np.bincount(bq, weights=vpos.imag, minlength=len(ends) - 1)
        adj = vpos.copy()
        adj[isplus] -= (sums / nplus)[bq[isplus]]
        # D u, for the identity <Du, Tv> = <X, T* D* T v>
        usum = np.bincount(bq[isplus], weights=u.real[isplus], minlength=len(ends) - 1) + 1j * np.bincount(bq[isplus], weights=u.imag[isplus], minlength=len(ends) - 1)
        Du = u - (usum / nplus)[bq]
        adj_freq = sf.fft(adj, norm="ortho").real
        w = adj_freq * (y0b < 0)
        w[0] = 0
        lhs = float(np.vdot(Du, vpos).real)
        rhs = -float(np.dot(y0b, w)) + float(X[0] * adj_freq[0])
        J["contrast_identity_err"] = abs(lhs - rhs) / d
        J["w_norm"] = float(np.linalg.norm(w))
        J["contrast_loss_over_n14"] = (float(np.dot(X, v)) - lhs) / (d * n ** 0.25)
        J["contrast_loss_bound_over_n14"] = sqrt(3 * n) / (d * n ** 0.25)
        J["mark_term_over_n14"] = float(X[0] * adj_freq[0]) / (d * n ** 0.25)

        def f_of(test):
            uu = test.copy()
            total = np.zeros(n)
            for t in range(len(Z["signs"]) - 1, -1, -1):
                gamma = rt * Z["phi0"][t]
                total += gamma * uu / (2 * rt * d)
                uu = (uu + Z["signs"][t] * K(uu)) / 2
            f = np.zeros(p)
            f[pos] = sf.ifft(total.astype(complex), norm="ortho").real
            return f

        def haar_split(f):
            mblk = max(1, int(sqrt(p) / log(2 + p)))
            e2 = np.arange(mblk + 1) * p // mblk
            pref = np.concatenate(([0], np.cumsum(np.tile(c, 2))))
            st = np.arange(p)
            score = np.zeros(p)
            for lo, hi in zip(e2[:-1], e2[1:]):
                s = pref[st + hi] - pref[st + lo]
                score += s.astype(float) ** 2 / (hi - lo)
            shift = int(np.argmin(score))
            o2 = (shift + np.arange(p)) % p
            pc = np.concatenate(([0.0], np.cumsum(c[o2].astype(float))))
            pf = np.concatenate(([0.0], np.cumsum(f[o2])))
            lo, hi = e2[:-1].copy(), e2[1:].copy()
            coarse = float(np.sum((pc[hi] - pc[lo]) * (pf[hi] - pf[lo]) / (hi - lo)))
            prods = []
            cmax = 0.0
            while len(lo):
                keep = hi - lo > 1
                lo, hi = lo[keep], hi[keep]
                if not len(lo):
                    break
                mid = (lo + hi) // 2
                la, lb = (mid - lo).astype(float), (hi - mid).astype(float)
                sc = np.sqrt(la * lb / (la + lb))
                cd = sc * ((pc[mid] - pc[lo]) / la - (pc[hi] - pc[mid]) / lb)
                fd = sc * ((pf[mid] - pf[lo]) / la - (pf[hi] - pf[mid]) / lb)
                prods.append(cd * fd)
                cmax = max(cmax, float(np.max(np.abs(cd))))
                lo, hi = np.concatenate((lo, mid)), np.concatenate((mid, hi))
            prods = np.concatenate(prods) if prods else np.zeros(0)
            M = int(p ** 0.1)
            idx = np.argsort(-np.abs(prods))
            top = float(np.sum(prods[idx[:M]]))
            rest = float(np.sum(prods[idx[M:]]))
            return {"blocks": mblk, "min_proj_sq": float(score.min()), "M": M, "coarse": coarse,
                    "top": top, "top_abs": float(np.sum(np.abs(prods[idx[:M]]))), "rest": rest,
                    "sum_abs_all": float(np.sum(np.abs(prods))), "f_norm": float(np.linalg.norm(f)),
                    "max_c_detail": cmax}

        for name, test in (("F", v), ("J", w)):
            f = f_of(test)
            pairing = float(np.dot(c.astype(float), f))
            hs = haar_split(f)
            J[f"{name}_adjoint_err"] = abs(pairing - float(np.dot(y0b, test)) / d)
            J[f"{name}_haar_err"] = abs(hs["coarse"] + hs["top"] + hs["rest"] - pairing)
            J[f"{name}_f_norm"] = hs["f_norm"]
            J[f"{name}_coarse_over_n14"] = hs["coarse"] / n ** 0.25
            J[f"{name}_top_abs_over_n14"] = hs["top_abs"] / n ** 0.25
            J[f"{name}_sum_abs_all_over_n14"] = hs["sum_abs_all"] / n ** 0.25
            J[f"{name}_left_over_n14"] = max(-hs["rest"] - credit, 0.0) / n ** 0.25
            J[f"{name}_blocks_M"] = [hs["blocks"], hs["M"]]
            J[f"{name}_max_c_detail_over_p316"] = hs["max_c_detail"] / p ** (3 / 16)
            J[f"{name}_min_proj_sq"] = hs["min_proj_sq"]
    return extra


# -------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--primes", type=int, nargs="*", default=[])
    ap.add_argument("--sides", type=int, nargs="*", default=[1])
    ap.add_argument("--dense", action="store_true", help="dense cosine-sum K instead of the FFT")
    ap.add_argument("--proof-lane", action="store_true", help="add the (G)-(J) diagnostics (side +1)")
    ap.add_argument("--jtest-eta", type=float, default=None)
    ap.add_argument("--square-roots", type=int, nargs="*", default=[])
    ap.add_argument("--walsh-dense", type=int, nargs="*", default=[])
    ap.add_argument("--walsh-cells", type=int, nargs="*", default=[])
    args = ap.parse_args()
    with open(args.out, "a") as handle:
        def emit(row, t0):
            row["seconds"] = round(time.time() - t0, 2)
            handle.write(json.dumps(row) + "\n")
            handle.flush()
            print(json.dumps({k: row[k] for k in ("kind", "q", "side", "n", "tail_0.005", "max_deficit", "W_l2_ratio", "seconds") if k in row}), flush=True)

        for p in args.primes:
            pos, chi, sign = prime_setup(p)
            for side in args.sides:
                t0 = time.time()
                if args.dense:
                    model, mat = dense_cyclic_model(sign, side)
                    lab = {"kind": "prime-dense", "q": p, "side": side,
                           "max_entry_over_cap": float(np.max(np.abs(mat)) * model.n / sqrt(p)),
                           "sym_resid": float(np.max(np.abs(mat - mat.T)))}
                else:
                    model = fft_model(sign, side)
                    lab = {"kind": "prime", "q": p, "side": side}
                lab["q_mod8"] = p % 8
                extra = prime_extra(p, pos, chi, sign, args.jtest_eta) if (args.proof_lane and side == 1) else None
                emit(analyse(model, lab, extra), t0)
        for r in args.square_roots:
            sign = square_setup(r)
            for side in args.sides:
                t0 = time.time()
                emit(analyse(fft_model(sign, side), {"kind": "square", "q": r * r, "r": r, "side": side}), t0)
        for m in args.walsh_dense:
            t0 = time.time()
            model, info, _ = walsh_dense(m)
            lab = {"kind": "walsh-dense", "m_side": m, "side": 1}
            lab.update(info)
            emit(analyse(model, lab), t0)
        for m in args.walsh_cells:
            t0 = time.time()
            emit(analyse(walsh_cells(m), {"kind": "walsh-cells", "m_side": m, "side": 1}), t0)


if __name__ == "__main__":
    main()
