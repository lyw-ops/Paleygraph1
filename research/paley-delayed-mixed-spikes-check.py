"""Replay the mixed difference identity after deleting exceptional shifts."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np
from scipy import fft


ORBIT = runpy.run_path(str(Path(__file__).with_name("paley-220-pair-spread-census-orbit.py")))
from square_control import square_field_sign

TOL = 5e-10


def expand(half):
    return np.r_[half, half[-2:0:-1]]


def check_orbit(n, sign, eta):
    T = round(n**(1/3))
    T += T**3 < n
    a, b = isqrt(T), 4*T
    d = b-a
    K_even = ORBIT["kernel"](n, sign)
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
        z = (z+K_even(phi))/2

    B = np.maximum(-z-np.abs(initial)-C-eta*d/sqrt(n), 0)
    B[0] = 0
    final_phi = np.sqrt(z*z+offsets)
    f = expand((final_phi-z)/2)
    velocity = expand((K_even(final_phi)-z)/2)
    B = expand(B)
    if not np.any(B):
        return dict(T=T, sites=0, probes=[])

    def K(value):
        return fft.irfft(sign*fft.rfft(value), n=n)

    def cross_correlation(left, right):
        return fft.irfft(np.conj(fft.rfft(left))*fft.rfft(right), n=n)

    positive_f = fft.irfft((sign == 1)*fft.rfft(f), n=n)
    epsilon = np.linalg.norm(positive_f)
    assert epsilon <= np.linalg.norm(velocity)+TOL
    D = cross_correlation(B, f)
    mean = B.sum()*f.sum()/n
    assert abs(D[0]-B @ f) < TOL
    assert abs(D.mean()-mean) < TOL
    U = D-mean
    if U[0] <= 0:
        return dict(T=T, sites=int(np.count_nonzero(B)), centered_contact=float(U[0]), probes=[])
    positive_U = cross_correlation(B, positive_f)
    np.testing.assert_allclose(U+K(U), 2*positive_U, rtol=0, atol=TOL)
    assert np.max(np.abs(positive_U)) <= np.linalg.norm(B)*epsilon+TOL

    p = 2*n+1
    outliers = 1+np.argsort(-np.abs(U[1:]), kind="stable")
    sizes = sorted({k for k in [1, 2, 4, 8, 16, int(p**0.25)] if k < n})
    probes = []
    for size in sizes:
        deleted = np.r_[0, outliers[:size-1]]
        beta = np.linalg.norm(U[deleted])
        u = np.zeros(n)
        u[deleted] = U[deleted]/beta
        Ku = K(u)
        X = -sqrt(n)*Ku
        Y = sqrt(n)*U/beta
        Y[deleted] = 0
        paired = (X @ Y)/n
        exact = 1+u @ Ku-2*(u @ positive_U)/beta
        assert abs(paired-exact) < TOL
        abs_u = np.abs(u).sum()
        error_bound = sqrt(p)*abs_u**2/n + 2*abs_u*np.linalg.norm(B)*epsilon/beta
        assert abs(paired-1) <= error_bound+TOL

        fourth = np.mean(X**4)
        independent_fourth = (p/(2*n))**2 * (3-1.5*np.sum(u**4))
        body_moment = np.mean(np.abs(Y)**(4/3))**0.75
        assert abs(paired) <= fourth**0.25*body_moment+TOL
        positive_X = np.maximum(X, 0)
        negative_X = np.maximum(-X, 0)
        positive_Y = np.maximum(Y, 0)
        negative_Y = np.maximum(-Y, 0)
        signed_holder = (
            np.mean(positive_X**4)**0.25*np.mean(positive_Y**(4/3))**0.75
            + np.mean(negative_X**4)**0.25*np.mean(negative_Y**(4/3))**0.75
        )
        assert paired <= signed_holder+TOL
        probes.append(dict(
            deleted=size, scale_ratio=float(beta/U[0]),
            pairing=float(paired), pairing_error=float(abs(paired-exact)),
            body_L43=float(body_moment), fourth=float(fourth),
            fourth_normalized_error=float(sqrt(p)*abs(fourth-independent_fourth)/abs_u**4),
            positive_fourth_share=float(np.mean(positive_X**4)/fourth),
        ))
    return dict(T=T, sites=int(np.count_nonzero(B)), scaled_tail=float((B @ B)/sqrt(T)),
                centered_contact=float(U[0]), probes=probes)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.005)
    args = parser.parse_args()
    if not (args.primes or args.square_roots) or args.eta <= 0:
        parser.error("supply field orders and a positive threshold")
    if not all(ORBIT["prime"](p) for p in args.primes):
        parser.error("prime orders must be congruent to 1 modulo 4")
    for p in args.primes:
        print(json.dumps(dict(order=p, **check_orbit(*ORBIT["field"](p), args.eta))), flush=True)
    for root in args.square_roots:
        full_sign = square_field_sign(root)
        n = len(full_sign)
        print(json.dumps(dict(order=root*root, **check_orbit(n, full_sign[:n//2+1], args.eta))), flush=True)


if __name__ == "__main__":
    main()
