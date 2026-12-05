"""Run from the isolate with the supplied Python and -B. Three genuine primes only."""
import os
for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "2"

from pathlib import Path
import runpy
import numpy as np
from scipy.linalg import svd
from flint import arb

review = runpy.run_path(str(Path(__file__).with_name("paley-303-abel-sign-cone-check.py")))


def certify_vi(symbol, signs, h):
    kappa = arb(h+1)/(h-1)
    candidate, face = review["propose"](symbol, signs, float(kappa))
    repair = review["dyadic_center"]
    project = review["project_image"]
    row = repair(candidate)
    for _ in range(12):
        projected, _ = project(row, signs, face, symbol, kappa)
        row = repair(projected)
    assert sum(row).is_zero()
    assert all(z.is_zero() for z, free in zip(row, face) if not free)
    active = min((z*int(d)).lower() for z, d, free in zip(row[1:], signs[1:], face[1:]) if free)
    assert active > 0
    projected, slack = project(row, signs, face, symbol, kappa)
    residual = review["euclidean"]([x-y for x, y in zip(row, projected)]).upper()
    distance = (residual/(1-1/kappa)).upper()
    # tau(y) is monotone and translation equivariant, hence 1-Lipschitz in sup norm.
    assert slack > 2*distance/kappa
    src = [z*int(d) for z, d in zip(row, signs)]
    src[0] += 1
    y = [z/kappa for z in review["multiplier"](symbol, src)]
    tau = sum(z for z, free in zip(y, face) if free)/int(face.sum())
    inactive = [(-int(d)*(z-tau)).lower() for z, d, free in zip(y[1:], signs[1:], face[1:]) if not free]
    inactive_margin = min(inactive)-2*distance/kappa if inactive else None
    energy = (review["euclidean"](row)+arb(0, distance))**2
    assert active > distance
    print("VI", "I", face.sum(), "residual", residual, "distance", distance,
          "active lower", active-distance, "inactive lower", inactive_margin,
          "tau", tau, "energy", energy, flush=True)
    return np.array([float(z) for z in row]), face, float(energy)


def spectrum(symbol, signs, h, v, face, exact_energy):
    n = len(symbol)
    kappa = (h+1)/(h-1)
    a, b = 2/(h-1), 2*h/(h-1)
    assert np.array_equal(face[1:], face[:0:-1])
    assert np.array_equal(signs[1:], signs[:0:-1])
    reps = np.flatnonzero(face[:n//2+1])
    m = np.where((reps == 0) | (reps == n//2), 1., 2.)
    roots = np.sqrt(m)
    kernel = np.fft.ifft(symbol).real
    # E columns are orbit indicators divided by sqrt(m). Take the average
    # over the two possible column sites (also valid for singleton orbits).
    i, j = reps[:, None], reps[None, :]
    block = (kernel[(i-j) % n]+kernel[(i+j) % n])*(roots[:, None]*roots[None, :]/2)
    assert np.max(np.abs(block-block.T)) < 1e-14
    matrix = np.diag(np.full(len(m), kappa))-block*signs[reps]
    source = roots*kernel[reps]
    w = roots/np.sqrt(m.sum())
    w[0] -= 1
    w /= np.linalg.norm(w)
    # H=1-2ww^t maps the within-face constant to the first axis.
    matrix -= 2*np.outer(w, w@matrix)
    matrix -= 2*np.outer(matrix@w, w)
    source -= 2*w*(w@source)
    matrix, source = matrix[1:, 1:], source[1:]
    response = roots*v[reps]
    response = (response-2*w*(w@response))[1:]
    linear_res = np.linalg.norm(matrix@response-source)
    u, sig, vh = svd(matrix, full_matrices=False, check_finite=True)
    weights = (u.T@source)**2
    wrong_energy = np.sum(((vh@source)/sig)**2)
    recovered = vh.T@((u.T@source)/sig)
    assert np.linalg.norm(recovered-response) < 2e-11
    assert linear_res < 2e-12
    sig, weights = sig[::-1], weights[::-1]
    assert sig[0] > a-2e-12 and sig[-1] < b+2e-12
    sig = np.clip(sig, a, b)
    payments = weights/sig**2
    assert abs(sum(payments)-exact_energy) < 2e-11
    cum = np.cumsum(weights)
    peak = np.argmax(cum/sig**2)
    print("SVD dimension", len(sig), "linear residual", linear_res,
          "response discrepancy", np.linalg.norm(recovered-response),
          "energy", payments.sum(), "right test", wrong_energy,
          "source mass", weights.sum(), "sigma min", sig[0],
          "max ratio", cum[peak]/sig[peak]**2, "at", sig[peak],
          "rel", sig[peak]/a, "cum mass", cum[peak], "index", peak+1, flush=True)
    # Display [a,2a), ... with b included in the last band.
    lo = a
    while lo < b:
        hi = min(2*lo, b)
        # Snap the final comparison for powers of two in h.
        if abs(hi-b) < 1e-14:
            hi = b
        band = (sig >= lo) & ((sig <= hi) if hi == b else (sig < hi))
        print("band", lo, hi, "count", band.sum(), "mass", weights[band].sum(),
              "energy", payments[band].sum(), flush=True)
        lo = hi
    # Identify a basis-independent cluster at the very bottom to roundoff.
    near = sig <= sig[0]+1e-10
    print("bottom cluster", near.sum(), "mass", weights[near].sum(), "energy", payments[near].sum(),
          "first separated sigma", sig[~near][0] if (~near).any() else None, flush=True)


def main():
    for p in (149, 1009, 10193):
        symbol = review["field_symbol"](p, 1)
        n = len(symbol)
        T = next(t for t in range(1, n+1) if t**3 >= n)
        L = arb(T+2).log()/2
        h = int((arb(T)**(arb(3)/4)*L).ceil().unique_fmpz())
        signs, margin, tail, _, _, _, error = review["actual_mask"](symbol, h)
        print("prime", p, "n T h", n, T, h, "positive bulk", sum(signs[1:]>0),
              "margin", margin, "tail", tail, "total error", error, flush=True)
        previous = None
        for s in (1, -1):
            signs[0] = s
            print("mark", s, flush=True)
            v, face, energy = certify_vi(symbol, signs, h)
            if previous is not None:
                assert np.array_equal(previous, face)
            previous = face.copy()
            if p == 10193:
                normalized = 4*energy/((1+2*s*v[0])*np.sqrt(T))
                assert abs(normalized-.87433360) < 1e-8 and sum(~face) == 68
            spectrum(symbol, signs, h, v, face, energy)


if __name__ == "__main__":
    main()
