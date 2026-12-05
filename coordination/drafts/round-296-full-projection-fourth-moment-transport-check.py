"""Check the fourth-moment bounds for the original projected bank."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import product
from math import gcd
from random import Random
from runpy import run_path

from flint import acb, arb, ctx


ZERO, ONE, TOL = arb(0), arb(1), arb("1e-50")


def leq(x, y):
    assert (x-y).upper() < TOL, (x, y)


def averages(values, period):
    means = [ZERO]*period
    for j, x in enumerate(values):
        means[j % period] += x
    return [mean/(len(values)//period) for mean in means]


def transform_prime(values, p, b):
    other = len(values)//p**b
    previous = averages(values, other)
    result = [previous[j % other] for j in range(len(values))]
    for r in range(1, b+1):
        period = other*p**r
        current = averages(values, period)
        factor = ONE/(2*arb(p**r).sqrt().sqrt())
        result = [out+factor*(current[j % period]-previous[j % len(previous)])
                  for j, out in enumerate(result)]
        previous = current
    return result


def tensor_check():
    rng = Random(216)
    for n, factors in ((16, ((2, 4),)), (27, ((3, 3),)), (25, ((5, 2),)),
                       (720, ((2, 4), (3, 2), (5, 1)))):
        for attempt in range(3):
            values = [arb(rng.randrange(-20, 21)) for _ in range(n)]
            if attempt == 1:
                values = [ONE] + [ZERO]*(n-1)
            if attempt == 2:
                values = [arb(7)]*n
            output = values
            for p, b in factors:
                output = transform_prime(output, p, b)
            squared = sum((x*x for x in values), ZERO)/n
            fourth = sum((y**4 for y in output), ZERO)/n
            leq(fourth, squared**2)
            if attempt == 2:
                leq(squared**2, fourth)
    print("Residue and tensor checks on grids 16, 27, 25, 720")


def mobius(n):
    sign, p = 1, 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            sign = -sign
            if n % p == 0:
                return 0
        p += 1
    return -sign if n > 1 else sign


def ramanujan(e, j):
    common = gcd(e, j)
    return sum(d*mobius(e//d) for d in range(1, common+1) if common % d == 0)


def private_check():
    n = 840
    parts = (
        [ramanujan(3, j)+2*ramanujan(12, j) for j in range(n)],
        [ramanujan(5, j)-ramanujan(10, j) for j in range(n)],
        [ramanujan(7, j)+ramanujan(14, j) for j in range(n)],
    )
    for orders in product(range(len(parts)), repeat=4):
        if any(orders.count(i) == 1 for i in orders):
            a, b, c, d = (parts[i] for i in orders)
            assert sum(x*y*z*w for x, y, z, w in zip(a, b, c, d, strict=True)) == 0
    fourth = sum(sum(values)**4 for values in zip(*parts, strict=True))
    exact = sum(x**4 for row in parts for x in row)
    exact += 6*sum(x*x*y*y for i, left in enumerate(parts)
                   for right in parts[i+1:] for x, y in zip(left, right, strict=True))
    assert fourth == exact
    energy = sum(x*x for row in parts for x in row)
    assert fourth <= Fraction(3*12, n)*energy**2
    print("Exact private-power fourth moment", fourth)


def omega(n):
    count, p = 0, 2
    while p*p <= n:
        if n % p == 0:
            count += 1
            while n % p == 0:
                n //= p
        p += 1
    return count + (n > 1)


def physical_check(prime, T):
    r279 = run_path("research/paley-279-signed-retention-rate-gap-check.py")
    with redirect_stdout(StringIO()):
        state = r279["setup"]()(dict(p=prime, T=T, eta="1/200"))
    n, U, symbol = (state[key] for key in ("n", "U", "symbol"))
    frequencies = acb.dft(U)
    bank, weighted, orders = [], ZERO, set()
    for j, frequency in enumerate(frequencies):
        order = n//gcd(n, j)
        if order*order <= T and order > 1 and symbol[j] == -1:
            bank.append(frequency)
            weighted += arb(4**omega(order))*arb(order).sqrt()*abs(frequency)**2/n
            orders.add(order)
        else:
            bank.append(acb(0))
    projected = acb.dft(bank, inverse=True)
    assert all(z.imag.contains(0) for z in projected)
    fourth_squared = sum((z.real**4 for z in projected), ZERO).sqrt()
    bound = weighted/arb(n).sqrt()
    leq(fourth_squared, bound)
    print("p=", prime, "actual bank orders", sorted(orders), "fourth norm squared",
          fourth_squared.str(10), "energy bound", bound.str(10))
    return orders


if __name__ == "__main__":
    ctx.prec = 1024
    tensor_check()
    private_check()
    low_orders = physical_check(389, 6)
    other_orders = physical_check(1609, 10)
    assert low_orders and other_orders and len(low_orders | other_orders) > 1
