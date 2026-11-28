"""Check synthetic spatial witnesses and their two one-step Paley speeds."""

import argparse
import json
from math import sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))


def replay(order, seed, trials):
    n, multipliers = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    rho = scale**(-0.5)
    rng = np.random.default_rng(seed)
    reflection = np.minimum(np.arange(n), (-np.arange(n)) % n)

    def apply_k(row):
        return fft.irfft(multipliers * fft.rfft(row), n=n)

    def project(row, sign):
        return (row - row.mean() + sign * apply_k(row)) / 2

    marked = np.zeros(n)
    marked[0] = 1
    column = project(marked, 1)
    column /= column[0]
    padding = 2 * max(1, sqrt(n) * np.max(abs(column[1:]))) + 1
    baseline = (1 - padding / sqrt(n)) * column + padding / sqrt(n)
    assert np.min(baseline) > 0
    assert np.linalg.norm(project(baseline, -1)) < 1e-9

    receiver = support = None
    best_mass = 0.0
    for _ in range(trials):
        selected = rng.random(n//2 + 1)[reflection] < scale/n
        selected[0] = False
        sites = np.count_nonzero(selected)
        if sites < scale/2 or sites > 2*scale:
            continue
        f = selected * scale**(-0.25)
        response = apply_k(f)
        allowed = (~selected) & (response > 0) & (response <= 1/scale)
        allowed[0] = False
        mass = response[allowed].sum()
        if mass > best_mass:
            receiver, support, best_mass = f, allowed, mass
    assert receiver is not None
    response = apply_k(receiver)
    expected_size = rho * np.count_nonzero(support)
    winner = None
    best_score = 0.0
    for _ in range(trials):
        mask = support & (rng.random(n//2 + 1)[reflection] < rho)
        size = np.count_nonzero(mask)
        if size < expected_size/2 or size > 2*expected_size:
            continue
        indicator = mask.astype(float)
        interaction = np.dot(indicator, apply_k(indicator))
        if abs(interaction) > size/4:
            continue
        positive = np.where(mask, 0, baseline)
        probe = np.where(mask, response, 0)
        nu = project(positive, -1)
        score = -np.dot(probe, nu)
        if score > best_score:
            best_score = score
            winner = mask, indicator, interaction, positive, probe, nu

    assert winner is not None
    mask, indicator, interaction, positive, probe, nu = winner
    size = np.count_nonzero(mask)
    negative = marked + ((positive.sum() - 1) / size) * indicator
    velocity = (apply_k(positive + negative) - (positive - negative)) / 2
    plus, minus = project(velocity, 1), project(velocity, -1)
    assert np.max(abs(positive * negative - marked)) < 1e-9
    assert abs((positive - negative).sum()) < 1e-9
    assert np.max(probe) <= 1/scale
    speed_error = max(np.linalg.norm(plus - project(negative, 1)), np.linalg.norm(minus + nu))
    assert speed_error < 1e-9

    kernel_column = fft.irfft(multipliers, n=n)
    holes = np.flatnonzero((receiver > 0) | (abs(nu) > 4*scale**(-0.25)*n**(-0.25)))
    holes = np.union1d([0], holes)
    block = (np.eye(len(holes)) + kernel_column[(holes[:, None] - holes) % n] - 1/n) / 2
    lifted = np.zeros(n)
    lifted[holes] = np.linalg.solve(block, nu[holes])
    source = nu - project(lifted, 1)
    signed = np.dot(receiver, apply_k(mask * (apply_k(source) - source)))
    interpolation_error = max(
        np.max(abs(source[holes])), abs(source.mean()), np.linalg.norm(project(source, -1) - nu),
        abs(signed - 2*best_score),
    )
    assert interpolation_error < 1e-9

    return dict(
        order=order, T=scale, receiver_sites=int(np.count_nonzero(receiver)), mask_sites=int(size),
        score=best_score, score_times_T_quarter=best_score*scale**0.25,
        score_over_delta=best_score*scale**(5/12),
        quadratic_form_per_site=interaction/size,
        negative_speed=float(np.linalg.norm(minus)), positive_speed=float(np.linalg.norm(plus)),
        signed_pairing=signed, speed_error=speed_error, interpolation_error=interpolation_error,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--trials", type=int, default=12)
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("use at least one trial")
    for order in args.primes:
        print(json.dumps(replay(order, args.seed, args.trials)), flush=True)


if __name__ == "__main__":
    main()
