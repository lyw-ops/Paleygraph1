"""Round 349. Floating-point diagnostics, with integer coset counts given the FFT hole."""
import csv
import math
import platform
import statistics
import sys
import time

import numpy as np
import scipy
from scipy.linalg import eigh


def factors(v):
    f = 2
    while f * f <= v:
        if v % f == 0:
            yield f
            while v % f == 0:
                v //= f
        f += 1
    if v > 1:
        yield v


def eligible(limit):
    sieve = bytearray([1]) * (limit + 1)
    for j in range(2, math.isqrt(limit) + 1):
        if sieve[j]:
            sieve[j*j::j] = bytes((limit - j*j) // j + 1)
    return [p for p in range(5, limit + 1, 4) if sieve[p]]


def compute(p):
    n = (p - 1) // 2
    primes = list(factors(n))
    a = next(x for x in range(2, p)
             if all(pow(x, (p-1)//f, p) != 1 for f in primes))
    x = 1
    squares = []
    for _ in range(n):
        squares.append(x)
        x = x * (a*a % p) % p
    chi = -np.ones(p)
    chi[0] = 0
    chi[squares] = 1
    s = chi[1 - np.array(squares)]
    mask = (s == -1)
    assert mask.sum() == n//2 and np.array_equal(s[1:], s[:0:-1])
    k = np.fft.fft(s) / math.sqrt(p)
    assert np.max(abs(k.imag)) < 1e-12
    diff = 1 - k.real**2 - p**(-0.4)
    margin = float(np.min(abs(diff[1:])))
    diff[0] = -1
    E = np.flatnonzero(diff <= 0)
    assert np.array_equal(diff <= 0, diff[(-np.arange(n)) % n] <= 0)
    pairs = int(np.sum(diff[(E+n//2) % n] <= 0)) // 2
    c = np.fft.fft(mask).real / (n//2)
    idx = (E[:, None] - E) % n
    A = c[idx]
    B = (-1 - math.sqrt(p) * k.real[idx]) / n
    np.fill_diagonal(B, 1.)
    error = float(np.max(abs(A-B)))
    assert error < 1e-12
    w, v = eigh(A, subset_by_index=[0, 0], driver='evr')
    residual = float(np.linalg.norm(A @ v[:, 0] - w[0]*v[:, 0]))
    L = primes[-1]
    m = n // L
    hi = int(np.bincount(E % m).max())
    lo = int(mask.reshape(L, m).sum(axis=0).min())
    group = 'large' if L*L > p else ('smooth' if L**3 <= p else 'middle')
    return dict(p=p, n=n, L=L, group=group, e=len(E), lam=float(w[0]),
                margin=margin, residual=residual, error=error, pairs=pairs,
                hi=hi, lo=lo, test=int(m % L != 0 and hi <= lo))


def summary(rows):
    def report(group, data):
        if data:
            worst = min(data, key=lambda a: a['lam'])
            print(group, len(data), worst['p'], round(worst['lam'], 9),
                  round(statistics.median(a['lam'] for a in data), 6),
                  sum(a['test'] for a in data), sum(a['pairs'] > 0 for a in data))
    print('group count argmin min median test_pass quartic_hit')
    for lower, upper in [(0, 20000), (0, 1000), (1000, 5000), (5000, 10000),
                         (10000, 15000), (15000, 20000)]:
        print(lower, upper)
        data = [a for a in rows if lower < a['p'] <= upper]
        report('all', data)
        for group in ['smooth', 'middle', 'large']:
            report(group, [a for a in data if a['group'] == group])
    for a in rows:
        if a['lam'] <= 1e-8 or a['p'] in (1009, 4001, 8009, 10009):
            print(a)
    print('min margin', min(a['margin'] for a in rows),
          'max residual', max(a['residual'] for a in rows),
          'max error', max(a['error'] for a in rows))
    report('positive above 1e-8', [a for a in rows if a['lam'] > 1e-8])


if __name__ == '__main__':
    start = time.perf_counter()
    print(platform.python_version(), np.__version__, scipy.__version__)
    results = [compute(p) for p in eligible(20000)]
    with open(sys.argv[1], 'x', newline='', encoding='ascii') as out:
        writer = csv.DictWriter(out, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    summary(results)
    print('elapsed seconds', time.perf_counter() - start)
