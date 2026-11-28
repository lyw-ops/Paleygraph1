"""Check directional negative lags against the actual exterior credit."""

import argparse
from collections import deque
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def check(n, sign, eta, alpha):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b - a
    h = 2*int(alpha*sqrt(T)) + 1
    if h >= d:
        raise ValueError("lag exceeds the original window")
    kernel = ORBIT["kernel"](n, sign)
    sq = ORBIT["sq"]
    counts = np.full(len(sign), 2)
    counts[[0, -1]] = 1
    offsets = np.full(len(sign), 4/(T*n))
    offsets[0] = 4
    zero_offsets = np.zeros_like(offsets)
    zero_offsets[0] = 4

    z = np.zeros(len(sign))
    credit = np.zeros_like(z)
    for t in range(b):
        phi = np.sqrt(z*z + offsets)
        if t == a:
            initial = z
        if t > a:
            credit += (phi + z)/2
        z = (z + kernel(phi))/2
    hinge = np.maximum(-z - np.abs(initial) - credit - eta*d/sqrt(n), 0)
    hinge[0] = 0
    selected = hinge > 0
    local_counts = counts[selected]
    weights = local_counts * hinge[selected]/(initial[selected] - z[selected])

    z = np.zeros(len(sign))
    zero = np.zeros_like(z)
    positive_history, negative_history = deque(), deque()
    rolling_credit = np.zeros_like(z)
    local_positive = np.zeros((d, len(weights)))
    local_negative = np.empty_like(local_positive)
    exterior = np.empty((d-h, len(weights)))
    exterior_mean = np.empty(d-h)
    positive_energy = np.zeros(b)
    zero_energy = np.zeros(b)
    mass_sq_sum = 0.0
    forbidden_loss = 0.0
    interior_loss = 0.0
    constant_loss = 0.0
    floor_loss = 0.0
    for t in range(b):
        phi = np.sqrt(z*z + offsets)
        phi_zero = np.sqrt(zero*zero + zero_offsets)
        positive = (phi + z)/2
        negative = (phi - z)/2
        zero_part = np.maximum(-zero[selected], 0)
        positive_energy[t] = sq(z)
        zero_energy[t] = sq(zero)
        mass_sq_sum += (counts @ positive)**2/n
        if t >= a:
            local_negative[t-a] = zero_part
            negative_history.append((negative, zero_part))
            if t > a:
                positive_history.append(positive)
                rolling_credit += positive
                if len(positive_history) > h:
                    rolling_credit -= positive_history.popleft()
                local_positive[t-a] = positive[selected]
            if t >= a+h:
                previous, zero_before = negative_history.popleft()
                lagged = negative - previous
                projection = (rolling_credit - counts @ rolling_credit/n - kernel(rolling_credit))/2
                forbidden_loss += sq(lagged - projection)
                floor_difference = zero_part - zero_before - lagged[selected]
                floor_loss += floor_difference**2 @ weights
                interior_loss += rolling_credit[selected]**2 @ local_counts
                source = rolling_credit.copy()
                source[selected] = 0
                exterior_mean[t-a-h] = counts @ source/n
                constant_loss += weights.sum()*exterior_mean[t-a-h]**2
                exterior[t-a-h] = kernel(source)[selected]/2
        z = (z + kernel(phi))/2
        zero = (zero + kernel(phi_zero))/2

    assert forbidden_loss <= positive_energy[h] + 1e-9
    assert interior_loss <= h*(credit[selected]**2 @ local_counts) + 1e-10
    assert constant_loss <= weights.sum()*h*h*mass_sq_sum/n + 1e-10
    negative_lag = local_negative[h:] - local_negative[:-h]
    squared_error = ((negative_lag + exterior)**2).sum(axis=0) @ weights
    error_bound = (sqrt(forbidden_loss) + sqrt(interior_loss) + sqrt(floor_loss) + sqrt(constant_loss)/2)**2
    assert squared_error <= error_bound + 1e-9

    def energy(array):
        return float((array**2).sum(axis=0) @ weights)

    up = energy(np.maximum(negative_lag, 0))
    down = energy(np.maximum(-negative_lag, 0))
    boundary = abs((local_negative[h:]**2 - local_negative[:-h]**2).sum(axis=0) @ weights)
    amplitude = energy(local_negative[h:] + local_negative[:-h])
    assert up <= boundary + sqrt(amplitude*down) + 1e-10
    assert down <= boundary + sqrt(amplitude*up) + 1e-10

    radius = int(T**(3/4))
    credit_threshold = T**(-1/8)
    endpoint_height = np.maximum(local_negative[h:], local_negative[:-h])
    starts = np.arange(d-h)
    prefix = np.vstack((np.zeros(len(weights)), np.cumsum(local_positive, axis=0)))
    nearby = prefix[np.minimum(d, starts+h+radius+1)] - prefix[np.maximum(0, starts-radius)]
    bad = nearby > credit_threshold*endpoint_height
    calendar_charge = float((nearby*endpoint_height).sum(axis=0) @ weights)
    possible_offsets = min(d-1, h+radius)
    lag_budget = 2*b*(2*possible_offsets+1)/T
    lag_budget += 2*np.maximum(positive_energy[1:possible_offsets+1], zero_energy[1:possible_offsets+1]).sum()
    assert calendar_charge <= lag_budget + 1e-9
    assert energy(negative_lag*bad) <= calendar_charge/credit_threshold + 1e-10
    scale = d*sqrt(T)
    return dict(
        T=T, eta=eta, h=h, sites=int(local_counts.sum()),
        up_scaled=up/scale, down_scaled=down/scale,
        transport_up_scaled=energy(np.maximum(-exterior, 0))/scale,
        transport_down_scaled=energy(np.maximum(exterior, 0))/scale,
        with_constant_down_scaled=energy(np.maximum(exterior + exterior_mean[:, None]/2, 0))/scale,
        array_error_scaled=float(squared_error/scale),
        calendar_deleted_scaled=energy(negative_lag*bad)/scale,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--alpha", type=float, default=0.5)
    parser.add_argument("--through", type=int)
    args = parser.parse_args()
    if (
        not (args.primes or args.square_roots or args.through)
        or args.eta <= 0 or args.alpha <= 0 or (args.through is not None and args.through < 5)
    ):
        parser.error("supply field orders, a positive threshold and a positive lag constant")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("supply target primes congruent to 1 modulo 4")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, orientation=1, **check(n, sign, args.eta, args.alpha))), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        for orientation in (1, -1):
            result = check(n, orientation*full_sign[:n//2+1], args.eta, args.alpha)
            print(json.dumps(dict(order=root*root, orientation=orientation, **result)), flush=True)
    if args.through is not None:
        checked = 0
        nonempty = 0
        positive = []
        for p in range(5, args.through+1, 4):
            if not ORBIT["prime"](p):
                continue
            n, sign = ORBIT["field"](p)
            result = check(n, sign, args.eta, args.alpha)
            checked += 1
            nonempty += bool(result["sites"])
            if result["transport_down_scaled"] > 1e-14:
                positive.append((result["transport_down_scaled"], p))
        print(json.dumps(dict(
            through=args.through, checked=checked, nonempty=nonempty, eta=args.eta, alpha=args.alpha,
            positive_exterior_cases=len(positive), largest_positive=sorted(positive, reverse=True)[:5],
        )), flush=True)


if __name__ == "__main__":
    main()
