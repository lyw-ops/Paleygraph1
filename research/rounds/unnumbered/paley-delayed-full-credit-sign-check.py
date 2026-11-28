"""Replay the full-credit margin, cyclic sources, and exterior threshold sign."""

import argparse
from collections import deque
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))


def cyclic_blocks(rows, width):
    """Yield each consecutive width-term sum, with wrapping at the end."""
    first = []
    queue = deque()
    total = None
    row_count = 0
    for row in rows:
        row_count += 1
        if len(first) < width - 1:
            first.append(row)
        queue.append(row)
        if total is None:
            total = np.zeros_like(row)
        total += row
        if len(queue) == width:
            yield total
            total -= queue.popleft()
    assert row_count >= width
    for row in first:
        total += row
        yield total
        total -= queue.popleft()


def check(p, alpha, eta, all_thresholds=False):
    n, sign = ORBIT["field"](p)
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b-a
    D = d-1
    h = 2*int(alpha*sqrt(T))+1
    if h > D:
        raise ValueError("lag exceeds the charged interval")
    omitted = max(1, int(T**0.25))
    K = ORBIT["kernel"](n, sign)
    count = np.full(len(sign), 2)
    count[[0, -1]] = 1
    offsets = np.full(len(sign), 4/(T*n))
    offsets[0] = 4

    def orbit():
        z = np.zeros(len(sign))
        for t in range(b):
            phi = np.sqrt(z*z+offsets)
            plus = (phi+z)/2
            velocity = (K(phi)-z)/2
            yield t, z, plus, velocity
            z = z+velocity

    def charged_rows():
        return (plus for t, _, plus, _ in orbit() if t > a)

    credit = np.zeros(len(sign))
    for t, z, plus, velocity in orbit():
        if t == a:
            initial, initial_velocity = z, velocity
            initial_mass = (count @ plus)/sqrt(n)
        if t > a:
            credit += plus
    end = z+velocity
    height = sqrt(n)/d*(-end-np.abs(initial)-credit)
    height[0] = 0
    inside = np.flatnonzero(height > 0)
    order = inside[np.argsort(-height[inside], kind="stable")]
    active = height > eta
    weights = count[active]*(height[active]-eta)*d/(sqrt(n)*(initial[active]-end[active]))
    credit_image = K(credit)
    velocity_change = velocity-initial_velocity
    plus_change = (velocity_change - (count @ velocity_change)/n + K(velocity_change))/2
    error = 2*np.abs(velocity) + 2*np.abs(plus_change) + 2/sqrt(T*n)
    constant_margin = (count @ credit)/sqrt(n) - 2*((count @ plus)/sqrt(n)-initial_mass)
    margin = -2*end-2*np.abs(initial)-credit
    sign_slack = credit_image[inside]+margin[inside]-error[inside]-max(0,-constant_margin)/sqrt(n)
    assert sign_slack.max(initial=0) < 1e-10

    if all_thresholds and len(order):
        impulse = np.zeros(len(sign))
        impulse[0] = 1
        column = K(impulse)
        sums = order[:, None] + order
        matrix = column[np.abs(order[:, None]-order)] + column[np.minimum(sums,n-sums)]*(order != n//2)
        distinct = np.r_[height[order[:-1]] > height[order[1:]], True]
        valid = np.triu(np.ones((len(order), len(order)), dtype=bool)) & distinct[None, :]

    full_power = 0.0
    exterior_power = 0.0
    largest = None
    mean_check = np.zeros(len(order))
    for index, block in enumerate(cyclic_blocks(charged_rows(), h)):
        image = K(block)
        mean_check += image[order]
        full_power += np.maximum(image[active], 0)**2 @ weights
        if index <= D-h:
            if all_thresholds and len(order):
                outputs = image[order,None] - np.cumsum(matrix*block[order], axis=1)
                outputs[~valid] = -np.inf
                row, column_index = np.unravel_index(outputs.argmax(), outputs.shape)
                value = float(outputs[row,column_index])
                if largest is None or value > largest[0]:
                    lower = height[order[column_index+1]] if column_index+1 < len(order) else 0
                    witness_eta = float((height[order[column_index]]+lower)/2)
                    largest = (value, a+index, int(order[row]), witness_eta)
                    mask = height > witness_eta
                    source = block.copy()
                    source[mask] = 0
                    assert abs(K(source)[order[row]]-value) < 1e-10
            if np.any(active):
                source = block.copy()
                source[active] = 0
                exterior_power += np.maximum(K(source)[active], 0)**2 @ weights
    mean_error = np.abs(mean_check-h*credit_image[order]).max(initial=0)
    assert mean_error < 1e-9
    long_power = 0.0
    if not all_thresholds:
        for removed in cyclic_blocks(charged_rows(), omitted):
            long_power += np.maximum(credit_image[active] - K(removed)[active],0)**2 @ weights
    scale = d*sqrt(T)
    return dict(
        p=p,T=T,h=h,eta=eta,nonempty=bool(len(order)),constant_margin=constant_margin,
        cyclic_mean_error=float(mean_error),max_exterior_all_thresholds=largest,
        full_positive_scaled=float(full_power/scale),exterior_positive_scaled=float(exterior_power/scale),
        long_positive_scaled=float(long_power/scale) if not all_thresholds else None,omitted=omitted,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("primes",nargs="*",type=int)
    parser.add_argument("--through",type=int)
    parser.add_argument("--alpha",type=float,default=0.5)
    parser.add_argument("--eta",type=float,default=0.005)
    args = parser.parse_args()
    if not (args.primes or args.through) or args.alpha <= 0 or args.eta < 0:
        parser.error("supply target primes or a limit, a positive lag constant, and a nonnegative threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("use primes congruent to 1 modulo 4")
    for p in args.primes:
        print(json.dumps(check(p,args.alpha,args.eta)),flush=True)
    if args.through:
        checked = 0
        witness = []
        for p in range(5,args.through+1,4):
            if not ORBIT["prime"](p):
                continue
            checked += 1
            result = check(p,args.alpha,args.eta,all_thresholds=True)
            if result["nonempty"]:
                witness.append((result["max_exterior_all_thresholds"],p,result["h"]))
        print(json.dumps(dict(
            through=args.through,alpha=args.alpha,checked=checked,nonempty=len(witness),
            positive=sum(row[0][0]>1e-10 for row in witness),
            largest=max(witness) if witness else None,
        )),flush=True)


if __name__ == "__main__":
    main()
