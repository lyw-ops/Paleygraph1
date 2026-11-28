"""Check the complete sixth-moment decomposition for actual receiver pieces."""

import argparse
from itertools import combinations
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-unaveraged-cubic-check.py"))
ORBIT, states, full, select_outputs, height_cut = (
    BASE[key] for key in ("ORBIT", "states", "full", "select_outputs", "height_cut")
)


def verify_moments(prime, kernel, g, support, omega):
    n = len(g)
    columns = sqrt(n) * kernel[(np.arange(n) - support[:, None]) % n]
    keep = []
    for triple in combinations(range(len(support)), 3):
        i, j, k = support[list(triple)]
        if 0 not in ((2 * i - j - k) % n, (2 * j - i - k) % n, (2 * k - i - j) % n):
            keep.append(triple)
    assert keep
    labels = np.array(keep)
    cubic_rows = np.prod(columns[labels], axis=1)
    weights = 6 * np.prod(g[support[labels]], axis=1)
    gram = cubic_rows @ cubic_rows.T / n
    independent = (prime / (2 * n))**3 * np.eye(len(labels))
    gram_error = np.max(abs(gram - independent))
    gram_budget = (prime / n)**3 * (6 / sqrt(prime) + 12 / (prime - 1))
    assert gram_error <= gram_budget + 1e-12

    weighted_rows = weights[:, None] * cubic_rows
    wave = weighted_rows.sum(axis=0)
    energy = np.mean(wave**2)
    overlap = np.any(labels[:, None, :, None] == labels[None, :, None, :], axis=(2, 3))
    weighted_gram = (weights[:, None] * weights) * gram
    overlap_score = weighted_gram[overlap].sum()
    disjoint_score = weighted_gram[~overlap].sum()
    assert np.any(~overlap)

    # The incidence sum counts each pair once when the triples share a label.
    incidence = 0.0
    for size, sign in ((1, 1), (2, -1), (3, 1)):
        for subset in combinations(range(len(support)), size):
            includes = np.all([np.any(labels == label, axis=1) for label in subset], axis=0)
            incidence += sign * np.mean(weighted_rows[includes].sum(axis=0)**2)
    gram_residual = abs(energy - overlap_score - disjoint_score)
    incidence_residual = abs(incidence - overlap_score)
    cube = wave / n**1.5
    scale_residual = abs(n**2 * np.dot(cube, cube) - energy)
    coefficient = cubic_rows @ omega
    summed_score = np.dot(weights, coefficient) / n**1.5
    direct_score = np.dot(omega, cube)
    score_residual = abs(summed_score - direct_score)
    assert max(gram_residual, incidence_residual, scale_residual) <= 1e-11 * energy
    assert score_residual <= 1e-12 * np.linalg.norm(omega) * np.linalg.norm(cube)
    return dict(centers=len(support), triples=len(labels), energy=float(energy),
                overlap=float(overlap_score), disjoint=float(disjoint_score),
                gram_error=float(gram_error), gram_residual=float(gram_residual),
                incidence_residual=float(incidence_residual), scale_residual=float(scale_residual),
                score_residual=float(score_residual))


def replay(prime, args):
    n, sign = ORBIT["field"](prime)
    T = round(n**(1 / 3))
    T += T**3 < n
    a, r = isqrt(T), 4 * T - 1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, T, a, r + 1, apply_half, args)
    lag = min(ceil(2 * sqrt(T)), (r - a) // 3)
    starts = np.arange(a + 1, a + 4)
    selected = set(np.r_[starts, starts + lag])
    rows = {t: (full(u), full(v)) for t, _, u, v, _, _, _ in states(n, floor, apply_half, r) if t in selected}
    early = [np.mean([rows[t][k] for t in starts], axis=0) for k in (0, 1)]
    late = [np.mean([rows[t + lag][k] for t in starts], axis=0) for k in (0, 1)]
    Y = late[1] - early[1]
    f = full(receiver) * (Y > 0)
    f[0] = 0
    support = np.argsort(-Y * f, kind="stable")[:args.centers]
    support = support[f[support] > 0]
    assert len(support) >= 6
    sign = full(sign)
    kernel = fft.ifft(sign).real
    g = np.zeros(n)
    local = kernel[(support[:, None] - support) % n]
    g[support] = np.linalg.solve(np.eye(len(support)) + local, f[support])
    h = fft.ifft(sign * fft.fft(g)).real
    peak = np.maximum(early[1], late[1])
    mask = (np.maximum(early[0], late[0]) <= args.height_factor / T) & (abs(h) >= 1e-7 / T)
    mask &= (abs(h) >= .0001 * peak) & (peak >= .0001 * abs(h))
    mask[np.r_[support, 0]] = False
    assert mask.any()
    chosen, _, _ = height_cut(h, Y, mask, T)
    omega = chosen * Y / sqrt(n)
    return dict(prime=prime, mask_size=int(chosen.sum()), **verify_moments(prime, kernel, g, support, omega))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--centers", type=int, default=8)
    parser.add_argument("--height-factor", type=float, default=.08)
    parser.add_argument("--eta", type=float, default=.001)
    parser.add_argument("--level", type=float, default=0)
    parser.add_argument("--credit-cap", type=float, default=.35)
    parser.add_argument("--relative-credit", type=float, default=4)
    parser.add_argument("--comparability", type=float, default=.01)
    parser.add_argument("--band-factor", type=float, default=512)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if args.centers < 6 or args.height_factor <= 0:
        parser.error("use at least six centers and a positive height factor")
    for prime in args.primes:
        print(json.dumps(replay(prime, args)), flush=True)


if __name__ == "__main__":
    main()
