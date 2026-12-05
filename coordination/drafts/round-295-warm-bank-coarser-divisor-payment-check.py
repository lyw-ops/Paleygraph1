"""Check the coarser-grid inequalities and genuine Paley sign examples."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd, isqrt
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")

    def ray(signs):
        d = len(signs)
        entries = [sum((s*(2*arb.pi()*u*c/d).cos() for u, s in enumerate(signs)), zero)/d for c in range(d)]
        off = zero
        for value in entries[1:]:
            off = off.max(-value)
        denominator = one+entries[0]+off
        assert denominator.lower() > 0
        return (one+d*off)/denominator, 2/denominator-one

    def check_even_counts(signs):
        e = len(signs)
        assert e % 2 == 0
        d = e//2
        for j in range(1, e):
            if j != d:
                assert signs[2*j % e] == signs[j]*signs[(j+d) % e]
        positives = signs.count(1)
        assert 4*positives >= e-2
        if d % 2 and e > 2:
            exact_negatives = sum(gcd(j, e) == 1 and signs[j] == -1 for j in range(1, e))
            assert exact_negatives <= 2*signs[::2].count(1)

    with redirect_stdout(StringIO()):
        data = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, y, floor = (data[key] for key in ("n", "y", "floor"))
    kernel, symbol = (data["f"]["s"][key] for key in ("K", "symbol"))
    assert n == 90
    divisors = [d for d in range(1, n+1) if n % d == 0]
    grid = {d: symbol[::n//d] for d in divisors}
    constants = {d: ray(signs) for d, signs in grid.items() if d > 1}
    for e in divisors:
        if e % 2 == 0:
            check_even_counts(grid[e])

    def class_sums(row, d):
        return [sum(row[c::d], zero) for c in range(d)]

    def projected_norm(sums):
        return len(sums)*sum((value*value for value in sums), zero)/n

    activation = [[((v**2+4*(one if i == 0 else floor)).sqrt()-v)/2 for i, v in enumerate(row)] for row in y]
    checked = 0
    for start, end in ((0, 1), (16, 17)):
        F = [(activation[start][i]+activation[end][i])/2 for i in range(n)]
        mu = sum(F, zero)/arb(n).sqrt()
        centered = [v-mu/arb(n).sqrt() for v in F]
        K = kernel(F)
        plus = [(a+b)/2 for a, b in zip(centered, K, strict=True)]
        minus = [(a-b)/2 for a, b in zip(centered, K, strict=True)]
        norms = {d: projected_norm(class_sums(F, d)) for d in divisors}
        positive_norm = sum((v*v for v in plus), zero)
        for e in divisors:
            for d in divisors:
                if e % d == 0:
                    assert (arb(e)/d*norms[d]-norms[e]).lower() > -tol
                    gamma = constants[d][0] if d > 1 else one
                    bound = arb(e)/d*gamma*(mu**2+2*positive_norm)
                    assert (bound-norms[e]).lower() > -tol
                    checked += 1
            if e > 1:
                gamma, rho = constants[e]
                rhs = rho*projected_norm(class_sums(plus, e))+(gamma-one)*mu**2
                assert (rhs-projected_norm(class_sums(minus, e))).lower() > -tol
            if e >= 4 and e % 2 == 0:
                d = e//2
                peak = max((v for v in class_sums(F, d)), key=float)
                excess = (2*peak/arb(n).sqrt()-mu).max(zero)
                assert (positive_norm-grid[d].count(1)*excess*excess).lower() > -tol
    print("actual warm coarser-to-finer comparisons", checked)

    p, generator = 3529, 17
    assert all(p % j != 0 for j in range(2, isqrt(p)+1))
    assert p-1 == 2**3*3**2*7**2
    assert all(pow(generator, (p-1)//q, p) != 1 for q in (2, 3, 7))

    def signs(d):
        root = pow(generator, (p-1)//d, p)
        return [0]+[1 if pow((1-pow(root, j, p)) % p, (p-1)//2, p) == 1 else -1 for j in range(1, d)]

    coarse, fine = signs(18), signs(36)
    assert coarse == fine[::2] and coarse == [0]+[1]*17
    check_even_counts(coarse)
    check_even_counts(fine)
    exact_negatives = sum(gcd(j, 36) == 1 and fine[j] == -1 for j in range(1, 36))
    assert exact_negatives == 8
    factor, _ = ray(fine)
    assert factor.lower() > 7
    print("p", p, "fine order 36 negative multiplicity", exact_negatives,
          "direct factor", factor.str(15), "factor via order 18", 2)


if __name__ == "__main__":
    main()
