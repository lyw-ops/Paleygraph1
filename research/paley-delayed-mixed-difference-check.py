"""Replay the centered mixed difference law on the original credited orbit."""

import argparse
import json
from math import factorial, isqrt, log, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign

TOL = 5e-10


def expand(half):
    return np.r_[half, half[-2:0:-1]]


def distance_rms(values, levels):
    distance = np.full_like(values, np.inf)
    for level in levels:
        distance = np.minimum(distance, np.abs(values-level))
    return sqrt(np.mean(distance**2))


def difference_law(B, f, k, sign):
    n = len(k)
    fft_f = fft.rfft(f)
    D = fft.irfft(np.conj(fft.rfft(B))*fft_f, n=n)
    for h in (0, 1, n//2):
        assert np.isclose(D[h], B @ np.roll(f, -h), atol=TOL, rtol=TOL)
    mean = B.sum()*f.sum()/n
    assert np.isclose(D.mean(), mean, atol=TOL, rtol=TOL)
    A = D[0]-mean
    forbidden = fft.irfft((sign == 1)*fft_f, n=n)
    error = B @ forbidden
    assert np.isclose(k @ D, -A+2*error, atol=TOL, rtol=TOL)
    if A <= 0 or n <= 2:
        return dict(centered_contact=A, sites=int(np.count_nonzero(B)))

    D_off = D[1:]-D[1:].mean()
    k_off = k[1:]-k[1:].mean()
    zeta = (n-2)/(n-1)
    gamma = 1-2*error/(zeta*A)
    assert np.isclose(k_off @ k_off, zeta, atol=TOL, rtol=TOL)
    assert np.isclose(k_off @ D_off, -zeta*A+2*error, atol=TOL, rtol=TOL)

    Y = sqrt(n)*D_off/A
    X = -gamma*sqrt(n)*k_off
    variance = (D_off @ D_off)/A**2
    residual = np.linalg.norm(Y-X)/sqrt(n)
    assert np.isclose(variance, zeta*gamma**2+residual**2, atol=TOL, rtol=TOL)
    assert np.isclose((Y @ X)/n, zeta*gamma**2, atol=TOL, rtol=TOL)
    sorted_Y = np.sort(Y)
    transport_gap = np.mean((sorted_Y-np.sort(X))**2)*(n-1)/n
    baseline = sqrt(n)*D[1:].mean()/A
    positivity_gap = np.sum(np.maximum(-X-baseline, 0)**2)/n
    assert max(transport_gap, positivity_gap) <= residual**2+TOL

    arcsine_integrals = (sqrt(2)/np.pi)*np.sin(np.pi*np.arange(n)/(n-1))
    sorted_arcsine = np.diff(sorted_Y) @ arcsine_integrals[1:-1]
    alternate = sorted_Y @ -np.diff(arcsine_integrals)
    assert np.isclose(sorted_arcsine, alternate, atol=TOL, rtol=TOL)

    levels = np.linspace(-1, 1, 5)
    levels_x = distance_rms(X, levels)
    levels_y = distance_rms(Y, levels)
    assert max(levels_x-levels_y, 0)**2*(n-1)/n <= residual**2+TOL
    return dict(centered_contact=A, sites=int(np.count_nonzero(B)), gamma=gamma,
                relative_variance=variance, baseline=baseline,
                sorted_gap=transport_gap, positivity_gap=positivity_gap,
                sorted_arcsine=sorted_arcsine, fixed_five_level_distance=levels_y)


def check_orbit(n, sign, eta):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b-a
    K = ORBIT["kernel"](n, sign)
    offsets = np.full(len(sign), 4/(T*n))
    offsets[0] = 4
    z = np.zeros(len(sign))
    C = np.zeros_like(z)
    for t in range(b):
        phi = np.sqrt(z*z+offsets)
        if t == a:
            initial = z
        if t > a:
            C += (phi+z)/2
        z = (z+K(phi))/2
    x = np.maximum(-z, 0)
    ell = sqrt(T)/(sqrt(n)*log(2+T)**2)
    B = np.maximum(x-np.abs(initial)-C-eta*d/sqrt(n), 0)
    f = np.maximum(x-ell, 0)
    full_activation = (np.sqrt(z*z+offsets)-z)/2
    B[0] = f[0] = 0
    if eta*d/sqrt(n) > ell:
        active = B > 0
        np.testing.assert_allclose(f[active], (B+np.abs(initial)+C)[active]+eta*d/sqrt(n)-ell,
                                   atol=TOL, rtol=TOL)
    impulse = np.zeros_like(z)
    impulse[0] = 1
    k = expand(K(impulse))
    assert abs(k[0]+1/n) < TOL
    assert abs(k.sum()) < TOL
    B = expand(B)
    return dict(T=T, eta=eta, scaled_tail=float((B @ B)/sqrt(T)),
                clipped=difference_law(B, expand(f), k, sign),
                full=difference_law(B, expand(full_activation), k, sign))


def poisson_certificate():
    from flint import arb, ctx

    with ctx.workprec(128):
        e_inverse = (-arb(1)).exp()
        probability = e_inverse
        cdf = arb(0)
        partial = arb(0)
        for k in range(8):
            cdf += probability
            partial += cdf.sin_pi()
            probability /= k+1
        lower = arb(2).sqrt()*partial/arb.pi()
        upper = lower+arb(2).sqrt()*100*e_inverse/(81*factorial(9))
        assert arb("0.889510") < lower and upper < arb("0.889513")
        assert 1/upper**2 > arb("1.263")
        return dict(poisson_overlap_lower=lower.str(20), poisson_overlap_upper=upper.str(20))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--poisson-certificate", action="store_true")
    args = parser.parse_args()
    if not (args.primes or args.square_roots or args.poisson_certificate) or args.eta <= 0:
        parser.error("supply field orders or the Poisson certificate, and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("prime orders must be congruent to 1 modulo 4")
    for p in args.primes:
        print(json.dumps(dict(order=p, **check_orbit(*ORBIT["field"](p), args.eta))), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        print(json.dumps(dict(order=root*root, **check_orbit(n, full_sign[:n//2+1], args.eta))), flush=True)
    if args.poisson_certificate:
        print(json.dumps(poisson_certificate()), flush=True)


if __name__ == "__main__":
    main()
