"""Outward certificate at q=17^2 for a credited receiver with R > (-w)_+."""
import json
from math import isqrt
import runpy

from flint import acb, arb, ctx

ctx.prec = 160
p, nonsquare = 17, 3
n = (p * p - 1) // 2
T = next(t for t in range(1, n) if t**3 >= n)
a, b = isqrt(T), 4 * T
root_n = arb(n).sqrt()
site = 117
alpha = arb(2 * b - 1) / (2 * b + 1)
unit = (1, 0)


def times(left, right):
    x, y = left
    u, v = right
    return ((x * u + nonsquare * y * v) % p, (x * v + u * y) % p)


def power(base, exponent):
    result = unit
    while exponent:
        if exponent % 2:
            result = times(result, base)
        base = times(base, base)
        exponent //= 2
    return result


assert pow(nonsquare, (p - 1) // 2, p) == p - 1
assert n == 144 and 2 * n == 2**5 * 3**2
generator = next((x, y) for y in range(1, p) for x in range(p)
                 if all(power((x, y), 2 * n // factor) != unit for factor in (2, 3)))
assert power(generator, 2 * n) == unit
symbol = []
for index in range(n):
    x, y = power(generator, 2 * index)
    difference = ((1 - x) % p, -y % p)
    if difference == (0, 0):
        symbol.append(0)
    else:
        character = power(difference, n)
        assert character in (unit, (p - 1, 0))
        symbol.append(1 if character == unit else -1)
assert symbol[0] == 0 and symbol[1:] == symbol[:0:-1]
domain = runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")
assert symbol == [int(x) for x in domain["square_symbol"](p)]


def apply(row):
    return [v.real for v in acb.dft(
        [x * s for x, s in zip(acb.dft(row), symbol)], inverse=True
    )]


def activate(row, floor):
    return [(x*x + 4 * omega).sqrt() if omega else abs(x)
            for x, omega in zip(row, floor)]


def norm_upper(row):
    # Use absolute upper endpoints before squaring, keeping this sum nonnegative.
    return sum(abs(x).upper()**2 for x in row).sqrt().upper()


def next_midpoint(row, radius, floor):
    values = [(x + y) / 2 for x, y in zip(row, apply(activate(row, floor)))]
    increment = norm_upper([x.rad() for x in values])
    return [x.mid() for x in values], (radius + increment).upper()


cold = [arb(0)] * n
warm = [arb(0)] * n
cold_radius = arb(0)
warm_radius = arb(0)
cold_floor = [arb(1)] + [arb(0)] * (n - 1)
warm_floor = [arb(1)] + [arb(1) / (n * T)] * (n - 1)
credit = arb(0)
for s in range(b):
    if s == a:
        credit += abs(cold[site] + arb(0, cold_radius))
    if s > a:
        credit += (activate([warm[site]], [warm_floor[site]])[0] + warm[site]) / 2
        credit += arb(0, warm_radius)
    cold, cold_radius = next_midpoint(cold, cold_radius, cold_floor)
    warm, warm_radius = next_midpoint(warm, warm_radius, warm_floor)
terminal_negative = -(cold[site] + arb(0, cold_radius))
assert terminal_negative > 0

midpoint = cold[:]
for _ in range(1000):
    midpoint = [(alpha * x).mid() for x in apply(activate(midpoint, cold_floor))]
image = [alpha * x for x in apply(activate(midpoint, cold_floor))]
residual = norm_upper([x - y for x, y in zip(image, midpoint)])
fixed_radius = (residual / (1 - alpha)).upper()
assert fixed_radius < arb("1e-14")
fixed_negative = -(midpoint[site] + arb(0, fixed_radius))
assert fixed_negative > 0

output = {"q": p*p, "generator": list(generator), "site": site,
          "a": a, "b": b, "T": T, "precision_bits": ctx.prec,
          "cold_radius": str(cold_radius), "warm_radius": str(warm_radius),
          "fixed_radius": str(fixed_radius), "credit": str(credit),
          "cold_negative": str(terminal_negative), "fixed_negative": str(fixed_negative)}
for denominator, bounds in ((200, ("0.8279","0.8281")), (1000, ("0.8086","0.8089"))):
    credited = terminal_negative - credit - (b - a) / (denominator * root_n)
    ratio = fixed_negative / credited
    assert credited > fixed_negative > 0
    assert arb(bounds[0]) < ratio < arb(bounds[1])
    # The orbit and fixed point are invariant under inversion, as is the credit.
    output[str(denominator)] = {"credited": str(credited), "ratio": str(ratio),
                                "weak_mass_div_sqrt_T_at_site_pair": str(2 * credited**2 / arb(T).sqrt())}
print(json.dumps(output, indent=2))
