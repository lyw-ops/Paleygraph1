"""Replay the negative activation parity convolution and its credited hinge."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign

TOL = 5e-11


def expand(half):
    return np.r_[half, half[-2:0:-1]]


def check_sign(sign):
    n = len(sign)
    index = np.arange(n)
    assert np.array_equal(sign[2*index % n], sign*np.roll(sign, n//2))


def check_row(f, sign, active=None):
    n = len(f)
    index = np.arange(n)
    even = index % 2 == 0
    mu = f.sum()/sqrt(n)
    nu = f/f.sum()
    nu_even = nu*even
    nu_odd = nu*(~even)
    imbalance = nu_even.sum()-nu_odd.sum()
    doubled = np.bincount(2*index % n, weights=nu, minlength=n)
    F = fft.fft(nu)
    product = F*np.roll(F, n//2)*F[2*index % n]
    R = fft.ifft(product).real
    doubled_transform = fft.fft(doubled)
    even_triples = fft.ifft(fft.fft(nu_even)**2*doubled_transform).real
    odd_triples = fft.ifft(fft.fft(nu_odd)**2*doubled_transform).real
    direct = even_triples-odd_triples
    identity_error = float(np.max(np.abs(R-direct)))
    assert identity_error < TOL
    assert np.max(np.abs(R[~even])) < TOL
    assert abs(product[0]-imbalance) < TOL and abs(product[n//2]-imbalance) < TOL

    forbidden = mu*np.linalg.norm(F[sign == 1])
    bound_scaled = (2+sqrt(2))*forbidden*np.linalg.norm(f)/mu**2
    uniform = (2*imbalance/n)*even
    error_scaled = n*np.max(np.abs(R-uniform))
    assert error_scaled <= bound_scaled+TOL
    if sign[n//2] == 1:
        assert abs(imbalance) <= forbidden/mu+TOL

    largest_mass_in_pair = 0.0
    pairs = 0
    for k in range(3, min(n, 64)+1):
        if n % k:
            continue
        residues = index % k
        e = np.bincount(residues, weights=nu_even, minlength=k)[:, None]
        o = np.bincount(residues, weights=nu_odd, minlength=k)[None, :]
        coset_R = np.bincount(residues, weights=R, minlength=k)[4*np.arange(k) % k]
        contrast = coset_R[:, None]-coset_R
        eligible = (4*np.subtract.outer(np.arange(k), np.arange(k))) % k != 0
        delta = 1-e-o
        lower = e**3+o**3-3*delta
        assert np.all(lower[eligible] <= contrast[eligible]+TOL)
        assert np.all(np.abs(contrast[eligible]) <= 2*bound_scaled/k+TOL)
        pairs += int(eligible.sum())
        largest_mass_in_pair = max(largest_mass_in_pair, float((1-delta)[eligible].max(initial=0)))

    result = dict(mu=float(mu), forbidden=float(forbidden), parity_imbalance=float(imbalance),
                  identity_error=identity_error, scaled_error=float(error_scaled),
                  scaled_bound=float(bound_scaled), coset_pairs=pairs,
                  largest_mass_in_tested_pair=largest_mass_in_pair)
    if active is not None:
        tested = []
        for residue, opposite in enumerate((odd_triples, even_triples)):
            members = index[active & (index % 2 == residue)]
            if not 0 < len(members) <= 512:
                continue
            sums = np.unique(np.add.outer(members, members) % n)
            sumset = np.zeros(n, dtype=bool)
            for member in members:
                sumset[(sums+2*member) % n] = True
            size = int(sumset.sum())
            source_mass = nu[members].sum()
            opposite_mass = opposite[sumset].sum()
            baseline = (-1)**residue * uniform[sumset].sum()
            assert opposite_mass >= source_mass**3 - baseline - (size/n)*bound_scaled - TOL
            tested.append(dict(parity=residue, sites=len(members), sumset_size=size,
                               source_mass_cube=float(source_mass**3), opposite_mass=float(opposite_mass)))
        result["receiver_sets"] = tested
    return result


def check_orbit(n, half_sign, eta):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b-a
    length = min(d, max(1, round(T**0.75)))
    sign = expand(half_sign)
    check_sign(sign)
    K = ORBIT["kernel"](n, half_sign)
    offsets = np.full(len(half_sign), 4/(T*n))
    offsets[0] = 4
    z = np.zeros(len(half_sign))
    credit = np.zeros_like(z)
    negative_sum = np.zeros_like(z)
    late_states = []
    for t in range(b):
        phi = np.sqrt(z*z + offsets)
        if t == a:
            initial = z
        if t > a:
            credit += (phi+z)/2
        if t >= b-length:
            negative_sum += (phi-z)/2
            late_states.append(z)
        z = (z+K(phi))/2
    f = expand(negative_sum/length)
    end = expand(z)
    final_phi_half = np.sqrt(z*z + offsets)
    terminal = (expand(final_phi_half)-end)/2
    velocity_norm = sqrt(ORBIT["sq"]((K(final_phi_half)-z)/2))
    delta = max(sqrt(ORBIT["sq"](z-row)) for row in late_states)
    debit = expand(np.abs(initial)+credit) + eta*d/sqrt(n)
    B = np.maximum(-end-debit, 0)
    B_late = np.maximum(f-debit, 0)
    B[0] = B_late[0] = 0
    assert np.linalg.norm(B-B_late) <= delta+sqrt(1/T)+TOL
    terminal_result = check_row(terminal, sign)
    late_result = check_row(f, sign, B > 0)
    assert terminal_result["forbidden"] <= velocity_norm+TOL
    start_late = expand(late_states[0])
    displacement = (end-start_late)/length
    projected_state = np.linalg.norm(fft.fft(displacement, norm="ortho")[sign == 1])
    assert abs(projected_state-late_result["forbidden"]) < TOL
    assert late_result["forbidden"] <= delta/length+TOL
    return dict(T=T, L=length, chi_2=int(sign[n//2]),
                delta_scaled=delta/T**0.25, credited_scaled=float((B @ B)/sqrt(T)),
                late_credited_scaled=float((B_late @ B_late)/sqrt(T)),
                terminal=terminal_result, late=late_result)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--sign-through", type=int)
    args = parser.parse_args()
    if not (args.primes or args.square_roots or args.sign_through) or args.eta <= 0:
        parser.error("supply field orders or a scan bound, and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("prime orders must be congruent to 1 modulo 4")
    for p in args.primes:
        print(json.dumps(dict(order=p, **check_orbit(*ORBIT["field"](p), args.eta))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        print(json.dumps(dict(order=root*root, **check_orbit(n, sign[:n//2+1], args.eta))), flush=True)
    if args.sign_through:
        primes = positions = 0
        for p in range(5, args.sign_through+1, 4):
            if ORBIT["prime"](p):
                n, half_sign = ORBIT["field"](p)
                check_sign(expand(half_sign))
                primes += 1
                positions += n
        print(json.dumps(dict(through=args.sign_through, primes=primes, positions=positions)), flush=True)


if __name__ == "__main__":
    main()
