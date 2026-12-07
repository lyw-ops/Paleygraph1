"""Binary64 fixed-mask bulk flux on the R296 fields, using counting norms."""

import json
from math import sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft

ROOT = Path(__file__).resolve().parents[1]
CONTROL = run_path(str(ROOT / "coordination/drafts/round-296-square-order-control-check.py"))
ARCHIVE = ROOT / "research/paley-314-prime-signed-work-check.jsonl"


def degree_screen(column, degree_limit, tolerance):
    n = len(column)
    divisors, labels = np.unique(np.gcd(np.arange(n), n), return_inverse=True)
    keep = np.zeros(n, dtype=bool)
    counts = {}
    for label, divisor in enumerate(divisors):
        order = n // int(divisor)
        if order == 1:
            continue
        group = labels == label
        conjugates = np.sort(n * column[group])
        count = 1 + int(np.count_nonzero(np.diff(conjugates) > tolerance))
        if count <= degree_limit:
            counts[order] = count
            keep[group] = True
    return keep, counts


def measure(kind, base, archived):
    symbol = CONTROL[kind + "_symbol"](base)
    n = len(symbol)
    T = CONTROL["window"](n)
    b = 4 * T
    half = symbol[:n // 2 + 1]
    column = irfft(half, n=n)
    degree_limit = 1
    while (degree_limit + 1) ** 5 <= T:
        degree_limit += 1
    low, degrees = degree_screen(column, degree_limit, 1e-7)
    for tolerance in (1e-8, 1e-6):
        nearby, other = degree_screen(column, degree_limit, tolerance)
        assert np.array_equal(low, nearby) and other == degrees

    def kernel(f):
        return irfft(half * rfft(f), n=n)

    def orbit():
        state = np.zeros(n)
        for _ in range(b):
            phi = np.abs(state)
            phi[0] = np.hypot(2.0, state[0])
            incoming = kernel(phi)
            state = (state + incoming) / 2
            yield state, phi, incoming

    for endpoint, _, _ in orbit():
        pass
    rows = []
    for side in (1, -1):
        mask = side * endpoint < 0
        mask[0] = False
        rows.append((side, mask, mask & low, [], [], []))

    for _, phi, incoming in orbit():
        # Both oriented factors of side cancel in the site divergence.
        phi[0] = 0
        incoming[0] = 0
        divergence = incoming * kernel(phi) - phi * kernel(incoming)
        for _, mask, restricted, full, selected, rest in rows:
            full.append(float(np.sum(divergence[mask])))
            selected.append(float(np.sum(divergence[restricted])))
            rest.append(float(np.sum(divergence[mask & ~low])))

    def prefixes(steps):
        values = np.r_[0., np.cumsum(steps)] / sqrt(T)
        hits = np.flatnonzero(values > 1.)
        h = int(hits[0]) if len(hits) else None
        return dict(endpoint=float(values[-1]), maximum=float(values.max()),
                    first_above_one=h,
                    bracketing_values=None if h is None else values[h-1:h+1].tolist())

    for side, mask, restricted, full, selected, rest in rows:
        raw, small, remainder = map(prefixes, (full, selected, rest))
        archive_error = abs(raw["endpoint"] - archived[kind, base, side])
        partition_error = np.max(np.abs(
            np.cumsum(full) - np.cumsum(selected) - np.cumsum(rest)
        )) / sqrt(T)
        assert archive_error < 1e-9 and partition_error < 1e-9
        print(json.dumps(dict(kind=kind, base=base, side=side, n=n, T=T, b=b,
                              degree_limit=degree_limit, degree_by_retained_order=degrees,
                              low_sites=int(low.sum()), receiver_sites=int(mask.sum()),
                              low_receiver_sites=int(restricted.sum()), full=raw, low=small,
                              remainder=remainder, archive_error=archive_error,
                              partition_error=float(partition_error))), flush=True)


if __name__ == "__main__":
    with ARCHIVE.open() as source:
        archived = {(r["kind"], r["base"], r["side"]): r["bulk_commutator_scaled"]
                    for r in map(json.loads, source)}
    for prime, square_base in ((10009, 103), (100049, 317), (1032193, 1009)):
        measure("prime", prime, archived)
        measure("square", square_base, archived)
