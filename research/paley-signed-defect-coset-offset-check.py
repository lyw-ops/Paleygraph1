"""Check the linear coset repair and the finite order-three obstruction."""

from collections import defaultdict
from itertools import combinations, combinations_with_replacement
import json
from math import gcd
from pathlib import Path
import runpy

from flint import fmpz_poly
import numpy as np


HERE = Path(__file__).resolve().parent


def conjugate_pair_remainders(order):
    cyclotomic = fmpz_poly.cyclotomic(order)
    length = cyclotomic.degree()
    remainders = []
    for exponent in range(order):
        polynomial = [0] * order
        polynomial[exponent] += 1
        polynomial[-exponent % order] += 1
        remainder = fmpz_poly(polynomial) % cyclotomic
        remainders.append(tuple(int(remainder[i]) for i in range(length)))
    return remainders


def check_order_three():
    orders = [order for order in range(3, 421, 3) if 420 % order == 0]
    pair_checks = 0
    for order in orders:
        remainders = conjugate_pair_remainders(order)
        for phase in range(3):
            shifted_remainders = {
                r: remainders[(r + phase * (order // 3)) % order]
                for r in range(1, order, 3)
            }
            inverse = defaultdict(list)
            for exponent, remainder in shifted_remainders.items():
                inverse[remainder].append(exponent)
            for first, second in combinations(shifted_remainders, 2):
                pair_checks += 1
                needed = tuple(
                    (-3 if index == 0 else 0) - left - right
                    for index, (left, right) in enumerate(
                        zip(shifted_remainders[first], shifted_remainders[second])
                    )
                )
                for third in inverse.get(needed, []):
                    if third <= second or gcd(order, first, second, third) != 1:
                        continue
                    exponents = (first, second, third)
                    if any(sum(triple) % order == 0
                           for triple in combinations_with_replacement(exponents, 3)):
                        continue
                    raise ValueError(f"unexcluded order-three model: {order}, {exponents}, {phase}")
    return {"orders": orders, "integer_pair_lookups": pair_checks, "survivors": 0}


def check_reciprocal_repair(sign, side, order, residue):
    n = len(sign)
    root_n = np.sqrt(n)
    coset_size = n // order
    support = np.arange(n) % order == residue
    coordinates = np.arange(coset_size)
    model = np.zeros(n)
    amplitude = 1.05 if coset_size > 3 else 0.0
    model[support] = np.maximum(1 + amplitude * np.cos(2 * np.pi * coordinates / coset_size), 0)
    u = 0.999 * root_n * model / model.sum() + 0.001 / root_n
    blocks = np.arange(n).reshape(order, coset_size).T
    forbidden = [block[sign[block] == -side] for block in blocks]
    favorable = np.tile(np.array([len(block) == 0 for block in forbidden]), order)

    inside = np.where(support, u, 0)
    phi_inside = np.fft.ifft(inside, norm="ortho")
    projected = np.fft.fft(np.where(favorable, phi_inside, 0), norm="ortho")
    phi_outside = np.fft.ifft(u - inside, norm="ortho")
    phi = np.fft.ifft(u, norm="ortho")
    phase = np.exp((-2j * np.pi / n) * np.outer(np.flatnonzero(support), np.arange(n)))
    difference = np.zeros(coset_size, dtype=complex)
    for sites in forbidden:
        if len(sites):
            difference += np.mean(phase[:, sites] * (phi_outside - phi)[sites], axis=1)
    difference *= order / root_n
    residual = float(np.max(np.abs(projected[support] - u[support] - difference)))
    if residual > 1e-12:
        raise ValueError("the reciprocal-count identity failed to replay")
    return {
        "sign": side,
        "subgroup_order": order,
        "frequency_coset_residue": residue,
        "linear_repair_residual": residual,
    }


if __name__ == "__main__":
    print(json.dumps(check_order_three()), flush=True)
    shifts = runpy.run_path(str(HERE / "paley-signed-defect-complement-shifts-check.py"))
    for prime, side, order, residue in ((193, 1, 3, 0), (193, 1, 3, 1), (13, -1, 2, 0)):
        sign = np.asarray(shifts["PROFILE"]["CAPS"]["paley_sign"](prime))
        print(json.dumps({"prime": prime, **check_reciprocal_repair(sign, side, order, residue)}),
              flush=True)
