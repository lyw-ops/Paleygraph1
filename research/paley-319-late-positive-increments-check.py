"""Binary64 R319 control on the actual frozen mask, in raw counting units."""

import json
from math import sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft


HERE = Path(__file__).resolve().parent
R318 = run_path(str(HERE / "paley-318-mark-minus-mean-check.py"))


def positive_squares(values):
    return np.maximum(values, 0.0) ** 2


def crossing(squares, start, threshold):
    hits = np.flatnonzero(np.cumsum(squares[start:]) > threshold)
    return int(start + hits[0]) if hits.size else None


def measure(kind, base, archive):
    symbol = R318["CONTROL"][kind + "_symbol"](base)
    n = len(symbol)
    T = R318["CONTROL"]["window"](n)
    b = 4 * T
    c = max(j for j in range(1, T + 1) if j**5 <= T**2)
    half = symbol[: n // 2 + 1]
    k = irfft(half, n=n)
    for _, _, endpoint in R318["orbit"](n, half, b):
        pass
    masks = {side: side * endpoint[1:] < 0 for side in (1, -1)}
    traces = {side: [] for side in masks}
    for x, phi, nxt in R318["orbit"](n, half, b):
        mean = float(phi.mean())
        production = 2 * (1 - (sqrt(n) * mean / 2) ** 2)
        movement = float(np.sum((nxt - x) ** 2))
        energy_error = float(nxt @ nxt - x @ x + movement - production)
        site_work = k[1:] * (phi[0] * x[1:] - x[0] * phi[1:]) - mean * phi[1:]
        lag = float(k @ x) - (phi[0] - mean)
        for side, mask in masks.items():
            signed = float(site_work[mask].sum())
            current = side * x[1:] < 0
            mismatch = float(site_work[mask & ~current].sum() - site_work[current & ~mask].sum())
            root = side * x[0]
            root_step = side * (nxt[0] - x[0])
            correction = (phi[0] + root) * (lag / 2 - root_step) + 2 * side * k[0] - root * mean
            traces[side].append((signed, mismatch, production, correction, energy_error))
    for side, trace in traces.items():
        signed, mismatch, production, correction, energy_error = np.array(trace).T
        squares = positive_squares(signed)
        r318 = archive[kind, base, side]
        prefix_error = float(np.max(np.abs(np.cumsum(signed) - r318["prefix"]["signed"])))
        identity_error = float(np.max(np.abs(signed - mismatch - production - correction)))
        F = float(squares[c:].sum())
        assert r318["tail_start"] == c and r318["receiver_sites"] == int(masks[side].sum())
        assert abs(F - r318["positive_increment_tail_energy"]) < 1e-10
        assert max(prefix_error, identity_error, np.max(np.abs(energy_error))) < 1e-10
        yield dict(kind=kind, base=base, side=side, T=T, c=c, b=b,
                   receiver_sites=int(masks[side].sum()), endpoint_bulk_zeros=int(np.sum(endpoint[1:] == 0)),
                   F=F, post_T=float(squares[T:].sum()), first_t_over_one=crossing(squares, c, 1),
                   first_post_T_t_over_nine_eighths=crossing(squares, T, 9/8),
                   mismatch_positive_squares=float(positive_squares(mismatch[c:]).sum()),
                   production_positive_squares=float(positive_squares(production[c:]).sum()),
                   exact_identity_max_error=identity_error, energy_max_error=float(np.max(np.abs(energy_error))),
                   R318_prefix_max_error=prefix_error,
                   trace=dict(s=signed.tolist(), mismatch=mismatch.tolist(),
                              production=production.tolist(), root_correction=correction.tolist()))


if __name__ == "__main__":
    with (HERE / "paley-318-mark-minus-mean-check.jsonl").open() as source:
        archive = {(row["kind"], row["base"], row["side"]): row for row in map(json.loads, source)}
    for kind, base in R318["CASES"]:
        for row in measure(kind, base, archive):
            print(json.dumps(row, allow_nan=False, separators=(",", ":")), flush=True)
