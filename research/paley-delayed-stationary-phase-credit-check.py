"""Replay the mixed-floor stationary loss on the original credited window."""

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
total = ORBIT["total"]
sq = ORBIT["sq"]


def replay(n, sign, eta):
    scale = round(n ** (1 / 3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4 * scale
    suffix = isqrt(isqrt(scale))
    occupation_length = isqrt(scale)
    kernel = ORBIT["kernel"](n, sign)
    w, _ = DAMPED["solve"](kernel, len(sign), b)
    stationary_phi = ORBIT["activation"](w)
    gw = total(stationary_phi) / (2 * sqrt(n))
    w_positive = np.maximum(w, 0)
    w_negative = np.maximum(-w, 0)
    w_positive[0] = w_negative[0] = 0
    floors = np.full_like(w, 1 / (scale * n))
    floors[0] = 1
    z = np.zeros_like(w)
    credit = np.zeros_like(w)
    loss_residual = 0.0
    terminal_overlap_sum = np.zeros(2)
    negative_occupation = np.zeros_like(w)
    peak = 0.0
    velocity_energy = 0.0
    phase_energy = 0.0
    suffix_speed = 0.0
    for t in range(b):
        phi = np.sqrt(z**2 + 4 * floors)
        plus, minus = (phi + z) / 2, (phi - z) / 2
        if t == a:
            early = z.copy()
        if a < t:
            credit += plus
        z_next = (z + kernel(phi)) / 2
        velocity = z_next - z
        overlaps = np.array([total(w_positive * minus), total(w_negative * plus)])
        loss = 2 * overlaps.sum() + phi[0] * stationary_phi[0] - z[0] * w[0] - 4
        g = total(phi) / (2 * sqrt(n))
        left = sq(z_next - (1 + 1 / b) * w) + sq(velocity - w / b) + 2 * (g - gw)**2 + loss
        right = sq(z - w) + 2 * (1 - 1 / n) / scale
        loss_residual = max(loss_residual, abs(left - right))
        if t == b - suffix:
            suffix_speed = sqrt(sq(velocity))
        if t >= b - suffix:
            terminal_overlap_sum += overlaps
        if t >= b - occupation_length:
            negative_occupation += minus
            if t == b - occupation_length:
                occupation_start = z.copy()
        z = z_next
        peak = max(peak, sq(z))
        velocity_energy += sq(velocity)
        phase_energy += loss

    phi = np.sqrt(z**2 + 4 * floors)
    terminal_overlaps = np.array([
        total(w_positive * (phi - z) / 2),
        total(w_negative * (phi + z) / 2),
    ])
    suffix_bound = terminal_overlap_sum / suffix + (suffix + 1) / 2 * suffix_speed * np.array([
        sqrt(sq(w_positive)), sqrt(sq(w_negative)),
    ])
    negative = np.maximum(-z, 0)
    tail = np.maximum(negative - np.abs(early) - credit - eta * (b - a) / sqrt(n), 0)
    tail[0] = 0
    receiver = tail > 0
    removed = np.minimum(tail, np.abs(w))
    tail_overlap = total(tail * w_positive)
    negative_occupation /= occupation_length
    displacement = (z - occupation_start) / occupation_length
    projected_displacement = (displacement - total(displacement) / n + kernel(displacement)) / 2
    signed_pairing = total(-tail * kernel(negative_occupation))
    pairing_prediction = (
        total(tail * negative_occupation)
        - total(tail) * total(negative_occupation) / n
        - 2 * total(tail * projected_displacement)
    )

    atol = 1e-8
    assert loss_residual <= atol
    assert np.all(terminal_overlaps <= suffix_bound + atol)
    assert tail_overlap <= terminal_overlaps[0] + atol
    assert sq(removed) <= tail_overlap + sq(w_negative) + atol
    assert sq(credit * receiver) <= sq(negative * receiver) + atol
    assert abs(signed_pairing - pairing_prediction) <= atol
    negative[0] = 0
    return dict(
        T=scale, eta=eta, stationary_energy=sq(w), stationary_bulk_positive=sq(w_positive),
        stationary_bulk_negative=sq(w_negative), maximum_orbit_energy=peak,
        terminal_bulk_negative=sq(negative),
        velocity_energy=velocity_energy, phase_energy=phase_energy,
        receiver_size=int(total(receiver.astype(float))), tail_energy=sq(tail),
        clipped_tail_energy=sq(tail - removed), mass_on_stationary_positive=tail_overlap,
        clipped_difference_energy=sq(removed), loss_max_residual=loss_residual,
        terminal_phase=terminal_overlaps.tolist(), terminal_phase_bound=suffix_bound.tolist(),
        suffix_signed_pairing=signed_pairing,
        suffix_pairing_residual=abs(signed_pairing - pairing_prediction),
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if args.eta < 0:
        parser.error("eta must be nonnegative")
    for order in args.primes:
        n, sign = ORBIT["field"](order)
        print(json.dumps(dict(order=order, **replay(n, sign, args.eta))), flush=True)
    for root in args.square_roots:
        full_sign = DAMPED["square_field_sign"](root)
        n = len(full_sign)
        sign = full_sign[:n // 2 + 1]
        for direction in (1, -1):
            print(json.dumps(dict(
                order=root**2, square_root=root, direction=direction,
                **replay(n, direction * sign, args.eta),
            )), flush=True)


if __name__ == "__main__":
    main()
