"""Replay the parallel-coset exterior probe on genuine Paley endpoints."""

from math import gcd
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    case = setup(dict(p=181, T=5, eta="1/200"))
    n, K, dot = (case[key] for key in ("n", "K", "dot"))
    rows = set(case["S"])
    assert rows

    def equal(left, right):
        error = left-right
        assert error.contains(0) and abs(error) < tolerance, error

    def coset(order, shift):
        stride = n//order
        return set(range(shift % stride, n, stride))

    def restriction(field, sites):
        return [value if i in sites else zero for i, value in enumerate(field)]

    fields = (case["neg"][case["b"]], case["U"])
    checked = 0
    for order in (5, 6, 9):
        stride = n//order
        parallel = [coset(order, offset) for offset in range(stride)]
        for offset in sorted({i % stride for i in rows}):
            core = parallel[offset]
            exterior = set(range(n))-core
            e = restriction([one/arb(order).sqrt()]*n, core)
            h = K(e)
            kappa = dot(e, h)
            for cell in parallel:
                anchor = min(cell)
                for i in cell:
                    equal(h[i], h[anchor])
            for i in core:
                equal(h[i], kappa*e[i])
            for i in core & rows:
                equal(case["U"][i], case["gap"][i]+case["theta"]+case["omega"][i]
                      +case["x"][case["a"]][i].max(zero))

            returns = []
            for field in fields:
                phase = [value+image for value, image in zip(field, K(field), strict=True)]
                observed = -dot(h, restriction(field, exterior))
                equal(observed, (1+kappa)*dot(e, field)-dot(e, phase))
                returns.append(observed)

            for donor_orders in ((2,), (3, 10), (5, 9), (6, 15)):
                donors = [coset(size, offset+index) for index, size in enumerate(donor_orders)]
                mask = set.union(*donors) & exterior
                densities = [arb(len(cell & mask))/order for cell in parallel]
                for cell in parallel:
                    for size, donor in zip(donor_orders, donors, strict=True):
                        assert len(cell & donor) in (0, gcd(order, size))
                bound = min(order, sum(gcd(order, size) for size in donor_orders))
                assert all(len(cell & mask) <= bound for cell in parallel)
                moment = sum((density*sum((h[i]**2 for i in cell), zero)
                              for density, cell in zip(densities, parallel, strict=True)), zero)
                equal(moment, dot(restriction(h, mask), restriction(h, mask)))
                for field in fields:
                    signed = sum((abs(h[i]*field[i]) for i in mask), zero)
                    norm2 = sum((field[i]**2 for i in mask), zero)
                    assert signed**2-norm2*moment < tolerance
                    assert signed**2-norm2*bound/order < tolerance
                    checked += 1

            print(f"order={order} offset={offset} receiving={len(core & rows)} "
                  f"1+kappa={(1+kappa).str(10)} "
                  f"terminal={returns[0].str(10)} displacement={returns[1].str(10)}")
    print(f"{checked} endpoint and donor-mask bounds checked with 1024-bit Arb intervals")


if __name__ == "__main__":
    main()
