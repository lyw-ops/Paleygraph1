#!/usr/bin/env python3
"""R336 finite checks for research/claude-k1-limit-energy-336.md.

Binary64 diagnostics only.  Nothing here proves an asymptotic statement.

Replay (about seven minutes on the authoring machine, peak memory about 2 GB):
  .venv/bin/python -B research/paley-336-k1-limit-energy-check.py \
      | cmp - research/paley-336-k1-limit-energy-check.jsonl

Objects.  q = p^k = 1 mod 4 (p an odd prime; k = 1, k = 2 and odd k >= 3 are
used), Q the nonzero squares of F_q, n = (q-1)/2, s(a) = chi(1-a) on Q,
K = F diag(s) F^{-1} on real even vectors indexed by Z_n (the characters of
the cyclic group Q).  Orientation sigma = +1 uses K, sigma = -1 uses -K.

Cold orbit (zero floor, root weight one):
  z_0 = 0, phi(z)(0) = sqrt(z(0)^2 + 4), phi(z)(k) = |z(k)| for k != 0,
  z_{t+1} = (z_t + sigma K phi(z_t)) / 2, delta_t = z_{t+1} - z_t,
  g_t = sum(phi_t)/(2 sqrt n), a_t = z_t(0), exp(gamma_t) = (phi_t(0)+a_t)/2,
  E_N = 2 sum_{t<N} (1 - g_t^2) = ||z_N||^2 + sum_{t<N} ||delta_t||^2.

Record kinds written to stdout (one JSON object per line):
  orbit     : one field, one orientation; E_N, ||z_N||^2, g_N, the root and
              the bulk sup norm max_{k!=0} sqrt(n)|z_N(k)| at checkpoints;
              the step norm ||delta_N|| and the root and squared bulk norm
              of the minus row A_{-,N}/g_N (Theorem F4 of the report).
              At prime squares also the subfield frequencies (multiples of
              r-1): their l2 mass, their mean and the exact prediction of
              that mean (Lemma 1.1), and the sup norm off these frequencies.
  mirror    : bitwise comparison of the two orientations (Remark 1.1 of R335).
  group     : statistics over several primes of one size at depth 64.
  fit       : weighted least squares a + b q^(-1/2) through the group means.
  regime    : first checkpoint at which a field leaves the prime reference.
  frame     : residuals of the identities and inequalities of Section 2.
  toy       : the abstract mode-pairing model of Section 4.2 (no field).
  constants : 4 sqrt 2, the Gaussian closure value, the lower bound of 2.7.
"""
import json
import math
import sys

import numpy as np
import scipy.fft as sf
from scipy.special import erf

CHECK = (1, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384,
         512, 768, 1024)

# (p, k, depth, sigma)
DEEP = (
    (10141, 1, 1024, 1), (100801, 1, 1024, 1), (1008001, 1, 1024, 1),
    (1008001, 1, 1024, -1), (4042501, 1, 512, 1), (10001881, 1, 512, 1),
    (127, 2, 1024, 1), (337, 2, 1024, 1), (1249, 2, 1024, 1),
    (1249, 2, 1024, -1), (1999, 2, 512, 1), (3163, 2, 512, 1),
    (5, 7, 1024, 1), (13, 5, 256, 1), (101, 3, 256, 1), (5, 9, 128, 1),
)
REFERENCE = (10001881, 1, 1)

# Primes p = 1 mod 4 with (p-1)/2 13-smooth (fast transforms), the first ones
# above each target; plus two primes without that property.
GROUPS = (
    (10 ** 4, (10141, 10193, 10369, 10501, 10753, 10781, 11617, 11701, 12097,
               12101, 12289, 12601, 12637, 13001, 13313, 13441)),
    (10 ** 5, (100673, 100801, 101089, 101377, 101641, 101921, 102061, 103681,
               105601, 106921, 108109, 108161, 109201, 110881, 112501, 114661,
               114689, 115201, 115249, 117937, 118273, 118801, 119809, 120121)),
    (10 ** 6, (1006237, 1006721, 1008001, 1008421, 1010881, 1016401, 1022113,
               1022209, 1029001, 1029601, 1032193, 1037233, 1038337, 1041041,
               1053697, 1064801, 1067221, 1075201, 1075649, 1078001, 1088641,
               1102249, 1103873, 1108801)),
    (4 * 10 ** 6, (4036033, 4042501, 4082401, 4095001, 4106701, 4150301,
                   4152721, 4158001, 4181761, 4218241, 4233601, 4234033)),
    (10 ** 7, (10001881, 10053473, 10062361, 10063873, 10103941, 10108801,
               10123777, 10125001)),
    (4 * 10 ** 7, (40080041, 40213889, 40245661)),
)
NONSMOOTH = (1000033, 4000037)
GROUP_DEPTH = 64
GROUP_N = (8, 16, 32, 64)
GROUP_SUP_N = (1, 2, 3, 4, 6, 8, 16, 32, 64)

FRAME_FIELDS = ((1009, 1), (10141, 1), (31, 2), (127, 2))
FRAME_DEPTH = 512


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    i = 3
    while i * i <= m:
        if m % i == 0:
            return False
        i += 2
    return True


def prime_factors(m):
    out = []
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1
    if m > 1:
        out.append(m)
    return out


def field_signs(p, k):
    """s_j = chi(1 - h^j), h = g^2, j in Z_n, for F_q with q = p^k.

    F_q = F_p[x]/(x^k - red(x)).  The pair (red, g) is accepted only if
    g^(q-1) = 1 and g^((q-1)/l) != 1 for every prime l | q-1; a unit of that
    order exists only when the quotient ring is a field, so the test also
    certifies irreducibility.  Elements are coded in base p.
    For k = 2 also returns the indicator on Q of the subfield F_p^*.
    """
    q = p ** k
    assert is_prime(p) and q % 4 == 1
    fac = prime_factors(q - 1)

    def mul1(a, b, red):
        prod = [0] * (2 * k - 1)
        for i in range(k):
            if a[i]:
                for j in range(k):
                    prod[i + j] = (prod[i + j] + a[i] * b[j]) % p
        for d in range(2 * k - 2, k - 1, -1):
            c = prod[d]
            if c:
                prod[d] = 0
                for j in range(k):
                    prod[d - k + j] = (prod[d - k + j] + c * red[j]) % p
        return tuple(prod[:k])

    def power(a, e, red):
        r = tuple([1] + [0] * (k - 1))
        while e:
            if e & 1:
                r = mul1(r, a, red)
            a = mul1(a, a, red)
            e >>= 1
        return r

    one = tuple([1] + [0] * (k - 1))
    found = None
    if k == 1:
        red = (0,)
        for c in range(2, p):
            if all(pow(c, (p - 1) // f, p) != 1 for f in fac):
                found = (red, (c,))
                break
    else:
        width = min(k, 3)
        for code in range(1, p ** width):
            red = [0] * k
            cc = code
            for i in range(width):
                red[i] = cc % p
                cc //= p
            red = tuple(red)
            if red[0] == 0:
                continue
            for gcode in range(p, p * p + p):
                g = [0] * k
                g[0] = gcode % p
                g[1] = (gcode // p) % p
                if k > 2:
                    g[2] = (gcode // (p * p)) % p
                g = tuple(g)
                if power(g, q - 1, red) != one:
                    break
                if all(power(g, (q - 1) // f, red) != one for f in fac):
                    found = (red, g)
                    break
            if found:
                break
    assert found is not None
    red, g = found

    def vmul(arr, b):
        m = arr.shape[1]
        prod = np.zeros((2 * k - 1, m), dtype=np.int64)
        for j in range(k):
            if b[j]:
                prod[j:j + k] += arr * b[j]
        prod %= p
        for d in range(2 * k - 2, k - 1, -1):
            c = prod[d]
            for j in range(k):
                if red[j]:
                    prod[d - k + j] = (prod[d - k + j] + c * red[j]) % p
        return prod[:k]

    powers = np.zeros((k, 1), dtype=np.int64)
    powers[0, 0] = 1
    step = g
    while powers.shape[1] < q - 1:
        powers = np.concatenate([powers, vmul(powers, step)], axis=1)
        step = mul1(step, step, red)
    powers = powers[:, :q - 1]
    last = tuple(int(v) for v in powers[:, -1])
    assert mul1(last, g, red) == one
    weights = np.array([p ** i for i in range(k)], dtype=np.int64)[:, None]
    code = (powers * weights).sum(axis=0)
    log = np.zeros(q, dtype=np.int64)
    log[code] = np.arange(q - 1)
    h = powers[:, 0:q - 1:2]
    y = (-h) % p
    y[0] = (1 - h[0]) % p
    ycode = (y * weights).sum(axis=0)
    s = np.where(log[ycode] % 2 == 0, 1.0, -1.0)
    s[0] = 0.0
    sub = None
    if k == 2:
        sub = (h[1] == 0)
        assert int(sub.sum()) == p - 1
    return s, sub


class Field:
    def __init__(self, p, k):
        self.p = p
        self.k = k
        self.q = p ** k
        self.n = (self.q - 1) // 2
        self.s, self.sub = field_signs(p, k)
        n = self.n
        # s is even under j -> -j, so K is real symmetric and even vectors
        # can be handled with real transforms.
        assert np.array_equal(self.s[1:], self.s[1:][::-1])
        self.sh = self.s[:n // 2 + 1].copy()
        self.x = sf.irfft(self.sh + 0j, n) * math.sqrt(n)      # F s / sqrt n

    def K(self, v):
        """K v for a real even vector v."""
        return sf.irfft(self.sh * sf.rfft(v).real, self.n)

    def label(self):
        return "%d^%d" % (self.p, self.k) if self.k > 1 else "%d" % self.p


def phi_cold(z):
    out = np.abs(z)
    out[0] = math.sqrt(z[0] * z[0] + 4.0)
    return out


def fmt(v):
    return float("%.9e" % v)


def emit(rec):
    sys.stdout.write(json.dumps(rec, sort_keys=True) + "\n")
    sys.stdout.flush()


def run_orbit(fld, depth, sigma, checkpoints, want_sub=True):
    """Returns {N: dict} at the checkpoints N <= depth."""
    n = fld.n
    rn = math.sqrt(n)
    rq = math.sqrt(fld.q)
    z = np.zeros(n)
    subfreq = None
    if want_sub and fld.sub is not None:
        subfreq = np.arange(fld.p - 1, n, fld.p - 1)
        off = np.ones(n, dtype=bool)
        off[subfreq] = False
        off[0] = False
        size_s = len(subfreq) + 1                 # with the root
    out = {}
    e_cum = 0.0
    d_cum = 0.0
    pred = 0.0
    min_sub = float("inf")
    marks = set(c for c in checkpoints if c <= depth)
    for t in range(depth + 1):
        ph = phi_cold(z)
        g = float(ph.sum()) / (2.0 * rn)
        if subfreq is not None and t > 0:
            min_sub = min(min_sub, float((sigma * z[subfreq]).min()))
        znew = 0.5 * (z + sigma * fld.K(ph))
        d = znew - z
        dd = float(d @ d)
        if t in marks:
            ab = np.abs(z)
            ab[0] = 0.0
            z2 = float(z @ z)
            # the pair A_+- = (phi +- z)/2 at time t: its cone defects are at
            # most ||delta_t||; minus row A_-/g has root exp(-sigma gamma)/g
            # and squared bulk norm ||A_-||^2/g^2 - 1 (orbit of sigma K).
            am = (ph - sigma * z) / 2.0
            rec = {
                "N": t, "E": fmt(e_cum), "z2": fmt(z2),
                "dsum": fmt(d_cum), "g": fmt(g), "deficit": fmt(1.0 - g * g),
                "a_sqrt_q": fmt(z[0] * rq), "sup_bulk": fmt(rn * ab.max()),
                "delta_norm": fmt(math.sqrt(dd)),
                "row_minus_root": fmt(am[0] / g),
                "row_minus_bulk_norm_sq": fmt(float(am @ am) / (g * g) - 1.0),
            }
            if subfreq is not None:
                zs = z[subfreq]
                rec["sub_l2"] = fmt(float(zs @ zs))
                rec["sub_mean"] = fmt(rn * sigma * float(zs.mean()))
                rec["sub_mean_pred"] = fmt(rn * pred / (size_s - 1))
                rec["sub_min_so_far"] = fmt(rn * min_sub)
                rec["sup_off_sub"] = fmt(rn * ab[off].max())
            out[t] = rec
        if t == depth:
            break
        if subfreq is not None:
            # exact identity (Lemma 1.1) for the orbit of sigma K, written
            # for the vector y = sigma z (the orbit of K):  sum over S\0 of
            # y_{t+1} = sum_{t' <= t} ( exp(gamma) - |S| g / sqrt n - y_{t'+1}(0) )
            # as long as y >= 0 on S\0 at the times t' <= t.
            eg = (ph[0] + sigma * z[0]) / 2.0
            pred += eg - size_s * g / rn - sigma * znew[0]
        d_cum += dd
        e_cum += 2.0 * (1.0 - g * g)
        z = znew
    return out


def deep_runs():
    ref = None
    store = {}
    for (p, k, depth, sigma) in DEEP:
        fld = Field(p, k)
        res = run_orbit(fld, depth, sigma, CHECK)
        store[(p, k, sigma)] = (fld.q, res)
        emit({"kind": "orbit", "field": fld.label(), "p": p, "k": k,
              "q": fld.q, "n": fld.n, "sigma": sigma, "depth": depth,
              "checkpoints": [res[c] for c in CHECK if c in res]})
        del fld
    # mirror: the two orientations must give identical E, z2, g
    for (p, k) in ((1008001, 1), (1249, 2)):
        qa, ra = store[(p, k, 1)]
        qb, rb = store[(p, k, -1)]
        same = all(ra[c][key] == rb[c][key] for c in ra
                   for key in ("E", "z2", "dsum", "g", "sup_bulk"))
        anti = all(ra[c]["a_sqrt_q"] == -rb[c]["a_sqrt_q"] for c in ra)
        emit({"kind": "mirror", "p": p, "k": k, "q": qa,
              "E_z2_g_sup_identical": bool(same), "root_negated": bool(anti)})
    # regime: first checkpoint where E_N differs from the reference prime
    ref = store[REFERENCE][1]
    for (p, k, depth, sigma) in DEEP:
        if sigma != 1 or (p, k, sigma) == REFERENCE:
            continue
        q, res = store[(p, k, sigma)]
        first = {}
        for tol in (0.02, 0.1, 1.0):
            hit = None
            for c in CHECK:
                if c in res and c in ref and abs(res[c]["E"] - ref[c]["E"]) > tol:
                    hit = c
                    break
            first[str(tol)] = hit
        last = max(c for c in CHECK if c in res and c in ref)
        emit({"kind": "regime", "p": p, "k": k, "q": q,
              "reference_q": store[REFERENCE][0],
              "first_checkpoint_E_differs_by_more_than": first,
              "last_common_checkpoint": last,
              "E_minus_reference_at_last": fmt(res[last]["E"] - ref[last]["E"]),
              "E_minus_reference_at_64": fmt(res[64]["E"] - ref[64]["E"])})


def group_runs():
    means = []
    for target, plist in GROUPS:
        rows = []
        for p in plist:
            fld = Field(p, 1)
            res = run_orbit(fld, GROUP_DEPTH, 1, CHECK, want_sub=False)
            rows.append([float(p)]
                        + [res[c]["E"] for c in GROUP_N]
                        + [res[c]["z2"] for c in GROUP_N]
                        + [res[c]["sup_bulk"] for c in GROUP_SUP_N]
                        + [res[c]["deficit"] for c in GROUP_N]
                        + [abs(res[c]["a_sqrt_q"]) for c in GROUP_N])
            del fld
        rows = np.array(rows)
        m = rows.mean(axis=0)
        sd = rows.std(axis=0, ddof=1)
        cnt = len(plist)
        a, b = 1, 1 + len(GROUP_N)
        c, d = b + len(GROUP_N), b + len(GROUP_N) + len(GROUP_SUP_N)
        e = d + len(GROUP_N)
        rec = {
            "kind": "group", "target": target, "count": cnt,
            "mean_q": fmt(m[0]), "mean_inv_sqrt_q": fmt(float(np.mean(rows[:, 0] ** -0.5))),
            "N": list(GROUP_N), "sup_N": list(GROUP_SUP_N),
            "E_mean": [fmt(v) for v in m[a:b]], "E_sd": [fmt(v) for v in sd[a:b]],
            "z2_mean": [fmt(v) for v in m[b:c]], "z2_sd": [fmt(v) for v in sd[b:c]],
            "sup_mean": [fmt(v) for v in m[c:d]],
            "sup_max": [fmt(v) for v in rows[:, c:d].max(axis=0)],
            "sup_min": [fmt(v) for v in rows[:, c:d].min(axis=0)],
            "deficit_mean": [fmt(v) for v in m[d:e]],
            "deficit_sd": [fmt(v) for v in sd[d:e]],
            "abs_a_sqrt_q_max": [fmt(v) for v in rows[:, e:].max(axis=0)],
        }
        emit(rec)
        means.append((rec["mean_inv_sqrt_q"], cnt, m, sd, (a, b, c)))
    # weighted least squares a + b * q^(-1/2) at depth 64, groups from 10^5 on
    for name, pos in (("E_64", 0), ("z2_64", 1)):
        xs, ys, ws = [], [], []
        for (u, cnt, m, sd, (a, b, c)) in means[1:]:
            idx = (a if pos == 0 else b) + len(GROUP_N) - 1
            xs.append(u)
            ys.append(m[idx])
            ws.append(cnt / (sd[idx] ** 2))
        xs, ys, ws = np.array(xs), np.array(ys), np.array(ws)
        sw, swx, swy = ws.sum(), (ws * xs).sum(), (ws * ys).sum()
        swxx, swxy = (ws * xs * xs).sum(), (ws * xs * ys).sum()
        det = sw * swxx - swx * swx
        icpt = (swxx * swy - swx * swxy) / det
        slope = (sw * swxy - swx * swy) / det
        chi2 = float((ws * (ys - icpt - slope * xs) ** 2).sum())
        emit({"kind": "fit", "quantity": name, "model": "a + b q^(-1/2)",
              "groups_used": len(xs), "a": fmt(icpt), "a_se": fmt(math.sqrt(swxx / det)),
              "b": fmt(slope), "b_se": fmt(math.sqrt(sw / det)), "chi2": fmt(chi2),
              "dof": len(xs) - 2})
    for p in NONSMOOTH:
        fld = Field(p, 1)
        res = run_orbit(fld, GROUP_DEPTH, 1, CHECK, want_sub=False)
        emit({"kind": "orbit", "field": fld.label(), "p": p, "k": 1, "q": p,
              "n": fld.n, "sigma": 1, "depth": GROUP_DEPTH, "note": "non-smooth n control",
              "checkpoints": [res[c] for c in CHECK if c in res]})
        del fld


def frame_checks():
    for (p, k) in FRAME_FIELDS:
        fld = Field(p, k)
        n = fld.n
        rn = math.sqrt(n)
        lam = fld.x * rn
        one = np.ones(n)
        e0 = np.zeros(n)
        e0[0] = 1.0

        def proj(v, sign):
            return 0.5 * (v - v.mean() + sign * fld.K(v))

        # cone rows of mass sqrt n: (name, side, vector); side -1 means P_+ v = 0
        rows = []
        c = 2.0 / (1.0 + float(lam[1:].max()))
        v = one + c * (n * e0 - one - lam) / 2.0
        rows.append(("basic_minus", -1, v * rn / v.sum()))
        c = 2.0 / (1.0 - float(lam[1:].min()))
        u = one + c * (n * e0 - one + lam) / 2.0
        rows.append(("basic_plus", 1, u * rn / u.sum()))
        if fld.sub is not None:
            u = np.zeros(n)
            u[np.arange(0, n, fld.p - 1)] = 1.0
            rows.append(("subfield_plus", 1, u * rn / u.sum()))
        row_info = []
        for name, side, v in rows:
            assert v.min() > -1e-12
            defect = float(np.linalg.norm(proj(v, -side)))
            b = float(np.linalg.norm(v - v.mean()))
            row_info.append([name, side, v, defect, b])

        z = np.zeros(n)
        e_cum = 0.0
        d_cum = 0.0
        sum_g = 0.0
        sum_ep = 0.0
        sum_em = 0.0
        worst_identity = 0.0
        worst_defect_identity = 0.0
        worst_g_bound = -float("inf")
        worst_monotone = -float("inf")
        prev_d = float("inf")
        zs = [z.copy()]
        ds = []
        slack = {info[0]: float("inf") for info in row_info}
        drift_res = {info[0]: 0.0 for info in row_info}
        sum_pair = {info[0]: 0.0 for info in row_info}
        for t in range(FRAME_DEPTH):
            ph = phi_cold(z)
            g = float(ph.sum()) / (2.0 * rn)
            ap = (ph + z) / 2.0
            am = (ph - z) / 2.0
            znew = 0.5 * (z + fld.K(ph))
            d = znew - z
            dn = float(np.linalg.norm(d))
            # ||delta||^2 = ||P_- A_+||^2 + ||P_+ A_-||^2  (J z_t = 0)
            lhs = dn * dn
            rhs = float(np.linalg.norm(proj(ap, -1)) ** 2 + np.linalg.norm(proj(am, 1)) ** 2)
            worst_defect_identity = max(worst_defect_identity, abs(lhs - rhs))
            # |1 - g^2| <= sqrt(||z||^2 + 2) ||delta||
            worst_g_bound = max(worst_g_bound,
                                abs(1.0 - g * g) - math.sqrt(float(z @ z) + 2.0) * dn)
            worst_monotone = max(worst_monotone, dn - prev_d)
            prev_d = dn
            for info in row_info:
                name, side, v = info[0], info[1], info[2]
                sum_pair[name] += float((ap if side == -1 else am) @ v)
            sum_g += g
            sum_ep += ap[0]
            sum_em += am[0]
            e_cum += 2.0 * (1.0 - g * g)
            d_cum += lhs
            z = znew
            zs.append(z.copy())
            ds.append(d)
            N = t + 1
            z2 = float(z @ z)
            worst_identity = max(worst_identity, abs(e_cum - z2 - d_cum))
            for info in row_info:
                name, side, v, defect, b = info
                # drift identity (2.2) of R335
                pair = float(z @ v)
                res = sum_pair[name] - (sum_g - pair if side == -1 else sum_g + pair)
                drift_res[name] = max(drift_res[name], abs(res))
                # Proposition F3: E_N <= 4 N (1 - v(0) rho_N) + 4 b ||z_N||
                rho = (sum_ep if side == -1 else sum_em) / N
                bound = 4.0 * N * (1.0 - v[0] * rho) + 4.0 * b * math.sqrt(z2)
                slack[name] = min(slack[name], bound - e_cum)
        # Cesaro inequality of Proposition F2
        ces = []
        for (N, M) in ((16, 64), (64, 256), (128, 512), (256, 512)):
            bm = max(float(w @ w) for w in zs[:M + 1])
            shift = zs[M] / M
            left = sum(float((ds[t] - shift) @ (ds[t] - shift)) for t in range(N))
            ces.append({"N": N, "M": M, "left": fmt(left),
                        "right": fmt(bm * (1.0 + N / M)), "ok": bool(left <= bm * (1.0 + N / M))})
        emit({"kind": "frame", "field": fld.label(), "q": fld.q, "depth": FRAME_DEPTH,
              "energy_identity_residual_max": fmt(worst_identity),
              "defect_identity_residual_max": fmt(worst_defect_identity),
              "g_bound_excess_max": fmt(worst_g_bound),
              "step_norm_increase_max": fmt(worst_monotone),
              "rows": [{"row": info[0], "side": info[1], "root": fmt(info[2][0]),
                        "bulk_norm_sq": fmt(info[4] ** 2),
                        "cone_defect": fmt(info[3]),
                        "drift_identity_residual_max": fmt(drift_res[info[0]]),
                        "one_sided_bound_slack_min": fmt(slack[info[0]])}
                       for info in row_info],
              "cesaro": ces})


def toy_model():
    """Abstract model: H = L^2 even functions of theta, x = sqrt2 cos theta,
    c_m = sqrt2 cos(m theta), K c_{2j} = c_{2j+1}, K c_{2j+1} = c_{2j} (j >= 1),
    K 1 = 0, K x = e (outside the bulk).  Bulk recursion
    W_{t+1} = (W_t + 2 x + K|W_t|) / 2 on a midpoint grid of M points."""
    marks = (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048, 4096)
    for M in (2 ** 12, 2 ** 16):
        th = math.pi * (np.arange(M) + 0.5) / M
        x = math.sqrt(2.0) * np.cos(th)
        w = np.zeros(M)
        e_cum = 0.0
        out = []
        worst_mu = 0.0
        for t in range(marks[-1] + 1):
            aw = np.abs(w)
            g = float(aw.mean()) / 2.0
            worst_mu = max(worst_mu, abs(float((aw * x).mean())))
            if t in marks:
                out.append({"N": t, "E": fmt(e_cum), "W2": fmt(float((w * w).mean())),
                            "g": fmt(g), "sup": fmt(float(aw.max()))})
            e_cum += 2.0 * (1.0 - g * g)
            c = sf.dct(aw, type=2, norm="ortho")
            d = np.zeros(M)
            d[2::2] = c[3::2]
            d[3::2] = c[2::2]
            w = 0.5 * (w + 2.0 * x + sf.idct(d, type=2, norm="ortho"))
        emit({"kind": "toy", "grid": M, "root_pairing_abs_max": fmt(worst_mu),
              "checkpoints": out})


def constants():
    # Gaussian closure: E | 2 sqrt2 cos(theta) + sigma Z | = 2, by quadrature.
    th = (np.arange(200000) + 0.5) * math.pi / 200000
    a = 2.0 * math.sqrt(2.0) * np.cos(th)

    def mean_abs(sig):
        r = a / sig
        return float(np.mean(a * erf(r / math.sqrt(2.0))
                             + sig * math.sqrt(2.0 / math.pi) * np.exp(-r * r / 2.0)))

    lo, hi = 0.5, 3.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if mean_abs(mid) < 2.0:
            lo = mid
        else:
            hi = mid
    sig = 0.5 * (lo + hi)
    m1 = 2.0 * math.sqrt(2.0) / math.pi
    emit({"kind": "constants", "four_sqrt_two": fmt(4.0 * math.sqrt(2.0)),
          "gaussian_closure_energy": fmt(4.0 + sig * sig),
          "gaussian_closure_variance": fmt(sig * sig),
          "mean_abs_x_limit": fmt(m1),
          "lower_bound_8_over_1_plus_mean_abs_x": fmt(8.0 / (1.0 + m1)),
          "sqrt2_minus_1_squared": fmt((math.sqrt(2.0) - 1.0) ** 2)})


def main():
    constants()
    frame_checks()
    toy_model()
    deep_runs()
    group_runs()


if __name__ == "__main__":
    main()
