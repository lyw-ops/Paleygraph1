"""Outward enclosures for the two small target/control orbits and the restricted prime matrix."""
from math import isqrt
from pathlib import Path
from runpy import run_path

from flint import acb, arb, arb_mat, ctx

common = run_path(str(Path(__file__).with_name("paley-299-general-receiver-gap.py")))
import numpy as np


def mass(row):
    return sum((x*x for x in row), arb(0))


def prime_compression(signs, sites):
    """Bound the exact matrix below by a rational shift, via an approximate Gram factor."""
    ctx.prec = 160
    n, m = len(signs), len(sites)
    k = [z.real for z in acb.dft(signs, inverse=True)]
    matrix = arb_mat([[int(i == j) + k[(i-j) % n] - arb(1)/n for j in sites] for i in sites])
    shift = arb(1)/2
    approx = np.array([[float(matrix[i, j].mid()) for j in range(m)] for i in range(m)])
    L = arb_mat(np.linalg.cholesky(approx - float(shift)*np.eye(m)).tolist())
    residual = matrix - L * L.transpose()
    for i in range(m):
        residual[i, i] -= shift
    err = max(sum(abs(residual[i, j]) for j in range(m)).upper() for i in range(m))
    assert err < arb("1e-10")
    print(f"prime compression, exact S size={m}, shift={shift}, row-sum error={err.str(8)}", flush=True)


def score_on_hinge(signs, cold, prefix, occupation, depth_a, threshold, interior_max=None):
    n = len(signs)
    sites = []
    f = [arb(0)]*n
    hinge_sq = arb(0)
    for j in range(1, n):
        raw = -cold[j]-abs(prefix[j])-occupation[j]-threshold
        assert raw > 0 or raw < 0, j
        if raw > 0:
            assert cold[j] < 0
            if interior_max is not None:
                assert interior_max[j] < 0
            sites.append(j)
            f[j] = -cold[j]-depth_a[j]
            assert f[j] > 0
            hinge_sq += raw*raw
    norm_sq = mass(f)
    transform = acb.dft(f)
    pos = sum((z.real*z.real+z.imag*z.imag for s,z in zip(signs,transform) if s == 1), arb(0))
    score = 2*pos/(n*norm_sq)
    return sites, hinge_sq, norm_sq, score


def check(control, kind, base, side):
    ctx.prec = 192
    signs = [side*int(z) for z in control[f"{kind}_symbol"](base)]
    n = len(signs)
    T = control["window"](n)
    a, b = isqrt(T), 4*T
    def kernel(row):
        transform = acb.dft(row)
        signed = [s*z for s, z in zip(signs, transform, strict=True)]
        return [z.real for z in acb.dft(signed, inverse=True)]

    def advance(center, activation, previous_error):
        step = [(x+k)/2 for x,k in zip(center, kernel(activation))]
        # The exact midpoint map is nonexpansive in counting norm.
        local_error = arb(n).sqrt()*max(x.rad().upper() for x in step)
        return [x.mid() for x in step], (previous_error+local_error).upper()

    def enclose(center, error):
        return [arb(x, error) for x in center]

    cold_error = warm_error = arb(0)
    cold = [arb(0)]*n
    warm = cold.copy()
    occupation = cold.copy()
    interior_max = None
    warm4 = [arb(4)] + [arb(4)/(n*T)]*(n-1)
    full = (kind,side) in (("prime",1), ("square",-1))
    for t in range(b if full else a+12):
        phi = [(cold[0]*cold[0] + 4).sqrt()] + [abs(x) for x in cold[1:]]
        psi = [(y*y + h).sqrt() for y, h in zip(warm, warm4)]
        if t == a:
            prefix = enclose(cold, cold_error)
            # Only off-mark components enter any restriction.
            depth_a = [(-x).max(0) for x in prefix]
        if a < t <= a+11:
            threshold = (t-a)/(200*arb(n).sqrt())
            _, _, _, score = score_on_hinge(signs, enclose(cold, cold_error), prefix,
                                            occupation, depth_a, threshold)
            if kind == "square" and side == -1 and t == a+11:
                assert score < arb(1)/4
            else:
                assert score > arb(1)/4
            if t == a+11:
                print(f"{kind} {base} {side:+d} all 11 live signs of gap-1/4 resolved, "
                      f"last score={score.str(10)}", flush=True)
                if not full:
                    return
        if t > a:
            # The warm positive factor has scalar Lipschitz constant one.
            occupation = [w+(v+y)/2+arb(0,warm_error) for w, v, y in zip(occupation, psi, warm)]
            actual = enclose(cold, cold_error)
            interior_max = actual if interior_max is None else [x.max(y) for x,y in zip(interior_max,actual)]
        cold, cold_error = advance(cold, phi, cold_error)
        warm, warm_error = advance(warm, psi, warm_error)
    print(f"{kind} {base} final l2 error bounds {cold_error.str(6)} {warm_error.str(6)}", flush=True)
    cold = enclose(cold, cold_error)
    threshold = (b-a)/(200*arb(n).sqrt())
    sites, hinge_sq, norm_sq, score = score_on_hinge(
        signs, cold, prefix, occupation, depth_a, threshold, interior_max)
    assert mass(cold)/arb(T).sqrt() > arb(1)/2 and mass(cold)/arb(T).sqrt() < 3
    assert hinge_sq/arb(T).sqrt() > arb(1)/10000
    assert norm_sq/arb(T).sqrt() > arb(1)/10000
    interval = ("0.7012932", "0.7012933") if kind == "prime" else ("0.0211724", "0.0211725")
    assert arb(interval[0]) < score and score < arb(interval[1]), (len(sites), score.str(12))
    assert len(sites) == (186 if kind == "prime" else 57)
    print(f"{kind} {base} {side:+d} exact orbit m={len(sites)} H/N={(hinge_sq/arb(T).sqrt()).sqrt().str(10)} "
          f"gap={score.str(12)} margin={(score-arb(1)/4).str(12)}", flush=True)
    if kind == "prime":
        prime_compression(signs, sites)


if __name__ == "__main__":
    common["verify_inputs"]()
    control = run_path(str(common["ENGINE"]))
    for case in (("prime", 10009, 1), ("square", 103, -1),
                 ("prime", 10009, -1), ("square", 103, 1)):
        check(control, *case)
