"""R323 binary64 raw strip LPs. Run from the repository root with -B."""

import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.optimize import linprog


HERE = Path(__file__).resolve().parent
FIELD = runpy.run_path(str(HERE / "paley-194-nsuniv-field.py"))
PRIMES = (101, 229, 401, 613, 1009, 2017, 3037, 4001, 6029, 8009, 12037, 16001, 24029, 32009)
WIDTHS = (0.01, 0.05)


def emit(row):
    print(json.dumps(row, sort_keys=True, allow_nan=False), flush=True)


def structure(mu, q):
    # mu has one entry per individual character, including zero of mass zero.
    n = len(mu)
    modes = np.arange(n)
    orders = [h for h in range(1, isqrt(2*q) + 1)
              if n % h == 0 and 16*q <= 25*h*h <= 36*q]
    covered = np.zeros(n, dtype=bool)
    for h in orders:
        covered |= modes % h == 0
    covered[0] = False
    return dict(orders=orders, union_mass=float(mu[covered].sum()),
                uniform_union_mass=float(covered.sum() / (n-1)),
                support=int(np.count_nonzero(mu > 1e-9)),
                effective_support=float(1 / (mu @ mu)),
                top10_mass=float(np.sort(mu)[-10:].sum()),
                max_mass=float(mu.max()))


def dual_optimum(matrix, weights, spectral, cap):
    # y are signed cell weights, |y_i| <= w_i, sum y_i = 0. lambda >= 0.
    # Each nonzero frequency imposes A_j.y - b_j lambda + t <= 0.
    cells, columns = matrix.shape
    rank = np.argsort(spectral, kind="stable")
    assert spectral[rank[0]] < cap
    count = max(20, int(np.count_nonzero(spectral <= cap)))
    active = np.zeros(columns, dtype=bool)
    active[rank[:count]] = True
    eq = np.r_[np.ones(cells), 0., 0.][None, :]
    obj = np.r_[np.zeros(cells), cap, -1.]
    bounds = [(-w, w) for w in weights] + [(0., None), (None, None)]
    while True:
        rows = np.column_stack((matrix[:, active].T, -spectral[active],
                                np.ones(active.sum())))
        fit = linprog(obj, A_ub=rows, b_ub=np.zeros(len(rows)), A_eq=eq, b_eq=[0.],
                      bounds=bounds, method="highs-ipm",
                      options={"primal_feasibility_tolerance": 1e-9,
                               "dual_feasibility_tolerance": 1e-9,
                               "ipm_optimality_tolerance": 1e-10})
        if not fit.success:
            raise RuntimeError(fit.message)
        y, lam, intercept = fit.x[:cells], fit.x[-2], fit.x[-1]
        cost = matrix.T @ y - spectral * lam
        missing = np.flatnonzero(~active & (cost + intercept > 1e-9))
        if missing.size == 0:
            law = np.zeros(columns)
            law[active] = -fit.ineqlin.marginals
            assert law.min() > -1e-9 and abs(law.sum() - 1) < 1e-8
            law = np.maximum(0., law)
            law /= law.sum()
            # Recenter and rescale the probe and reprice all columns.
            y = y - weights * (y.sum() / weights.sum())
            y /= max(1., np.max(np.abs(y) / weights))
            assert lam >= -1e-9
            lam = max(lam, 0.)
            lower = np.min(lam * spectral - matrix.T @ y) - lam * cap
            return law, float(lower), int(active.sum())
        # Add a batch of the largest violations, including all if few remain.
        take = max(32, int(active.sum()) // 2)
        selected = np.argsort(-cost[missing], kind="stable")[:take]
        active[missing[selected]] = True


def readings(p, degree, side, previous):
    q, root = p**degree, sqrt(p**degree)
    assert FIELD["is_prime"](p) and q % 4 == 1
    signs, _ = FIELD["sign_a"](p, degree)
    n = len(signs)
    k = np.arange(1, n//2 + 1)
    indices = k[signs[k] == side]
    mult = np.where(2*indices == n, 1, 2)
    domain = signs == side
    assert np.array_equal(signs[1:], signs[:0:-1])
    assert mult.sum() == domain.sum() == (n-1-side)//2
    weights = mult/root
    cosine = np.cos((2*np.pi/n) * np.arange(n))
    matrix = np.asfortranarray(cosine[np.outer(indices, k) % n])
    spectral = weights @ matrix
    assert np.max(np.abs(spectral - np.fft.rfft(domain)[1:].real/root)) < 1e-10
    for e in WIDTHS:
        cap = -0.5 + e
        folded, lower, active = dual_optimum(matrix, weights, spectral, cap)
        mu = np.zeros(n)
        mu[k] = folded/np.where(2*k == n, 1, 2)
        mu[-k] = mu[k]
        values = np.fft.fft(mu).real[domain]
        bias = float(values.sum()/root)
        raw = float(np.abs(values - np.median(values)).sum()/root)
        assert bias <= cap + 1e-8 and abs(raw-lower) < 1e-7
        row = dict(kind="lp", statistic="raw", p=p, degree=degree, q=q, side=side,
                   e=e, cells=len(indices), folded_columns=len(k), priced_in_lp=active,
                   B=bias, V=raw, dual_lower=lower, law=structure(mu, q))
        if (q, side) in previous and e == 0.01:
            ref = previous[q, side]
            if side == -1:
                assert abs(ref-raw) < 1e-7
                row["r322_raw"] = ref
            else:
                assert ref <= raw + 1e-7
                row["r322_cell_averaged"] = ref
        if degree == 2 and side == -1:
            assert np.all(np.arange(n)[domain] % ((p+1)//2) != 0)
            packet = np.zeros(n)
            packet[p-1::p-1] = 2/(p-1)
            witness = np.fft.fft(packet).real[domain]
            assert abs(packet.sum()-1) < 1e-12
            assert np.max(np.abs(witness + 2/(p-1))) < 1e-12
            assert abs(raw) < 1e-8 and -(p+1)/(2*p) < cap
            row["packet_B_exact"] = f"-{p+1}/{2*p}"
        yield row


def trend(p, v, e):
    x = np.log(p)
    adjusted = np.maximum(v, 1e-8)
    slope, intercept = np.polyfit(x, v, 1)
    power, log_scale = np.polyfit(x, np.log(adjusted), 1)
    tail_power = np.polyfit(x[-4:], np.log(adjusted[-4:]), 1)[0]
    ref = np.median(v[:3])
    tail = np.median(v[-4:])
    ratio = tail/ref
    if min(v[-4:]) > e and ratio >= 0.75 and tail_power >= -0.12:
        decision = "supports a fixed positive lower limit"
    elif max(v[-4:]) <= 1e-8 or (ratio <= 0.60 and tail_power <= -0.15):
        decision = "decays toward zero"
    else:
        decision = "neither"
    return dict(kind="trend", e=e, first_median=ref, tail_median=tail,
                tail_min=min(v[-4:]), ratio=ratio, tail_power=tail_power,
                log_slope=slope, log_intercept=intercept, power=power,
                power_scale=np.exp(log_scale), decision=decision)


def main():
    saved = (HERE / "paley-322-new-route-review-check.jsonl").read_text().splitlines()
    previous = {(s["q"], s["side"]): s["minimum_dispersion"] for s in map(json.loads, saved)}
    values = {e: [] for e in WIDTHS}
    for p in PRIMES:
        for row in readings(p, 1, -1, previous):
            values[row["e"]].append(row["V"])
            emit(row)
    for p, deg in ((101, 1), (401, 1), (1009, 1), (11, 2), (19, 2), (29, 2)):
        for side in ((-1, 1) if deg == 2 else (1,)):
            for row in readings(p, deg, side, previous):
                emit(row)
    for e in WIDTHS:
        emit(trend(PRIMES, np.array(values[e]), e))


if __name__ == "__main__":
    main()
