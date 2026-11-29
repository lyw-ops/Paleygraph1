"""Coordinator diagnostic for the R259 candidate on the true prime orbit."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt, sqrt
from pathlib import Path

import numpy as np


def prior_replay():
    root = Path(__file__).resolve().parents[2]
    source = root / "research" / "paley-257-signed-local-resolvent-replay.py"
    spec = spec_from_file_location("r257_orbit", source)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_pairings(K, k, widths, support, terminal, states, weights, orbit_data, eta, a, b):
    n = len(k)
    u = np.eye(n)[:, support] - 1 / n
    next_r = k @ u
    next_s = u[0]
    iterations = []
    inside_error = exterior = mark = increments = means = affine_bulk = source = 0.0
    pair_matches = (support[:, None] == support) | (support[:, None] == (-support) % n)
    for t in reversed(range(len(states))):
        z = states[t]
        phi = np.hypot(z, widths)
        m = z / phi
        epsilon = widths / phi
        q = np.exp(-np.arcsinh(z[0] / 2))
        test_plus = terminal * weights[t]
        test_minus = terminal - test_plus
        h = K(u, axis=0)
        mh = m[:, None] * h
        mu = mh.mean(axis=0)
        previous = (u + mh - mu) / 2
        r = k @ previous
        s = previous[0]
        full_term = 0.0
        for sign, qsign, test in ((1, q, test_plus), (-1, 1 / q, test_minus)):
            coefficient = sign * qsign * (1 + sign * m) * k
            full_term += coefficient @ (h @ test)
            means += sign * qsign * (mu @ test)
            increments += 2 * qsign * ((next_r - sign * next_s - r + sign * s) @ test)
        pair_weight = 2 / (phi[0] - z[0] * m[support])
        commutator = k[:, None] * (m[:, None] - m[support]) * h
        np.testing.assert_allclose(commutator.sum(axis=0) @ (pair_weight * terminal),
                                   full_term, atol=1e-14)
        matching_coefficient = (q * (1 + m[support]) * test_plus
                                - (1 - m[support]) * test_minus / q) * k[support]
        matching_entries = matching_coefficient * h[support]
        inside_error = max(inside_error, np.abs(matching_entries[pair_matches]).max())
        removed = k[0] * epsilon[0] * (h[0] @ (test_plus - test_minus))
        exterior += full_term - removed
        mark += removed
        source += epsilon[0] * (next_r @ terminal)
        affine_bulk += (widths[1:] * epsilon[1:] / 2) @ (h[1:] @ terminal)
        iterations.append((q, next_r, next_s, r, s, test_plus, test_minus))
        u = previous
        next_r, next_s = r, s

    np.testing.assert_allclose(exterior + mark + increments + means, source, atol=1e-13)
    cold, warm, start, warm_start, occupation, _, hinge, v, _ = orbit_data
    endpoint = ((warm - cold) @ v + (start - warm_start) @ (u @ terminal))
    prefix = start @ (u @ terminal) + np.abs(start) @ v
    debit = occupation @ v + eta * (b - a) / sqrt(n) * v.sum()
    np.testing.assert_allclose(hinge + prefix + debit + source, endpoint - affine_bulk,
                               atol=1e-13)

    iterations.reverse()
    mix = coefficient_change = 0.0
    for before, after in zip(iterations, iterations[1:]):
        q0, _, _, _, _, old_test_plus, _ = before
        q1, _, _, r, s, test_plus, test_minus = after
        mix += (q0 * (r - s) - (r + s) / q0) @ (old_test_plus - test_plus)
        coefficient_change += ((q0 - q1) * ((r - s) @ test_plus)
                               + (1 / q0 - 1 / q1) * ((r + s) @ test_minus))
    q0, _, _, r, s, test_plus, test_minus = iterations[0]
    beginning = q0 * ((r - s) @ test_plus) + ((r + s) @ test_minus) / q0
    q1, r, s, _, _, test_plus, test_minus = iterations[-1]
    end = q1 * ((r - s) @ test_plus) + ((r + s) @ test_minus) / q1
    abel_error = abs(increments - 2 * (mix + coefficient_change + end - beginning))
    assert inside_error < 1e-14 and abel_error < 1e-13
    return inside_error, abel_error, mix, exterior


def compare(p, previous, eta=0.005, dense_through=997):
    n = (p - 1) // 2
    T, a, b = previous.window(n)
    symbol = previous.paley_sign(p)[:n // 2 + 1]

    def K(values, axis=-1):
        factor = symbol[:, None] if axis == 0 else symbol
        return previous.irfft(factor * previous.rfft(values, axis=axis), n=n, axis=axis)

    root = np.zeros(n)
    root[0] = 1
    k = K(root)
    widths = np.full(n, 2 / sqrt(n * T))
    widths[0] = 2
    data = previous.orbit(K, widths, root, 1 / sqrt(n), T, a, b, eta, False)
    v = data[-2]
    support = np.flatnonzero(v)
    terminal = v[support]
    if not len(support):
        print(p, "empty receiver")
        return
    warm = np.zeros(n)
    states = []
    mixing = []
    ratios_squared = []
    for t in range(b):
        if t > a:
            angle = np.arcsinh(warm[support] / widths[support]) - np.arcsinh(warm[0] / 2)
            ratio_squared = np.exp(2 * angle)
            mixing.append(1 / (1 + ratio_squared))
            ratios_squared.append(ratio_squared)
            if p <= dense_through:
                states.append(warm)
        warm = (warm + K(np.hypot(warm, widths))) / 2
    mixing = np.array(mixing)
    change = np.diff(mixing, axis=0)
    weighted_variation = np.linalg.norm(change * terminal, axis=1).sum()
    coordinate_variation = np.linalg.norm(np.abs(change).sum(axis=0) * terminal)
    crossings = np.count_nonzero((mixing[1:] > 0.5) != (mixing[:-1] > 0.5))
    print(f"{p} T={T} s={len(support)} V={weighted_variation:.9g}"
          f" TV={coordinate_variation:.9g} crossings={crossings} min_lambda={mixing.min():.9g}",
          flush=True)
    squared = np.array(ratios_squared)
    total_plus = squared.sum(axis=0)
    total_minus = (1 / squared).sum(axis=0)
    times = len(squared)
    constant_mix = (total_minus + times) / (total_plus + total_minus + 2 * times)
    ratio = np.sqrt(squared)
    cost = ((constant_mix * ratio - (1 - constant_mix) / ratio) ** 2).sum(axis=0)
    np.testing.assert_allclose(cost, (total_plus * total_minus - times**2)
                               / (total_plus + total_minus + 2 * times), atol=1e-12)
    pure = np.dot(k[support]**2, np.minimum(total_plus, total_minus))
    mixed = np.dot(k[support]**2, cost)
    print(f"  constant-mixture/pure price={mixed / pure:.7g}"
          f" inside_bound/T^.25={sqrt(2 * mixed) / T**.25:.7g}", flush=True)
    if p <= dense_through:
        inside, abel, mix, exterior = check_pairings(
            K, k, widths, support, terminal, states, mixing, data, eta, a, b)
        print(f"  inside={inside:.3g} Abel={abel:.3g} J_mix={mix:.9g}"
              f" exterior/T^.25={exterior / T**.25:.7g}", flush=True)


def scan(ceiling, previous):
    thresholds = (0.005, 0.0001)
    counts = {eta: [0, 0, 0] for eta in thresholds}
    examples = {eta: [] for eta in thresholds}
    for p in range(5, ceiling + 1, 4):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        n = (p - 1) // 2
        T, a, b = previous.window(n)
        symbol = previous.paley_sign(p)[:n // 2 + 1]

        def apply(values):
            return previous.irfft(symbol * previous.rfft(values), n=n)

        root = np.zeros(n)
        root[0] = 1
        widths = np.full(n, 2 / sqrt(n * T))
        widths[0] = 2
        cold, _, prefix, _, occupation, _, _, _, states = previous.orbit(
            apply, widths, root, 1 / sqrt(n), T, a, b, thresholds[0], True)
        trajectory = np.stack(states)
        difference = (np.arcsinh(trajectory / widths)
                      - np.arcsinh(trajectory[:, :1] / 2))
        weights = 1 / (1 + np.exp(2 * difference))
        switches = np.diff(weights > 0.5, axis=0).sum(axis=0)
        raw_score = -cold - np.abs(prefix) - occupation
        for eta in thresholds:
            counts[eta][0] += 1
            hinge = np.maximum(raw_score - eta * (b - a) / sqrt(n), 0)
            hinge[0] = 0
            active = hinge > 0
            if not active.any():
                continue
            counts[eta][1] += 1
            hits = int(switches[active].sum())
            if hits:
                counts[eta][2] += 1
                v = hinge[active] / np.linalg.norm(hinge)
                changes = np.diff(weights[:, active], axis=0)
                variation = np.linalg.norm(changes * v, axis=1).sum()
                examples[eta].append((p, hits, int(active.sum()), variation))
    print("Threshold: primes, nonempty, receiver crossings", counts)
    for eta, rows in examples.items():
        print(eta, "(prime, crossings, receiver size, variation)", rows)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="+", type=int, default=[
        53, 97, 373, 997, 12553, 100049, 1000033])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--dense-through", type=int, default=997)
    parser.add_argument("--scan-through", type=int)
    args = parser.parse_args()
    prior = prior_replay()
    if args.scan_through is not None:
        scan(args.scan_through, prior)
    else:
        for prime in args.primes:
            compare(prime, prior, args.eta, args.dense_through)
