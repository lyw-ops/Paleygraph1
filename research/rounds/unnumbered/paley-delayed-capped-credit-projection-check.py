"""Replay the exact removal of high-credit source coordinates on the delayed orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
PERSISTENT = runpy.run_path(str(HERE / "paley-delayed-persistent-affine-output-check.py"))
ORBIT = PERSISTENT["ORBIT"]
DAMPED = PERSISTENT["DAMPED"]
full = PERSISTENT["full"]


def trace(n, sign, scale, a, b, r, kernel):
    floor = np.full(len(sign), 1 / (scale*n))
    floor[0] = 1
    state = np.zeros_like(floor)
    prefix = np.zeros_like(floor)
    credit = np.zeros_like(floor)
    negatives, prefixes = [], []
    for t in range(b+1):
        phi = np.sqrt(state**2 + 4*floor)
        positive = (phi + state) / 2
        if t >= 1:
            prefix += positive
        if a < t < b:
            credit += positive
        if t == a:
            early = state.copy()
            negative_at_a = (phi - state) / 2
        if t >= r:
            negatives.append((phi - state) / 2)
            prefixes.append(prefix.copy())
        if t == b:
            return early, negative_at_a, credit, state, negatives, prefixes, positive
        state = (state + kernel(phi)) / 2


def replay(n, sign, eta, cap_constant):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    q = (b-a) / sqrt(n)
    r = b - max(1, round(0.5 * sqrt(scale)))
    kernel = ORBIT["kernel"](n, sign)
    early, negative_at_a, credit, end, negatives, prefixes, positive_at_b = trace(
        n, sign, scale, a, b, r, kernel,
    )
    tail = np.maximum(np.maximum(-end, 0) - abs(early) - credit - eta*q, 0)
    tail[0] = 0
    tail = np.where(tail <= 4*scale**(-1/4), tail, 0)
    norm = np.linalg.norm(full(tail))
    if norm == 0:
        return dict(T=scale, tail_energy=0.0)

    y = np.maximum(-sqrt(n) * full(kernel(tail / norm)), 0)
    late = np.stack([full(row) for row in negatives])
    low, high = late.min(axis=0), late.max(axis=0)
    support = ((y >= 0.05*norm) & (low >= 0.005*norm**2/sqrt(n)) & (low <= 4*q)
               & (high <= 2*low) & (full(credit)*scale**0.25 <= (b-a-1)*low))
    delete_count = min(scale, n-1)
    support[np.argpartition(y, n-delete_count)[-delete_count:]] = False
    support[0] = False
    cap = 0.2 * norm
    h = np.where(support, np.minimum(y, cap)**2 + 2*cap*np.maximum(y-cap, 0), 0) / sqrt(n)

    source_bound = cap_constant / sqrt(scale)
    prefix_rate = full(prefixes[-1]) / b
    delete = prefix_rate > source_bound
    delete[0] = True
    indices = np.flatnonzero(delete)
    sign_full = full(sign)

    def project(row):
        return (row - row.mean() - ifft(sign_full * fft(row)).real) / 2

    f = project(h)
    column = ifft(sign_full).real
    gram = (np.eye(len(indices)) - 1/n - column[(indices[:, None] - indices) % n]) / 2
    conditioning_bound = np.max(np.sum(abs(2*gram - np.eye(len(indices))), axis=1))
    assert conditioning_bound < 1 - 64*np.finfo(float).eps, "increase the cap for the row-sum test"

    def remove_high_credit(row):
        correction = np.zeros(n)
        correction[indices] = np.linalg.solve(gram, row[indices])
        return row - project(correction)

    probe = remove_high_credit(f)
    assert np.linalg.norm(probe) <= np.linalg.norm(f) + 1e-10
    assert np.linalg.norm(probe - project(probe)) < 1e-9
    assert np.max(abs(probe[indices])) < 1e-9

    capped_prefix = np.stack([np.where(delete, 0, full(row)) for row in prefixes])
    capped_credit = np.where(delete, 0, full(credit))
    assert capped_prefix.max() <= b*source_bound + 1e-9
    corrected_contact = late @ probe
    capped_contact = capped_prefix @ probe
    prefix_residual = float(np.max(abs(corrected_contact - capped_contact)))
    charged_contact = float(np.dot(capped_credit, probe))
    early_contact = float(np.dot(full(negative_at_a), probe))
    endpoint_contact = float(np.dot(full(positive_at_b), probe))
    charged_residual = abs(charged_contact - (corrected_contact[-1] - early_contact - endpoint_contact))
    u = full(tail) / norm
    receiver_indices = np.arange(n)
    contact_difference = late - capped_prefix
    phase_residual = 0.0
    for z in sorted({1, n//8, n//3} - {0}):
        modulation = np.exp(2j * np.pi * ((z*receiver_indices) % n) / n)
        image = sqrt(n) * ifft(sign_full * fft(u*modulation))
        test = np.zeros(n)
        test[support] = h[support] * abs(image[support] / y[support])**2
        phase_probe = remove_high_credit(project(test))
        phase_residual = max(phase_residual, float(np.max(abs(contact_difference @ phase_probe))))
    assert max(prefix_residual, charged_residual, phase_residual) < 1e-9

    return dict(
        T=scale, block=b-r, tail_energy=norm**2, capped_sites=len(indices),
        gram_row_bound=float(conditioning_bound),
        bulk_overlap=float(np.max(late[:, 1:] @ prefix_rate[1:])),
        uncapped_test=float((late @ f).min()), capped_test=float(corrected_contact.min()),
        charged_contact=charged_contact, early_contact=early_contact,
        prefix_residual=prefix_residual, charged_residual=charged_residual, phase_residual=phase_residual,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--cap", type=float, default=1.0)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.eta, args.cap) <= 0:
        parser.error("use a positive threshold and cap constant")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args.eta, args.cap))), flush=True)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        for orientation in (1, -1):
            result = replay(n, orientation*sign[:n//2+1], args.eta, args.cap)
            print(json.dumps(dict(order=root**2, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
