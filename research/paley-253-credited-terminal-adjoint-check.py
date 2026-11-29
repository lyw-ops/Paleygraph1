"""R253. Double-precision signed Cayley/occupation test; no files are written."""
import argparse
import importlib.util
from math import isqrt, log, sqrt
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
from theta import prime_field_generator


def transform(row):
    return np.fft.ifft(row, norm="ortho")


def run_orbits(symbol, eta):
    n = len(symbol)
    T = round(n ** (1 / 3))
    T += int(T**3 < n)
    assert (T - 1)**3 < n <= T**3
    a, b = isqrt(T), 4 * T
    d = b - a
    y = np.zeros((2, n))
    width = y.copy()
    width[1] = 2 / np.sqrt(T)
    width[:, 0] = 2 * np.sqrt(n)
    signs, gammas, credits = [], [], []
    for t in range(b):
        psi = np.hypot(y, width)
        if t == a:
            credits.append(abs(y[0]) / d)
        if t > a:
            credits.append((psi[1] + y[1]) / (2 * d))
        diag = np.sign(y[0]).astype(np.int8)
        diag[0] = 0
        signs.append(diag)
        gammas.append(psi[0, 0])
        y = (y + np.fft.fft(symbol * np.fft.ifft(psi, axis=-1), axis=-1).real) / 2
    credits.append(np.full(n, eta))
    total = sum(credits)
    hinge = np.maximum(-y[0] / d - total, 0)
    hinge[0] = 0
    height = np.linalg.norm(hinge)
    v = hinge / height if height else hinge
    pi = sum(abs(transform(np.sqrt(np.maximum(row, 0) * v))) ** 2 for row in credits)
    assert abs(pi.sum() - total @ v) < 1e-9
    return T, d, y[0], v, height, pi, signs, gammas


def adjoint(symbol, d, signs, gammas, terminal):
    u = terminal.copy()
    acc = np.zeros(len(u))
    for diag, gamma in zip(reversed(signs), reversed(gammas)):
        acc += gamma * u
        u = (u + diag * np.fft.fft(symbol * np.fft.ifft(u)).real) / 2
    return transform(acc / (2 * d * np.sqrt(len(u)))).real


def terminal_test(p, positions, symbol, T, cold, v):
    # R218 (G) finite partition search. No finite discrepancy rate is assumed.
    count = p // T
    bins = np.repeat(np.arange(count), np.diff(np.arange(count + 1) * p // count))
    for step in range(1, min(p, 129)):
        for origin in (0, 1):
            groups = bins[((positions - origin) * pow(step, -1, p)) % p]
            plus = symbol == 1
            observed = np.bincount(groups[plus], minlength=count)
            if np.min(observed) == 0:
                continue
            vals = transform(v)
            sums = np.bincount(groups, weights=vals.real, minlength=count)
            sums = sums + 1j * np.bincount(groups, weights=vals.imag, minlength=count)
            vals[plus] -= (sums / observed)[groups[plus]]
            w = np.fft.fft(vals, norm="ortho").real * (cold < 0)
            w[0] = 0
            return w, f"{step}/{origin}"
    return None, "none"


def parameter_blocks(chi):
    p = len(chi)
    count = max(1, int(p**0.4))
    ends = np.arange(count + 1) * p // count
    prefix = np.r_[0, np.cumsum(np.tile(chi, 2))]
    offsets = np.arange(p)
    score = np.zeros(p)
    for lo, hi in zip(ends, ends[1:]):
        delta = prefix[hi + offsets] - prefix[lo + offsets]
        score += delta**2 / (hi - lo)
    shift = int(np.argmin(score))
    assert score[shift] <= count - 1 + 1e-9
    order = (np.arange(p) + shift) % p
    return np.split(order, ends[1:-1])


def least_positive_cost(x, y):
    """Integrate (Q_x-Q_y)_+ using exact integer quantile breakpoints."""
    nx, ny = len(x), len(y)
    x, y = np.sort(x), np.sort(y)
    end = np.union1d(np.arange(nx + 1) * ny, np.arange(ny + 1) * nx)
    left = end[:-1]
    return np.diff(end) @ np.maximum(x[left // ny] - y[left // nx], 0) / (nx * ny)


def retained_symbol(c, field_f):
    p = len(c)
    count = max(1, int(sqrt(p) / log(2 + p)))
    ends = np.arange(count + 1) * p // count
    prefix = np.r_[0, np.cumsum(np.tile(c, 2))]
    shifts = np.arange(p)
    scores = np.zeros(p, dtype=np.int64)
    unit = (p // count) * (p // count + 1)
    for lo, hi in zip(ends, ends[1:]):
        part = prefix[hi+shifts] - prefix[lo+shifts]
        scores += part**2 * (unit // (hi-lo))
    order = (shifts + int(scores.argmin())) % p
    cs = np.r_[0, np.cumsum(c[order])]
    fs = np.r_[0, np.cumsum(field_f[order])]
    residual = c[order].astype(float)
    stack = list(zip(ends, ends[1:]))
    details = []
    for lo, hi in stack:
        residual[lo:hi] -= (cs[hi]-cs[lo]) / (hi-lo)
    while stack:
        lo, hi = stack.pop()
        if hi-lo == 1:
            continue
        mid = (lo+hi)//2
        a, b = mid-lo, hi-mid
        h = sqrt(a*b/(a+b))
        cc = h*((cs[mid]-cs[lo])/a - (cs[hi]-cs[mid])/b)
        fc = h*((fs[mid]-fs[lo])/a - (fs[hi]-fs[mid])/b)
        details.append((abs(cc*fc), lo, mid, hi, cc*h))
        stack.extend(((lo,mid), (mid,hi)))
    for _, lo, mid, hi, coeff in sorted(details, reverse=True)[:int(p**0.1)]:
        residual[lo:mid] -= coeff/(mid-lo)
        residual[mid:hi] += coeff/(hi-mid)
    result = np.empty(p)
    result[order] = residual
    return result


def all_signs_cost(f, pi, side):
    # Each nonidentity x has two preimages; +/-1 are zero-weight dummy parameters.
    # side is the actual symbol, its sum is +/-1 for the prime and opposite-square cases.
    neg = np.repeat((f-pi)[side < 0], 2)
    pos = np.repeat((f+pi)[side > 0], 2)
    size = max(len(neg), len(pos))
    neg, pos = np.pad(neg, (0,size-len(neg))), np.pad(pos, (0,size-len(pos)))
    return size/2 * least_positive_cost(neg, pos)


def opposite_square(r, eta):
    path = Path(__file__).with_name("paley-218-tail-scaling-run.py")
    spec = importlib.util.spec_from_file_location("r218", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    symbol = -module.square_sign(r).astype(float)
    _, d, cold, v, height, pi, signs, gammas = run_orbits(symbol, eta)
    f = adjoint(symbol, d, signs, gammas, v)
    assert abs(symbol @ f - cold @ v / d) < 1e-8
    assert abs(-symbol @ f - pi.sum() - height) < 1e-8
    scale = len(v)**0.25
    print(f"opposite-square r={r} support={np.count_nonzero(v)} H={height/scale:.7f} "
          f"q={pi.sum()/scale:.7f} global={all_signs_cost(f, pi, symbol)/scale:.7f}")


def prime(p, eta):
    n = (p - 1) // 2
    g = prime_field_generator(p)
    positions = np.array([pow(g, 2*j, p) for j in range(n)], dtype=np.int64)
    chi = np.full(p, -1)
    chi[positions] = 1
    chi[0] = 0
    c = chi[(1 - np.arange(p)) % p]
    symbol = c[positions]
    T, d, cold, v, height, pi, signs, gammas = run_orbits(symbol, eta)
    w, order = terminal_test(p, positions, symbol, T, cold, v)
    cq = (positions != 1)
    inverse = np.full(p, -1)
    inverse[positions] = np.arange(n)
    us = np.arange(2, p - 1)
    x = np.array([pow((1 - int(u)) * pow(1 + int(u), -1, p), 2, p) for u in us])
    index = inverse[x]
    assert np.all(index >= 0) and np.all(np.bincount(index, minlength=n) == 2*cq)
    np.testing.assert_array_equal(symbol[index], chi[us])
    blocks = parameter_blocks(chi)
    for label, test in [('B', v), ('J-retained', w)]:
        if test is None:
            continue
        f = adjoint(symbol, d, signs, gammas, test)
        source = symbol @ f
        assert abs(source - cold @ test / d) < 1e-8
        root_term = 0.0
        if label == 'J-retained':
            extended = np.zeros(p)
            extended[positions] = f
            m = retained_symbol(c, extended)[positions]
            root_term = -m[0] * f[0]
            source = m @ f
            f = symbol * m * f
        global_cost = all_signs_cost(f, pi, symbol)
        field_f, field_pi = np.zeros(p), np.zeros(p)
        field_f[us], field_pi[us] = f[index], pi[index]
        local, signed, exact_local = 0.0, 0.0, 0.0
        for block in blocks:
            minus, plus = block[chi[block] < 0], block[chi[block] > 0]
            nm, np_ = len(minus), len(plus)
            length = nm + np_
            if min(nm, np_) == 0:
                raise ValueError("finite block has an empty sign class")
            xm = field_f[minus] - 2*nm/length * field_pi[minus]
            xp = field_f[plus] + 2*np_/length * field_pi[plus]
            local += length / 4 * least_positive_cost(xm, xp)
            signed += length / 4 * (xm.mean() - xp.mean())
            em = (field_f[minus] - field_pi[minus]) * (2*nm/length)
            ep = (field_f[plus] + field_pi[plus]) * (2*np_/length)
            exact_local += length / 4 * least_positive_cost(em, ep)
        original = -source - pi.sum()
        delta = sum((len(block[chi[block] < 0]) - len(block[chi[block] > 0])) / 4
                    * (field_f[block[chi[block] < 0]].mean()
                       + field_f[block[chi[block] > 0]].mean()) for block in blocks)
        assert abs(original - (signed + delta + root_term - pi[0])) < 1e-8
        assert exact_local >= original + pi[0] - root_term - 1e-8
        if label == 'B':
            assert abs(height - original) < 1e-8
        scale = n**0.25
        print(f"{p} {eta:g} {label} {order} {np.count_nonzero(v)} "
              + " ".join(f"{value/scale:.7f}" for value in
                         (height, pi.sum(), original, exact_local, local, local-signed, global_cost, delta, root_term-pi[0])))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", nargs="+", type=int, default=[9413, 65537])
    parser.add_argument("--eta", type=float, default=0.005)
    parser.add_argument("--square-roots", nargs="*", type=int, default=[])
    args = parser.parse_args()
    if args.eta <= 0:
        parser.error("eta must be positive")
    print("p eta test terminal_affine support H q signed exact_local balanced_local reverse global imbalance root_offset (scaled by n^1/4)")
    for prime_order in args.primes:
        prime(prime_order, args.eta)
    for r in args.square_roots:
        opposite_square(r, args.eta)
