"""Independent finite certificates. From the isolate, run with the supplied Python -B."""
from math import isqrt
from pathlib import Path
import runpy

from flint import acb, arb, ctx
import numpy as np
from scipy.linalg import eigh, helmert

# Only the floating-point face proposal is shared. Its output is a trial.
propose = runpy.run_path(str(Path(__file__).with_name(
    "paley-303-abel-sign-cone-check.py")))["propose"]
ctx.prec = 192


def symbol_for(p):
    assert p % 4 == 1 and all(p % d for d in range(2, isqrt(p) + 1))
    n = (p - 1) // 2
    # Select the first generator by the prime-divisor order test.
    divisors = [d for d in range(2, p) if (p - 1) % d == 0
                and all(d % m for m in range(2, isqrt(d) + 1))]
    g = next(g for g in range(2, p)
             if all(pow(g, (p - 1) // d, p) != 1 for d in divisors))
    symbol = [pow((1 - pow(g, 2*j, p)) % p, n, p) for j in range(n)]
    assert set(symbol) == {0, 1, p-1}
    symbol = [-1 if c == p-1 else c for c in symbol]
    assert symbol[0] == 0 and symbol[1:] == symbol[:0:-1]
    return symbol


def apply_k(symbol, row):
    freq = [c*z for c, z in zip(symbol, acb.dft(row))]
    return [z.real for z in acb.dft(freq, inverse=True)]


def check_mask(symbol, h):
    # Treat a binary64 trajectory as arbitrary dyadic points. Bound its actual
    # one-step defects at those points and accumulate a posteriori errors.
    n = len(symbol)
    state = np.zeros(n)
    rho = arb(h-1)/h
    weight = 1-rho
    error = mean_error = arb(0)
    average = [arb(0)]*n
    steps = 42*h
    for _ in range(steps):
        points = [arb(float(x)) for x in state]
        average = [s+weight*x for s, x in zip(average, points)]
        mean_error += weight*error
        phi = np.abs(state)
        phi[0] = np.hypot(2, state[0])
        nxt = (state + np.fft.ifft(np.fft.fft(phi)*symbol).real)/2
        exact_phi = [abs(x) for x in points]
        exact_phi[0] = (4+points[0]**2).sqrt()
        image = apply_k(symbol, exact_phi)
        max_defect = max(abs((x+y)/2-float(z)).upper()
                         for x, y, z in zip(points, image, nxt))
        error = (error + arb(n).sqrt()*max_defect).upper()
        state, weight = nxt, weight*rho
    error = (mean_error + rho**steps*arb(2*(steps+h-1)).sqrt()).upper()
    margin = min(abs(x).lower() for x in average[1:])-error
    assert margin > 0
    signs = np.array([1]+[1 if x > 0 else -1 for x in average[1:]])
    return signs, margin, error


def certify_face(symbol, h, signs, printed_active, printed_inactive):
    kappa = arb(h+1)/(h-1)
    trial, face = propose(symbol, signs, float(kappa))
    assert face[0] and np.array_equal(face[1:], face[:0:-1])
    # Round at a common denominator and enforce the face equations exactly.
    integers = [round(float(x)*2**80) if free else 0 for x, free in zip(trial, face)]
    integers[0] = -sum(integers[1:])
    x = [arb(z)/2**80 for z in integers]
    assert sum(x).is_zero()
    src = [int(d)*z for d, z in zip(signs, x)]
    src[0] += 1
    grad = [kappa*z-y for z, y in zip(x, apply_k(symbol, src))]
    mean = sum(g for g, free in zip(grad, face) if free)/int(face.sum())
    residual = sum((g-mean)**2 for g, free in zip(grad, face) if free).sqrt().upper()
    dist = (residual/(kappa-1)).upper()
    active = min((int(d)*z).lower() for d, z, free in zip(signs[1:], x[1:], face[1:])
                 if free)-dist
    assert active > arb(printed_active)
    # From trial to exact face solve, grad changes by at most (kappa+1)*dist.
    inactive = [(int(d)*(g-grad[0])).lower() for d, g, free in zip(signs, grad, face)
                if not free]
    inactive_lower = None
    if inactive:
        inactive_lower = (min(inactive)-2*(kappa+1)*dist)/kappa
        assert inactive_lower > arb(printed_inactive)
    norm = sum(z**2 for z in x).sqrt()+arb(0, dist)
    energy = norm**2
    assert arb("0.934")-energy > arb("0.00039529")
    print("mark", signs[0], "sites", face.sum(), "distance", dist, "active", active,
          "inactive (projection units)", inactive_lower, "energy", energy, flush=True)
    return face


def full_space_diagnostic(symbol, signs, face, h):
    sites = np.flatnonzero(face)
    basis = helmert(len(sites))
    kernel = np.fft.ifft(symbol).real
    block = kernel[(sites[:, None]-sites) % len(kernel)]
    source = basis @ kernel[sites]
    a = 2/(h-1)
    matrix = (1+a)*np.eye(len(sites)-1) - (basis @ (block*signs[sites])) @ basis.T
    values, vectors = eigh(matrix @ matrix.T)
    weights = (vectors.T @ source)**2
    bottom = values < (2*a)**2
    print("full-space binary64", len(values), "energy", sum(weights/values),
          "peak", max(np.cumsum(weights)/values), "bottom mass", sum(weights[bottom]),
          "bottom energy", sum(weights[bottom]/values[bottom]), flush=True)


def main():
    for p, positives, sites, mask_margin, active, inactive in [
        (149, 36, 74, ".0360268", (".0177372", ".0181733"), (None, None)),
        (1009, 269, 494, ".00117144", (".00047544", ".00048397"),
         (".00033904", ".00034512")),
        (10193, 2544, 5028, ".0000569610", (".000016802", ".000016690"),
         (".000006814", ".000006769")),
    ]:
        symbol = symbol_for(p)
        T = next(t for t in range(1, len(symbol)+1) if t**3 >= len(symbol))
        h = int((arb(T)**(arb(3)/4)*arb(T+2).log()/2).ceil().unique_fmpz())
        signs, margin, error = check_mask(symbol, h)
        assert margin > arb(mask_margin) and sum(signs[1:] > 0) == positives
        print("p T h", p, T, h, "bulk mask margin", margin, "error", error, flush=True)
        faces = []
        for s, act, off in zip((1, -1), active, inactive):
            signs[0] = s
            face = certify_face(symbol, h, signs, act, off)
            assert face.sum() == sites
            if p in (149, 1009):
                full_space_diagnostic(symbol, signs, face, h)
            faces.append(face)
        assert np.array_equal(*faces)


if __name__ == "__main__":
    main()
