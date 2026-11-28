"""Round 194 audit: independent recomputation of theta_+ / theta_- for Paley local graphs.

Independent of theta.py and of research/paley-194-nsuniv-field.py:

  field   F_p[x]/(f), f the first monic degree-k polynomial with NO monic factor of
          degree <= k/2 (trial division by every monic polynomial; neither a cycle
          walk nor Rabin's test).  Multiplication by schoolbook product + reduction.
  chi     membership in the explicitly enumerated set {y*y : y != 0} (no log table,
          no Euler criterion).
  Q       h = (first element of multiplicative order q-1)^2; its orbit must have
          exactly n = (q-1)/2 elements, all squares.  s[j] = chi(1 - h^j).
  theta   (a) the DUAL linear programme
                 theta_sigma = 1 + min sum_k y_k,  y >= 0,
                 1 + sum_k y_k cos(2 pi jk/n) = 0  for every j with s(j) = sigma,
              k over 1..n/2 (weights on frequency pairs), solved by HiGHS dual simplex;
          (b) the primal (support) LP, own matrix build, HiGHS dual simplex.
  bounds  rigorous rational lower bounds from the primal point: round to integers at
          scale 10^9, bound every Fourier coefficient below with Arb balls computed
          term by term (arb.cos_pi of exact rationals; NOT acb.dft), repair the
          diagonal.  Upper bounds from theta_+ theta_- = n.

Usage:  .venv/bin/python -B research/paley-194-audit-theta.py 5^3 13^3 7^2 13^2 101 ...
Output: one JSON line per order.
"""

import itertools
import json
import sys
import time
from fractions import Fraction
from math import isqrt, pi, sqrt

import numpy as np
from scipy.optimize import linprog


def polymod(a, f, p):
    """a mod monic f, coefficient lists low degree first."""
    a = list(a)
    k = len(f) - 1
    for d in range(len(a) - 1, k - 1, -1):
        c = a[d] % p
        if c:
            for i in range(k + 1):
                a[d - k + i] = (a[d - k + i] - c * f[i]) % p
    return [x % p for x in a[:k]] + [0] * max(0, k - len(a))


def has_small_factor(f, p):
    k = len(f) - 1
    for d in range(1, k // 2 + 1):
        for tail in itertools.product(range(p), repeat=d):
            g = list(tail) + [1]
            r = polymod(f, g, p)
            if not any(r):
                return True
    return False


def field(p, k):
    if k == 1:
        f = [0, 1]
    else:
        for tail in itertools.product(range(p), repeat=k):
            f = list(tail) + [1]
            if not has_small_factor(f, p):
                break
    q = p ** k

    def enc(c):
        return sum(ci * p ** i for i, ci in enumerate(c))

    def dec(x):
        return [(x // p ** i) % p for i in range(k)]

    def mul(x, y):
        a, b = dec(x), dec(y)
        prod = [0] * (2 * k - 1)
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b):
                    prod[i + j] += ai * bj
        return enc(polymod(prod, f, p)) if k > 1 else (x * y) % p

    def sub(x, y):
        return enc([(a - b) % p for a, b in zip(dec(x), dec(y))])

    return q, f, mul, sub


def sign_sequence(p, k):
    q, f, mul, sub = field(p, k)
    n = (q - 1) // 2
    squares = set(mul(y, y) for y in range(1, q))
    assert len(squares) == n and 0 not in squares
    assert sub(0, 1) in squares, "q must be 1 mod 4"
    # first element whose orbit under multiplication has q-1 elements
    for g in range(2, q):
        orbit, x = 1, g
        while x != 1:
            x = mul(x, g)
            orbit += 1
            if orbit > q:
                raise RuntimeError("not a field")
        if orbit == q - 1:
            break
    h = mul(g, g)
    powers = [1]
    for _ in range(n - 1):
        powers.append(mul(powers[-1], h))
    assert mul(powers[-1], h) == 1 and len(set(powers)) == n and set(powers) == squares
    s = np.zeros(n, dtype=int)
    for j in range(1, n):
        s[j] = 1 if sub(1, powers[j]) in squares else -1
    return q, n, f, g, s


def lp_dual(s, sigma):
    n = len(s)
    ks = np.arange(1, n // 2 + 1)
    js = np.array([j for j in range(1, n // 2 + 1) if s[j] == sigma])
    A = np.cos(2 * pi * (np.outer(js, ks) % n) / n)
    res = linprog(np.ones(len(ks)), A_eq=A, b_eq=-np.ones(len(js)), bounds=(0, None), method="highs-ds")
    if not res.success:
        raise RuntimeError(res.message)
    return 1 + res.fun


def lp_primal(s, sigma):
    n = len(s)
    ks = np.arange(1, n // 2 + 1)
    js = np.array([j for j in range(1, n // 2 + 1) if s[j] == sigma])
    C = np.cos(2 * pi * (np.outer(ks, js) % n) / n)
    res = linprog(-np.ones(len(js)), A_ub=-C, b_ub=np.ones(len(ks)), bounds=(None, None), method="highs-ds")
    if not res.success:
        raise RuntimeError(res.message)
    return 1 - res.fun, js, res.x


def rigorous_lower(n, js, x, scale=10**9, prec=200):
    """Rational lower bound from pair masses x on offsets js (Arb balls, term by term)."""
    from flint import arb, ctx, fmpq

    ctx.prec = prec
    w = [round(scale * float(v)) for v in x]
    worst = None
    cos_cache = {}
    for k in range(1, n // 2 + 1):
        acc = arb(scale)
        for j, wj in zip(js, w):
            r = (int(j) * k) % n
            c = cos_cache.get(r)
            if c is None:
                c = arb(fmpq(2 * r, n)).cos_pi()
                cos_cache[r] = c
            acc += wj * c
        lo = acc.lower()
        worst = lo if worst is None or lo < worst else worst
    repair = max(0, -int(worst.floor().unique_fmpz()))
    total = scale + sum(w) + repair
    return max(Fraction(1), Fraction(total, scale + repair))


def parse(text):
    p, k = (int(t) for t in text.split("^")) if "^" in text else (int(text), 1)
    assert p > 2 and all(p % d for d in range(2, isqrt(p) + 1))
    return p, k


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    rigorous = "--no-rigorous" not in sys.argv
    for text in args:
        t0 = time.time()
        p, k = parse(text)
        q, n, f, g, s = sign_sequence(p, k)
        out = {"order": text, "q": q, "n": n, "modulus_low_first": f, "generator_code": int(g),
               "count_plus": int((s == 1).sum()), "count_minus": int((s == -1).sum()),
               "s_half": int(s[n // 2])}
        dp, dm = lp_dual(s, 1), lp_dual(s, -1)
        pp, jp, xp = lp_primal(s, 1)
        pm, jm, xm = lp_primal(s, -1)
        out.update(theta_plus_dual=dp, theta_minus_dual=dm, theta_plus_primal=pp, theta_minus_primal=pm,
                   product_minus_n=dp * dm - n, delta=dp - sqrt(n), ratio=dp / sqrt(n))
        if rigorous:
            lo_p, lo_m = rigorous_lower(n, jp, xp), rigorous_lower(n, jm, xm)
            out.update(plus_lower=f"{lo_p.numerator}/{lo_p.denominator}",
                       plus_upper=f"{(Fraction(n) / lo_m).numerator}/{(Fraction(n) / lo_m).denominator}",
                       minus_lower=f"{lo_m.numerator}/{lo_m.denominator}",
                       plus_lower_dec=float(lo_p), plus_upper_dec=float(Fraction(n) / lo_m),
                       minus_lower_dec=float(lo_m), minus_upper_dec=float(Fraction(n) / lo_p))
        out["seconds"] = round(time.time() - t0, 1)
        print(json.dumps(out), flush=True)


if __name__ == "__main__":
    main()
