"""Floating diagnostic (unreviewed): ordinary theta of both Paley localization
supports over F_{p^k}, to compare prime, square and odd-prime-power orders.

Usage from the repository root (arguments are p^k with p^k = 1 mod 4):
    .venv/bin/python -B coordination/roadmaps/ppower_theta_diagnostic.py 13^2 5^3 13^3 17^3 5^5

Evidence only: floating LP values from theta.optimize, no interval certificate.
Written for coordination/roadmaps/roadmap-v2-2026-11-24.md."""
import sys, itertools, math
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import theta as T

def field(p, k):
    # elements as tuples of length k (low degree first); find irreducible monic poly
    def mulmod(a, b, mod):
        res = [0]*(2*k-1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b):
                    res[i+j] = (res[i+j] + x*y) % p
        for d in range(2*k-2, k-1, -1):
            c = res[d]
            if c:
                for j in range(k):
                    res[d-k+j] = (res[d-k+j] - c*mod[j]) % p
        return tuple(res[:k])
    q = p**k
    one = tuple([1]+[0]*(k-1))
    for mod in itertools.product(range(p), repeat=k):  # x^k + sum mod[j] x^j
        if k == 1:
            mod = (0,)
        for gen in itertools.islice(itertools.product(range(p), repeat=k), 1, 200):
            # try gen as generator under this modulus
            seen = {}
            x = one
            ok = True
            for e in range(q-1):
                if x in seen or not any(x):
                    ok = False; break
                seen[x] = e
                x = mulmod(x, gen, mod)
            if ok and x == one:
                return seen, mod, gen
    raise RuntimeError("no field found")

def sign_array(p, k):
    log, mod, gen = field(p, k)
    q = p**k
    n = (q-1)//2
    exp = [None]*(q-1)
    for el, e in log.items():
        exp[e] = el
    one = exp[0]
    s = np.zeros(n, dtype=np.int8)
    for j in range(1, n):
        x = exp[2*j]
        y = tuple((a-b) % p for a, b in zip(one, x))
        s[j] = 1 if log[y] % 2 == 0 else -1
    return s

for p, k in [(int(a.split("^")[0]), int(a.split("^")[1])) for a in sys.argv[1:]]:
    q = p**k
    if q % 4 != 1:
        continue
    s = sign_array(p, k)
    n = len(s)
    assert all(s[j] == s[-j] for j in range(1, n))
    out = []
    for sg in (1, -1):
        res = T.optimize(s, sg)
        row = res[0]
        out.append(row.sum())
    print(f"q={p}^{k}={q} n={n} theta_plus={out[0]:.5f} theta_minus={out[1]:.5f} "
          f"plus/sqrt(n)={out[0]/math.sqrt(n):.5f} product/n={out[0]*out[1]/n:.6f}", flush=True)
