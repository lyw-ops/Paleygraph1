"""R350. Search for small leakage with no distinguished coefficient. Evidence only."""
import math
import time

import numpy as np


def mask(p):
    n = (p - 1) // 2
    x = np.arange(1, n + 1, dtype=np.int64)
    residues = set((x*x % p).tolist())
    for g in sorted(residues):
        row = [1]
        while True:
            y = row[-1] * g % p
            if y == 1:
                break
            row.append(y)
        if len(row) == n:
            d = np.array([(1 - t) % p not in residues and t != 1 for t in row])
            assert d.sum() == n//2
            return d
    raise ValueError(p)


def search(p, fraction, rng):
    n, r = (p-1)//2, math.sqrt(p)
    k = int(n*fraction)
    sample = mask(p)
    best = (math.inf,)
    valid = 0
    for trial in range(16):
        z = rng.normal(size=n)
        # Alternating spatial shrinkage and hard thresholding, with an
        # outward step for the mean absolute spatial value.
        for step in range(100):
            z /= np.linalg.norm(z)
            F = np.fft.fft(z)
            F = F * (1 - 0.9*sample) + 0.16 * F / np.maximum(abs(F), 1.e-12)
            z = np.fft.ifft(F).real
            z[np.argpartition(abs(z), n-k)[:n-k]] = 0
            if step % 5 != 4:
                continue
            a = np.mean(abs(np.fft.fft(z)))
            v = np.rint(z * (1.06*r/a)).astype(np.int64)
            if abs(v).sum() > n or abs(v).max() > r:
                continue
            amp = abs(np.fft.fft(v))/r
            if amp.mean() < 0.95:
                continue
            valid += 1
            assert np.count_nonzero(v) <= k
            best = min(best, (np.linalg.norm(amp[sample])/math.sqrt(n),
                              np.mean(np.minimum(amp, 10)), amp.mean(),
                              abs(v).sum()/n, abs(v).max()/r))
    print(p, k, valid, *(f'{x:.6f}' for x in best))


if __name__ == '__main__':
    start = time.perf_counter()
    rng = np.random.default_rng(350)
    print('p cap valid leakage clipped mean cost peak')
    for prime in (1009, 4001, 10009, 32009):
        for rho in (.02, .08, .20):
            search(prime, rho, rng)
    print('elapsed seconds', time.perf_counter() - start)
