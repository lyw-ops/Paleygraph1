"""Round 196 audit: checks of report A (l2-criterion-necessity), Propositions 1-3, Lemmas B-D,
the N^2 lemma, and a planted-subgroup probe.  Auditor's own code; floating diagnostics only.

  .venv/bin/python -B research/paley-196-audit-models.py prop1 prop2 prop3 lemmas nsq planted \
      > research/paley-196-audit-models.jsonl
"""

import importlib.util
import json
import sys
from math import gcd, sqrt
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("audit_core", HERE / "paley-196-audit-core.py")
core = importlib.util.module_from_spec(spec)
spec.loader.exec_module(core)

TAUS = [3.0, 0.7, 0.2, 0.05, 0.01, 0.002]


def emit(**row):
    print(json.dumps(row), flush=True)


def solve(K, tau):
    try:
        v, res, steps = core.solve_newton(K, tau)
        how = "newton"
    except RuntimeError:
        v, res, steps = core.solve_picard(K, tau)
        how = "picard"
    return v, res, how


def f_of(K, v, tau, sigma):
    """the smoothed optimiser f_{sigma,tau} = (A_sigma/c) inverse transform, on the group."""
    n = K.n
    W = 1.0 + tau * (n - 1) / n
    Ap, Am = core.spectra(v, tau)
    A = Ap if sigma == 1 else Am
    return np.fft.ifft(A / sqrt(W / n)).real, W


def prop1():
    for h in (4, 6, 10, 30, 100, 300):
        n = h * h
        s = -np.ones(n, dtype=np.int8)
        s[::h] = 1
        s[0] = 0
        lp = (core.theta_lp(s, 1), core.theta_lp(s, -1)) if n <= 900 else (None, None)
        K = core.Kernel(s)
        for tau in TAUS:
            v, res, how = solve(K, tau)
            S = core.summary(K, v, tau)
            W = S["W"]
            a = 1 - tau / W
            cp = (1 / h) * (1 - (tau / W) / (a * h + tau / W))
            closed_plus = W * ((h - 1) * a * a + 1)
            closed_minus = W * (1 + cp * cp * (n - h))
            fp, _ = f_of(K, v, tau, 1)
            pred = np.where(np.arange(n) % h == 0, a, 0.0)
            pred[0] = 1.0
            emit(check="prop1", h=h, n=n, tau=tau, solver=how, residual=res,
                 theta_plus_lp=lp[0], theta_minus_lp=lp[1],
                 normsq_plus=S["norm_A_plus"] ** 2, closed_plus=closed_plus,
                 normsq_minus=S["norm_A_minus"] ** 2, closed_minus=closed_minus,
                 rel_err_plus=abs(S["norm_A_plus"] ** 2 / closed_plus - 1),
                 rel_err_minus=abs(S["norm_A_minus"] ** 2 / closed_minus - 1),
                 f_plus_max_dev=float(np.max(np.abs(fp - pred))),
                 minus_bound_ok=bool(S["norm_A_minus"] ** 2 <= W * (1 + n / h ** 2) + 1e-9))


def balanced_sign(h):
    n = 4 * h * h
    s = -np.ones(n, dtype=np.int8)
    s[1::2] = 1
    s[::4 * h] = 1
    s[0] = 0
    return s


def prop2():
    for h in (2, 3, 5, 10, 14, 20, 100, 300):
        n = 4 * h * h
        s = balanced_sign(h)
        lp = (core.theta_lp(s, 1), core.theta_lp(s, -1)) if n <= 1600 else (None, None)
        K = core.Kernel(s)
        for tau in TAUS:
            v, res, how = solve(K, tau)
            S = core.summary(K, v, tau)
            W = S["W"]
            fp, _ = f_of(K, v, tau, 1)
            mass_H1 = float(fp[::4 * h].sum())
            emit(check="prop2", h=h, n=n, tau=tau, solver=how, residual=res,
                 count_plus=int((s == 1).sum()), theta_plus_lp=lp[0], theta_minus_lp=lp[1],
                 fhat_plus_0=S["fhat_plus_0"], lemmaB_lower=2 * h / W,
                 lemmaB_ok=bool(S["fhat_plus_0"] >= 2 * h / W - 1e-9),
                 mass_H1=mass_H1, eq21_ok=bool(S["fhat_plus_0"] <= 2 * mass_H1 + 1e-9 and mass_H1 <= h + 1e-9),
                 normsq_plus=S["norm_A_plus"] ** 2, bound=h / W,
                 ratio=S["norm_A_plus"] ** 2 * W / h, bound_ok=bool(S["norm_A_plus"] ** 2 >= h / W - 1e-9),
                 norm_minus=S["norm_A_minus"])
        # the sign-flipped array: sigma = - of -s
        Kf = core.Kernel(-s)
        v, res, how = solve(Kf, 0.05)
        S = core.summary(Kf, v, 0.05)
        emit(check="prop2_flip", h=h, n=n, tau=0.05, normsq_minus=S["norm_A_minus"] ** 2,
             bound=h / S["W"], bound_ok=bool(S["norm_A_minus"] ** 2 >= h / S["W"] - 1e-9),
             theta_minus_lp=(core.theta_lp(-s, -1) if n <= 1600 else None))


class LexKernel:
    """K on Z/n1 x Z/2, s(x, y) = s1(x) for x != 0, s(0, 1) = -1, by a 2-D FFT.
    Frequency vectors are stored flat as [(k, +) for k] + [(k, -) for k]; index 0 is the mark."""

    def __init__(self, s1):
        self.n1 = len(s1)
        self.n = 2 * self.n1
        s = np.stack([s1.astype(float), s1.astype(float)], axis=1)
        s[0, 1] = -1.0
        self.s = s

    def __call__(self, x):
        X = x.reshape(2, self.n1).T                      # (k, eps)
        f = np.fft.ifft2(X)
        return np.fft.fft2(self.s * f).real.T.reshape(-1)


def group_theta_lp(svals, chars, sigma):
    """theta_sigma on an arbitrary finite abelian group given the real parts of its characters:
    chars[k, g] = Re k(g).  Element 0 is the identity."""
    idx = [g for g in range(len(svals)) if svals[g] == sigma]
    if not idx:
        return 1.0
    C = chars[:, idx]
    res = linprog(-np.ones(len(idx)), A_ub=-C, b_ub=np.ones(C.shape[0]), bounds=(0, None), method="highs")
    assert res.success
    return 1.0 + float(res.x.sum())


def prop3():
    for r in (7, 11, 13, 41, 43, 97):
        s1 = core.sign_square(r)
        n1 = len(s1)
        n = 2 * n1
        # exact archive values at the square itself, by LP where small
        if n1 <= 1000:
            emit(check="square_theta_lp", r=r, n=n1, theta_plus_lp=core.theta_lp(s1, 1),
                 theta_minus_lp=core.theta_lp(s1, -1), expect_plus=r - 1, expect_minus=(r + 1) / 2)
        s2 = -np.ones(n, dtype=np.int8)
        s2[::2] = s1
        lp2 = (core.theta_lp(s2, 1), core.theta_lp(s2, -1)) if n <= 1700 else (None, None)
        lpl = (None, None)
        if n <= 400:
            # lex group Z/n1 x Z/2, elements g = x + n1*y
            x = np.arange(n1)
            sv = np.concatenate([s1, s1]).astype(int)
            sv[n1] = -1
            base = np.cos(2 * np.pi * np.outer(x, x) / n1)
            chars = np.block([[base, base], [base, -base]])
            lpl = (group_theta_lp(sv, chars, 1), group_theta_lp(sv, chars, -1))
        Ksq = core.Kernel(s1)
        K2 = core.Kernel(s2)
        KL = LexKernel(s1)
        for tau in (0.2, 0.05, 0.01, 0.002):
            v, res, _ = solve(K2, tau)
            S2 = core.summary(K2, v, tau)
            tau1 = tau / (1 + tau / (2 * n1))
            vs, _, _ = solve(Ksq, tau1)
            Ss = core.summary(Ksq, vs, tau1)
            sumf_two = S2["norm_A_plus"] ** 2 / S2["W"]
            sumf_sq = Ss["norm_A_plus"] ** 2 / Ss["W"]
            vl, resl, _ = solve(KL, tau)
            SL = core.summary(KL, vl, tau)
            vh, _, _ = solve(Ksq, tau / 2)
            Sh = core.summary(Ksq, vh, tau / 2)
            sumf_lex = SL["norm_A_plus"] ** 2 / SL["W"]
            sumf_half = Sh["norm_A_plus"] ** 2 / Sh["W"]
            emit(check="prop3", r=r, n=n, tau=tau,
                 twocopies_theta_lp=lp2, lex_theta_lp=lpl, expect=(r - 1, r + 1),
                 twocopies_sum_f_sq=sumf_two, square_sum_f_sq_tau1=sumf_sq,
                 twocopies_rel_err=abs(sumf_two / sumf_sq - 1),
                 lex_sum_f_sq=sumf_lex, half_formula=0.5 * (sumf_half + 1),
                 lex_rel_err=abs(sumf_lex / (0.5 * (sumf_half + 1)) - 1),
                 lex_sector_err=SL["sector_err"], lex_residual=resl,
                 twocopies_norm_plus=S2["norm_A_plus"], twocopies_norm_minus=S2["norm_A_minus"],
                 lex_norm_plus=SL["norm_A_plus"], lex_norm_minus=SL["norm_A_minus"])


def lemmas():
    """Lemma B bracket, Lemma C, Lemma D identity (1.2) and bound (1.3) at squares; N^2 masses."""
    for r in (13, 29, 41, 43, 97, 103):
        s = core.sign_square(r)
        n = len(s)
        K = core.Kernel(s)
        idxB = np.arange(0, n, (r + 1) // 2)             # B = F_r^x, order r-1
        idxN = np.arange(0, n, r - 1)                    # N^2, order (r+1)/2
        assert np.all(s[idxB[1:]] == 1)
        sgnN = int(s[idxN[1]]) if len(idxN) > 1 else 0
        assert np.all(s[idxN[1:]] == sgnN)
        for tau in (0.2, 0.05, 0.01, 0.002):
            v, res, how = solve(K, tau)
            S = core.summary(K, v, tau)
            W = S["W"]
            row = dict(check="lemmas", r=r, r_mod_4=r % 4, n=n, tau=tau, residual=res, solver=how,
                       norm_plus=S["norm_A_plus"], norm_minus=S["norm_A_minus"],
                       fhat_plus_0=S["fhat_plus_0"], fhat_minus_0=S["fhat_minus_0"],
                       product_times_W_over_n=S["fhat_plus_0"] * S["fhat_minus_0"] * W / n,
                       eta=S["fhat_plus_0"] - (r - 1) / W, eps=(r + 1) / 2 - S["fhat_minus_0"],
                       N2_sign=sgnN, expect_N2_sign=(-1 if r % 4 == 1 else 1))
            for name, sigma, idx in (("B", 1, idxB), ("N2", sgnN, idxN)):
                f, _ = f_of(K, v, tau, sigma)
                fhat = np.fft.fft(f).real
                Hn = len(idx)
                perp = np.arange(0, n, Hn)               # characters trivial on H
                lhs = Hn * (1 / fhat[0] + (tau / n) * np.sum(1 / fhat[perp[1:]]))
                mass = float(f[idx].sum())
                bound = (Hn / n) * fhat[0] + tau * (1 - Hn / n) ** 2 / (W - Hn / fhat[0])
                row[f"{name}_eq12_err"] = abs(lhs - W)
                row[f"{name}_mass"] = mass
                row[f"{name}_eq13_bound"] = float(bound)
                row[f"{name}_eq13_ok"] = bool(mass >= bound - 1e-9)
                row[f"{name}_lemmaC_ok"] = bool(float(np.sum(f * f)) >= mass ** 2 / Hn - 1e-9)
                row[f"{name}_lemmaC_err"] = abs(float(np.sum(f * f)) * W -
                                               (S["norm_A_plus"] if sigma == 1 else S["norm_A_minus"]) ** 2)
            # heuristic formula of report A, section 5.1
            ans = W * ((r - 2) * ((1 - tau) / (1 + tau)) ** 2 + 1 + (2 * tau / (1 + tau)) ** 2)
            row["ansatz_norm_plus"] = sqrt(ans)
            row["ansatz_rel_err"] = abs(sqrt(ans) / S["norm_A_plus"] - 1)
            emit(**row)


def nsq():
    """N^2 minus 1 lies in D_- iff r = 1 mod 4 (report A, section 5.3), all odd primes r < 160."""
    bad = []
    rows = []
    for r in range(3, 160, 2):
        if not core.is_prime(r):
            continue
        s = core.sign_square(r)
        n = len(s)
        idxN = np.arange(r - 1, n, r - 1)
        idxB = np.arange((r + 1) // 2, n, (r + 1) // 2)
        vals = set(int(x) for x in s[idxN])
        okN = (len(idxN) == 0) or vals == {-1 if r % 4 == 1 else 1}
        okB = np.all(s[idxB] == 1)
        rows.append(r)
        if not (okN and okB):
            bad.append(r)
    emit(check="nsq", primes_tested=rows, failures=bad)


def random_even(n, rng):
    """uniform even sign array with n/2 - 1 plus signs (auditor's own sampling)."""
    assert n % 2 == 0
    pairs = n // 2 - 1
    mid = -1 if pairs % 2 == 0 else 1
    plus_pairs = (n // 2 - 1 - (1 if mid == 1 else 0)) // 2
    half = -np.ones(pairs, dtype=np.int8)
    half[rng.permutation(pairs)[:plus_pairs]] = 1
    s = np.zeros(n, dtype=np.int8)
    s[1:n // 2] = half
    s[n // 2] = mid
    s[n // 2 + 1:] = half[::-1]
    return s


def planted():
    """random array with a planted subgroup clique of order h = c sqrt(n); c fixed, h growing."""
    depths = {8, 32, 128, 512}
    for c_target in (1.3, 1.1, 1.05, 1.0, 0.9):
        for h in (50, 100, 200, 400, 800):
            m = int(round(h / c_target ** 2))
            if (h * m) % 2:
                m += 1
            n = h * m
            for seed in (11, 12):
                rng = np.random.default_rng(1000 * seed + h)
                s = random_even(n, rng)
                s[::m] = 1
                s[0] = 0
                K = core.Kernel(s)
                for tau in (0.05,):
                    v, res, how = solve(K, tau)
                    S = core.summary(K, v, tau)
                    W = S["W"]
                    f, _ = f_of(K, v, tau, 1)
                    av = core.averaged(K, tau, depths)
                    emit(check="planted", c_target=c_target, c=sqrt(h / m), h=h, m=m, n=n, seed=seed, tau=tau,
                         residual=res, solver=how,
                         theta_plus_over_sqrt_n_bracket=[S["fhat_plus_0"] / sqrt(n), W * S["fhat_plus_0"] / sqrt(n)],
                         norm_plus=S["norm_A_plus"], norm_minus=S["norm_A_minus"],
                         mass_on_subgroup=float(f[::m].sum()),
                         z_T_0={T: av[T]["z_T_0"] for T in sorted(av)},
                         sqrt_n_z_T_0={T: sqrt(n) * av[T]["z_T_0"] for T in sorted(av)},
                         Hbar_T={T: av[T]["Hbar_T"] for T in sorted(av)},
                         Hbar_T_bulk={T: av[T]["Hbar_T_bulk"] for T in sorted(av)})


def marks():
    """Fixed-depth marked coordinates z_{T,0} and Hbar_T (tau = 0.05) of the four exact families."""
    def run(name, K, n):
        av = core.averaged(K, 0.05, {2, 8, 32})
        emit(check="model_marks", model=name, n=n, tau=0.05,
             z_T_0={T: av[T]["z_T_0"] for T in sorted(av)}, Hbar_T={T: av[T]["Hbar_T"] for T in sorted(av)})
    for h in (30, 100, 300, 1000):
        n = h * h
        s = -np.ones(n, dtype=np.int8)
        s[::h] = 1
        s[0] = 0
        run(f"cliques:{h}", core.Kernel(s), n)
    for h in (30, 100, 300, 1000):
        s = balanced_sign(h)
        run(f"balanced:{h}", core.Kernel(s), len(s))
    for r in (41, 97, 229, 701):
        s1 = core.sign_square(r)
        n = 2 * len(s1)
        s2 = -np.ones(n, dtype=np.int8)
        s2[::2] = s1
        run(f"twocopies:{r}", core.Kernel(s2), n)
        if r <= 389:
            run(f"lex:{r}", LexKernel(s1), n)


if __name__ == "__main__":
    table = {"prop1": prop1, "prop2": prop2, "prop3": prop3, "lemmas": lemmas, "nsq": nsq, "planted": planted,
             "marks": marks}
    for name in sys.argv[1:]:
        table[name]()
