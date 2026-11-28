"""Replay the persistent output mask and its exterior time evolution."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy.fft import fft, ifft


HERE = Path(__file__).resolve().parent
CLIPPED = runpy.run_path(str(HERE / "paley-delayed-clipped-affine-groups-check.py"))
ORBIT = CLIPPED["ORBIT"]
DAMPED = CLIPPED["DAMPED"]
full = CLIPPED["full"]
total = ORBIT["total"]
sq = ORBIT["sq"]


def trace(n, sign, a, b, r, scale, kernel):
    floor = np.full(len(sign), 1 / (scale*n))
    floor[0] = 1
    state = np.zeros(len(sign))
    credit, mean_state, mean_activation = (np.zeros_like(state) for _ in range(3))
    charge_energy = charge_mass_square = 0.0
    late_states, late_activations, late_velocities, late_masses = [], [], [], []
    for t in range(b + 1):
        phi = np.sqrt(state**2 + 4 * floor)
        velocity = (kernel(phi) - state) / 2
        g = total(phi) / (2 * sqrt(n))
        if t == a:
            window_start = state.copy()
        if t == a + 1:
            charged_start = state.copy()
        if a < t < b:
            credit += (phi + state) / 2
            mean_state += state
            mean_activation += phi
            charge_energy += sq(velocity)
            charge_mass_square += g*g
        if r <= t:
            late_states.append(state)
            late_activations.append(phi)
            late_velocities.append(velocity)
            late_masses.append(g)
        state = state + velocity

    return (
        window_start, charged_start, credit, mean_state / (b-a-1), mean_activation / (b-a-1),
        charge_energy, charge_mass_square, np.stack(late_states), np.stack(late_activations),
        np.stack(late_velocities), np.array(late_masses),
    )


def replay(n, sign, block_scale, eta, gamma):
    scale = round(n ** (1 / 3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4 * scale
    q = (b - a) / sqrt(n)
    block = max(1, round(block_scale * sqrt(scale)))
    r = b - block
    kernel = ORBIT["kernel"](n, sign)
    (early, charged_start, credit, charged_mean, charged_phi, charge_energy, charge_mass_square,
     states, activations, velocities, masses) = trace(n, sign, a, b, r, scale, kernel)
    charged_steps = b - a - 1
    end = states[-1]
    late_phi = activations[:-1].mean(axis=0)
    late_mean = states[:-1].mean(axis=0)
    late_negatives = (activations - states) / 2
    late_positives = (activations + states) / 2

    drop = sq(states[0] - charged_mean) - sq(end - charged_mean)
    boundary = (
        charged_steps * drop
        + block * (sq(charged_start) - sq(end) + 2 * total(late_mean * (end - charged_start)))
        + 2 * total((end - charged_start) * (end - states[0]))
    )
    switching = total(charged_phi * late_phi - charged_mean * late_mean) - 4*(1 + (1-1/n)/scale)
    velocity_loss = (charge_energy / charged_steps + sum(sq(v) for v in velocities[:-1]) / block
                     - 2 * total((end - charged_start) * (end - states[0])) / (charged_steps * block))
    mass_loss = 2 * (charge_mass_square / charged_steps + np.mean(masses[:-1]**2)
                     - total(charged_phi) / sqrt(n) * np.mean(masses[:-1]))
    rectangle_residual = abs(boundary / (charged_steps * block) - switching - velocity_loss - mass_loss)
    overlap = credit / charged_steps * late_negatives[:-1].mean(axis=0)
    overlap[0] = 0
    assert rectangle_residual < 1e-9
    assert 2 * total(overlap) <= switching + 4/scale + 1e-10

    tail = np.maximum(np.maximum(-end, 0) - np.abs(early) - credit - eta*q, 0)
    tail[0] = 0
    tail = np.where(tail <= 4 * scale**(-1/4), tail, 0)
    energy = sq(tail)
    result = dict(T=scale, block=block, tail_energy=energy, block_drop=drop,
                  charged_overlap=total(overlap), rectangle_residual=rectangle_residual)
    if energy == 0:
        return result

    norm = sqrt(energy)
    u = full(tail / norm)
    x = sqrt(n) * full(kernel(tail / norm))
    y = np.maximum(-x, 0)
    low, high = full(late_negatives.min(axis=0)), full(late_negatives.max(axis=0))
    credit_leverage = scale**0.25
    support = ((y >= 0.05 * norm) & (low >= 0.005 * energy / sqrt(n)) & (low <= 4*q)
               & (high <= 2*low) & (full(credit) * credit_leverage <= charged_steps * low))
    delete_count = min(scale, n - 1)
    support[np.argpartition(y, n - delete_count)[-delete_count:]] = False
    support[0] = False

    cap = gamma * norm
    h = np.minimum(y, cap)**2 + 2 * cap * np.maximum(y-cap, 0)
    length = min(max(1, isqrt(scale)), n // 2)
    origin = np.zeros_like(tail)
    origin[0] = 1
    column = full(kernel(origin))
    blurred = np.zeros(n)
    for gap in range(1-length, length):
        blurred += n * (1-abs(gap)/length) * ifft(
            fft(u * np.roll(u, -gap)) * fft(column * np.roll(column, gap))
        ).real
    h_star = np.zeros(n)
    h_star[support] = (h[support] / y[support]**2) * (x**2 - blurred)[support]
    assert all(np.all(full(state)[support] < 0) for state in states)

    kept_potential = np.array([np.dot(full(v), h_star) / sqrt(n) for v in late_negatives])
    flux_input = full(late_positives[1:].sum(axis=0))
    exterior = np.where(support, 0, flux_input)
    kh = ifft(full(sign) * fft(h_star)).real
    minus_h = (h_star - h_star.mean() - kh) / 2
    endpoint = np.dot(h_star - minus_h, full(late_negatives[-1] - late_negatives[0])) / sqrt(n)
    flux = -np.dot(kh + h_star.mean(), exterior) / (2 * sqrt(n))
    interior = np.dot(minus_h[support], flux_input[support]) / sqrt(n)
    flux_residual = abs(kept_potential[-1] - kept_potential[0] - endpoint - flux - interior)
    assert flux_residual < 1e-9
    result.update(
        output_size=int(support.sum()), core_pairing=float(np.dot(low[support], h[support]) / sqrt(n)),
        min_retained_pairing=float(kept_potential.min()), max_retained_pairing=float(kept_potential.max()),
        exterior_flux=float(flux), endpoint_error=float(endpoint), interior_flux=float(interior),
        flux_residual=float(flux_residual),
    )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="*", type=int, default=[])
    parser.add_argument("--square-roots", nargs="*", type=int, default=[])
    parser.add_argument("--block-scale", type=float, default=0.5)
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--gamma", type=float, default=0.2)
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.block_scale <= 1 or min(args.eta, args.gamma) <= 0:
        parser.error("use positive thresholds and a block scale in (0, 1]")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args.block_scale, args.eta, args.gamma))), flush=True)
    for root in args.square_roots:
        sign = DAMPED["square_field_sign"](root)
        n = len(sign)
        for direction in (1, -1):
            values = replay(n, direction * sign[:n//2+1], args.block_scale, args.eta, args.gamma)
            print(json.dumps(dict(order=root**2, direction=direction, **values)), flush=True)


if __name__ == "__main__":
    main()
