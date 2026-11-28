"""Replay the cross-block contact identities on the original credited orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign

TOL = 5e-11


def check(n, sign, eta, early_blocks):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b-a
    tau = 1/T
    K = ORBIT["kernel"](n, sign)
    counts = np.full(len(sign), 2)
    counts[[0, -1]] = 1
    bulk = counts.copy()
    bulk[0] = 0
    offsets = np.full(len(sign), 4*tau/n)
    offsets[0] = 4

    blocks = d//max(1, a//2) if early_blocks else max(2, round(T**0.2))
    edges = a + (d*np.arange(blocks+1))//blocks
    lengths = np.diff(edges)
    assert lengths.max() <= 2*lengths.min()
    weights = lengths/d
    z = np.zeros(len(sign))
    energies = [0.0]
    for _ in range(a):
        z = (z + K(np.sqrt(z*z + offsets)))/2
        energies.append(ORBIT["sq"](z))
    initial = z
    initial_plus = (np.sqrt(z*z + offsets) + z)/2

    state, displacement, plus, minus = [], [], [], []
    for length in lengths:
        start = z
        state_sum = np.zeros_like(z)
        activation_sum = np.zeros_like(z)
        for _ in range(length):
            phi = np.sqrt(z*z + offsets)
            state_sum += z
            activation_sum += phi
            z = (z + K(phi))/2
            energies.append(ORBIT["sq"](z))
        state.append(state_sum/length)
        plus.append((activation_sum + state_sum)/(2*length))
        minus.append((activation_sum - state_sum)/(2*length))
        displacement.append((z-start)/length)
    end = z
    M = 1 + max(energies)

    def with_window(rows):
        rows = np.asarray(rows)
        return np.vstack((rows, weights @ rows))

    def gram(left, right, measure=counts):
        return (left*measure) @ right.T

    def project(rows, side):
        return (rows - (rows @ counts)[:, None]/n + side*np.stack([K(row) for row in rows]))/2

    Z, D, U, V = map(with_window, (state, displacement, plus, minus))
    g = (U @ counts)/sqrt(n)
    np.testing.assert_allclose(g, (V @ counts)/sqrt(n), atol=TOL, rtol=0)
    roots_plus, roots_minus = U[:, 0], V[:, 0]
    overlap = gram(U, V, bulk)
    masses = np.outer(g, g)
    roots = np.outer(roots_plus, roots_minus)
    signed = gram(project(Z, 1), project(D, 1)) + gram(project(D, -1), project(Z, -1))
    remainder = gram(D, D) + masses - roots
    exact_error = np.max(np.abs(overlap-signed-remainder))
    assert exact_error < TOL

    inverse_lengths = 1/np.r_[lengths, d]
    epsilon = tau + (9*M/4)*np.add.outer(inverse_lengths, inverse_lengths)
    epsilon += 4*M*np.outer(inverse_lengths, inverse_lengths)
    assert np.all(roots <= 1+epsilon+TOL)
    assert np.all(roots.diagonal() >= 1-TOL)
    for root in (roots_plus, roots_minus):
        ratio = root[:, None]/root
        assert np.all(ratio <= 1+epsilon+TOL)
        assert np.all(ratio >= 1/(1+epsilon)-TOL)
    assert np.all(np.abs(g-1) <= epsilon.diagonal()+TOL)

    def contrast(matrix):
        return matrix[:-1, :-1] - matrix[:-1, -1:] - matrix[-1:, :-1] + matrix[-1, -1]

    contrast_error = np.max(np.abs(contrast(overlap)-contrast(signed)-contrast(remainder)))
    assert contrast_error < TOL
    signed_partition = -(weights @ contrast(signed).diagonal())
    partition_error = -(weights @ contrast(remainder).diagonal())
    diagonal = weights @ overlap.diagonal()[:-1]
    assert abs(overlap[-1, -1] - diagonal - signed_partition - partition_error) < TOL

    L = int(lengths.min())
    floor = tau*(1-1/n)
    diagonal_bound = sum(energies[1:min(2*L, d)])/(2*d*L)
    full_diagonal = diagonal + weights @ (roots.diagonal()[:-1]-1)
    assert -TOL <= full_diagonal-floor <= diagonal_bound+TOL
    mark_excess = roots[-1, -1]-1
    displacement_variance = weights @ gram(D[:-1]-D[-1], D[:-1]-D[-1]).diagonal()
    mass_variance = weights @ (g[:-1]-g[-1])**2
    collective = overlap[-1, -1] + mark_excess + displacement_variance + mass_variance
    collective_error = abs(collective-full_diagonal-signed_partition)
    assert collective_error < TOL

    credit = d*U[-1]-initial_plus
    threshold = eta*d/sqrt(n)
    hinge = np.maximum(-end-np.abs(initial)-credit-threshold, 0)
    hinge[0] = 0
    active = hinge > 0
    receiver = np.divide(hinge, initial-end, where=active, out=np.zeros_like(hinge))
    assert np.all((receiver >= 0) & (receiver <= 1+TOL))
    masked = (bulk*receiver) @ (U[-1]*V[-1])
    assert masked <= overlap[-1, -1]+TOL
    masked_collective = masked + mark_excess + displacement_variance + mass_variance
    assert masked_collective <= floor+diagonal_bound+signed_partition+TOL
    return dict(
        T=T, intervals=lengths.tolist(), M_scaled=M/sqrt(T), sites=int(counts @ active),
        contact_error=float(exact_error), contrast_error=float(contrast_error),
        collective_error=float(collective_error),
        scaled_full_bulk=sqrt(T)*overlap[-1, -1], scaled_masked=sqrt(T)*masked,
        scaled_diagonal=sqrt(T)*full_diagonal, scaled_signed_contrast=sqrt(T)*signed_partition,
        scaled_remainder=sqrt(T)*partition_error,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--early-blocks", action="store_true", help="partition into blocks of length near a/2")
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or args.eta <= 0:
        parser.error("supply field orders and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("prime orders must be congruent to 1 modulo 4")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        result = check(n, sign, args.eta, args.early_blocks)
        print(json.dumps(dict(order=p, orientation=1, **result)), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        for side in (1, -1):
            result = check(n, side*full_sign[:n//2+1], args.eta, args.early_blocks)
            print(json.dumps(dict(order=root*root, orientation=side, **result)), flush=True)


if __name__ == "__main__":
    main()
