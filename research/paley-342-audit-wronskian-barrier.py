"""R342 line A2 audit: independent checks of the barrier (Theorem B) of
research/claude-weighted-wronskian-342.md.

Auditor script (Claude Opus subagent, agent audit, not a certification).

Parts (each prints JSON lines; the last line is a summary):

 eig      exact check (Fractions, squared comparisons) of claim (E) at the three
          certified points, and the eigenvector ratio theta (binary64 display).
 psi      Psi evaluated in EXACT rational arithmetic directly from the group
          description of section 4.4 in the ORIGINAL variables
          (yA, yB, lamA, lamB, t, nu), on a rational grid; plus binary64 random
          sampling and local refinement.  This is independent of the worker's
          phi-reformulation.  Finite sampling only: it cannot certify (S).
 sound    soundness spot-check of the worker's bound: for random rational
          points, the worker's psi_upper on the degenerate box at
          (phi, lamA, lamB, t) must be >= the exact Psi at that point.
 mutate   the worker's certify() must FAIL when asked for more slack than
          exists (mu0 = 1/25 > sampled slack) and at a point where (S) is false;
          run with a reduced cell limit.  Shows the certificate is not vacuous.
 b2       mean-field compatibility of the barrier pattern with the
          conclusions of line B2 (binary64 grid): the block-mean matrix on any
          subset with a sqrt(p) points of A and b sqrt(p) of B.
 sim      finite random pattern Sigma (block probabilities as in Theorem B) at
          s = 61, 101: exact integer evaluation of W (Paley form) and W^s
          on structured and random (X, Y, signs, nu), every admissible R0.
          Finite evidence about the asymptotic statement only.

Usage: .venv/bin/python -B research/paley-342-audit-wronskian-barrier.py
"""
import importlib.util
import json
import math
import random
import sys
from fractions import Fraction as F

import numpy as np

POINTS = {
    "main": (F(1), F(1), F(877, 10000), F(2063, 5000), F(3101, 10000), F(1, 50), F(999, 1000)),
    "second": (F(1), F(1), F(207, 500), F(91, 1000), F(39, 125), F(1, 40), F(99, 100)),
    "third": (F(6, 5), F(6, 5), F(431, 1000), F(153, 1000), F(131, 200), F(1, 40), F(499, 500)),
}


def out(row):
    print(json.dumps(row, sort_keys=True), flush=True)


# ---------------------------------------------------------------- eig
def eig_part():
    ok = True
    for name, (al, be, eA, eB, eAB, mu0, lt) in POINTS.items():
        mAA, mBB, mAB = 1 - 2 * eA, 1 - 2 * eB, 1 - 2 * eAB
        a, b, c2 = al * mAA, be * mBB, al * be * mAB * mAB
        # eigenvalues (a+b)/2 +- sqrt(((a-b)/2)^2 + c2)
        h = (a + b) / 2
        disc = ((a - b) / 2) ** 2 + c2
        # lambda_max >= lt  <=>  sqrt(disc) >= lt - h ; lt > h here
        top_ok = (lt - h) <= 0 or (lt - h) ** 2 <= disc
        # lambda_max < 1 <=> sqrt(disc) < 1 - h (1 - h > 0)
        below1 = (1 - h) > 0 and disc < (1 - h) ** 2
        # lambda_min > -1 <=> sqrt(disc) < 1 + h
        above_m1 = (1 + h) > 0 and disc < (1 + h) ** 2
        lmax = float(h) + math.sqrt(float(disc))
        lmin = float(h) - math.sqrt(float(disc))
        c = math.copysign(math.sqrt(float(c2)), float(mAB))  # off-diagonal keeps the sign of muAB
        theta_vec = (lmax - float(a)) / c  # (u, v) = (c, lmax - a): v/u in the normalized basis
        # f = 1_A + theta 1_B with |A| = alpha s, |B| = beta s: normalized vector (sqrt(alpha), theta sqrt(beta))
        theta = theta_vec * math.sqrt(float(al)) / math.sqrt(float(be))
        r = {"part": "eig", "point": name, "lambda_max": lmax, "lambda_min": lmin,
             "eta": 1 - max(abs(lmax), abs(lmin)), "theta": theta,
             "top_at_least_target": bool(top_ok), "inside_open_interval": bool(below1 and above_m1),
             "muAA": float(mAA), "muBB": float(mBB), "muAB": float(mAB)}
        # |A| = |B| at all three points: if |theta| > 1, exchange the names of A and B
        # (ratio 1/theta); if theta < 0, switch B (allowed in F_2; for Lemma 2L this uses
        # that the proof of (b) is invariant under switching the pattern).
        th = abs(theta)
        r["relabel_A_B"] = th > 1
        r["switch_needed"] = theta < 0
        r["theta_in_unit_interval_after_relabel"] = min(th, 1 / th)
        ok = ok and r["top_at_least_target"] and r["inside_open_interval"]
        out(r)
    return ok


# ---------------------------------------------------------------- psi (exact, original variables)
def g(t, z):
    u, v = t - z, 1 - t - z
    return u * v if (u > 0 and v > 0) else 0 * u


def psi_exact(P, yA, yB, lA, lB, t, nu):
    al, be, eA, eB, eAB = P
    mAA, mBB, mAB = 1 - 2 * eA, 1 - 2 * eB, 1 - 2 * eAB
    y = yA + yB
    if y == 0:
        return F(-1, 2) if isinstance(t, F) else -0.5
    SA = yA * (2 * lA - 1)
    SB = yB * (2 * lB - 1)
    MA = nu * (mAA * SA + mAB * SB) / y
    MB = nu * (mAB * SA + mBB * SB) / y
    tot = 0
    for (yX, lX, MX, aX) in ((yA, lA, MA, al), (yB, lB, MB, be)):
        tot += yX * lX * g(t, (1 - MX) / 2)
        tot += yX * (1 - lX) * g(t, (1 + MX) / 2)
        tot += (aX - yX) * g(t, (1 - abs(MX)) / 2)
    return (y / t) * tot - F(1, 2) if isinstance(t, F) else (y / t) * tot - 0.5


def psi_part():
    rows_ok = True
    for name, (al, be, eA, eB, eAB, mu0, lt) in POINTS.items():
        P = (al, be, eA, eB, eAB)
        best = None
        cnt = 0
        ys = [al * F(i, 10) for i in range(11)]
        yb = [be * F(i, 10) for i in range(11)]
        lams = [F(i, 4) for i in range(5)]
        ts = [F(i, 40) for i in range(1, 21)]
        for nu in (1, -1):
            for yA in ys:
                for yB in yb:
                    for lA in lams:
                        for lB in lams:
                            for t in ts:
                                v = psi_exact(P, yA, yB, lA, lB, t, nu)
                                cnt += 1
                                if best is None or v > best[0]:
                                    best = (v, yA, yB, lA, lB, t, nu)
        # binary64 random sampling plus coordinate refinement
        Pf = tuple(float(x) for x in P)
        rng = random.Random(342)
        fbest = None
        for _ in range(60000):
            x = (rng.random() * Pf[0], rng.random() * Pf[1], rng.random(), rng.random(),
                 1e-3 + rng.random() * (0.5 - 1e-3), rng.choice((1, -1)))
            v = psi_exact(Pf, *x)
            if fbest is None or v > fbest[0]:
                fbest = (v, x)
        v, x = fbest
        x = list(x)
        lo = [0, 0, 0, 0, 1e-3]
        hi = [Pf[0], Pf[1], 1, 1, 0.5]
        step = 0.05
        while step > 1e-7:
            improved = False
            for i in range(5):
                for sgn in (1, -1):
                    xn = list(x)
                    xn[i] = min(hi[i], max(lo[i], xn[i] + sgn * step))
                    vn = psi_exact(Pf, *xn)
                    if vn > v:
                        v, x, improved = vn, xn, True
            if not improved:
                step /= 2
        r = {"part": "psi", "point": name, "mu0": str(mu0), "grid_points": cnt,
             "grid_max_exact": float(best[0]),
             "grid_argmax": [str(z) for z in best[1:]],
             "grid_max_below_minus_mu0": bool(best[0] <= -mu0),
             "refined_max_binary64": v, "refined_argmax": [round(z, 5) if isinstance(z, float) else z for z in x],
             "refined_below_minus_mu0": bool(v <= -float(mu0))}
        rows_ok = rows_ok and r["grid_max_below_minus_mu0"] and r["refined_below_minus_mu0"]
        out(r)
    return rows_ok


# ---------------------------------------------------------------- worker module
def load_worker():
    path = "research/paley-342-wronskian-barrier-certificate.py"
    spec = importlib.util.spec_from_file_location("worker_cert", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def sound_part():
    W = load_worker()
    rng = random.Random(7342)
    ok = True
    worst_gap = None
    n = 0
    for name, (al, be, eA, eB, eAB, mu0, lt) in POINTS.items():
        Pw = (al, be, 1 - 2 * eA, 1 - 2 * eB, 1 - 2 * eAB)
        P = (al, be, eA, eB, eAB)
        for _ in range(4000):
            yA = al * F(rng.randint(0, 1000), 1000)
            yB = be * F(rng.randint(0, 1000), 1000)
            if yA + yB == 0:
                continue
            lA = F(rng.randint(0, 100), 100)
            lB = F(rng.randint(0, 100), 100)
            t = F(rng.randint(1, 500), 1000)
            nu = rng.choice((1, -1))
            phi = yA / (yA + yB)
            box = ((phi, phi), (lA, lA), (lB, lB), (t, t))
            ub = W.psi_upper(box, nu, Pw)
            v = psi_exact(P, yA, yB, lA, lB, t, nu)
            n += 1
            gap = ub - v
            if worst_gap is None or gap < worst_gap:
                worst_gap = gap
            if ub < v:
                ok = False
    out({"part": "sound", "checks": n, "min_upper_minus_exact": float(worst_gap), "ok": ok})
    return ok


def mutate_part():
    W = load_worker()
    res = []
    al, be, eA, eB, eAB, mu0, lt = POINTS["main"]
    Pw = (al, be, 1 - 2 * eA, 1 - 2 * eB, 1 - 2 * eAB)
    ok1, info1 = W.certify(Pw, F(1, 25), max_cells=150000)
    res.append({"case": "main point, mu0 = 1/25", "certified": ok1, "info": info1})
    # a point where (S) should fail: A a near-clique with few bad pairs, B balanced
    Pbad = (F(1), F(1), F(1, 2) - F(1, 2) * F(9, 10), F(41, 100), F(31, 100))
    Pbad_w = (Pbad[0], Pbad[1], 1 - 2 * Pbad[2], 1 - 2 * Pbad[3], 1 - 2 * Pbad[4])
    ok2, info2 = W.certify(Pbad_w, F(0), max_cells=150000)
    res.append({"case": "eA = 1/20 (strong near-clique), mu0 = 0", "certified": ok2, "info": info2})
    for r in res:
        out(dict(part="mutate", **r))
    return (not ok1) and (not ok2)


# ---------------------------------------------------------------- b2 compatibility (mean field)
def b2_part():
    al, be, eA, eB, eAB, mu0, lt = POINTS["main"]
    mAA, mBB, mAB = (float(1 - 2 * e) for e in (eA, eB, eAB))
    best_norm = (0, None)
    best_r1 = (0, None)
    best_r2 = (0, None)
    min_minority = (1, None)
    N = 401
    for i in range(N):
        a = i / (N - 1)
        for j in range(N):
            b = j / (N - 1)
            v = a + b
            if v == 0:
                continue
            Mx = np.array([[a * mAA, math.sqrt(a * b) * mAB], [math.sqrt(a * b) * mAB, b * mBB]])
            ev = np.linalg.eigvalsh(Mx)
            if v <= 1.03:
                nm = max(abs(ev))
                if nm > best_norm[0]:
                    best_norm = (nm, (a, b))
            if 0.99 <= v <= 1.03:
                r1 = abs(a * a * mAA + 2 * a * b * mAB + b * b * mBB) / v ** 2
                r2 = abs(sum(ev ** 3)) / v ** 3
                if r1 > best_r1[0]:
                    best_r1 = (r1, (a, b))
                if r2 > best_r2[0]:
                    best_r2 = (r2, (a, b))
            if v >= 0.99:
                bad = (a * a * float(eA) + 2 * a * b * float(eAB) + b * b * float(eB)) / v ** 2
                mino = min(bad, 1 - bad)
                if mino < min_minority[0]:
                    min_minority = (mino, (a, b))
    r = {"part": "b2", "max_block_norm_support_le_1.03": best_norm[0], "at": best_norm[1],
         "max_rho1_0.99_to_1.03": best_r1[0], "rho1_at": best_r1[1],
         "max_rho2_0.99_to_1.03": best_r2[0], "rho2_at": best_r2[1],
         "min_sign_proportion_support_ge_0.99": min_minority[0], "minority_at": min_minority[1],
         "ok": best_norm[0] < 0.995 and best_r1[0] < 0.88 and best_r2[0] < 0.88 and min_minority[0] > 0.06}
    out(r)
    return r["ok"]


# ---------------------------------------------------------------- finite simulation
def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def sim_part():
    al, be, eA, eB, eAB, mu0, lt = POINTS["main"]
    mu = {("A", "A"): float(1 - 2 * eA), ("B", "B"): float(1 - 2 * eB),
          ("A", "B"): float(1 - 2 * eAB), ("B", "A"): float(1 - 2 * eAB)}
    rows = []
    allok = True
    for s in (61, 101, 151):
        p = s * s + 1
        while not (is_prime(p) and p % 4 == 1):
            p += 1
        d = (p - 1) // 2
        s_floor = int(math.isqrt(p))
        m = 2 * s_floor
        blocks = ["A"] * s_floor + ["B"] * s_floor
        rng = np.random.default_rng(342 + s)
        Sig = np.zeros((m, m), dtype=np.int64)
        for x in range(m):
            for y in range(x + 1, m):
                q = (1 + mu[(blocks[x], blocks[y])]) / 2
                v = 1 if rng.random() < q else -1
                Sig[x, y] = Sig[y, x] = v
        norm = float(max(abs(np.linalg.eigvalsh(Sig.astype(float)))))
        theta = 0.4605
        f = np.array([1.0] * s_floor + [theta] * s_floor)
        rq = float(f @ Sig @ f / (f @ f)) / math.sqrt(p)

        ratio = [0.0]

        def check(Xmask, Ymask, sg, nu):
            """min over admissible R0 of rhs - lhs, for W (Paley form, needs sg = 1) and W^s."""
            Y = np.nonzero(Ymask)[0]
            n = len(Y)
            if n < 2:
                return None
            # bad count for y != x: entries with Sig = 0 (diagonal) are neither
            bad = ((nu * np.outer(sg, sg[Y]) * Sig[:, Y]) == -1).sum(axis=1)
            X = np.nonzero(Xmask)[0]
            tau = (~Ymask[X]).astype(np.int64)
            dl = bad[X]
            worst = None
            for R0 in range(1, n + 1):
                r = np.maximum(0, R0 - dl)
                # W^s: kappa = n - 1 - R0 >= 0, rho = R0 - 1 <= d - 1, d + kappa <= p - 1
                kap = n - 1 - R0
                if kap >= 0 and R0 - 1 <= d - 1 and d + kap <= p - 1:
                    lhs = int((r * np.maximum(0, kap + tau - R0 + r)).sum())
                    rhs = R0 * (d + kap - (R0 - 1))
                    sl = rhs - lhs
                    worst = sl if worst is None else min(worst, sl)
                    ratio[0] = max(ratio[0], lhs / rhs)
                if np.all(sg == sg[0]):  # W, Paley form; nu = -1 via a nonresidue dilation
                    kap = n - R0
                    if R0 - 1 <= d and d + kap <= p - 1:
                        lhs = int((r * np.maximum(0, kap + tau - R0 + r)).sum())
                        rhs = R0 * (d - (R0 - 1))
                        sl = rhs - lhs
                        worst = sl if worst is None else min(worst, sl)
                        ratio[0] = max(ratio[0], lhs / rhs)
            return worst

        allmask = np.ones(m, dtype=bool)
        Amask = np.array([b == "A" for b in blocks])
        Bmask = ~Amask
        ones = np.ones(m, dtype=np.int64)
        swB = np.where(Amask, 1, -1)
        cases = []
        for nm, X, Y, sg in (("S,S,+", allmask, allmask, ones), ("S,S,B switched", allmask, allmask, swB),
                             ("S,A,+", allmask, Amask, ones), ("S,B,+", allmask, Bmask, ones),
                             ("A,A,+", Amask, Amask, ones), ("B,B,+", Bmask, Bmask, ones)):
            for nu in (1, -1):
                cases.append((nm, nu, check(X, Y, sg, nu)))
        # random Y and random sign functions, X = S
        rr = random.Random(s)
        min_rand = None
        for _ in range(400):
            Ym = np.array([rr.random() < rr.choice((0.3, 0.6, 0.9)) for _ in range(m)])
            sg = np.array([rr.choice((1, -1)) if rr.random() < 0.3 else 1 for _ in range(m)])
            nu = rr.choice((1, -1))
            w = check(allmask, Ym, sg, nu)
            if w is not None:
                min_rand = w if min_rand is None else min(min_rand, w)
        worst_struct = min(c[2] for c in cases if c[2] is not None)
        r = {"part": "sim", "s": s, "p": p, "m": m, "norm_over_sqrtp": norm / math.sqrt(p),
             "two_level_rq": rq, "structured": [[c[0], c[1], c[2]] for c in cases],
             "min_slack_structured": worst_struct, "max_lhs_over_rhs": ratio[0], "min_slack_random": min_rand,
             "all_inequalities_hold": bool(worst_struct >= 0 and (min_rand is None or min_rand >= 0)),
             "norm_le_sqrtp": norm <= math.sqrt(p)}
        rows.append(r)
        out(r)
    return rows


def main():
    parts = sys.argv[1:] or ["eig", "psi", "sound", "mutate", "b2", "sim"]
    summary = {}
    if "eig" in parts:
        summary["eig_ok"] = eig_part()
    if "psi" in parts:
        summary["psi_sample_ok"] = psi_part()
    if "sound" in parts:
        summary["sound_ok"] = sound_part()
    if "mutate" in parts:
        summary["mutate_fails_as_expected"] = mutate_part()
    if "b2" in parts:
        summary["b2_mean_field_compatible"] = b2_part()
    if "sim" in parts:
        rows = sim_part()
        summary["sim_all_hold"] = [r["all_inequalities_hold"] for r in rows]
        summary["sim_norm_le_sqrtp"] = [r["norm_le_sqrtp"] for r in rows]
    out(dict(part="summary", **summary))


if __name__ == "__main__":
    main()
