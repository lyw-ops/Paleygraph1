"""Measure distinct-shift fourth moments on the actual credited receivers."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
DAMPED = runpy.run_path(str(HERE / "paley-damped-window-certificate.py"))
ORBIT = DAMPED["ORBIT"]
sq = ORBIT["sq"]
total = ORBIT["total"]
dct = ORBIT["evenfft"]


def fourth_moments(n, kernel, column, receiver, delete_outputs):
    energy = sq(receiver)
    if energy == 0:
        return dict(energy=0.0, size=0)

    profile = receiver / sqrt(energy)
    x = sqrt(n) * kernel(profile)
    p2, p3, p4 = [dct(dct(column**power) * dct(profile**power)) / n for power in (2, 3, 4)]
    assert np.allclose(x, dct(dct(column) * dct(profile)) / n, rtol=1e-9, atol=1e-9)
    distinct = x**4 - 6 * x**2 * p2 + 3 * p2**2 + 8 * x * p3 - 6 * p4
    repeated = 6 * x**2 * p2 - 3 * p2**2 - 8 * x * p3 + 6 * p4
    full_negative = np.maximum(-np.r_[x, x[-2:0:-1]], 0)
    selected = np.argpartition(full_negative, n - delete_outputs)[-delete_outputs:]
    full_distinct = np.r_[distinct, distinct[-2:0:-1]]
    retained_distinct = (full_distinct.sum() - full_distinct[selected].sum()) / n
    full_negative[selected] = 0

    if n <= 20:
        full_profile = np.r_[profile, profile[-2:0:-1]]
        full_column = np.r_[column, column[-2:0:-1]]
        for row in range(len(profile)):
            symmetric = np.zeros(5)
            symmetric[0] = 1
            for value in full_profile * full_column[(row - np.arange(n)) % n]:
                symmetric[1:] += value * symmetric[:-1]
            assert abs(distinct[row] - 24 * symmetric[4]) < 1e-10

    return dict(
        energy=energy, size=int(total((receiver > 0).astype(float))),
        profile_l1=total(profile), fourth=total(x**4) / n,
        negative_fourth=total(np.maximum(-x, 0)**4) / n,
        distinct_fourth=total(distinct) / n, repeated_fourth=total(repeated) / n,
        independent_fourth=((2*n+1) / n)**2 / 4 * (3 - 1.5 * total(profile**4)),
        deleted_outputs=delete_outputs, retained_distinct_fourth=float(retained_distinct),
        retained_negative_fourth=float((full_negative**4).mean()),
    )


def replay(n, sign, eta):
    scale = round(n ** (1 / 3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4 * scale
    d = b - a
    q = d / sqrt(n)
    kernel = ORBIT["kernel"](n, sign)
    w, _ = DAMPED["solve"](kernel, len(sign), b)
    stationary_activation = (ORBIT["activation"](w) - w) / 2
    mark = np.zeros_like(w)
    mark[0] = 1
    column = sqrt(n) * kernel(mark)
    if n <= 20:
        full_column = np.r_[column, column[-2:0:-1]]
        indices = np.arange(n)
        entries = full_column[(indices[:, None] - indices) % n]
        tensor = np.einsum("hi,hj,hk,hl->ijkl", entries, entries, entries, entries) / n
        assert abs(tensor.sum()) < 1e-9
        assert np.isclose((tensor**2).sum(), ((n - 1)**4 + n - 1) / n, rtol=1e-12)

    floors = np.full_like(w, 1 / (scale * n))
    floors[0] = 1
    state = np.zeros_like(w)
    credit = np.zeros_like(w)
    for t in range(b):
        phi = np.sqrt(state**2 + 4 * floors)
        if t == a:
            early = state.copy()
        if t > a:
            credit += (phi + state) / 2
        state = (state + kernel(phi)) / 2

    phi = np.sqrt(state**2 + 4 * floors)
    velocity = (kernel(phi) - state) / 2
    g = total(phi) / (2 * sqrt(n))
    mass_identity_residual = abs(g**2 - 1 - (1 - 1/n)/scale + total(state * velocity) + sq(velocity))
    assert mass_identity_residual < 1e-9

    tail = np.maximum(np.maximum(-state, 0) - np.abs(early) - credit - eta * q, 0)
    tail[0] = 0
    static_hinge = np.maximum(stationary_activation - eta * q, 0)
    static_hinge[0] = 0
    overlap = np.minimum(tail, (d - 1) / (b + 1) * stationary_activation)
    delete_outputs = min(scale, n - 1)
    return dict(
        T=scale, eta=eta, terminal_mass=g, station_energy=sq(w),
        mass_identity_residual=mass_identity_residual,
        tail=fourth_moments(n, kernel, column, tail, delete_outputs),
        static=fourth_moments(n, kernel, column, static_hinge, delete_outputs),
        stationary_overlap=fourth_moments(n, kernel, column, overlap, delete_outputs),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if args.eta < 0:
        parser.error("eta must be nonnegative")
    for order in args.primes:
        n, sign = ORBIT["field"](order)
        print(json.dumps(dict(order=order, **replay(n, sign, args.eta))), flush=True)
    for root in args.square_roots:
        full_sign = DAMPED["square_field_sign"](root)
        n = len(full_sign)
        sign = full_sign[:n // 2 + 1]
        for direction in (1, -1):
            print(json.dumps(dict(
                order=root**2, square_root=root, direction=direction, **replay(n, direction * sign, args.eta),
            )), flush=True)


if __name__ == "__main__":
    main()
