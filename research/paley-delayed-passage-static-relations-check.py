"""Replay the signed endpoint displacement and relations on a static mask."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


HERE = Path(__file__).resolve().parent
GRAM = runpy.run_path(str(HERE / "paley-delayed-passage-gram-check.py"))
ORBIT, states, full = (GRAM[name] for name in ("ORBIT", "states", "full"))
select_outputs, square_field_sign = GRAM["select_outputs"], GRAM["square_field_sign"]


def replay(n, sign, order, args):
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    r = b-1
    apply_half = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, gain_w, decline_w = select_outputs(
        n, sign, scale, a, b, apply_half, args,
    )
    endpoints = {}
    for t, _, _, negative, _, velocity_plus, _ in states(n, floor, apply_half, r):
        if t in (a, r):
            endpoints[t] = negative, velocity_plus
    difference = full(endpoints[r][0]-endpoints[a][0])
    projection = full(endpoints[r][1]-endpoints[a][1])
    growth = full(gain_w > 0) & (difference > 0)
    decline = full(decline_w > 0) & (difference < 0)
    mask = growth | decline
    density = mask.mean()
    column = fft.irfft(sign, n=n)
    f = full(receiver)

    def apply_k(row):
        return fft.irfft(sign*fft.rfft(row), n=n)

    y = apply_k(f)
    bulk = difference.copy()
    bulk[0] = 0
    image = apply_k(bulk)
    correction = 2*projection+difference.mean()-difference[0]*column
    identity_error = np.max(abs(image+difference-correction))
    assert identity_error < 1e-10
    masked_y = y*mask
    one_pass = -np.dot(masked_y, difference)
    assert np.all((masked_y*difference) <= 1e-10)
    two_pass = np.dot(masked_y, image)
    pairing_error = abs(two_pass-one_pass-np.dot(masked_y, correction))
    assert pairing_error < 1e-9

    capped = np.where(abs(bulk) <= args.source_height*scale**(-1/4), bulk, 0)
    high = bulk-capped
    high_image = apply_k(high)
    assert np.linalg.norm(high_image[mask]) <= mask.sum()**0.25*np.linalg.norm(high_image, ord=4)+1e-10

    def centered_pair(row, transported):
        return np.dot(masked_y, transported)-density*np.dot(f, row-row.mean())

    exact = centered_pair(bulk, image)
    retained = centered_pair(capped, apply_k(capped))
    high_pair = centered_pair(high, high_image)
    assert abs(exact-retained-high_pair) < 1e-9

    coefficient_cutoff = args.coefficient_factor*sqrt(density)*order**(-1/4)
    mask_spectrum = fft.rfft(mask)
    check_rows = sorted({0, n//3, n//2})
    offsets = sorted({h % n for h in range(-args.offset_radius, args.offset_radius+1)}-{0})
    signed_offsets = absolute_offsets = coefficient_error = 0.0
    retained_pairs = 0
    for h in offsets:
        product = column*np.roll(column, h)
        entries = fft.irfft(mask_spectrum*np.conj(fft.rfft(product)), n=n)+density/n
        for x in check_rows:
            direct = np.dot(mask, np.roll(product, x))+density/n
            coefficient_error = max(coefficient_error, abs(direct-entries[x]))
        use = (entries != 0) & (abs(entries) <= coefficient_cutoff)
        weights = (f*np.roll(capped, -h))[use]
        signed_offsets += np.dot(weights, entries[use])
        absolute_offsets += np.dot(abs(weights), abs(entries[use]))
        retained_pairs += np.count_nonzero(weights)
    assert coefficient_error < 1e-10
    assert abs(signed_offsets) <= absolute_offsets+1e-10
    degree_bound = coefficient_cutoff*len(offsets)*np.linalg.norm(f)*np.linalg.norm(capped)
    assert absolute_offsets <= degree_bound+1e-10
    return dict(
        T=scale, receiver_sites=int(np.count_nonzero(f)), growth_sites=int(growth.sum()),
        decline_sites=int(decline.sum()), one_pass=one_pass, two_pass=two_pass,
        centered=exact, capped=retained, high_source=high_pair, high_source_norm=np.linalg.norm(high),
        coefficient_cutoff=coefficient_cutoff, offsets=len(offsets), pairs=int(retained_pairs),
        signed_offsets=signed_offsets, absolute_offsets=absolute_offsets, degree_bound=degree_bound,
        identity_error=identity_error, pairing_error=pairing_error, coefficient_error=coefficient_error,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    parser.add_argument("--source-height", type=float, default=0.05)
    parser.add_argument("--coefficient-factor", type=float, default=0.1)
    parser.add_argument("--offset-radius", type=int, default=6)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if min(args.source_height, args.coefficient_factor, args.offset_radius) <= 0:
        parser.error("use positive height, coefficient factor and radius")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, p, args))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            order = root**2
            result = replay(n, orientation*sign[:n//2+1], order, args)
            print(json.dumps(dict(order=order, orientation=orientation, **result)), flush=True)


if __name__ == "__main__":
    main()
