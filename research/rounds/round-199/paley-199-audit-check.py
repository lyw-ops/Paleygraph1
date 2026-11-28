"""Round 199 audit: independent recomputation of the masked sparse-character LP.

Independent of research/paley-199-sparse-check.py and of paley-194-audit-theta.py:
own field construction, direct (non-FFT) transforms, Gauss sums from the trace
character, every support of size <= m enumerated as a set closed under negation.

Run:  .venv/bin/python -B research/paley-199-audit-check.py
Prints only; writes nothing.  Floating point unless a line says "exact".
"""

import itertools
import sys
from math import comb, isqrt, sqrt

import numpy as np
from scipy.optimize import linprog


# ---------------------------------------------------------------- fields
class Field:
    """F_{p^k}, elements are integers 0..q-1 read in base p (low digit first)."""

    def __init__(self, p, k):
        self.p, self.k, self.q = p, k, p ** k
        self.mod = self._irreducible()
        self._build_tables()

    def _digits(self, x):
        return [(x // self.p ** i) % self.p for i in range(self.k)]

    def _reduce(self, c):
        p, k, f = self.p, self.k, self.mod
        c = list(c)
        for i in range(len(c) - 1, k - 1, -1):
            lead = c[i] % p
            if lead:
                for j in range(k + 1):
                    c[i - k + j] = (c[i - k + j] - lead * f[j]) % p
        return [x % p for x in c[:k]] + [0] * max(0, k - len(c))

    def _polydivides(self, d, f):
        """Does monic d divide monic f over F_p?"""
        p = self.p
        r = list(f)
        dd = len(d) - 1
        for i in range(len(r) - 1, dd - 1, -1):
            lead = r[i] % p
            if lead:
                for j in range(dd + 1):
                    r[i - dd + j] = (r[i - dd + j] - lead * d[j]) % p
        return all(x % p == 0 for x in r[:dd])

    def _irreducible(self):
        p, k = self.p, self.k
        if k == 1:
            return [0, 1]
        # search from the top so that the polynomial differs from a low-first search
        for tail in itertools.product(range(p - 1, -1, -1), repeat=k):
            f = list(tail) + [1]
            if f[0] == 0:
                continue
            ok = True
            for deg in range(1, k // 2 + 1):
                for dt in itertools.product(range(p), repeat=deg):
                    if self._polydivides(list(dt) + [1], f):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return f
        raise RuntimeError("no irreducible polynomial")

    def mul(self, x, y):
        if self.k == 1:
            return x * y % self.p
        a, b = self._digits(x), self._digits(y)
        c = [0] * (2 * self.k - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    c[i + j] += ai * bj
        c = self._reduce(c)
        return sum(ci * self.p ** i for i, ci in enumerate(c))

    def add(self, x, y):
        if self.k == 1:
            return (x + y) % self.p
        return sum(((a + b) % self.p) * self.p ** i
                   for i, (a, b) in enumerate(zip(self._digits(x), self._digits(y))))

    def neg(self, x):
        if self.k == 1:
            return (-x) % self.p
        return sum(((-a) % self.p) * self.p ** i for i, a in enumerate(self._digits(x)))

    def power(self, x, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul(r, x)
            x = self.mul(x, x)
            e >>= 1
        return r

    def _build_tables(self):
        q = self.q
        factors = [r for r in range(2, q) if (q - 1) % r == 0
                   and all(r % s for s in range(2, isqrt(r) + 1))]
        for g in range(2, q):
            if all(self.power(g, (q - 1) // r) != 1 for r in factors):
                break
        else:
            raise RuntimeError("no generator")
        self.g = g
        self.exp = [1] * (q - 1)
        for i in range(1, q - 1):
            self.exp[i] = self.mul(self.exp[i - 1], g)
        assert len(set(self.exp)) == q - 1 and self.mul(self.exp[-1], g) == 1
        self.log = {x: i for i, x in enumerate(self.exp)}

    def trace(self, x):
        y, tr = x, 0
        for _ in range(self.k):
            tr = self.add(tr, y)
            y = self.power(y, self.p)
        assert y == x and tr < self.p
        return tr


def setup(p, k):
    F = Field(p, k)
    q = F.q
    assert q % 4 == 1
    n = (q - 1) // 2
    one_minus = [F.add(1, F.neg(F.exp[2 * i])) for i in range(n)]
    s = np.zeros(n, dtype=int)
    for i in range(1, n):
        s[i] = 1 if F.log[one_minus[i]] % 2 == 0 else -1
    return F, q, n, s


def dft(n):
    """eta_k(g^{2i}) = exp(2 pi i k i / n); rows k, columns i.  Direct, no FFT."""
    idx = np.arange(n)
    return np.exp(2j * np.pi * np.outer(idx, idx) / n)


# ---------------------------------------------------------------- identities
def check_identities(F, q, n, s, rng):
    t = sqrt(q)
    E = dft(n)
    lam = (E @ s)
    assert np.max(abs(lam.imag)) < 1e-8
    lam = lam.real
    idx = np.arange(n)
    # exact facts
    assert s[0] == 0 and np.array_equal(s, s[(-idx) % n])            # inversion-even
    assert int(s.sum()) == -1 and int((s == -1).sum()) == n // 2      # lambda_0, |D_-|
    assert np.max(abs(lam[1:])) <= t + 1e-9
    mask = (s == -1).astype(float)

    # identity (1) with a random real symmetric coefficient vector of full support,
    # and with sparse supports containing 0, n/2, a pair h,-h.
    worst = 0.0
    trials = []
    a = rng.normal(size=n)
    a = (a + a[(-idx) % n]) / 2
    trials.append(a)
    for h in (1, n // 2 - 1 if n > 4 else 1):
        a = np.zeros(n)
        a[0], a[n // 2 % n] = rng.normal(), rng.normal()
        a[h % n] = a[(-h) % n] = rng.normal()
        trials.append(a)
    for a in trials:
        w = (E.T @ a)                      # w(x_i) = sum_h a_h eta_h(x_i)
        assert np.max(abs(w.imag)) < 1e-8
        w = w.real
        f = mask * w / t
        f[0] += 1.0
        lhs = 2 * (E @ f)
        b = a.sum()
        rhs = 2 + (n / t) * a[(-idx) % n] - b / t \
            - np.array([np.dot(a, lam[(k + idx) % n]) for k in range(n)]) / t
        worst = max(worst, np.max(abs(lhs - rhs)))
    assert worst < 1e-8, worst

    # identity (2) for two additive characters with opposite Gauss sign
    Efull = np.exp(2j * np.pi * np.outer(np.arange(q - 1), np.arange(q - 1)) / (q - 1))
    signs_seen = set()
    c_nonsq = F.exp[1]
    for c in (1, c_nonsq):
        psi = np.array([np.exp(2j * np.pi * F.trace(F.mul(c, x)) / F.p) for x in F.exp])
        gauss = (Efull @ psi) / t                 # g(alpha_j)/t, alpha_j(g) = e(j/(q-1))
        gamma = gauss[n]
        assert abs(gamma.imag) < 1e-9 and abs(abs(gamma.real) - 1) < 1e-9
        signs_seen.add(int(round(gamma.real)))
        assert abs(gauss[0] + 1 / t) < 1e-9       # trivial character: g = -1
        for j in range(1, q - 1):
            if j == n:
                continue
            assert abs(abs(gauss[j]) - 1) < 1e-9
            pred = gamma.real * (gauss[j] / gauss[(j + n) % (q - 1)]).real
            assert abs(lam[j % n] / t - pred) < 1e-8, (j, lam[j % n] / t, pred)
    assert signs_seen == {1, -1}
    return lam, worst


# ---------------------------------------------------------------- LPs
def supports_upto(n, m):
    """All inclusion-maximal subsets S of Z/n with S = -S and |S| <= m."""
    singles = [0, n // 2] if n % 2 == 0 else [0]
    pairs = [h for h in range(1, (n + 1) // 2) if (2 * h) % n != 0]
    out = []
    for ns in range(len(singles) + 1):
        if ns > m:
            continue
        for sing in itertools.combinations(singles, ns):
            npairs = (m - ns) // 2
            if npairs > len(pairs):
                npairs = len(pairs)
            # maximality: add a single if one is left and budget allows
            if ns < len(singles) and ns + 2 * npairs < m:
                continue
            for pr in itertools.combinations(pairs, npairs):
                out.append((sing, pr))
    return out


def lp_tables(n, s, q):
    t = sqrt(q)
    E = dft(n)
    idx = np.arange(n)
    mask = (s == -1).astype(float)
    # masked cosine columns, one per inversion orbit, and their transforms
    cols = {}
    for h in range(n // 2 + 1):
        c = np.cos(2 * np.pi * h * idx / n)
        if (2 * h) % n != 0:
            c = 2 * c
        phys = mask * c / t
        cols[h] = (phys, (E @ phys).real)

    def solve(orbits):
        A = np.array([cols[h][1] for h in orbits]).T          # n x |orbits|
        res = linprog(-A[0], A_ub=-A, b_ub=np.ones(n), bounds=(None, None), method="highs")
        if res.status == 3:
            return np.inf
        assert res.success, res.message
        f = sum(x * cols[h][0] for x, h in zip(res.x, orbits))
        f[0] += 1
        spec = (E @ f)
        assert np.max(abs(spec.imag)) < 1e-7 and spec.real.min() > -1e-7
        assert f[0] == 1 and np.all(f[(s != -1) & (idx != 0)] == 0)
        return spec.real[0]

    return solve


def theta_plus(n, s):
    E = dft(n)
    idx = np.arange(n)
    orbits = [h for h in range(1, n // 2 + 1) if s[h] == 1]
    if not orbits:
        return 1.0
    cols = []
    for h in orbits:
        v = np.zeros(n)
        v[h] += 1
        v[(-h) % n] += 1
        cols.append((E @ v).real)
    A = np.array(cols).T
    res = linprog(-A[0], A_ub=-A, b_ub=np.ones(n), bounds=(None, None), method="highs")
    assert res.success
    return 1 - res.fun


def run_lp(p, k, mmax, rng):
    F, q, n, s = setup(p, k)
    lam, err1 = check_identities(F, q, n, s, rng)
    t = sqrt(q)
    solve = lp_tables(n, s, q)
    explicit = (t + 1) / 2
    const = solve([0])
    best = {}
    counts = {}
    for m in range(1, mmax + 1):
        sup = supports_upto(n, m)
        counts[m] = len(sup)
        best[m] = max(solve(list(sing) + list(pr)) for sing, pr in sup)
    full = solve(list(range(n // 2 + 1)))
    tp = theta_plus(n, s)
    assert abs(tp * full - n) < 1e-6 * n, (tp, full, n)
    assert explicit <= const + 1e-8
    prev = const
    for m in range(1, mmax + 1):
        assert prev <= best[m] + 1e-7
        prev = best[m]
    assert prev <= full + 1e-7
    assert abs(best[1] - const) < 1e-7 or best[1] > const
    return q, n, explicit, const, best, full, tp, counts, lam


# ---------------------------------------------------------------- squares, exact
def square_control_exact(p, k):
    """q = r^2: 1_B (B = F_r^x) is plus-feasible with transform |B| on the annihilator."""
    F, q, n, s = setup(p, k)
    r = isqrt(q)
    assert r * r == q
    # B = (r+1)-th powers of the generator; in Q because r+1 is even
    B = [(r + 1) * j for j in range(r - 1)]
    assert all(e % 2 == 0 for e in B)
    Bq = sorted((e // 2) % n for e in B)                # indices in Q = <g^2>
    assert len(set(Bq)) == r - 1 and Bq[0] == 0
    assert all(s[i] == 1 for i in Bq if i != 0)          # exact: B\{1} inside D_+
    step = (r + 1) // 2
    assert Bq == [step * j for j in range(r - 1)] and step * (r - 1) == n
    # 1_B is the indicator of the subgroup of index (r+1)/2 in Z/n: its transform is
    # (r-1) on multiples of r-1 and 0 elsewhere (exact, orthogonality).
    return q, r, n, (r - 1), n // (r - 1), (r + 1) / 2


# ---------------------------------------------------------------- Katz 9.6
def katz_bound_test(p, k, rng, r_list=(2, 3, 4), max_deg=3, tuples=40):
    F = Field(p, k)
    q = F.q
    t = sqrt(q)
    N = q - 1
    Efull = np.exp(2j * np.pi * np.outer(np.arange(N), np.arange(N)) / N)
    worst_ratio = 0.0
    tested = 0
    for c in (1, F.exp[1]):
        psi = np.array([np.exp(2j * np.pi * F.trace(F.mul(c, x)) / F.p) for x in F.exp])
        gauss = (Efull @ psi) / t
        for r in r_list:
            for trial in range(tuples):
                tw = rng.choice(N, size=r, replace=False)
                if trial % 2 == 0:
                    tw[0] = 0                       # trivial character among the twists
                    if len(set(tw.tolist())) < r:
                        continue
                good = np.array([x for x in range(N) if all((x + a) % N for a in tw)])
                assert len(good) == N - r
                theta = np.array([gauss[(good + a) % N] for a in tw])   # r x (N-r)
                assert np.max(abs(abs(theta) - 1)) < 1e-9
                for exps in itertools.product(range(-max_deg, max_deg + 1), repeat=r):
                    if not any(exps):
                        continue
                    val = np.ones(len(good), dtype=complex)
                    for e, row in zip(exps, theta):
                        val = val * (row ** e if e >= 0 else np.conj(row) ** (-e))
                    integral = abs(val.mean())
                    pos = sum(e for e in exps if e > 0)
                    negs = sum(-e for e in exps if e < 0)
                    bound = max(pos, negs) / t + 2 * r / (q - 1)
                    worst_ratio = max(worst_ratio, integral / bound)
                    tested += 1
    return q, tested, worst_ratio


def main():
    rng = np.random.default_rng(199)
    quick = "--quick" in sys.argv

    print("# Katz 9.6 as transcribed: max over tested monomials of |integral| / bound (must be <= 1)")
    for p, k in ((13, 1), (29, 1), (5, 2), (3, 3)) if not quick else ((13, 1),):
        q, tested, ratio = katz_bound_test(p, k, rng)
        print(f"q={q:4d} monomials={tested:7d} worst |int|/bound = {ratio:.4f}")
        assert ratio <= 1 + 1e-9

    print("\n# identities (1),(2) and LPs.  M_m: all supports S=-S with |S|<=m (floating)")
    print("q        n  explicit   constant        M1        M2        M3        M4"
          "    theta_-    theta_+     n/M3  #LP(3) #LP(4)")
    fields = [(5, 1), (13, 1), (17, 1), (29, 1), (37, 1), (41, 1), (53, 1), (61, 1),
              (73, 1), (89, 1), (97, 1), (101, 1), (109, 1), (113, 1), (5, 3),
              (137, 1), (149, 1), (157, 1), (173, 1), (181, 1), (193, 1), (197, 1),
              (3, 2), (5, 2), (7, 2), (3, 4), (11, 2), (13, 2)]
    if quick:
        fields = [(5, 1), (13, 1), (17, 1), (29, 1), (41, 1), (101, 1), (3, 2), (5, 2), (7, 2), (5, 3)]
    for p, k in fields:
        q, n, explicit, const, best, full, tp, counts, lam = run_lp(p, k, 4, rng)
        label = f"{p}^{k}" if k > 1 else f"{p}"
        print(f"{label:6s} {n:4d} {explicit:9.7f} {const:10.7f} {best[1]:9.7f} {best[2]:9.7f} "
              f"{best[3]:9.7f} {best[4]:9.7f} {full:10.7f} {tp:10.7f} {n / best[3]:8.5f} "
              f"{counts[3]:6d} {counts[4]:6d}")
        r = isqrt(q)
        if r * r == q:
            for v in (explicit, const, best[1], best[2], best[3], best[4], full):
                assert abs(v - (r + 1) / 2) < 1e-7
            assert abs(tp - (r - 1)) < 1e-6

    print("\n# square control, exact integer checks: B=F_r^x in Q, B\\{1} in D_+, weak duality cap n/(r-1)")
    for p, k in ((3, 2), (5, 2), (7, 2), (3, 4), (11, 2), (13, 2), (17, 2), (19, 2), (5, 4), (3, 6)):
        if quick and p ** k > 200:
            continue
        q, r, n, massB, cap, target = square_control_exact(p, k)
        assert cap * 2 == r + 1
        print(f"q={q:4d} r={r:3d} (r mod 4 = {r % 4}) n={n:4d} |B|={massB:3d} cap n/|B|={cap} = (r+1)/2 exact")


if __name__ == "__main__":
    main()
