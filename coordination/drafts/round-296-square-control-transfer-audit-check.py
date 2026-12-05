"""Check the two side identities and sample the original norm-activity test."""

from math import gcd, isqrt, log2, sqrt
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.fft import irfft, rfft


CONTROL = run_path(str(Path(__file__).with_name("round-296-square-order-control-check.py")))


def check_reverse_sign(symbol):
    """Use integer signs for the cyclic doubling identity and a unit run."""
    symbol = symbol.astype(np.int8)
    n = len(symbol)
    reverse = -symbol
    frequencies = np.arange(1, n, dtype=np.int64)
    frequencies = frequencies[frequencies != n//2]
    shifted = (frequencies+n//2) % n
    twice = (2*frequencies) % n
    assert np.array_equal(symbol[shifted]*symbol[frequencies], symbol[twice])
    assert np.array_equal(reverse[shifted]*reverse[frequencies], -reverse[twice])
    assert reverse[n//2] == -1

    length = isqrt(int(log2(2*n+1)))
    eligible = next(k for k in range(1, n) if gcd(k, n) == 1
                    and all(reverse[(h*k) % n] == 1 for h in range(1, length+1)))
    assert length >= 2
    assert reverse[(eligible+n//2) % n] == -1
    return eligible, length


def check_comb(base, symbol):
    n = len(symbol)
    d, m = base-1, (base+1)//2
    assert n == d*m and sum(symbol) == -1
    assert np.all(symbol[m::m] == 1)
    impulse = np.zeros(n)
    impulse[0] = 1
    half = -symbol[:n//2+1]
    kernel = irfft(half*rfft(impulse), n=n)
    np.testing.assert_allclose(kernel[0], 1/n, rtol=0, atol=1e-14)
    np.testing.assert_allclose(kernel[d::d], -base/n, rtol=0, atol=1e-14)

    vector = np.full(n, -1/d)
    vector[::d] += 1
    image = irfft(half*rfft(vector), n=n)
    np.testing.assert_allclose(image, -vector, rtol=0, atol=1e-13)
    q = base**2
    ratio = np.linalg.norm(image, ord=4) / (
        n**(-1/4)*(np.linalg.norm(vector)+q**(-1/8)*np.abs(vector).sum()))
    return m-1, ratio


def activity(symbol):
    """Binary64 value of (b-a-1)||delta_b-A^T delta_3T||/N from R272."""
    n = len(symbol)
    T = CONTROL["window"](n)
    a, b = isqrt(T), 4*T
    half = symbol[:n//2+1]

    def apply(row):
        return irfft(half*rfft(row), n=n)

    x = np.zeros(n)
    for s in range(b+1):
        activation = abs(x)
        activation[0] = np.hypot(x[0], 2)
        next_state = (x+apply(activation))/2
        if s == 3*T:
            initial = next_state-x
        if s == b:
            final = next_state-x
            break
        x = next_state

    slope = np.where(x > 0, 1.0, -1.0)
    slope[0] = x[0]/np.hypot(x[0], 2)
    predicted = initial-initial.mean()
    for _ in range(T):
        predicted = (predicted+apply(slope*predicted))/2
    scale = (b-a-1)/T**0.25
    return scale*np.linalg.norm(final-predicted)


def prime_control(p, symbol):
    n = len(symbol)
    small = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    d = min({*small, *(n//d for d in small)}, key=lambda j: abs(j/sqrt(p)-1))
    assert d > 2
    signs = symbol[n//d::n//d]
    return d, np.count_nonzero(signs == 1), np.count_nonzero(signs == -1)


if __name__ == "__main__":
    for base in (103, 317, 1009):
        side = CONTROL["square_symbol"](base)
        unit, length = check_reverse_sign(side)
        comb_count, ratio = check_comb(base, side)
        print(f"square {base}²: unit {unit}, positive run {length}, off-mark comb {comb_count}, "
              f"quartic ratio {ratio:.8f}, R272 activity {activity(-side):.9g}", flush=True)
    for p in (10009, 100049, 1032193):
        side = CONTROL["prime_symbol"](p)
        d, plus, minus = prime_control(p, side)
        print(f"prime {p}: nearest order {d}, signs +{plus}/-{minus}, "
              f"R272 activity {activity(side):.9g}", flush=True)
