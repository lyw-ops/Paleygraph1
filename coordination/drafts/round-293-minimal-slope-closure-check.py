"""Check the exact order counts and the physical slope's Hilbert–Schmidt norm."""

from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from math import gcd, isqrt, prod
from runpy import run_path

from flint import acb, arb, ctx


ctx.prec = 1024
ZERO, ONE = arb(0), arb(1)


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def prime_divisors(n):
    return [d for d in divisors(n) if d > 1 and all(d % k for k in range(2, isqrt(d)+1))]


def valuation(f, p):
    power = 0
    while f % p == 0:
        f //= p
        power += 1
    return power


def totient(n):
    return sum(gcd(i, n) == 1 for i in range(n))


def local_count(p, a, b, c):
    if a != c:
        return totient(p**a) if b == max(a, c) else 0
    if a == 0:
        return int(b == 0)
    if b < a:
        return totient(p**b)
    if b == a:
        return p**(a-1)*(p-2)
    return 0


def order_count(primes, f, e, v):
    return prod(local_count(p, valuation(f, p), valuation(e, p), valuation(v, p))
                for p in primes)


def order(n, x):
    return n//gcd(n, x)


def exact_counts():
    checked = 0
    for q in (1, 8, 9, 12, 15, 18, 24, 30, 36, 45, 60, 90, 120):
        divs, primes = divisors(q), prime_divisors(q)
        targets = [order(q, x) for x in range(q)]
        for gamma in range(q):
            observed = Counter((targets[beta], targets[(beta+gamma) % q]) for beta in range(q))
            for f in divs:
                for e in divs:
                    expected = order_count(primes, f, e, targets[gamma])
                    assert observed[f, e] == expected
                    checked += 1
    print("exact order-count checks", checked)


def orbital_check():
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    fields = ["n", "b", "bank", "slopes", "project", "K", "x", "tests", "intercepts", "heavy"]
    with redirect_stdout(StringIO()):
        data = observer["returned_fields"](base["run"], fields)
    n, bank, slopes, project = (data[k] for k in ("n", "bank", "slopes", "project"))
    assert n == 90 and bank == [2, 3, 5, 6, 9, 10]
    target = {x for x in range(n) if x == 0 or order(n, x) in bank}
    for u in divisors(n):
        q = n//u
        inferred = {1, *(e//gcd(e, u) for e in bank)}
        closure = {(x+j*q) % n for x in target for j in range(u)}
        assert closure == {x for x in range(n) if order(q, x) in inferred}
        assert len(closure) == u*sum(totient(f) for f in inferred)

    u = 6
    q = n//u
    live_orders = {1, *(e//gcd(e, u) for e in bank)}
    modes = [order(q, x) in live_orders for x in range(n)]
    assert sum(modes) == 42
    assert sum(order(n//2, x) <= 15 for x in range(n)) == 42
    assert 2*sum(totient(f) for f in {1, *(e//gcd(e, 2) for e in bank)}) == 26
    possible = divisors(q)
    primes = prime_divisors(q)
    crossings = {v: sum(order_count(primes, f, e, v)
                        for f in live_orders for e in possible if e not in live_orders)
                 for v in possible}
    assert crossings == {1: 0, 3: 4, 5: 2, 15: 5}

    columns = [project([ONE if j == i else ZERO for j in range(n)], modes) for i in range(n)]
    for s in (1, 2, 18):
        slope = slopes[s]
        physical = ZERO
        for column in columns:
            product = base["mul"](slope, column)
            escaped = base["add"](product, project(product, modes), -1)
            physical += base["dot"](escaped, escaped)
        fourier = acb.dft(slope)
        expected = sum((u*crossings[order(q, gamma)]*(abs(x)/n)**2
                        for gamma, x in enumerate(fourier)), ZERO)
        base["zero"](physical-expected)
        print("physical slope at time", s, "squared crossing norm", physical.str(12))

    kernel, tests, orbit = (data[key] for key in ("K", "tests", "x"))
    add, dot, mul, check_zero = (base[key] for key in ("add", "dot", "mul", "zero"))
    adjoint = tests[data["b"]]
    transfer = direct = bulk = ZERO
    for s in reversed(range(data["b"])):
        readout = kernel(adjoint)
        residue_means = [sum(slopes[s][c::u], ZERO)/(n//u) for c in range(u)]
        periodic = [residue_means[i % u] for i in range(n)]
        periodic_product = mul(periodic, readout)
        for cell in add(periodic_product, project(periodic_product, modes), -1):
            check_zero(cell)
        backward = [x/2 for x in add(adjoint, mul(slopes[s], readout))]
        confined = project(backward, modes)
        transfer += dot(orbit[s], add(backward, confined, -1))
        intercept = data["intercepts"][s]
        direct += intercept[0]*readout[0]/2
        bulk += dot(intercept[1:], readout[1:])/2
        adjoint = add(tests[s], confined)
    check_zero(data["heavy"]-transfer-direct-bulk)
    for name, value in (("retained signed window", data["heavy"]), ("high transfer", transfer),
                        ("direct mark", direct), ("bulk", bulk)):
        print(name, value.str(12))


if __name__ == "__main__":
    exact_counts()
    orbital_check()
