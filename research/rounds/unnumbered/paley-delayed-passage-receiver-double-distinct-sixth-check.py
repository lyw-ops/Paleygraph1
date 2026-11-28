"""Compare the physical and positional collision deletions on small prime kernels."""

import argparse
from itertools import combinations, product
import json
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
ORBIT = runpy.run_path(str(HERE / "paley-220-pair-spread-census-orbit.py"))
FULL = runpy.run_path(str(HERE / "paley-delayed-passage-receiver-unaveraged-cubic-check.py"))["full"]


def removed_from_triple(centers, kernel, sign):
    n = len(sign)
    x = np.arange(n)
    self_inverse = np.flatnonzero((2 * x) % n == 0)
    result = np.zeros(n, dtype=complex)
    phase = 2j * np.pi / n
    for a, b, c in ((0, 1, 2), (0, 2, 1), (1, 2, 0)):
        i, j, k = centers[[a, b, c]]
        equal = ((2 * x - i - j) % n == 0) / n - 1 / n**2
        inverse = float(i == j) / n - 1 / n**2
        duplicate = np.sum(sign[self_inverse]**2 * np.exp(phase * (2 * x[:, None] - i - j) * self_inverse), axis=1)
        result += (equal + inverse - duplicate / n**2) * kernel[(x - k) % n]

    i, j, k = centers
    all_same_orbit = np.zeros(n, dtype=complex)
    for s, t in product((-1, 1), repeat=2):
        offset = (1 + s + t) * x - i - s * j - t * k
        all_same_orbit += kernel[offset % n] / n**2
    duplicate = np.sum(sign[self_inverse]**3 * np.exp(phase * (3 * x[:, None] - i - j - k) * self_inverse), axis=1)
    all_same_orbit -= 3 * duplicate / n**3
    return result - 2 * all_same_orbit


def overlap_incidence(block, labels):
    """Sum outer products over assigned common labels by inclusion–exclusion."""
    result = np.zeros((len(block), len(block)), dtype=complex)
    distinct_labels = np.unique(labels)
    for size, factor in ((1, 1), (2, -1), (3, 1)):
        for subset in combinations(distinct_labels, size):
            includes = np.all([np.any(labels == value, axis=1) for value in subset], axis=0)
            gathered = block[:, includes].sum(axis=1)
            result += factor * np.outer(gathered, gathered.conj())
    return result


def replay(prime):
    n, half_sign = ORBIT["field"](prime)
    if n > 24:
        raise ValueError("use p <= 49 for the full positional enumeration")
    sign = FULL(half_sign)
    kernel = fft.ifft(sign).real
    x = np.arange(n)
    physical = np.array([triple for triple in combinations(range(1, 8), 3)
                         if all((triple[i] + triple[j] - 2 * triple[k]) % n
                                for i, j, k in ((0, 1, 2), (0, 2, 1), (1, 2, 0)))])
    g = np.linspace(.11, .32, n)
    weights = 6 * np.prod(g[physical], axis=1)
    wave = np.prod(kernel[(x - physical[:, :, None]) % n], axis=1)
    triples = np.array(list(product(range(n), repeat=3)))
    mode = triples.sum(axis=1) % n
    orbits = np.minimum(triples, -triples % n)
    distinct = (orbits[:, 0] != orbits[:, 1]) & (orbits[:, 0] != orbits[:, 2]) & (orbits[:, 1] != orbits[:, 2])
    pairing = (physical @ triples.T) % n
    coefficients = np.exp(-2j * np.pi * pairing / n) * np.prod(sign[triples], axis=1) / n**3

    inside_fourier = np.stack([coefficients[:, (mode == d) & distinct].sum(axis=1) for d in x], axis=1)
    inside_wave = n * fft.ifft(inside_fourier, axis=1)
    explicit = np.stack([removed_from_triple(triple, kernel, sign) for triple in physical])
    internal_error = np.max(abs(wave - inside_wave - explicit))

    gram_full = np.zeros((len(physical), len(physical)), dtype=complex)
    gram_distinct = np.zeros_like(gram_full)
    orbit_overlaps = np.zeros_like(gram_full)
    for d in x:
        coefficients_full = coefficients[:, mode == d].sum(axis=1)
        gram_full += n * np.outer(coefficients_full, coefficients_full.conj())
        selected = (mode == d) & distinct
        block = coefficients[:, selected]
        labels = orbits[selected]
        disjoint = np.all(labels[:, None, :, None] != labels[None, :, None, :], axis=(2, 3))
        gram_distinct += n * ((block @ disjoint) @ block.conj().T)
        orbit_overlaps += n * overlap_incidence(block, labels)
    full_error = np.max(abs(gram_full - wave @ wave.T))
    orbit_error = np.max(abs(gram_distinct - inside_wave @ inside_wave.conj().T + orbit_overlaps))

    physical_disjoint = np.all(physical[:, None, :, None] != physical[None, :, None, :], axis=(2, 3))
    weighted = gram_distinct * weights[:, None] * weights
    double_distinct = weighted[physical_disjoint].sum()
    physical_overlap = 0j
    for size, factor in ((1, 1), (2, -1), (3, 1)):
        for subset in combinations(np.unique(physical), size):
            includes = np.all([np.any(physical == value, axis=1) for value in subset], axis=0)
            pinned = weights * includes
            physical_overlap += factor * (pinned @ gram_distinct @ pinned)
    double_error = abs(double_distinct - (weights @ gram_distinct @ weights - physical_overlap))
    assert np.any(physical_disjoint) and np.max(abs(gram_distinct)) > 1e-12
    assert max(internal_error, full_error, orbit_error, double_error) < 1e-12
    return dict(prime=prime, physical_triples=len(physical), internal_error=float(internal_error),
                full_error=float(full_error), orbit_error=float(orbit_error),
                double_error=float(double_error), double_distinct=float(double_distinct.real))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", default=[29, 37, 41])
    args = parser.parse_args()
    for prime in args.primes:
        print(json.dumps(replay(prime)), flush=True)


if __name__ == "__main__":
    main()
