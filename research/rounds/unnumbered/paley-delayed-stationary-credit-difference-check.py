"""Replay the stationary subtraction in the original delayed credit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy
import sys

import numpy as np


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
DAMPED = runpy.run_path(str(HERE / "paley-damped-window-certificate.py"))
ORBIT = DAMPED["ORBIT"]
sq = ORBIT["sq"]
total = ORBIT["total"]


def replay(n, sign, eta, height):
    scale = round(n ** (1 / 3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4 * scale
    d = b - a
    charged_steps = d - 1
    q = d / sqrt(n)
    beta = charged_steps / (b + 1)
    kernel = ORBIT["kernel"](n, sign)
    w, _ = DAMPED["solve"](kernel, len(sign), b)
    stationary = ORBIT["activation"](w)
    u, v = (stationary + w) / 2, (stationary - w) / 2

    floors = np.full_like(w, 1 / (scale * n))
    floors[0] = 1
    state = np.zeros_like(w)
    credit = np.zeros_like(w)
    root_identity_residual = 0.0
    for t in range(b):
        phi = np.sqrt(state**2 + 4 * floors)
        plus, minus = (phi + state) / 2, (phi - state) / 2
        root_loss = phi[0] * stationary[0] - state[0] * w[0] - 4
        root_identity_residual = max(root_identity_residual, abs(
            (plus[0] - u[0])**2 - plus[0] * u[0] * root_loss / 2
        ))
        if t == a:
            early = state.copy()
            early_negative = minus
        if t > a:
            credit += plus
        state = (state + kernel(phi)) / 2

    y0 = minus - early_negative - beta * v
    signed_credit = credit - charged_steps * u
    constant = (total(y0) - total(signed_credit) / 2) / n
    plus_projection = (y0 - total(y0) / n + kernel(y0)) / 2
    endpoint_negative = np.maximum(-state, 0)
    endpoint_error = endpoint_negative - minus + early_negative - np.maximum(-early, 0)
    error = plus_projection + endpoint_error
    static = beta * v
    response = -kernel(signed_credit) / 2 - (credit + charged_steps * u) / 2 - np.maximum(early, 0)
    score = endpoint_negative - np.abs(early) - credit
    identity_residual = score - static - response - constant - error
    identity_residual[0] = 0
    error[0] = 0

    def hinge(vector, threshold):
        result = np.maximum(vector - threshold, 0)
        result[0] = 0
        return result

    tail = hinge(score, eta * q)
    zero_cutoff_excess = hinge(score - static, 0)
    overlap = np.minimum(tail, static)
    receiver = tail > 0
    response_on_receiver = hinge(response, eta * q - constant) * receiver
    capped_negative = np.where(v <= height * q, v, 0)
    capped_negative[0] = 0
    stationary_pairing = total(-overlap * kernel(v))
    capped_pairing = total(-overlap * kernel(capped_negative))
    projection_of_w = (w - total(w) / n + kernel(w)) / 2
    pairing_prediction = total(overlap * v) - total(overlap) * total(v) / n
    pairing_prediction -= 2 * total(overlap * projection_of_w) / b
    removal_bound = sqrt(2 * n + 1) / n * total(overlap) * total(v - capped_negative)

    atol = 1e-8
    assert sqrt(sq(identity_residual)) <= atol
    assert root_identity_residual <= atol
    assert sqrt(sq(tail - overlap - response_on_receiver)) <= sqrt(sq(error * receiver)) + atol
    assert abs(stationary_pairing - pairing_prediction) <= atol
    assert abs(stationary_pairing - capped_pairing) <= removal_bound + atol
    return dict(
        T=scale, eta=eta, source_height=height, stationary_energy=sq(w),
        score_identity_residual=sqrt(sq(identity_residual)), error_norm=sqrt(sq(error)),
        root_identity_residual=root_identity_residual,
        marked_input_in_threshold_units=sqrt(2 * n + 1) * abs(signed_credit[0]) / (2 * n * q),
        constant_in_threshold_units=constant / q, original_tail=sq(tail),
        static_hinge=sq(hinge(static, eta * q / 2)),
        response_hinge=sq(hinge(response, eta * q / 2)),
        response_hinge_on_receiver=sq(hinge(response, eta * q) * receiver),
        combined_hinge=sq(hinge(static + response, eta * q)),
        stationary_overlap=sq(overlap), remaining_tail=sq(tail - overlap),
        zero_cutoff_excess=sq(zero_cutoff_excess),
        largest_excess_in_threshold_units=float(zero_cutoff_excess.max()) / q,
        stationary_pairing=stationary_pairing, capped_pairing=capped_pairing,
        stationary_pairing_residual=abs(stationary_pairing - pairing_prediction),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--through", type=int, default=0, help="include all target primes up to this order")
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.05)
    parser.add_argument("--source-height", type=float, default=1.0)
    args = parser.parse_args()
    primes = set(args.primes)
    primes.update(order for order in range(5, args.through + 1, 4) if ORBIT["prime"](order))
    if not primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if args.eta <= 0 or args.source_height <= 0:
        parser.error("eta and source height must be positive")
    for order in sorted(primes):
        n, sign = ORBIT["field"](order)
        print(json.dumps(dict(order=order, **replay(n, sign, args.eta, args.source_height))), flush=True)
    for root in args.square_roots:
        full_sign = DAMPED["square_field_sign"](root)
        n = len(full_sign)
        sign = full_sign[: n // 2 + 1]
        for direction in (1, -1):
            print(json.dumps(dict(
                order=root**2, square_root=root, direction=direction,
                **replay(n, direction * sign, args.eta, args.source_height),
            )), flush=True)


if __name__ == "__main__":
    main()
