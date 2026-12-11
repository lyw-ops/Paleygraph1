#!/usr/bin/env python3
"""R343 line N audit: the Theorem 3 construction at genuine primes.

Independent auditor script (Claude Opus subagent). Finite evidence only.

For primes p = 1 mod 8*prod(odd primes <= L) the script builds exactly the
report's vectors: w = 2 floor(p/32), a cyclic interval I of length w with
|I cap D| maximal (hence >= w d/p), a half-interval J (cyclic within I) with
|2|J cap D| - m| <= 1, h = 2*1_J - 1_I, f = h 1_D, B = I minus D, g = h 1_B.
It reports, in exact integer arithmetic (circular convolution by FFT, rounded,
with the rounding error recorded, and cross-checked by a direct product for
p <= 3000):
  - the hypotheses of (4): m >= d/25, |sum f| <= 1, |B| <= p/16, sum h = 0;
  - chi(k) = 1 for 1 <= k <= L;
  - E4 = (1/(p m)) sum_{x in R minus B} (S h)(x)^2 and the bound 50 p/(L m);
  - the extra-column count of rows of R minus B at distance >= 1 from the best
    three-cell fit, against |R| - |B| - n;
  - for comparison, the uncompleted f alone: (1/(p m)) sum_{x in R} (S f)^2
    and the three-cell count at threshold sqrt(m)/8 (the open lemma's test).
Also control primes not in the progression.
"""
import json
import math
import sys

import numpy as np


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def legendre_table(p):
    t = np.zeros(p, dtype=bool)
    x = np.arange(1, p, dtype=np.int64)
    t[(x * x) % p] = True
    chi = np.where(t, 1, -1).astype(np.int64)
    chi[0] = 0
    return chi


def conv_chi(chi, v, p):
    """(S v)(x) = sum_y chi(x - y) v(y), exact integers via FFT rounding."""
    F = np.fft.rfft(chi.astype(float)) * np.fft.rfft(v.astype(float))
    c = np.fft.irfft(F, n=p)
    r = np.rint(c)
    err = float(np.max(np.abs(c - r)))
    return r.astype(np.int64), err


def count_far(values, cellid, thr, open_interval=True):
    """Rows whose value is at distance >= thr from the best constant per cell:
    total minus, per cell, the max number of values in an open interval of
    length 2*thr (any real centre)."""
    total = len(values)
    agree = 0
    for c in np.unique(cellid):
        v = np.sort(values[cellid == c])
        # max number of points in an open interval of length 2 thr:
        # points v[i..j] fit iff v[j] - v[i] < 2 thr
        j = 0
        best = 0
        for i in range(len(v)):
            if j < i:
                j = i
            while j + 1 < len(v) and v[j + 1] - v[i] < 2 * thr:
                j += 1
            best = max(best, j - i + 1)
        agree += best
    return total - agree


def analyse(p, L, direct=False):
    chi = legendre_table(p)
    xs = np.arange(p)
    c0 = chi
    c1 = chi[(xs - 1) % p]
    inD = (c0 == 1) & (c1 == 1)
    d = int(inD.sum())
    n = (p - 1) // 2
    sq_ok = all(chi[k] == 1 for k in range(1, L + 1))
    w = 2 * (p // 32)
    # window counts of D over cyclic intervals [t, t+w)
    ext = np.concatenate([inD, inD[:w]]).astype(np.int64)
    cs = np.concatenate([[0], np.cumsum(ext)])
    win = cs[w:w + p] - cs[:p]
    t0 = int(np.argmax(win))
    m = int(win[t0])
    I = (t0 + np.arange(w)) % p
    dI = inD[I].astype(np.int64)
    half = w // 2
    ext2 = np.concatenate([dI, dI]).astype(np.int64)
    cs2 = np.concatenate([[0], np.cumsum(ext2)])
    cJ = cs2[half:half + w] - cs2[:w]
    s_ok = np.nonzero(np.abs(2 * cJ - m) <= 1)[0]
    s0 = int(s_ok[0])
    Jpos = (s0 + np.arange(half)) % w
    h = np.zeros(p, dtype=np.int64)
    h[I] = -1
    h[I[Jpos]] = 1
    f = np.where(inD, h, 0)
    g = h - f
    Bmask = (h != 0) & ~inD
    Rmask = ~inD & (xs != 0) & (xs != 1)
    RB = Rmask & ~Bmask
    Sh, e1 = conv_chi(chi, h, p)
    Sf, e2 = conv_chi(chi, f, p)
    if direct:
        idx = (xs[:, None] - xs[None, :]) % p
        Smat = chi[idx]
        assert np.array_equal(Smat @ h, Sh) and np.array_equal(Smat @ f, Sf)
    E4 = float(np.sum(Sh[RB] ** 2)) / (p * m)
    bound4 = 50.0 * p / (L * m)
    cellid = (c0 + 1) * 3 + (c1 + 1)
    far1 = count_far(Sh[RB].astype(float), cellid[RB], 1.0)
    # uncompleted f
    Ef = float(np.sum(Sf[Rmask] ** 2)) / (p * m)
    thr = math.sqrt(m) / 8
    farf = count_far(Sf[Rmask].astype(float), cellid[Rmask], thr)
    farh_thr = count_far(Sh[RB].astype(float), cellid[RB], thr)
    return {
        "p": p, "L": L, "chi_k_eq_1_for_k_le_L": sq_ok, "d": d, "w": w,
        "m": m, "m_ge_d/25": m * 25 >= d, "m_over_p": round(m / p, 5),
        "sum_h": int(h.sum()), "sum_f": int(f.sum()),
        "B": int(Bmask.sum()), "B_le_p/16": int(Bmask.sum()) * 16 <= p,
        "max_entry_normalized_f_times_sqrt_d": round(math.sqrt(d / m), 4),
        "E4_completed_exterior": round(E4, 6), "bound_50p_over_Lm": round(bound4, 3),
        "E4_le_bound": E4 <= bound4,
        "extra_col_rows_dist_ge_1": far1,
        "extra_col_required_|R|-|B|-n": int(Rmask.sum()) - int(Bmask.sum()) - n,
        "uncompleted_f_exterior_energy": round(Ef, 6),
        "uncompleted_f_three_cell_rows_at_sqrt(m)/8": farf,
        "completed_h_three_cell_rows_at_sqrt(m)/8_on_R_minus_B": farh_thr,
        "target_p/32": p / 32.0,
        "fft_round_err": max(e1, e2), "direct_checked": direct,
    }


def progression_primes(L, count, pmax):
    mod = 8
    for l in range(3, L + 1):
        if is_prime(l):
            mod *= l
    out = []
    k = 1
    while len(out) < count and mod * k + 1 <= pmax:
        if mod * k + 1 >= 400 and is_prime(mod * k + 1):
            out.append(mod * k + 1)
        k += 1
    return mod, out


if __name__ == "__main__":
    plan = [(2, 4, 2100), (3, 3, 2100), (5, 3, 2100), (7, 2, 3000),
            (7, 3, 10 ** 6), (11, 3, 10 ** 6), (13, 3, 2 * 10 ** 6),
            (17, 2, 10 ** 7)]
    seen = set()
    for L, cnt, pmax in plan:
        mod, ps = progression_primes(L, cnt, pmax)
        for p in ps:
            if (p, L) in seen:
                continue
            seen.add((p, L))
            row = analyse(p, L, direct=(p <= 3000))
            row["modulus"] = mod
            row["kind"] = "progression"
            print(json.dumps(row), flush=True)
    # controls: primes = 5 mod 8 (2 is a nonresidue), L = 1
    for p in [1013, 2003, 120121 + 0]:
        q = p
        while not (is_prime(q) and q % 8 == 5):
            q += 1
        row = analyse(q, 1, direct=(q <= 3000))
        row["kind"] = "control_p=5_mod_8"
        print(json.dumps(row), flush=True)


def tail_profile(p):
    """Fourier check of the proof of Theorem 3 at one prime: the bound
    |h^(k)| <= 5 sqrt(p)/(2|k|), the identity
    p ||(T - I) h||^2 = sum_k |chi(k) - 1|^2 |h^(k)|^2 (unitary transform),
    and the bound E4 <= (4/m) sum_{|k|>L'} |h^(k)|^2 that would hold if chi
    were 1 on 0 < |k| <= L'. Floating point diagnostic."""
    chi = legendre_table(p)
    xs = np.arange(p)
    inD = (chi == 1) & (chi[(xs - 1) % p] == 1)
    w = 2 * (p // 32)
    ext = np.concatenate([inD, inD[:w]]).astype(np.int64)
    cs = np.concatenate([[0], np.cumsum(ext)])
    win = cs[w:w + p] - cs[:p]
    t0 = int(np.argmax(win))
    m = int(win[t0])
    I = (t0 + np.arange(w)) % p
    dI = inD[I].astype(np.int64)
    half = w // 2
    ext2 = np.concatenate([dI, dI])
    cs2 = np.concatenate([[0], np.cumsum(ext2)])
    cJ = cs2[half:half + w] - cs2[:w]
    s0 = int(np.nonzero(np.abs(2 * cJ - m) <= 1)[0][0])
    h = np.zeros(p)
    h[I] = -1
    h[I[(s0 + np.arange(half)) % w]] = 1
    H = np.fft.fft(h) / math.sqrt(p)
    k = np.arange(p)
    kk = np.minimum(k, p - k)
    ratio = float(np.max(np.abs(H[1:]) * kk[1:] / math.sqrt(p)))
    mult = chi[k].astype(float)  # T multiplier chi(k) (Gauss sum sqrt p)
    mult[0] = 0.0
    lhs = float(np.sum(np.abs(mult - 1) ** 2 * np.abs(H) ** 2))
    Th = np.real(np.fft.ifft(np.fft.fft(chi.astype(float)) * np.fft.fft(h))) / math.sqrt(p)
    rhs = float(np.sum((Th - h) ** 2))
    prof = {}
    for Lp in [16, 32, 64, 128, 256, 1024, 4096]:
        tail = float(np.sum(np.abs(H[kk > Lp]) ** 2))
        prof[str(Lp)] = round(4 * tail / m, 5)
    qnr = next(a for a in range(2, p) if chi[a] == -1)
    return {"check": "tail_profile", "p": p, "m": m, "least_qnr": qnr,
            "max_|h^(k)|*|k|/sqrt(p)": round(ratio, 4), "bound": 2.5,
            "parseval_(T-I)h_rel_err": abs(lhs - rhs) / rhs,
            "E4_bound_if_chi=1_up_to_L'": prof}


if __name__ == "__main__":
    for p in [2521, 120121, 8168161]:
        print(json.dumps(tail_profile(p)), flush=True)
