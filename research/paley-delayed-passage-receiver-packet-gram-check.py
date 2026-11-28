"""Replay the Gram and dilation identities on packets from the Paley orbit."""

import argparse
import json
from math import ceil, isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


NEARBY = runpy.run_path(str(Path(__file__).with_name(
    "paley-delayed-passage-receiver-nearby-time-modes-check.py"
)))
ORBIT, states, full = (NEARBY[key] for key in ("ORBIT", "states", "full"))
select_outputs, band_rows = (NEARBY[key] for key in ("select_outputs", "band_rows"))
geometric_power = NEARBY["geometric_power"]


def packet_rows(negative, multipliers, offset, period, scale, u, v, a, args):
    arc = np.arange(period)
    distances = np.minimum(arc, period-arc)
    upper = min(period//8, max(3, int(5*sqrt(scale))))
    lower = min(upper-2, max(1, int(0.38*period/(v-u))))
    jackson = geometric_power(period, upper)**2
    jackson /= jackson.sum()
    low_multiplier = 2*np.maximum(1-distances/(2*lower), 0)-np.maximum(1-distances/lower, 0)
    modes = np.flatnonzero((distances > lower) & (distances <= 2*(upper-1)))
    spectrum = band_rows(negative, offset, period, modes, fft.fft(jackson)*(1-low_multiplier))

    width = max(2, int(0.13*period/(v-u)))
    center = offset+(u+v+1)/2-a
    phase = 2j*np.pi/period
    shifts = np.arange(2*width-1)
    coefficients = np.minimum(shifts+1, 2*width-1-shifts)/width**2
    targets = (modes[:, None]+shifts) % period
    packet_modes = np.unique(targets)
    packet = np.zeros((len(packet_modes), spectrum.shape[1]), dtype=complex)
    for j, coefficient in enumerate(coefficients):
        packet[np.searchsorted(packet_modes, targets[:, j])] += coefficient*np.exp(-phase*j*center)*spectrum
    packet *= (1-np.exp(-phase*packet_modes))[:, None]

    sector = multipliers < 0
    packets = [fft.ifft(full(row), norm="ortho")*sector for row in packet]
    ranking = np.argsort([-np.linalg.norm(row) for row in packets], kind="stable")
    retained = []
    for index in ranking[:args.rows]:
        row = packets[index]
        row[np.argsort(-abs(row), kind="stable")[:args.frequency_cut]] = 0
        retained.append(fft.fft(row, norm="ortho"))
    return retained, packet_modes[ranking[:args.rows]].tolist(), width


def dilation_profile(rows, multipliers, weight):
    n = len(weight)
    indices = np.arange(n)
    supports = np.flatnonzero(weight)
    column = fft.ifft(multipliers).real

    def apply_k(row):
        return fft.ifft(multipliers*fft.fft(row))

    gram_norm = hole_error = sector_error = 0.0
    representatives = []
    for row in rows:
        high = abs(row) > 4*np.linalg.norm(row)*n**(-0.25)
        holes = np.union1d(np.r_[0, supports], np.flatnonzero(high))
        gram = (np.eye(len(holes))-1/n+column[(holes[:, None]-holes) % n])/2
        smallest_eigenvalue = np.linalg.eigvalsh(gram)[0]
        assert smallest_eigenvalue > 0
        gram_norm = max(gram_norm, 1/smallest_eigenvalue)
        lift = np.zeros(n, dtype=complex)
        lift[holes] = np.linalg.solve(gram, row[holes])
        representative = row-(lift-lift.mean()+apply_k(lift))/2
        hole_error = max(hole_error, float(np.max(abs(representative[holes]))))
        projected = (representative-representative.mean()-apply_k(representative))/2
        sector_error = max(sector_error, float(np.max(abs(projected-row))))
        representatives.append(representative)

    kernels = column[(supports[:, None]-indices) % n]
    profile = np.zeros(n)
    for row in representatives:
        modulated_image = fft.ifft(kernels*row, axis=1)*n
        profile += weight[supports] @ abs(modulated_image)**2
    power = sum(np.dot(weight, abs(row)**2) for row in rows)
    power_error = abs(profile[0]-4*power)

    coefficients = fft.fft(profile)/n
    coefficient_error = 0.0
    for d in np.unique(np.r_[0:8, n-7:n, n//2]):
        diagonal = weight[supports] @ (kernels*np.roll(kernels, -d, axis=1))
        direct = sum(np.dot(diagonal, row.conj()*np.roll(row, -d)) for row in representatives)
        coefficient_error = max(coefficient_error, abs(direct-coefficients[d]))

    L = max(2, isqrt(n)//4)
    pulse = np.zeros(n)
    pulse[:L] = 1
    fejer = abs(fft.fft(pulse))**2/(n*L)
    filter_weights = np.maximum(1-np.minimum(indices, n-indices)/L, 0)
    fejer_mean = np.dot(fejer, profile)
    fejer_error = abs(fejer_mean-np.dot(filter_weights, coefficients))
    row = representatives[0]
    center = np.argmax(abs(row))
    scalar_loss = 2*(1-filter_weights[(indices-center) % n])
    correlation = fft.ifft(abs(row)**2)*n
    loss_at_dilation = 2*(np.linalg.norm(row)**2
                         -(correlation*np.exp(-2j*np.pi*indices*center/n)).real)
    loss_error = abs(np.dot(fejer, loss_at_dilation)-np.dot(scalar_loss, abs(row)**2))
    errors = (hole_error, sector_error, power_error, coefficient_error, fejer_error, loss_error)
    assert gram_norm < 10 and max(errors) < 1e-10, (gram_norm, errors)
    return dict(inverse_gram_norm=gram_norm, hole_error=hole_error, sector_error=sector_error,
                power_error=power_error, coefficient_error=coefficient_error,
                fejer_error=fejer_error, loss_error=loss_error, fejer_modes=L,
                identity_power=profile[0], fejer_mean=fejer_mean, uniform_mean=coefficients[0].real,
                largest_nonzero=float(np.max(abs(coefficients[1:]))))


def replay(order, args):
    n, sign = ORBIT["field"](order)
    scale = round(n**(1/3))
    scale += scale**3 < n
    a, b, period = isqrt(scale), 4*scale, 16*scale
    r, offset = b-1, 5*scale
    apply_k = ORBIT["kernel"](n, sign)
    floor, _, _, _, _, receiver, _, _, _, _ = select_outputs(n, sign, scale, a, b, apply_k, args)
    negative = np.array([row for t, _, _, row, _, _, _ in states(n, floor, apply_k, r) if t >= a])
    span = min(ceil(2*sqrt(scale)), (r-a)//2)
    trim = min((span-1)//2, max(1, int(0.15*sqrt(scale))))
    reports = []
    for u, v in ((a+trim, a+span-trim), (r-span+trim, r-trim)):
        weight = full(np.where(negative[v-a] > negative[u-a], receiver, 0))
        weight[0] = 0
        support_size = max(1, int(0.2*sqrt(n)))
        weight[np.argsort(-weight, kind="stable")[support_size:]] = 0
        receiver_sites = int(np.count_nonzero(weight))
        assert receiver_sites > 0, (order, u, v)
        rows, modes, width = packet_rows(negative, full(sign), offset, period, scale, u, v, a, args)
        report = dilation_profile(rows, full(sign), weight)
        reports.append(dict(times=[u, v], receiver_sites=receiver_sites,
                            time_modes=modes, window_width=width, **report))
    return dict(order=order, T=scale, reports=reports)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="+", required=True)
    parser.add_argument("--rows", type=int, default=4)
    parser.add_argument("--frequency-cut", type=int, default=6)
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--level", type=float, default=0.0)
    parser.add_argument("--credit-cap", type=float, default=0.35)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--band-factor", type=float, default=512.0)
    parser.add_argument("--block", type=int, default=1)
    args = parser.parse_args()
    if args.rows < 1 or args.frequency_cut < 0:
        parser.error("use a positive row count and a nonnegative frequency cut")
    for order in args.primes:
        print(json.dumps(replay(order, args)), flush=True)


if __name__ == "__main__":
    main()
