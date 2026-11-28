"""Replay the curvature formula using a balanced sum of the actual credit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign


def check(n, sign, eta):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b-a
    K = ORBIT["kernel"](n, sign)
    counts = np.full(len(sign), 2)
    counts[[0, -1]] = 1
    j = np.full(len(sign), 1/sqrt(n))
    offsets = np.full(len(sign), 4/(T*n))
    offsets[0] = 4

    def project(row, side):
        return (row - ((counts*row) @ j)*j + side*K(row))/2

    z = np.zeros(len(sign))
    credit = np.zeros_like(z)
    weighted = np.zeros_like(z)
    state_sum = np.zeros_like(z)
    phi_sum = np.zeros_like(z)
    velocity_squares = np.zeros_like(z)
    for t in range(b):
        phi = np.sqrt(z*z + offsets)
        plus = (phi+z)/2
        velocity = (K(phi)-z)/2
        if t == a:
            initial, initial_plus, initial_velocity = z, plus, velocity
        if t >= a:
            state_sum += z
            phi_sum += phi
            velocity_squares += velocity**2
        if t > a:
            credit += plus
            weighted += ((2*(t-a)-d)/d)*plus
        z = z + velocity
    end = z
    final_phi = np.sqrt(end*end + offsets)
    final_plus = (final_phi+end)/2
    final_velocity = (K(final_phi)-end)/2

    curvature = ((d-1)*(initial+end) - 2*(state_sum-initial))/d
    boundary = (1-1/d)*(initial_plus+final_plus) - 2*credit/d
    velocity_boundary = (1-1/d)*(initial_velocity+final_velocity)
    velocity_boundary -= (2/d)*(end-initial-initial_velocity)
    mass_boundary = (counts*j) @ boundary
    error = -(1-1/d)*project(final_plus, -1) + project(credit, -1)/d
    error -= project(velocity_boundary, 1) + mass_boundary*j
    exact_error = float(np.max(np.abs(curvature - boundary + project(weighted, -1) - error)))
    assert exact_error < 5e-11

    bulk_weighted = weighted.copy()
    bulk_weighted[0] = 0
    transport = K(bulk_weighted) - bulk_weighted
    reconstructed = boundary + transport/2 + error
    impulse = np.zeros_like(z)
    impulse[0] = weighted[0]
    reconstructed += (K(impulse) + ((counts*j) @ weighted)*j - impulse)/2
    assert np.max(np.abs(reconstructed-curvature)) < 5e-11

    q = d/sqrt(n)
    height = (-end-np.abs(initial)-credit)/q
    height[0] = 0
    ordered = np.flatnonzero(height > eta)
    ordered = ordered[np.argsort(-height[ordered], kind="stable")]
    if len(ordered) == 0:
        return dict(T=T, sites=0, identity_error=exact_error, greatest_exact=0.0,
                    greatest_signed=0.0, greatest_without_start=0.0, least_paired_transport=0.0)

    displacement = initial-end
    overlap = ((phi_sum/d)**2-(state_sum/d)**2)/4
    variance = velocity_squares/d-(displacement/d)**2
    charge = 4*(overlap-offsets/4)+2*variance
    curvature_from_transport = transport/2+(1-1/d)*initial_plus
    densities = np.stack((
        charge-2*displacement*curvature/d,
        charge-2*displacement*curvature_from_transport/d,
        charge-displacement*transport/d,
        displacement*transport/d,
    ))
    # The slope of each threshold curve is the negative prefix sum of its coefficients.
    h = height[ordered]
    coefficient = sqrt(T)*q*(counts[ordered]/displacement[ordered])*densities[:, ordered]
    endpoints = np.r_[h, eta]
    increments = (endpoints[:-1]-endpoints[1:])*np.cumsum(coefficient, axis=1)
    values = np.column_stack((np.zeros(len(densities)), np.cumsum(increments, axis=1)))
    np.testing.assert_allclose(values[:, -1], coefficient @ (h-eta), rtol=0, atol=1e-10)
    return dict(
        T=T, sites=int(counts[ordered].sum()), identity_error=exact_error,
        greatest_exact=float(values[0].max()), greatest_signed=float(values[1].max()),
        greatest_without_start=float(values[2].max()), least_paired_transport=float(values[3].min()),
        signed_at_eta=float(values[1, -1]), transport_at_eta=float(values[3, -1]),
        worst_eta=float(endpoints[values[1].argmax()]),
        worst_without_start_eta=float(endpoints[values[2].argmax()]),
    )


def certify_start_term():
    from flint import acb, arb, ctx

    p, T, a, b = 53, 3, 1, 12
    n, half_sign = ORBIT["field"](p)
    sign = [int(s) for s in np.r_[half_sign, half_sign[-2:0:-1]]]
    d = b-a
    with ctx.workprec(128):
        def apply(row):
            return [value.real for value in acb.dft(
                [s*value for s, value in zip(sign, acb.dft(row))], inverse=True
            )]

        weights = [arb(1)] + [arb(1)/(T*n)]*(n-1)
        states = [[arb(0)]*n]
        activations, images = [], []
        for _ in range(b):
            z = states[-1]
            phi = [(value**2 + 4*weight).sqrt() for value, weight in zip(z, weights)]
            image = apply(phi)
            activations.append(phi)
            images.append(image)
            states.append([(x+y)/2 for x, y in zip(z, image)])
        plus = [[(phi+z)/2 for phi, z in zip(activations[t], states[t])] for t in range(a, b)]
        weighted = [sum(arb(2*k-d)*plus[k][i]/d for k in range(1, d)) for i in range(n)]
        weighted[0] = arb(0)
        transported = apply(weighted)
        eta_q = arb(d)/(10000*arb(n).sqrt())
        support = []
        unfiltered, with_start, without_start = arb(0), arb(0), arb(0)
        for i in range(1, n):
            start, end = states[a][i], states[b][i]
            hinge = -end-abs(start)-sum(row[i] for row in plus[1:])-eta_q
            if hinge < 0:
                continue
            assert hinge > 0 and start-end > 0
            support.append(i)
            images_i = [row[i] for row in images[a:]]
            phi_i = [row[i] for row in activations[a:]]
            state_i = [row[i] for row in states[a:b]]
            velocities = [(image-z)/2 for image, z in zip(images_i, state_i)]
            receiver = hinge/(start-end)
            overlap = ((sum(phi_i)/d)**2-(sum(state_i)/d)**2)/4
            variance = sum(x**2 for x in velocities)/d-((end-start)/d)**2
            charge = 4*(overlap-weights[i])+2*variance
            correction = (transported[i]-weighted[i])/d
            without_start += receiver*charge-hinge*correction
            with_start += receiver*charge-hinge*(correction+2*(d-1)*plus[0][i]/d**2)
            unfiltered += receiver*(sum(y**2-x**2 for x, y in zip(phi_i, images_i))/d
                                    - (sum(images_i)/d)**2 + (sum(phi_i)/d)**2)
        scaled = [arb(T).sqrt()*x for x in (unfiltered, with_start, without_start)]
        for value, lower, upper in zip(scaled, ("-0.020820", "-0.002152", "0.005558"),
                                      ("-0.020819", "-0.002151", "0.005559")):
            assert arb(lower) < value < arb(upper), value
        return dict(p=p, eta="1/10000", support=support, unfiltered=scaled[0].str(19),
                    with_start=scaled[1].str(19), without_start=scaled[2].str(19))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--through", type=int)
    parser.add_argument("--certify-start-term", action="store_true")
    args = parser.parse_args()
    if not (args.primes or args.square_roots or args.through or args.certify_start_term) or args.eta <= 0:
        parser.error("supply field orders or a scan bound, and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("prime orders must be congruent to 1 modulo 4")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, orientation=1, **check(n, sign, args.eta))), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        for side in (1, -1):
            result = check(n, side*full_sign[:n//2+1], args.eta)
            print(json.dumps(dict(order=root*root, orientation=side, **result)), flush=True)
    if args.certify_start_term:
        print(json.dumps(certify_start_term()), flush=True)
    if args.through:
        keys = ("greatest_exact", "greatest_signed", "greatest_without_start", "least_paired_transport")
        counts = dict.fromkeys(keys, 0)
        records = {key: (0.0, None) for key in keys}
        primes = nonempty = 0
        for p in range(5, args.through+1, 4):
            if ORBIT["prime"](p):
                result = check(*ORBIT["field"](p), args.eta)
                primes += 1
                nonempty += result["sites"] > 0
                for key in keys:
                    magnitude = abs(result[key])
                    counts[key] += magnitude > 1e-12
                    if magnitude > records[key][0]:
                        records[key] = (magnitude, p)
        print(json.dumps(dict(through=args.through, primes=primes, nonempty=nonempty,
                              failures=counts, largest_magnitudes=records)), flush=True)


if __name__ == "__main__":
    main()
