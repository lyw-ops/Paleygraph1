"""Replay the finite-prefix dual and masked budget on the actual delayed orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def check_orbit(n, sign, eta):
    T = round(n ** (1 / 3))
    T += T**3 < n
    a, b = isqrt(T), 4 * T
    d = b - a
    tau = 1 / T
    phi_squared_offset = np.full(len(sign), 4 * tau / n)
    phi_squared_offset[0] = 4
    floor_mass = 1 + tau * (1 - 1 / n)
    kernel = ORBIT["kernel"](n, sign)
    total = ORBIT["total"]
    sq = ORBIT["sq"]
    weights = (b / (b + 1)) ** np.arange(b)
    weights /= weights.sum()
    sqrt_n = sqrt(n)

    z = np.zeros(len(sign))
    prefix_activation = np.zeros_like(z)
    prefix_state = np.zeros_like(z)
    window_activation = np.zeros_like(z)
    window_state = np.zeros_like(z)
    square_change_sum = np.zeros_like(z)
    window_speed = np.zeros_like(z)
    gaps = np.zeros(b)
    energies = np.zeros(b)
    speeds = np.zeros(b)
    for t, weight in enumerate(weights):
        phi = np.sqrt(z*z + phi_squared_offset)
        transported = kernel(phi)
        increment = (transported - z) / 2
        gaps[t] = total(phi) / (2 * sqrt_n)
        energies[t], speeds[t] = sq(z), sq(increment)
        prefix_activation += weight * phi
        prefix_state += weight * z
        if t == a:
            initial = z
            initial_positive = (phi + z) / 2
        if t >= a:
            window_activation += phi / d
            window_state += z / d
            square_change_sum += (transported**2 - phi**2) / d
            window_speed += increment**2 / d
        z = z + increment

    mean_g = weights @ gaps
    deficit = floor_mass - mean_g**2
    accounted_deficit = (
        weights[-1] * sq(z) / 2
        + (weights @ energies) / (2*b)
        + (weights @ speeds) / 2
        + weights @ (gaps - mean_g)**2
    )
    delta = b / (b + 2)
    paired_projection = prefix_activation - total(prefix_activation) / n - delta * kernel(prefix_state)
    endpoint_projection = kernel((1/delta - delta)*prefix_state + 2*weights[-1]*z)
    prefix_error = max(abs(deficit - accounted_deficit), sqrt(sq(paired_projection - endpoint_projection)))
    assert prefix_error <= 1e-10 * (1 + sqrt(sq(z)))
    root_product_sqrt = sqrt(prefix_activation[0]**2 - prefix_state[0]**2) / 2
    projection_norm = sqrt(sq(paired_projection))

    positive = (window_activation + window_state) / 2
    negative = (window_activation - window_state) / 2
    occupation = d * positive - initial_positive
    raw_hinge = np.maximum(-z, 0) - np.abs(initial) - occupation
    hinge = np.maximum(raw_hinge - eta*d/sqrt_n, 0)
    deeper_hinge = np.maximum(raw_hinge - 2*eta*d/sqrt_n, 0)
    hinge[0] = 0
    deeper_hinge[0] = 0
    low_mask = (deeper_hinge > 0) & (negative <= hinge / 4)

    window_transport = kernel(window_activation)
    covariance = square_change_sum - (window_transport**2 - window_activation**2)
    endpoint_change = (z - initial) / d
    balance_left = (
        positive * negative + window_speed / 2
        + ((z - window_state)**2 - (initial - window_state)**2) / (2*d)
    )
    balance_right = tau/n + endpoint_change**2 + covariance/4
    local_error = np.max(np.abs(balance_left[1:] - balance_right[1:]))
    assert local_error <= 1e-10 * (1 + sq(z))

    low_energy = sq(deeper_hinge * low_mask)
    transfer = total(covariance * low_mask)
    low_bound = 4*d*(tau/n*total(low_mask.astype(float)) + sq(endpoint_change * low_mask))
    assert low_energy <= low_bound + d*max(transfer, 0) + 1e-9*(1 + sq(z))
    high_floor = np.maximum(negative - eta*d/(4*sqrt_n), 0)
    high_floor[0] = 0
    assert sq(deeper_hinge) - low_energy <= 16*sq(high_floor) + 1e-9*(1 + sq(z))

    receiver = hinge > 0
    receiver_weight = np.zeros_like(z)
    np.divide(hinge, -z + initial, out=receiver_weight, where=receiver)
    weighted_transfer = total(covariance * receiver_weight)
    occupation_excess = np.maximum(2*negative - occupation - eta*d/sqrt_n - 2*positive, 0)
    occupation_excess *= receiver
    receiver_error_budget = 2*d*total(receiver_weight * (tau/n + endpoint_change**2))
    signed_terms = total(hinge*(hinge + occupation + eta*d/sqrt_n + 2*positive - 2*negative))
    signed_terms += d*total(receiver_weight*(2*positive*negative + window_speed))
    assert signed_terms <= receiver_error_budget + d*weighted_transfer/2 + 1e-9*(1 + sq(z))
    assert sq(hinge) <= (
        sq(occupation_excess) + d*max(weighted_transfer, 0)
        + 2*receiver_error_budget + 1e-9*(1 + sq(z))
    )

    projected_positive = (positive + total(positive)/n + kernel(positive))/2
    projected_tail = np.maximum(-sqrt_n*projected_positive - 2*eta, 0)
    projected_tail[0] = 0
    dual_ratio = None
    if projection_norm > 0:
        dual_ratio = 4*max(root_product_sqrt - mean_g, 0)/(projection_norm*T**0.25)
    return dict(
        T=T, eta=eta, prefix_deficit=deficit, prefix_identity_error=prefix_error,
        dual_ratio_over_T_quarter=dual_ratio,
        local_identity_error=float(local_error), credited_hinge_over_sqrt_T=sq(deeper_hinge)/sqrt(T),
        projected_tail_in_same_units=sq(projected_tail)*d*d/(n*sqrt(T)),
        low_sites=int(total(low_mask.astype(float))), low_hinge_over_sqrt_T=low_energy/sqrt(T),
        low_covariance_times_sqrt_T=transfer*sqrt(T),
        negative_mean_hinge_over_sqrt_T=sq(high_floor)/sqrt(T),
        credit_receiver_sites=int(total(receiver.astype(float))),
        credit_receiver_covariance_times_sqrt_T=weighted_transfer*sqrt(T),
        occupation_excess_over_sqrt_T=sq(occupation_excess)/sqrt(T),
    )


def check_reflection_control():
    from flint import arb, ctx, fmpq, fmpq_mat

    ctx.prec = 192
    raw = fmpq_mat([
        [-1, 0, 0, -2], [1, -4, -3, 0], [-3, 1, -2, 0],
        [-4, 2, -2, -1], [1, -3, 3, -3], [2, 2, 3, -4],
        [-2, 3, -4, -2], [-3, 4, -4, -2], [-2, 0, 4, -4],
    ])
    counts = [1, 2, 2, 2, 2, 2, 2, 2, 1]
    n, size = sum(counts), len(counts)
    metric = fmpq_mat([[count * (i == j) for j in range(size)] for i, count in enumerate(counts)])
    H = fmpq_mat([[int(i == j) - fmpq(count, n) for j, count in enumerate(counts)] for i in range(size)])
    columns = H * raw
    adjoint = columns.transpose() * metric
    reflection = H - 2 * columns * (adjoint * columns).inv() * adjoint
    assert reflection * reflection == H and reflection.transpose() * metric == metric * reflection
    assert reflection * fmpq_mat([[1] for _ in counts]) == fmpq_mat([[0] for _ in counts])
    entries = [[arb(reflection[i, j]) for j in range(size)] for i in range(size)]

    def transport(source):
        return [sum(value * x for value, x in zip(row, source)) for row in entries]

    z = [arb(0) for _ in counts]
    start, stop = 1, 12
    steps = stop - start
    offsets = [arb(4)] + [arb(4) / (3*n)] * (size - 1)
    activation_history, transported_history, positive_history = [], [], []
    for t in range(stop):
        phi = [(x*x + offset).sqrt() for x, offset in zip(z, offsets)]
        image = transport(phi)
        if t >= start:
            if t == start:
                initial = z
            activation_history.append(phi)
            transported_history.append(image)
            positive_history.append([(x + f)/2 for x, f in zip(z, phi)])
        z = [(x + y)/2 for x, y in zip(z, image)]

    transfer = arb(0)
    active = []
    for i in range(1, size):
        credit = sum(row[i] for row in positive_history[1:])
        h = (-z[i]).max(arb(0)) - abs(initial[i]) - credit - arb(steps)/(200*sqrt(n))
        if h < 0:
            continue
        assert h > 0 and -z[i] + initial[i] > 0
        source = [row[i] for row in activation_history]
        target = [row[i] for row in transported_history]
        covariance = sum(y*y - x*x for x, y in zip(source, target))/steps
        covariance -= (sum(target)/steps)**2 - (sum(source)/steps)**2
        transfer += counts[i] * h / (-z[i] + initial[i]) * covariance
        active.append(i)
    assert arb("0.00024307001420693513") < transfer < arb("0.00024307001420693515")
    print(json.dumps(dict(
        reflection_control_n=n, active_half_indices=active,
        receiver_covariance_interval=transfer.str(18),
    )), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--reflection-control", action="store_true")
    args = parser.parse_args()
    if not (args.primes or args.square_roots or args.reflection_control) or args.eta <= 0:
        parser.error("supply field orders or the reflection control, and a positive threshold")
    if args.reflection_control:
        check_reflection_control()
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, reflection=1, **check_orbit(n, sign, args.eta))), flush=True)
    for h in args.square_roots:
        full_sign = square_field_sign(h)
        n = len(full_sign)
        sign = full_sign[:n//2+1]
        for side in (1, -1):
            result = check_orbit(n, side*sign, args.eta)
            print(json.dumps(dict(order=h*h, reflection=side, **result)), flush=True)


if __name__ == "__main__":
    main()
