"""Outward interval check of a single weighted reverse-square affine return."""

from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, ctx


def main():
    ctx.prec = 2048
    root = Path(__file__).resolve().parents[1]
    control = run_path(str(root / "coordination/drafts/round-296-square-order-control-check.py"))
    signs = [-int(value) for value in control["square_symbol"](103)]
    n = len(signs)
    T = control["window"](n)
    a, b = isqrt(T), 4 * T
    assert (n, T, a, b) == (5304, 18, 4, 72)

    def kernel(row):
        coefficients = acb.dft(row)
        signed = [s * z for s, z in zip(signs, coefficients, strict=True)]
        # The exact transform is real by symmetry of the multiplier.
        return [z.real for z in acb.dft(signed, inverse=True)]

    def cold_activation(row):
        return [(row[0] ** 2 + 4).sqrt(), *(abs(value) for value in row[1:])]

    def step(row, activation):
        return [(x + k) / 2 for x, k in zip(row, kernel(activation), strict=True)]

    cold = [arb(0)] * n
    warm = cold.copy()
    occupation = cold.copy()
    warm_floor = [arb(4), *([arb(4) / (n * T)] * (n - 1))]
    for t in range(b):
        phi = cold_activation(cold)
        warm_phi = [(y ** 2 + floor).sqrt() for y, floor in zip(warm, warm_floor, strict=True)]
        if t == a:
            prefix = cold
            prefix_depth = [(v - x) / 2 for x, v in zip(cold, phi, strict=True)]
        if t > a:
            occupation = [w + (v + y) / 2 for w, y, v in zip(occupation, warm, warm_phi, strict=True)]
        cold = step(cold, phi)
        warm = step(warm, warm_phi)

    theta = (b - a) / (200 * arb(n).sqrt())
    depth = [arb(0)] * n
    hinge_squared = arb(0)
    sites = []
    for j in range(1, n):
        raw = -cold[j] - abs(prefix[j]) - occupation[j] - theta
        assert raw > 0 or raw < 0, f"unresolved hinge at {j}"
        if raw > 0:
            sites.append(j)
            hinge_squared += raw ** 2
            depth[j] = -cold[j] - prefix_depth[j]
            assert depth[j] > 0

    def mass(row):
        return sum((x ** 2 for x in row), arb(0))

    norm_squared = mass(depth)
    minority = mass(depth[1::2]) / norm_squared
    assert minority < arb(1) / 2
    # A single predetermined shift suffices to test the universal inequality.
    shift = 306
    affine = sum((depth[j] * depth[(2 * j - shift) % n] for j in sites), arb(0)) / norm_squared
    lower = (affine - (2 * minority).sqrt()).max(arb(0)) ** 2 / 8
    k_depth = kernel(depth)
    defect = 1 + sum((depth[j] * k_depth[j] for j in sites), arb(0)) / norm_squared
    assert len(sites) == 57 and defect < arb("0.0310") and lower > arb("0.1137")
    print(f"103^2 reversed, t={shift}, H/N={(hinge_squared / arb(T).sqrt()).sqrt().str(12)}, rows={len(sites)}")
    print(f"minority={minority.str(12)}, return={affine.str(12)}, defect={defect.str(12)}, RHS={lower.str(12)}")


if __name__ == "__main__":
    main()
