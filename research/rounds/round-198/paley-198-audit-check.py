"""Round 198 audit: independent checks of research/gpt-neighbourhood-projectors-198.md.

Independent of research/paley-194-nsuniv-field.py: the field F_q is built here from a
primitive polynomial found by search.  Integer statements are exact; everything that
goes through numpy eigenvalues or scipy linprog is floating and labelled [float].

Usage:  .venv/bin/python -B research/paley-198-audit-check.py [--sweep N] [--lp-max N]
"""

import argparse
import itertools
import math
from collections import Counter
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog


# ----------------------------------------------------------------------------- field

def prime_power(q):
    for p in range(2, q + 1):
        if q % p == 0:
            k, r = 0, q
            while r % p == 0:
                r //= p
                k += 1
            return (p, k) if r == 1 else None
    return None


def build_field(p, k):
    """Return (elems, log) for F_{p^k}: elems[i] = gamma^i as a coefficient tuple."""
    q = p**k
    if k == 1:
        for g in range(2, p):
            x, order = g, 1
            while x != 1:
                x = x * g % p
                order += 1
            if order == p - 1:
                break
        else:
            raise RuntimeError("no generator")
        elems, x = [], 1
        for _ in range(q - 1):
            elems.append((x,))
            x = x * g % p
        return elems, {e: i for i, e in enumerate(elems)}
    for tail in itertools.product(range(p), repeat=k):
        if tail[0] == 0:
            continue
        # modulus x^k + tail[k-1] x^{k-1} + ... + tail[0]; multiply by x repeatedly.
        cur = tuple([1] + [0] * (k - 1))
        elems = []
        seen = set()
        ok = True
        for _ in range(q - 1):
            if cur in seen:
                ok = False
                break
            seen.add(cur)
            elems.append(cur)
            top = cur[-1]
            shifted = (0,) + cur[:-1]
            cur = tuple((shifted[i] - top * tail[i]) % p for i in range(k))
        # x has order q-1 in the unit group of F_p[x]/(g) iff the quotient is a field
        # and x is primitive (the unit group has at most q-1 elements).
        if ok and cur == tuple([1] + [0] * (k - 1)) and len(elems) == q - 1:
            return elems, {e: i for i, e in enumerate(elems)}
    raise RuntimeError("no primitive polynomial")


def sign_row(p, k):
    """s[j] = chi(1 - gamma^{2j}), j in Z_n; s[0] = 0.  Also returns the field tables."""
    q = p**k
    n = (q - 1) // 2
    elems, log = build_field(p, k)
    one = elems[0]
    s = np.zeros(n, dtype=np.int64)
    for j in range(1, n):
        diff = tuple((a - b) % p for a, b in zip(one, elems[2 * j]))
        s[j] = 1 if log[diff] % 2 == 0 else -1
    return s, elems, log


# ------------------------------------------------------------------- exact field tests

def full_field_identities(p, k, elems, log):
    """S 1 = 0, S^2 = qI - J on F_q and the principal block on Q (exact integers)."""
    q = p**k
    n = (q - 1) // 2
    allel = [tuple([0] * k)] + elems
    idx = {e: i for i, e in enumerate(allel)}

    def chi(e):
        return 0 if not any(e) else (1 if log[e] % 2 == 0 else -1)

    S = np.zeros((q, q), dtype=np.int64)
    for i, a in enumerate(allel):
        for j, b in enumerate(allel):
            S[i, j] = chi(tuple((x - y) % p for x, y in zip(a, b)))
    assert (S == S.T).all() and (S.sum(axis=1) == 0).all()
    assert (S @ S == q * np.eye(q, dtype=np.int64) - 1).all()
    squares = [idx[elems[2 * j]] for j in range(n)]
    SQ = S[np.ix_(squares, squares)]
    assert (SQ.sum(axis=1) == -1).all()
    # multiplicative invariance: the block on Q is the circulant of the sign row
    s = np.array([SQ[0, j] for j in range(n)])
    diff = (np.arange(n)[None, :] - np.arange(n)[:, None]) % n
    assert (SQ == s[diff]).all()
    # anchors: every square is adjacent to 0, and C_u = Q ∩ (u+Q) = u D_+ has d elements
    zero = idx[tuple([0] * k)]
    assert all(S[zero, v] == 1 for v in squares)
    d = (q - 5) // 4
    dplus = {j for j in range(n) if s[j] == 1}
    for uj in (0, 1, n // 3):
        u = squares[uj]
        cu = {j for j in range(n) if S[u, squares[j]] == 1}
        assert len(cu) == d and cu == {(uj + j) % n for j in dplus}
    return True


def trace_identities(s, rng):
    """<I,X> = n f(1), <J,X> = n sum f, <S_Q,X> = n sum_{D+} f for supported even rows."""
    n = len(s)
    diff = (np.arange(n)[None, :] - np.arange(n)[:, None]) % n
    f = np.zeros(n, dtype=np.int64)
    for j in range(1, n):
        if s[j] == 1 and f[j] == 0:
            f[j] = f[(-j) % n] = int(rng.integers(-9, 10))
    f[0] = int(rng.integers(1, 5))
    X = f[diff]
    SQ = s[diff]
    assert (X == X.T).all()
    assert int(np.trace(X)) == n * f[0]
    assert int(X.sum()) == n * int(f.sum())
    assert int((SQ * X).sum()) == n * int(f[s == 1].sum())
    assert int(((s[diff] == -1) * X).sum()) == 0          # <B,X> = 0
    return True


# --------------------------------------------------------------------------- one order

def char_eigs(row):
    """[float] eigenvalues of the symmetric circulant with first row `row`."""
    return np.fft.fft(row).real


def analyse(p, k, rng, lp=True, full_max=130):
    q = p**k
    n = (q - 1) // 2
    d = (q - 5) // 4
    m = n // 2
    t = math.sqrt(q)
    s, elems, log = sign_row(p, k)
    out = {"q": q, "n": n, "d": d}

    # exact structure
    assert q % 4 == 1 and int(s.sum()) == -1 and (s == s[(-np.arange(n)) % n]).all()
    dplus = [j for j in range(n) if s[j] == 1]
    dminus = [j for j in range(n) if s[j] == -1]
    assert len(dplus) == d and len(dminus) == m and 2 * m == n
    if q <= full_max:
        full_field_identities(p, k, elems, log)
        out["field_identities"] = "exact"
    for _ in range(3):
        trace_identities(s, rng)

    # codegrees c(x) = |D+ ∩ x D+| (exact)
    ind = np.zeros(n, dtype=np.int64)
    ind[dplus] = 1
    c = {x: int(sum(ind[(y - x) % n] for y in dplus)) for x in dplus}
    assert all(c[x] == c[(-x) % n] for x in dplus)
    total = sum(c.values())
    out["hist"] = sorted(Counter(c.values()).items())
    out["cbar"] = Fraction(total, d) if d else None
    if d:
        # (t-2) cbar <= d (t-3)  <=>  t (d^2 - total) >= 3 d^2 - 2 total
        left, right = d * d - total, 3 * d * d - 2 * total
        assert left > 0 and right >= 0
        out["endpoint_exact"] = q * left * left >= right * right
        out["endpoint_equal"] = q * left * left == right * right
        out["slack4_at_t-1"] = d * (t - 2) - (d + (t - 2) * total / d)       # [float]

    # [float] spectra
    A = np.zeros(n)
    A[dplus] = 1
    B = np.zeros(n)
    B[dminus] = 1
    ea, eb, es = char_eigs(A), char_eigs(B), char_eigs(s.astype(float))
    assert abs(ea[0] - d) < 1e-9 and abs(eb[0] - m) < 1e-9 and abs(es[0] + 1) < 1e-9
    if n > 1:
        a = ea[1:].max()
        L = -eb[1:].min()
        assert abs(L - (1 + a)) < 1e-9 and abs(np.abs(es[1:]).max()) <= t + 1e-9
        assert np.allclose(es[1:], 2 * ea[1:] + 1) and np.allclose(eb[1:], -1 - ea[1:])
        assert L <= (1 + t) / 2 + 1e-9 and L > 0
        H = n * L / (m + L)
        out.update(a=a, L=L, H=H, H_over_sqrtn=H / math.sqrt(n), tm1=t - 1,
                   L_over_t=L / t)
        assert H <= t - 1 + 1e-9
        # certificate B + L I - (m+L) P is PSD with the constant vector in its kernel
        cert = eb + L
        cert[0] -= m + L
        assert abs(cert[0]) < 1e-9 and cert.min() > -1e-9
        # optimisation over a0 I + b B - J >= 0: a0(b) = max(n - b m, b * L) for b >= 0,
        # and for b < 0 the constant direction alone forces a0 > n.
        bs = np.linspace(0, 4 * n / (m + L), 40001)
        a0 = np.maximum(n - bs * m, bs * L)
        assert abs(a0.min() - H) < 1e-3 * max(1, H) and a0.min() >= H - 1e-9
        # the dual row delta_1 + 1_{D-}/L
        dual = 1 + eb / L
        assert dual.min() > -1e-9 and abs(dual[0] * H - n) < 1e-7 * n
        if d:
            # (5)
            cbar = total / d
            assert cbar <= d * d / n + a * (1 - d / n) + 1e-9
            # is the constant-edge witness PSD at its two endpoints?
            for name, T in (("H", H), ("t-1", t - 1)):
                out["witness_min_fhat_" + name] = (1 + (T - 1) / d * ea).min()

    # [float] raw and centred pairings at four masses, with an independent matrix build
    if d and n <= 400:
        diff = (np.arange(n)[None, :] - np.arange(n)[:, None]) % n
        SQ = s[diff].astype(float)
        I, J = np.eye(n), np.ones((n, n))
        for T in (1.0, 0.37 * t, t - 1, t):
            X = I + (T - 1) / d * (SQ == 1)
            for sg in (-1, 1):
                E = (I - J / q + sg * SQ / t) / 2
                assert np.linalg.eigvalsh(E).min() > -1e-9          # compression is PSD
                raw = (E * X).sum() / n
                assert abs(raw - (1 - T / q + sg * (T - 1) / t) / 2) < 1e-10
                h = (t - sg) ** 2 / (4 * q)
                Ec = E - h * J / n
                assert np.linalg.eigvalsh(Ec).min() > -1e-9         # still PSD
                cen = 2 * (Ec * X).sum() / n
                assert abs(cen - (t - sg) / t * (1 + sg * T / (t + sg))) < 1e-10
                # sign of each endpoint, read off without the closed form
                if sg == -1:
                    assert (raw > 1e-12) == (T < t - 1e-9)
                    assert (cen > 1e-12) == (T < t - 1 - 1e-9)

    # [float] the full plus-feasible polytope: f even, supported, f(1)=1, fhat >= 0
    if lp and d:
        classes = sorted({min(x, (-x) % n) for x in dplus})
        cols = []
        for x in classes:
            v = np.zeros(n)
            v[x] = v[(-x) % n] = 1
            cols.append(np.fft.fft(v).real)
        M = np.array(cols).T                      # fhat = 1 + M w
        mult = np.array([1 if x == (-x) % n else 2 for x in classes])
        cw = np.array([c[x] for x in classes]) * mult
        kw = dict(A_ub=-M, b_ub=np.ones(n), bounds=[(None, None)] * len(classes),
                  method="highs")
        r1 = linprog(-mult.astype(float), **kw)
        r2 = linprog(-cw.astype(float), **kw)
        assert r1.status == 0 and r2.status == 0
        theta = 1 - r1.fun
        out["theta_plus"] = theta
        out["lhs4_at_theta_opt"] = d + cw @ r1.x
        out["max_lhs4_feasible"] = d - r2.fun
        out["rhs4"] = d * (t - 2)
        assert out["max_lhs4_feasible"] <= out["rhs4"] + 1e-6      # (4) on the true set
        assert theta <= out["H"] + 1e-6

    # squares: the subfield row
    if k % 2 == 0:
        r = p ** (k // 2)
        step = n // (r - 1) if n % (r - 1) == 0 else None
        assert step is not None
        sub = [j for j in range(n) if j % step == 0]          # subgroup of order r-1
        assert len(sub) == r - 1 and all(s[j] == 1 for j in sub if j)
        fsub = np.zeros(n)
        fsub[sub] = 1
        assert np.fft.fft(fsub).real.min() > -1e-9
        out["subfield_T"] = r - 1
        out["subfield_lhs4"] = d + sum(c[j] for j in sub if j)
        out["subfield_rhs4"] = d * (r - 2)
        assert out["subfield_lhs4"] <= out["subfield_rhs4"]
        assert abs(out["H"] - (r - 1)) < 1e-9
    return out, s, c


def fmt(v):
    if isinstance(v, float):
        return f"{v:.6f}"
    return str(v)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sweep", type=int, default=3000)
    ap.add_argument("--lp-max", type=int, default=2500)
    args = ap.parse_args()
    rng = np.random.default_rng(198)

    orders = [(5, 1), (3, 2), (13, 1), (17, 1), (5, 2), (29, 1), (37, 1), (41, 1),
              (7, 2), (3, 4), (97, 1), (113, 1), (11, 2), (5, 3), (137, 1), (13, 2),
              (17, 2), (401, 1), (613, 1), (5, 4), (3, 6), (1009, 1), (2477, 1)]
    print("== detailed orders")
    for p, k in orders:
        out, s, c = analyse(p, k, rng, lp=p**k <= args.lp_max)
        print(" ".join(f"{key}={fmt(val)}" for key, val in out.items()))
        if (p, k) == (41, 1):
            # locate 2 and 5 among the squares of F_41 and compare their codegrees
            elems, log = build_field(41, 1)
            j2, j5 = log[(2,)] // 2, log[(5,)] // 2
            assert log[(2,)] % 2 == 0 and log[(5,)] % 2 == 0
            n = 20
            print("   p=41: c(2) =", c[j2], " c(5) =", c[j5],
                  " inverse classes distinct:", {j2, n - j2} != {j5, n - j5})
            # signed one-moment relaxation: move mass eps from the class of 2 to that of 5
            d, t = 9, math.sqrt(41)
            T = t - 1
            base = d + (T - 1) * sum(c.values()) / d
            eps = (d * (t - 2) - base) / (c[j5] - c[j2])
            print(f"   p=41: (4) at the constant row, T=t-1: {base:.6f} <= {d*(t-2):.6f};"
                  f" shifting mass eps > {eps:.6f} from class(2) to class(5) violates (4)")

    print("== sweep: exact endpoint inequality (t-2) cbar <= d (t-3), all q = 1 mod 4"
          f" prime powers, 5 < q < {args.sweep}")
    count, equal, worst = 0, [], None
    for q in range(9, args.sweep, 4):
        pk = prime_power(q)
        if pk is None:
            continue
        p, k = pk
        s, _, _ = sign_row(p, k)
        n, d = (q - 1) // 2, (q - 5) // 4
        ind = (s == 1).astype(np.int64)
        dplus = np.flatnonzero(ind)
        total = int(sum(ind[(dplus - x) % n].sum() for x in dplus))
        left, right = d * d - total, 3 * d * d - 2 * total
        assert left > 0 and right >= 0 and q * left * left >= right * right, q
        if q * left * left == right * right:
            equal.append(q)
        ratio = math.sqrt(q) * left / right if right else float("inf")
        if worst is None or ratio < worst[0]:
            worst = (ratio, q)
        count += 1
        if q < 36:
            print(f"   q={q}: cbar={Fraction(total, d)}")
    print(f"   {count} orders, all pass; equality at {equal}; smallest t*left/right ="
          f" {worst[0]:.6f} at q={worst[1]}")


if __name__ == "__main__":
    main()
