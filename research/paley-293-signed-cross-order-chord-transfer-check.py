"""Bounded cyclic-order checks and an outward replay on the archived prime orbit."""
from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path
import sys


def order(index, size):
    return size // gcd(index, size)


def affine_row(series, start, stop, s):
    size = stop - start
    center2 = start + stop - 1
    offsets = [2 * j - center2 for j in range(start, stop)]
    den = sum(t * t for t in offsets)
    shape = [Fraction(1, size) for _ in offsets]
    if den:
        shape = [v + Fraction((2*s-center2)*t, den) for v, t in zip(shape, offsets)]
    return [
        sum(data * v.numerator / v.denominator for data, v in zip(col, shape))
        for col in zip(*series[start:stop], strict=True)
    ]


def exact():
    cases = 0
    for n in range(2, 101):
        for u in range(1, n + 1):
            if n % u:
                continue
            size = n // u
            for a in range(size):
                for b in range(size):
                    e, f = order(a, size), order(b, size)
                    v = order(a-b, size)
                    assert lcm(e, f) == lcm(f, v)
                    assert order(a, n) // gcd(order(a, n), u) == e
                    cases += 1
            for cutoff in {1, max(1, size//3), size}:
                low = {i for i in range(n) if order(i, size) <= cutoff}
                assert len(low) <= u * cutoff * sum(size % d == 0 for d in range(1, size+1))
                assert {(i+size) % n for i in low} == low
    for size in range(1, 17):
        series = [[Fraction(j*j), Fraction(3-2*j)] for j in range(size)]
        fit = [affine_row(series, 0, size, j) for j in range(size)]
        err = [row[0]-f[0] for row, f in zip(series, fit)]
        assert sum(err) == sum(j*v for j, v in enumerate(err)) == 0
        assert all(row[1] == f[1] for row, f in zip(series, fit))
    print(cases, "quotient-order triples; affine moment identities at lengths 1..16")


def prime_geometry():
    from flint import arb, ctx, fmpz
    ctx.prec = 256
    p = 2**64 - 2**32 + 1
    primes = (2, 3, 5, 17, 257, 65537)
    # Lucas primality criterion, with the complete factorization of p-1.
    assert p-1 == 2**32 * 3 * 5 * 17 * 257 * 65537
    assert all(all(v % j for j in range(2, isqrt(v)+1)) for v in primes)
    assert pow(7, p-1, p) == 1
    assert all(gcd(pow(7, (p-1)//v, p)-1, p) == 1 for v in primes)
    n, t = (p-1)//2, 2**21
    assert (t-1)**3 < n <= t**3
    divisors = [1]
    for v, exp in zip(primes, (31, 1, 1, 1, 1, 1), strict=True):
        divisors = [d*v**j for d in divisors for j in range(exp+1)]
    bound = arb(n).sqrt() / (len(divisors)*arb(t+2).log()**2)
    cutoff = int(bound.floor().unique_fmpz())
    bank_max, u = isqrt(t), 1
    for first in sorted(divisors):
        grown = lcm(u, first)
        if grown > cutoff//bank_max:
            break
        u = grown
    new_cut = cutoff//u
    kept = [d for d in divisors if d//gcd(d,u) <= new_cut]
    assert all(d in kept for d in divisors if d <= bank_max)
    rank = sum(int(fmpz(d).euler_phi()) for d in kept)
    old_rank = sum(int(fmpz(d).euler_phi()) for d in divisors if d <= cutoff)
    assert rank <= old_rank <= len(divisors)*cutoff
    print("prime geometry", p, "cutoffs", cutoff, new_cut, "subgroup", u,
          "first excluded divisor", first, "ranks", old_rank, rank)


def interval():
    from flint import arb
    root = Path("research")
    old = run_path(str(root / "paley-292-joint-pooled-window-credit-verify.py"))
    old["run"]()  # verifies both original lens controls, comparator, Gram and source trace
    # Independent R292 forward reconstruction supplies the certified enlarged-class lift.
    fixture = run_path("coordination/drafts/round-292-audit-forward-arb.py")
    x, y, n, b, a, K = (fixture[key] for key in ("x", "y", "n", "b", "a", "K"))
    add, dot, mul, zero, project = (fixture[key] for key in ("add", "dot", "mul", "zero", "proj"))
    omega, par, window = (fixture[key] for key in ("omega", "par", "B"))
    z = arb(0)
    assert (n, a, b) == (90, 2, 20)
    delta = [add(x[j+1], x[j], -1) for j in range(b)]
    for lag in range(1, b):
        diffs = [add(delta[j+lag], delta[j], -1) for j in range(b-lag)]
        assert sum((dot(d,d) for d in diffs), z) < dot(x[lag], x[lag])
    g = [-omega*v/n for v in par]
    tests = [[z]*n for _ in range(b+1)]
    for u, sign in [(a, 1), (b, -1)]:
        for j in (u-1, u):
            tests[j] = add(tests[j], g, arb(sign)/2)
    results = []
    for subgroup, cutoff in ((1, 10), (1, 20), (2, 10)):
        size = n // subgroup
        low = [order(i, size) <= cutoff for i in range(n)]
        keep = lambda data: project(data, low)
        lam = tests[b]
        leaks = [[z]*n for _ in range(b)]
        direct = bulk = periodic = parity_edge = late = z
        for s in reversed(range(b)):
            cold = [(x[s][0]**2+4).sqrt(), *map(abs, x[s][1:])]
            warm = [(v*v+(4 if i == 0 else arb(4)/(5*n))).sqrt() for i,v in enumerate(y[s])]
            d = [(v+w)/(e+f) for v,w,e,f in zip(x[s], y[s], cold, warm, strict=True)]
            rho = add(cold, mul(d, x[s]), -1)
            k = K(lam)
            prod = mul(d, k)
            h = [v/2 for v in add(prod, keep(prod), -1)]
            leaks[s] = h
            if s >= b-2:
                late += dot(x[s], h)
            high = add(x[s], keep(x[s]), -1)
            coeff = dot(d, par)/n
            periodic += coeff*dot(high, mul(par, k))/2
            if subgroup == 1:
                f = 9 if cutoff == 10 else 15
                assert {order(i,n) for i in range(n) if low[i] and not low[(i+n//2)%n]} == {f}
                vk = project(k, [order(i,n) == f for i in range(n)])
                vx = project(x[s], [order(i,n) == 2*f for i in range(n)])
                parity_edge += coeff*dot(vx, mul(par, vk))/2
            else:
                means = [sum(d[c::2], z)/(n//2) for c in range(2)]
                per_k = [means[i%2]*v for i,v in enumerate(k)]
                for val in add(per_k, keep(per_k), -1):
                    zero(val)
            direct += rho[0]*k[0]/2
            bulk += dot(rho[1:], k[1:])/2
            lam = add(tests[s], [(v+w)/2 for v,w in zip(lam, keep(prod), strict=True)])
        flux = sum((dot(v,h) for v,h in zip(x[:b], leaks, strict=True)), z)
        zero(window-flux-direct-bulk)
        if subgroup == 1:
            zero(periodic-parity_edge)
            assert not periodic.contains(0)
        else:
            zero(periodic)
        # A separate finite block width four makes the moment projection nontrivial.
        cuts = (0,2,6,10,14,15,18,20)
        slow = fast = z
        for start, stop in zip(cuts[:-1], cuts[1:], strict=True):
            for s in range(start, stop):
                ah = affine_row(leaks, start, stop, s)
                ax = affine_row(x, start, stop, s)
                slow += dot(x[s], ah)
                fast += dot(add(x[s], ax, -1), leaks[s])
        zero(flux-slow-fast)
        results.append((flux, direct+bulk))
        print("subgroup",subgroup,"cutoff",cutoff,"rank",sum(low),"flux",flux.str(14),
              "parity",periodic.str(14),"late",late.str(14),
              "slow",slow.str(14),"fast",fast.str(14))
    for flux, work in results[:-1]:
        zero(flux-results[-1][0]-(results[-1][1]-work))


if __name__ == "__main__":
    exact()
    if sys.argv[1:] == ["--interval"]:
        prime_geometry()
        interval()
    elif sys.argv[1:]:
        raise SystemExit("usage: script.py [--interval]")
