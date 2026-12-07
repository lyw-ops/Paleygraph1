"""Round 311 audit: independent binary64 recomputation of the cold orbit.

Own implementation.  The symbol comes from paley-311-audit-reduction-field.py
(own field arithmetic), K is applied with numpy's complex FFT, the reversed
orbit is run directly with the multiplier -s (it is not obtained by negating
the ordinary orbit), and the work W_t is evaluated from the mask formula
(1/2) sum_{i != 0, H_i < -x_i} (H_i^2 - x_i^2) of the boxed estimate (6).

Usage: paley-311-audit-reduction-orbit.py square=31 prime=10009 ...
       an optional 'horizon=K' extends the sign and (3) checks to K*b steps.
All numbers are binary64 diagnostics.
"""

import json
import sys
from math import asinh, cosh, log, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np

FIELD = run_path(str(Path(__file__).resolve().parent / "paley-311-audit-reduction-field.py"))


def apply(symbol, vec):
    return np.fft.ifft(symbol * np.fft.fft(vec)).real


def run(kind, base, orientation, horizon=1):
    q = base * base if kind == "square" else base
    s_int, _seq, _tables = FIELD["paley_symbol"](q)
    n = len(s_int)
    ordinary = np.array(s_int, dtype=float)
    symbol = orientation * ordinary
    T = FIELD["window"](n)
    b = 4 * T
    steps = horizon * b
    rootn = sqrt(n)

    square = kind == "square"
    if square:
        r = base
        d = r - 1
        m = n // d
        beta = (r - 1) / rootn
        k = np.fft.ifft(ordinary).real          # column of the ordinary K
        A = np.zeros(n)
        A[::d] = beta
        e0 = np.zeros(n)
        e0[0] = 1.0
        B = np.full(n, 1 / rootn) + beta * (e0 - 1.0 / n - k) / 2
        AmB = A - B
        margin_const = (r - 2) / (r * r - 1)
        dense = None
        if n <= 600:
            idx = (np.arange(n)[:, None] - np.arange(n)[None, :]) % n
            dense = (orientation * k)[idx]

    x = np.zeros(n)
    res1 = res2 = res5 = res_comm = 0.0
    work_pos = work_signed = 0.0
    work_pos_at_b = None
    mark_sum = mu_sum = 0.0
    E = 0.0
    V = 0.0
    cosh_sum = 0.0
    one_minus_mu_sq = 0.0
    maxP = maxN = 0.0
    min_with = min_without = None
    min_margin3 = min_bound_with = min_bound_without = None
    Uplus = np.zeros(n)
    Uminus = np.zeros(n)
    record = {}
    for t in range(steps):
        phi = np.abs(x)
        phi[0] = sqrt(4.0 + x[0] * x[0])
        mu = phi.sum() / (2 * rootn)
        H = apply(symbol, phi)
        y = (x + H) / 2
        # identity (1), one step
        Enew = float(np.dot(y, y))
        move = float(np.dot(y - x, y - x))
        res1 = max(res1, abs(Enew + move - E - 2 * (1 - mu * mu)))
        # work on the arrival mask, bulk only
        xb, Hb, yb = x[1:], H[1:], y[1:]
        mask = Hb < -xb
        W = 0.5 * float(np.sum(Hb[mask] ** 2 - xb[mask] ** 2))
        v_old = np.maximum(-xb, 0.0)
        p_old = np.maximum(xb, 0.0)
        v_new = np.maximum(-yb, 0.0)
        N_old = float(np.dot(v_old, v_old))
        N_new = float(np.dot(v_new, v_new))
        diff = v_new - v_old
        res5 = max(res5, abs(N_new - N_old - (W - float(np.dot(diff, diff)) - 2 * float(np.dot(v_new, p_old)))))
        if t < b:
            work_pos += max(W, 0.0)
            work_signed += W
            mark_sum += abs(x[0])
            mu_sum += mu
            Uplus += (phi + x) / 2
            Uminus += (phi - x) / 2
            maxP = max(maxP, float(np.dot(p_old, p_old)))
            maxN = max(maxN, N_old)
        if square:
            u = orientation * x
            comb_old = float(u[::d].sum())
            comb_new = float(orientation * y[::d].sum())
            neg_comb = float(np.maximum(-u[d::d], 0.0).sum())
            rhs2 = (sqrt(4 + u[0] ** 2) - u[0]) / 2 + neg_comb - m * mu / rootn
            res2 = max(res2, abs(comb_new - comb_old - rhs2))
            z = asinh(u[0] / 2)
            cosh_sum += cosh(z - log(beta)) - 1
            one_minus_mu_sq += (1 - mu) ** 2
            V += move
            lhs3 = float(np.dot(AmB, orientation * y))
            rhs3 = 2 * cosh_sum + (Enew + V) / 2 + one_minus_mu_sq
            with_mark = comb_new
            without_mark = comb_new - orientation * y[0]
            lower = 2 * cosh_sum + margin_const
            cand = (lhs3 - rhs3, beta * with_mark - lower, beta * without_mark - lower)
            min_margin3 = cand[0] if min_margin3 is None else min(min_margin3, cand[0])
            min_bound_with = cand[1] if min_bound_with is None else min(min_bound_with, cand[1])
            min_bound_without = cand[2] if min_bound_without is None else min(min_bound_without, cand[2])
            min_with = with_mark if min_with is None else min(min_with, with_mark)
            min_without = without_mark if min_without is None else min(min_without, without_mark)
            if dense is not None and t < b:
                Dm = np.zeros(n)
                Dm[1:][mask] = 1.0
                comm = Dm * (dense @ phi) - dense @ (Dm * phi)
                jphi = phi.sum() / n
                form = float(np.dot(H, comm)) - jphi * float(np.dot(Dm, phi))
                inside = Dm > 0
                sub = dense[np.ix_(inside, ~inside)]
                double = float(H[inside] @ sub @ phi[~inside] - phi[inside] @ sub @ H[~inside])
                double -= jphi * float(np.dot(Dm, phi))
                res_comm = max(res_comm, abs(2 * W - form), abs(2 * W - double))
        x = y
        E = Enew
        if t == b - 1:
            xb = x[1:]
            Nb = float(np.dot(np.maximum(-xb, 0.0), np.maximum(-xb, 0.0)))
            Pb = float(np.dot(np.maximum(xb, 0.0), np.maximum(xb, 0.0)))
            maxP = max(maxP, Pb)
            maxN = max(maxN, Nb)
            record = dict(
                kind=kind, base=base, orientation=orientation, n=n, T=T, b=b,
                work_over_sqrtT=work_pos / sqrt(T),
                signed_work_over_sqrtT=work_signed / sqrt(T),
                N_b_over_sqrtT=Nb / sqrt(T),
                P_b_over_sqrtT=Pb / sqrt(T),
                E_b=float(np.dot(x, x)),
                x_b_mark=float(x[0]),
                max_prefix_N=maxN, max_prefix_P=maxP,
                N_b_le_work=bool(Nb <= work_pos + 1e-12),
                max_prefix_N_le_work=bool(maxN <= work_pos + 1e-12),
                work_over_T_tenth=work_pos / T ** 0.1,
                mean_abs_mark=mark_sum / b, mean_mu=mu_sum / b,
            )
            if square:
                D_b = 1 - mark_sum / (2 * b) - m / rootn * mu_sum / b - abs(float(x[0])) / b
                u = orientation * x
                comb_wo = float(u[d::d].sum())
                pos_comb_energy = float(np.sum(np.maximum(u[d::d], 0.0) ** 2))
                Up, Um = Uplus / b, Uminus / b
                mubar = mu_sum / b
                record.update(
                    r=base, d=d, m=m, D_b=D_b,
                    comb_sum_without_mark_over_b=comb_wo / b,
                    ineq4_holds=bool(comb_wo >= b * D_b - 1e-9),
                    comb_signed_energy=pos_comb_energy,
                    ineq4_energy_lower=b * b * max(D_b, 0.0) ** 2 / (m - 1),
                    ineq4_energy_holds=bool(pos_comb_energy >= b * b * max(D_b, 0.0) ** 2 / (m - 1) - 1e-9),
                    b2_over_m_over_sqrtT=b * b / m / sqrt(T),
                )
                if orientation == 1:
                    pairA = float(np.dot(A, Um)) - mubar - float(np.dot(A, x)) / b
                    pairB = float(np.dot(B, Up)) - mubar + float(np.dot(B, x)) / b
                    uu = beta * Um[0]
                    vv = Up[0] / beta
                    ww = float(np.dot(B[1:], Up[1:]))
                    record.update(
                        eq7_pairing_A_residual=pairA, eq7_pairing_B_residual=pairB,
                        eq7_u=uu, eq7_v=vv, eq7_w=ww, eq7_uv=uu * vv, eq7_mubar=mubar,
                        eq7_mass_residual=float(Up.sum()) - mubar * rootn,
                        eq7_bulk_Uplus_norm_sq=float(np.dot(Up[1:], Up[1:])),
                        eq7_product_over_b2_over_m=(1 + maxP) ** 4 * (1 + Pb) / (b * b / m),
                        eq7_maxP_over_T_tenth=maxP / T ** 0.1,
                    )
    out = dict(record)
    out.update(steps=steps, res_identity1=res1, res_balance5=res5)
    if square:
        out.update(
            res_comb_balance2=res2,
            res_commutator=res_comm if n <= 600 else None,
            min_comb_sum_with_mark_h_ge_1=min_with,
            min_comb_sum_without_mark_h_ge_1=min_without,
            min_margin_ineq3=min_margin3,
            min_margin_bound_with_mark=min_bound_with,
            min_margin_bound_without_mark=min_bound_without,
        )
    return out


if __name__ == "__main__":
    horizon = 1
    jobs = []
    for arg in sys.argv[1:]:
        key, value = arg.split("=")
        if key == "horizon":
            horizon = int(value)
        else:
            jobs.append((key, int(value)))
    for kind, base in jobs:
        for orientation in (1, -1):
            print(json.dumps(run(kind, base, orientation, horizon)), flush=True)
