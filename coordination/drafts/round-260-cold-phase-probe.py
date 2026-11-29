"""Finite cold-phase comparisons on the original warm-credited receiver."""

import argparse
from importlib.util import module_from_spec, spec_from_file_location
from math import isqrt, sqrt
from pathlib import Path

import numpy as np


def prior_replay():
    source = Path(__file__).resolve().parents[2] / "research/paley-257-signed-local-resolvent-replay.py"
    spec = spec_from_file_location("r257_orbit", source)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def problem(p, prior, keep_states):
    n = (p - 1) // 2
    T, a, b = prior.window(n)
    symbol = prior.paley_sign(p)[:n // 2 + 1]

    def K(values, axis=-1):
        factor = symbol[:, None] if axis == 0 else symbol
        return prior.irfft(factor * prior.rfft(values, axis=axis), n=n, axis=axis)

    root = np.zeros(n)
    root[0] = 1
    warm_width = np.full(n, 2 / sqrt(n * T))
    warm_width[0] = 2
    cold_width = 2 * root
    cold = np.zeros(n)
    warm = np.zeros(n)
    credit = np.zeros(n)
    rows = []
    for t in range(b):
        if t == a:
            prefix = cold
        if t == a + 1:
            first = cold
        phi = np.hypot(warm, warm_width)
        if t > a:
            credit += (phi + warm) / 2
            if keep_states:
                rows.append(cold)
        cold = (cold + K(np.hypot(cold, cold_width))) / 2
        warm = (warm + K(phi)) / 2
    return K, K(root), n, T, a, b, prefix, first, cold, credit, rows


def receiver(cold, prefix, credit, n, d, eta):
    hinge = np.maximum(-cold - np.abs(prefix) - credit - eta * d / sqrt(n), 0)
    hinge[0] = 0
    H = np.linalg.norm(hinge)
    return H, hinge / H if H else hinge


def forecast(K, n, a, b, support):
    cold = np.zeros(n)
    width = np.zeros(n)
    width[0] = 2
    retained_rows = []
    for t in range(b):
        if t > a:
            retained_rows.append(cold[support])
        cold = (cold + K(np.hypot(cold, width))) / 2
    return np.array(retained_rows)


def hard_plan(states, mode, cutoff):
    signs = states > 0
    if mode == "negative":
        signs[:] = False
    elif mode == "hysteresis":
        current = np.zeros(signs.shape[1], dtype=bool)
        for t, row in enumerate(states):
            current[row > cutoff] = True
            current[row < -cutoff] = False
            signs[t] = current
    return signs


def measure(rows, terminal):
    signs = rows > 0
    switched = np.diff(signs, axis=0)
    positive_steps = np.nonzero(signs)[0]
    last_positive = None if not len(positive_steps) else int(positive_steps.max())
    return int(signs.sum()), int(switched.sum()), last_positive, np.linalg.norm(
        switched * terminal, axis=1).sum()


def comparison(K, k, n, T, a, b, prefix, first, credit, states, H, v, eta, mode):
    support = np.flatnonzero(v)
    terminal = v[support]
    cutoff = T**0.25 / (np.log(2 + T) * T * sqrt(len(support)))
    assignments = hard_plan(np.array(states)[:, support], mode, cutoff)
    u = np.eye(n)[:, support] - 1 / n
    records = []
    totals = np.zeros(7)
    for t in range(len(states) - 1, -1, -1):
        cold = states[t]
        phi0 = np.hypot(cold[0], 2)
        eps = 2 / phi0
        q = (phi0 - cold[0]) / 2
        donors = cold > 0
        donors[support] = assignments[t]
        m = np.where(donors, 1.0, -1.0)
        m[0] = cold[0] / phi0
        h = K(u, axis=0)
        total_h = h @ terminal
        v_plus = terminal * ~assignments[t]
        v_minus = terminal - v_plus
        positive = donors[1:]
        # These selectors partition the actual bulk. The mark is handled separately.
        cross_plus = 2 * q * (k[1:][positive] @ (h[1:][positive] @ v_plus))
        cross_minus = -2 / q * (k[1:][~positive] @ (h[1:][~positive] @ v_minus))
        mh = m[:, None] * h
        mean = mh.mean(axis=0)
        prev = (u + mh - mean) / 2
        delta = u - prev
        kr = k @ delta
        half_abel = q * ((kr - delta[0]) @ v_plus) + (kr + delta[0]) @ v_minus / q
        mark_and_mean = (k[0] * eps * (h[0] @ (v_plus - v_minus))
                         + q * (mean @ v_plus) - (mean @ v_minus) / q)
        source = eps * total_h[0]
        defect = np.abs(cold[1:]) * (m[1:] * cold[1:] < 0)
        signed_defect = defect @ total_h[1:]
        absolute_defect = np.linalg.norm(defect)
        np.testing.assert_allclose(cross_plus + cross_minus + 2 * half_abel + mark_and_mean,
                                   source, atol=1e-13)
        totals += (cross_plus, cross_minus, 2 * half_abel, mark_and_mean, source,
                   signed_defect, absolute_defect)
        records.append((q, k @ prev, prev[0], v_plus))
        u = prev

    B = first @ (u @ terminal) + np.abs(prefix) @ v
    C = credit @ v
    D = eta * (b - a) * v.sum() / sqrt(n)
    error = H + B + C + D + totals[4] + totals[5]
    np.testing.assert_allclose(error, 0, atol=1e-12)
    records.reverse()
    J = sum((q0 * (r - s) - (r + s) / q0) @ (old_plus - new_plus)
            for (q0, _, _, old_plus), (_, r, s, new_plus) in zip(records, records[1:]))
    switches = np.diff(assignments, axis=0).sum()
    print(f"  {mode} switches={switches} X±={totals[0]:.8g},{totals[1]:.8g}"
          f" J={J:.8g} Abel={totals[2]:.8g} defect={totals[5]:.8g}"
          f" defect_bound={totals[6]:.8g} telescope_error={error:.2g}", flush=True)


def examples(primes, prior, eta, dense_through):
    for p in primes:
        K, k, n, T, a, b, prefix, first, cold, credit, states = problem(
            p, prior, p <= dense_through)
        H, v = receiver(cold, prefix, credit, n, b - a, eta)
        support = np.flatnonzero(v)
        if not len(support):
            print(f"{p} empty", flush=True)
            continue
        literal = np.array(states)[:, support] if states else forecast(K, n, a, b, support)
        positives, flips, last, variation = measure(literal, v[support])
        print(f"{p} T={T} s={len(support)} H={H:.8g} positive={positives}"
              f" switches={flips} latest_positive={None if last is None else a+1+last}"
              f" V={variation:.8g}", flush=True)
        if states:
            for mode in ("literal", "negative", "hysteresis"):
                comparison(K, k, n, T, a, b, prefix, first, credit, states, H, v, eta, mode)


def scan(ceiling, prior, eta):
    visited = nonempty = affected = max_switches = 0
    max_early_age = max_price = max_variation = 0
    sample_events = []
    for p in range(5, ceiling + 1, 4):
        if any(p % d == 0 for d in range(2, isqrt(p) + 1)):
            continue
        _, _, n, T, a, b, prefix, _, cold, credit, states = problem(p, prior, True)
        visited += 1
        H, v = receiver(cold, prefix, credit, n, b - a, eta)
        support = np.flatnonzero(v)
        if not H:
            continue
        nonempty += 1
        rows = np.array(states)[:, support]
        positives, flips, last, variation = measure(rows, v[support])
        if positives:
            affected += 1
            max_switches = max(max_switches, int(np.diff(rows > 0, axis=0).sum(axis=0).max()))
            max_early_age = max(max_early_age, last)
            max_variation = max(max_variation, variation)
            price = np.linalg.norm(np.linalg.norm(np.maximum(rows, 0), axis=1), ord=1)
            max_price = max(max_price, price / T**0.25)
            sample_events.append((p, positives, flips, last))
    print("Primes, nonempty, with cold positive visit:", visited, nonempty, affected)
    print("Max per-site switches, latest positive offset from a+1, V, static mismatch / T^.25:",
          max_switches, max_early_age, max_variation, max_price)
    print("Affected primes (p, positive site-times, switches, latest offset):", sample_events)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+",
                        default=[5, 13, 37, 53, 97, 373, 997, 2069, 2273, 5077, 6257, 12553, 100049])
    parser.add_argument("--scan-through", type=int)
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--dense-through", type=int, default=7000)
    args = parser.parse_args()
    prior = prior_replay()
    if args.scan_through is None:
        examples(args.primes, prior, args.eta, args.dense_through)
    else:
        scan(args.scan_through, prior, args.eta)


if __name__ == "__main__":
    main()
