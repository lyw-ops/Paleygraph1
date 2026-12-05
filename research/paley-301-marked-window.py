"""R301 binary64 screens and signed history diagnostic on the genuine orbit."""
import argparse
import math
from pathlib import Path
import sys

import numpy as np
from scipy.fft import dct, irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from square_control import square_field_sign
from theta import paley_sign, prime_field_generator

CASES = (
    ("prime", 10009, .34374866), ("square", 103, 1.97932766),
    ("prime", 100049, .41164163), ("square", 317, 3.64796707),
    ("prime", 1032193, .43244854), ("square", 1009, 5.89884382),
)


def activation(x):
    phi = np.abs(x)
    phi[0] = np.hypot(2, x[0])
    return phi


def evaluate(kind, base, expected, details):
    symbol = paley_sign(base) if kind == "prime" else square_field_sign(base)
    n = len(symbol)
    T = round(n ** (1 / 3))
    T += T ** 3 < n
    assert (T - 1) ** 3 < n <= T ** 3
    b = 4 * T
    root = math.sqrt(n)
    assert symbol[0] == 0 and np.array_equal(symbol[1:], symbol[:0:-1])
    half = symbol[:n // 2 + 1]
    weights = np.full(len(half), 2.)
    weights[[0, -1]] = 1

    def K(v):
        return dct(half * dct(v, type=1), type=1) / n

    k = dct(half.astype(float), type=1) / n
    frequency = np.arange(n)
    for i in (0, 1, 7, n // 3, n // 2):
        direct = np.cos((2 * np.pi / n) * ((frequency * i) % n)) @ symbol / n
        assert abs(k[i] - direct) < 4e-13
    assert abs(k[0] + 1 / n) < 1e-14
    marked_row = weights * k
    history = np.empty((b + 1, len(half)))
    history[0] = 0
    reverse = np.zeros(n)
    r = np.zeros(b + 1)
    mean2 = np.zeros(b)
    residual = np.zeros(4)
    sample = []
    for t in range(b):
        x = history[t]
        phi = activation(x)
        mean2[t] = weights @ phi / root
        y = history[t + 1] = (x + K(phi)) / 2
        reverse_phi = activation(reverse)
        reverse = (reverse - irfft(half * rfft(reverse_phi), n=n)) / 2
        r[t + 1] = marked_row @ y
        if t in {0, 1, 2*T, b-1}:
            direct_r = irfft(half * rfft(reverse), n=n)[0]
            assert abs(direct_r + r[t + 1]) < 1e-10
            sample.append((t+1, round(float(r[t+1]), 9)))
        kinetic = weights @ ((y-x)**2)
        energy_delta = weights @ ((y-x)*(y+x))
        residual = np.maximum(residual, [
            abs(r[t+1] - (r[t]+phi[0]-mean2[t]/root)/2),
            abs(energy_delta - 2 + mean2[t]**2 / 2 + kinetic),
            np.max(np.abs(y + reverse[:len(y)])),
            abs(mean2[t] - reverse_phi.sum()/root),
        ])
    assert max(residual) < 1e-10
    gap = r[:-1] - mean2
    values = []
    latest = np.flatnonzero(gap > 0)[-1]
    only_tangent = []
    for m in range(1, 2*T+1):
        d = 2*m-1
        z = np.sign(history[d])
        mark = np.hypot(2, history[d, 0])
        z[0] = history[d, 0] / mark
        c = 4/mark
        block = slice(m, d+1)
        affine_gap = r[block] - (history[block] @ (weights*z) + c)/root
        assert np.min(affine_gap - gap[block]) >= -1e-10
        assert abs(affine_gap[-1] - gap[d]) < 1e-10
        only_tangent.append(np.maximum(affine_gap[gap[block] <= 0], 0).sum())
        values.append((np.maximum(gap[block], 0).sum(), np.maximum(affine_gap, 0).sum()))
    values = np.asarray(values)
    arg = np.argmax(values, axis=0)
    assert abs(values[arg[0], 0] - expected) < 1e-8
    check_cover(T, root, r[:-1], mean2, values[:, 0], weights @ (history[b]**2))
    if kind == "prime":
        assert np.max(gap[2*T:]) <= 0
        assert values[-1, 1] == 0
    print(kind, base, "n,T", n,T, "max(A,B)", values.max(axis=0),
          "m", arg+1, "m=4", values[3], "final", values[-1],
          "positive t range/count", positive_range(gap), "r samples", sample,
          "residuals", residual, flush=True)
    if details:
        m_spill = int(np.argmax(only_tangent)) + 1
        print("max tangent mass on true-inactive times", max(only_tangent), "m", m_spill)
        windows = {4, 2*T, int(arg[0]+1), int(arg[1]+1), m_spill, min(latest,2*T)}
        packed = (int(latest)+1)//2
        windows.add(packed)
        for m in sorted(windows):
            prime = base if kind == "prime" and m == packed else None
            history_diagnostic(history, weights, K, k, gap, m, prime)


def check_cover(T, root, r, mean2, actual, final_energy):
    b = 4*T
    cover = [2**j for j in range((2*T-1).bit_length())] + [2*T]
    seen = np.zeros(b, dtype=bool)
    for m in cover:
        seen[m:2*m] = True
    assert not seen[0] and np.all(seen[1:])
    gap = np.maximum(0, r-mean2)
    deficit = np.maximum(0, 2-r)
    assert gap[0] == 0 and gap.sum() <= actual[np.array(cover)-1].sum()+1e-10
    assert deficit.sum() <= 4 + mean2.sum()/root + 1e-10
    energy_deficit = np.maximum(0, 1-(mean2/2)**2)
    assert np.max(energy_deficit - gap - deficit) < 1e-10
    assert final_energy <= 2*energy_deficit.sum()+1e-10


def positive_range(gap):
    times = np.flatnonzero(gap > 0)
    return (int(times[0]), int(times[-1]), len(times)) if len(times) else ()


def history_diagnostic(history, weights, K, k, gap, m, prime):
    """Apply the frozen row to geometrically weighted activations on actual excess times."""
    n = 2*(len(weights)-1)
    root = math.sqrt(n)
    end = 2*m-1
    endpoint = history[end]
    mark = np.hypot(2, endpoint[0])
    z = np.sign(endpoint)
    z[0] = endpoint[0]/mark
    c = 4/mark
    active = np.flatnonzero(gap[m:end+1] > 0) + m
    if not len(active):
        print("history m/count", m, 0)
        return
    # beta_s = sum_{active t>s} 2**(s-t). Include s<m and the initial marked activation.
    chosen = np.zeros(end+1)
    chosen[active] = 1
    beta = 0.
    H = np.zeros_like(k)
    for s in range(end-1, -1, -1):
        beta = (chosen[s+1] + beta)/2
        H += beta * activation(history[s])
    X = np.sum(history[active], axis=0)
    assert np.max(np.abs(K(H)-X)) < 2e-10
    a = K(z)/root
    assert abs(a[0] - (weights*k) @ z/root) < 5e-12
    marked = (1-a[0])*H[0]
    bulk = (weights[1:]*a[1:]) @ H[1:]
    uniform = weights @ H / n
    intercept = c*len(active)/root
    tangent = (weights*(k-z/root)) @ X - intercept
    assert abs(tangent - (marked-bulk-uniform-intercept)) < 1e-9
    true = gap[active].sum()
    assert tangent >= true-1e-10
    if prime is not None:
        prime_completion(prime, z, H, bulk)
    # Uniform bulk replacement with the same off-mark first norm.
    flat = -a[0]*((weights[1:] @ H[1:])/(n-1))
    # Separate the temporal tangent loss into wrong-sign off-mark mass and curved mark.
    bulk_slack = 0.
    mark_slack = 0.
    for t in active:
        x = history[t]
        bulk_slack += weights[1:] @ (abs(x[1:])-z[1:]*x[1:])/root
        mark_slack += (np.hypot(2, x[0])-z[0]*x[0]-c)/root
    assert abs(tangent - true - bulk_slack - mark_slack) < 1e-8
    print("history m,count,a0,mark,bulk,uniform,intercept,flat,bulk_slack,mark_slack,A",
          m, len(active), *(f"{v:.9g}" for v in
          (a[0],marked,bulk,uniform,intercept,flat,bulk_slack,mark_slack,true)))


def prime_completion(p, z, H, bulk):
    """Compute the off-mark correlation again by additive Fourier inversion over F_p."""
    n = (p-1)//2
    bulk_history = H.copy()
    bulk_history[0] = 0
    spectral = dct(z, type=1)*dct(bulk_history, type=1)/n
    W = np.zeros(p)
    step = prime_field_generator(p)**2 % p
    u = 1
    for h in range(n):
        W[u] = spectral[min(h, n-h)]
        u = u*step % p
    assert u == 1
    a = np.arange(1, (p+1)//2)
    legendre = np.full(p, -1)
    legendre[0] = 0
    legendre[(a*a) % p] = 1
    direct = legendre[(1-np.arange(p)) % p] @ W / math.sqrt(n)
    # Pair +/-a, since W is real. chi(1-u) has conjugate Fourier coefficients
    # sqrt(p) chi(a) exp(2 pi i a/p) on these primes.
    terms = np.exp((2j*np.pi/p)*a) * legendre[a] * rfft(W)[1:] / math.sqrt(p*n)
    total = 2*terms.real.sum()
    assert abs(bulk-direct) < 2e-10 and abs(total-bulk) < 2e-10
    print("prime completion full, |a|<=8, triangle",
          *(f"{v:.9g}" for v in (total, 2*terms[:8].real.sum(), 2*abs(terms).sum())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", action="store_true")
    args = parser.parse_args()
    np.set_printoptions(precision=10)
    for case in CASES:
        evaluate(*case, args.history)
