"""Replay the shift elimination and genuine quotient Fourier restriction."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from math import gcd, isqrt
from runpy import run_path

from flint import acb, arb, ctx


def signs(p, primitive, order):
    root = pow(primitive, (p-1)//order, p)
    assert pow(root, order, p) == 1
    assert all(pow(root, j, p) != 1 for j in range(1, order))
    residues = [pow((1-pow(root, k, p)) % p, (p-1)//2, p) for k in range(order)]
    return [1 if r == 1 else -1 if r == p-1 else 0 for r in residues]


def roots(order):
    return [acb(0, 2*arb.pi()*u/order).exp() for u in range(order)]


def transform(atoms, unit, u):
    return sum((amount*unit[(position*u) % len(unit)] for position, amount in atoms.items()), acb(0))


def group_atoms(atoms, order):
    grouped = {}
    for position, amount in atoms.items():
        key = position % order
        grouped[key] = grouped.get(key, arb(0))+amount
    return grouped


def equal(left, right):
    residual = left-right
    assert residual.contains(0) and abs(residual).upper() < arb("1e-48"), residual


def sampled_bound(atoms, q, positive):
    unit = roots(q)
    rho = Fraction(len(positive), q)
    density = rho/2
    values = {u: abs(transform(atoms, unit, u)) for u in positive}
    energy = (sum((value**2 for value in values.values()), arb(0))/q).sqrt()
    level = energy*(2*arb(rho.denominator)/rho.numerator).sqrt()
    small = {u for u, value in values.items() if value.upper() < level.lower()}
    assert Fraction(len(small), q) >= density
    distinguished = max(atoms, key=atoms.get)
    amount = atoms[distinguished]
    remaining = {c: acb(v) for c, v in atoms.items()}
    constant = (arb(rho.numerator)/(2*rho.denominator)).sqrt()
    trail = []

    for eliminated in (c for c in atoms if c != distinguished):
        difference = distinguished-eliminated
        assert q//gcd(q, difference) >= 4/density
        permitted = []
        for t in range(q):
            r = difference*t % q
            if Fraction(min(r, q-r), q) >= density/8:
                permitted.append(t)
        assert Fraction(q-len(permitted), q) <= density/2
        shift = max(permitted, key=lambda t: sum((u+t) % q in small for u in small))
        small = {u for u in small if (u+shift) % q in small}
        assert Fraction(len(small), q) >= density**2/2
        remaining = {c: v*(unit[c*shift % q]-unit[eliminated*shift % q])
                     for c, v in remaining.items() if c != eliminated}
        level *= 2
        for u in small:
            assert (abs(transform(remaining, unit, u))-level).upper() < arb("1e-48")
        constant *= arb(density.numerator)/(4*density.denominator)
        trail.append((shift, len(small)))
        density = density**2/2
    assert (energy-constant*amount).lower() >= 0
    print("positive frequency density", rho, "elimination shifts and overlaps", trail)
    print("sampled norm", energy.str(12), "lower certificate", (constant*amount).str(12))


def static_grid():
    p, primitive, e, d = 65537, 3, 1024, 2
    assert all(p % j for j in range(2, isqrt(p)+1))
    assert pow(primitive, (p-1)//2, p) == p-1
    q = e//d
    fine = {0: arb(1)/4, e//2: arb(1)/4, 1: arb(1)/4, e-1: arb(1)/4}
    grouped = group_atoms(fine, q)
    symbol = signs(p, primitive, e)
    positive = [k for k, sign in enumerate(signs(p, primitive, q)) if sign == 1]
    assert len(positive) >= q/4-1/2
    small_unit, large_unit = roots(q), roots(e)
    for k in range(q):
        assert (symbol[d*k] == 1) == (k in positive)
        equal(abs(transform(fine, large_unit, d*k)-transform(grouped, small_unit, k)), 0)
    print(f"genuine symbol p={p} e={e} q={q}, prescribed nonnegative core")
    sampled_bound(grouped, q, positive)


def physical_grid():
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, y = (fixture[key] for key in ("n", "a", "m", "y"))
    e, q = 18, 9
    symbol = [fixture["f"]["s"]["symbol"][u*n//e] for u in range(e)]
    positive = [k for k in range(q) if symbol[2*k] == 1]
    assert sum(symbol[u] == -1 for u in range(e) if gcd(u, e) == 1) <= 2*len(positive)
    fine_unit, coarse_unit = roots(e), roots(q)
    for s in (a-1, m-1):
        fine = {c: (-sum(y[s][c::e], arb(0))).nonnegative_part()/arb(n//e).sqrt()
                for c in range(e)}
        folded = group_atoms(fine, q)
        fine_energy = sum((abs(transform(fine, fine_unit, 2*k))**2 for k in positive), arb(0))/e
        coarse_energy = sum((abs(transform(folded, coarse_unit, k))**2 for k in positive), arb(0))/q
        equal(fine_energy, coarse_energy/2)
        print(f"p=181 warm endpoint clock={s} folded positive energy", fine_energy.str(12))


if __name__ == "__main__":
    ctx.prec = 1024
    static_grid()
    physical_grid()
