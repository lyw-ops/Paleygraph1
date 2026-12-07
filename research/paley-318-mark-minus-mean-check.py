"""Binary64 frozen-mask marked work. All traces use raw counting units."""

import json
from math import gcd, isqrt, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft


ROOT = Path(__file__).resolve().parents[1]
CONTROL = run_path(str(ROOT / "coordination/drafts/round-296-square-order-control-check.py"))
CASES = (("prime", 10009), ("square", 103), ("prime", 100049), ("square", 317),
         ("prime", 1032193), ("square", 1009), ("prime", 12289),
         ("prime", 65537), ("prime", 786433))
TOLERANCES = (1e-8, 1e-7, 1e-6)


def orbit(n, half_symbol, b):
    state = np.zeros(n)
    for _ in range(b):
        activation = np.abs(state)
        activation[0] = np.hypot(2.0, state[0])
        incoming = irfft(rfft(activation) * half_symbol, n=n)
        nxt = (state + incoming) / 2
        yield state, activation, nxt
        state = nxt


def level_ids(prices, units, tolerance):
    # Exact equality persists under i -> u*i for every cyclotomic automorphism.
    n = len(prices) + 1
    sites = np.arange(1, n)
    labels = np.zeros(n - 1, dtype=int)
    for u in units:
        conjugates = prices[(u * sites) % n - 1]
        order = np.lexsort((conjugates, labels))
        split = (np.diff(labels[order]) != 0) | (np.diff(conjugates[order]) > tolerance)
        labels[order] = np.cumsum(np.r_[True, split]) - 1
    # Label by the order of the least site, for tolerance comparisons.
    _, first = np.unique(labels, return_index=True)
    return np.argsort(np.argsort(first))[labels]


def concentration(level_work, width):
    gains = np.sort(level_work[level_work > 0])[::-1]
    if gains.size == 0:
        return 0.0, 0.0
    blocks = np.add.reduceat(gains, np.arange(0, gains.size, width))
    return float(np.linalg.norm(blocks)), float(gains[0])


def first_crossing(trace, threshold):
    return next((i + 1 for i, value in enumerate(trace) if value > threshold), None)


def measure(kind, base):
    symbol = CONTROL[kind + "_symbol"](base)
    n = len(symbol)
    T = CONTROL["window"](n)
    b, width = 4 * T, isqrt(T)
    half = symbol[: n // 2 + 1]
    k = irfft(half, n=n)[1:]
    for _, _, endpoint in orbit(n, half, b):
        pass
    masks = {side: side * endpoint[1:] < 0 for side in (1, -1)}
    units = [u for u in (1, 5, 7, 11, 13, 17) if gcd(u, n) == 1]
    labels = {tol: level_ids(n * k, units, tol) for tol in TOLERANCES}
    unique = {}
    for tol, ids in labels.items():
        unique[tol] = next((prev for prev in labels if prev < tol
                             and np.array_equal(ids, labels[prev])), tol)
    base_tolerance = 1e-7
    traces = {side: {name: [] for name in ("mark", "mean", "signed", "best_one",
                                          "half_scale_blocks", "positive_level_sum")}
              for side in masks}
    alt = {side: {tol: [] for tol in set(unique.values())} for side in masks}
    mark = dict.fromkeys(masks, 0.0)
    mean = dict.fromkeys(masks, 0.0)
    max_error = dict.fromkeys(masks, 0.0)
    tail_energy = dict.fromkeys(masks, 0.0)
    cutoff = max(d for d in range(1, T + 1) if d**5 <= T**2)
    cumulative = np.zeros(n - 1)
    for t, (x, phi, _) in enumerate(orbit(n, half, b)):
        marked_work = k * (phi[0] * x[1:] - x[0] * phi[1:])
        mean_charge = phi.mean() * phi[1:]
        increment = marked_work - mean_charge
        cumulative += increment
        for side, mask in masks.items():
            trace = traces[side]
            # Reversal changes x, k and the root state by the same sign.
            mark[side] += float(marked_work[mask].sum())
            mean[side] += float(mean_charge[mask].sum())
            if t >= cutoff:
                tail_energy[side] += max(float(increment[mask].sum()), 0.0) ** 2
            weights = cumulative[mask]
            for tol in alt[side]:
                sums = np.bincount(labels[tol][mask], weights=weights)
                norm, best = concentration(sums, width)
                alt[side][tol].append(norm)
                if tol == unique[base_tolerance]:
                    signed = float(sums.sum())
                    trace["signed"].append(signed)
                    trace["best_one"].append(best)
                    trace["half_scale_blocks"].append(norm)
                    trace["positive_level_sum"].append(float(sums[sums > 0].sum()))
                    max_error[side] = max(max_error[side], abs(signed - (mark[side] - mean[side])))
            trace["mark"].append(mark[side])
            trace["mean"].append(mean[side])
    for side, trace in traces.items():
        mask = masks[side]
        ids = labels[base_tolerance]
        totals = np.bincount(ids[mask], weights=cumulative[mask])
        best_level = int(np.argmax(totals))
        best_sites = mask & (ids == best_level)
        top = dict(work=float(totals[best_level]), sites=int(best_sites.sum()),
                   ordinary_nk=float(np.median(n * k[best_sites])))
        comb_work = None
        if kind == "square":
            comb = np.arange(1, n) % (base - 1) == 0
            comb_work = float(cumulative[comb & mask].sum())
        sensitivity = {}
        for tol, key in unique.items():
            values = alt[side][key]
            sensitivity[tol] = dict(levels=int(labels[tol].max()) + 1,
                                    endpoint=values[-1], first=first_crossing(values, sqrt(T)))
        scaled_crossings = {key: first_crossing(trace[key], sqrt(T))
                            for key in ("signed", "best_one", "half_scale_blocks")}
        yield dict(kind=kind, base=base, side=side, n=n, T=T, b=b, width=width,
                   receiver_sites=int(masks[side].sum()), tolerance=base_tolerance,
                   conjugating_units=units,
                   sensitivity=sensitivity, first_above_sqrt_T=scaled_crossings,
                   max_signed_reconstruction_error=max_error[side], tail_start=cutoff,
                   positive_increment_tail_energy=tail_energy[side], best_level=top,
                   subfield_comb_work=comb_work, prefix=trace)


if __name__ == "__main__":
    for field, parameter in CASES:
        for row in measure(field, parameter):
            print(json.dumps(row, allow_nan=False, separators=(",", ":")), flush=True)
