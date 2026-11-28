"""Even zero-floor orbit, root series, subgroup tests and high-order proxies."""
import argparse
import csv
from concurrent.futures import ThreadPoolExecutor
import json
from math import hypot, isqrt, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy import fft

HERE = Path(__file__).resolve().parent
PREFIX = HERE / 'paley-220-pair-spread-census'
sys.path.insert(0, str(HERE.parent))
from theta import prime_field_generator


def prime(p):
    return p >= 5 and p % 4 == 1 and all(p % j for j in range(3, isqrt(p) + 1, 2))


def smooth(n):
    for q in (2, 3, 5):
        while n % q == 0:
            n //= q
    return n == 1


def field(p):
    g = prime_field_generator(p)
    n = (p - 1) // 2
    chi = np.full(p, -1, dtype=np.int8)
    chi[0] = 0
    for lo in range(1, n + 1, 65536):
        a = np.arange(lo, min(n + 1, lo + 65536), dtype=np.int64)
        chi[a*a % p] = 1
    # Powers in chunks, keeping the largest integer product below p^2.
    length = min(8192, n // 2 + 1)
    g2 = (g*g) % p
    block = np.array([pow(g2, i, p) for i in range(length)], dtype=np.int64)
    hop = pow(g2, length, p)
    c = 1
    sign = np.empty(n // 2 + 1, dtype=np.int8)
    for i in range(0, sign.size, length):
        dest = sign[i:i + length]
        dest[:] = chi[(1 - (block[:dest.size] * c) % p) % p]
        c = c * hop % p
    return n, sign


def subgroup(n, s):
    divs = {q for d in range(1, isqrt(n) + 1) if n % d == 0 for q in (d, n // d)}
    out = [1, 1]
    for d in sorted(divs - {1}, reverse=True):
        part = s[n//d::n//d]
        # Reject mixed subgroups early, especially the whole square group.
        for idx, side in enumerate((1, -1)):
            if out[idx] == 1 and part[0] == side and np.all(part == side):
                out[idx] = d
        if min(out) > 1:
            break
    return out


def evenfft(x):
    return fft.dct(x, type=1)


def kernel(n, s):
    if n < 40000 or fft.next_fast_len(n, real=True) == n:
        return lambda x: evenfft(s * evenfft(x)) / n
    # Toeplitz + Hankel even restriction, as in the 219 trajectory runner.
    h = n // 2
    c = evenfft(s.astype(float)) / n
    length = fft.next_fast_len(n + 1, real=True)
    def spec(col):
        pad = np.zeros(length)
        pad[:h+1], pad[-h:] = col, col[:0:-1]
        return fft.rfft(pad).real.copy()
    direct = spec(c)
    k = np.arange(length//2+1, dtype=np.int64)
    flip = spec(c[::-1]) * np.exp((-2j*np.pi/length)*((k*h) % length))
    def apply(x):
        pad = np.zeros(length)
        pad[:h+1] = x
        pad[[0,h]] *= 0.5
        f = fft.rfft(pad, overwrite_x=True)
        other = f.conj()
        other *= flip
        f *= direct
        f += other
        return fft.irfft(f, length, overwrite_x=True)[:h+1]
    return apply


def total(x):
    return float(x[0] + x[-1] + 2*x[1:-1].sum())


def sq(x):
    return float(x[0]**2 + x[-1]**2 + 2*np.dot(x[1:-1], x[1:-1]))


def activation(z):
    phi = np.abs(z)
    phi[0] = hypot(z[0], 2)
    return phi


def deficits(u, v, n):
    # Unnormalised cyclic convolution. Summing bulk separately avoids the root.
    out = []
    for a, b in ((u, v), (v, u)):
        conv = evenfft(evenfft(b)**2) / n
        out.append(sqrt(n) - (2*np.dot(a[1:-1], conv[1:-1]) + a[-1]*conv[-1]))
    return out


def run(p, large=False):
    n, s = field(p)
    K = kernel(n, s)
    T = round(n**(1/3))
    T += T**3 < n
    b = 4*T
    d = b - isqrt(T)
    z = np.zeros(len(s))
    roots = []
    for _ in range(b):
        f = activation(z)
        roots.append(float(z[0]))
        z = 0.5*(z + K(f))
    ap = [(hypot(r,2) + r)/2 for r in roots]
    gp, gm = subgroup(n,s)
    row = dict(p=p, n=n, T=T, mod8=p%8, square_gap=p-isqrt(p)**2,
               smooth5=int(smooth(n)), subgroup_plus=gp, subgroup_minus=gm,
               rho=sum(ap)/b, energy_b=sq(z), root_y_b=sqrt(n)*z[0])
    for eta, col in ((.005, 'hinge005'), (.1, 'hinge1')):
        hinge = np.maximum(-sqrt(n)*z - eta*d, 0)
        hinge[0] = 0
        row[col] = sq(hinge)/n**(7/6)
    if large:
        for _ in range(b):
            z = .5*(z + K(activation(z)))
        phi = activation(z)
        k = (phi[0]-z[0])/2
        row.update(kind='orbit8T', steps=2*b, kappa=k, theta_plus=sqrt(n)/k,
                   theta_minus=sqrt(n)*k, product=k*row['rho'], norm_sq=sq(z),
                   residual=sqrt(sq(.5*(K(phi)-z))))
        u, v = (phi+z)/2, (phi-z)/2
        # Renormalize to the common mass specified in Prop. 5.3.
        u *= sqrt(n)/total(u)
        v *= sqrt(n)/total(v)
        row['deficit_minus'], row['deficit_plus'] = deficits(u,v,n)
        lower = []
        for side, x in ((1,u),(-1,v)):
            proj = .5*(x + total(x)/n + side*K(x))
            proj += max(0., -proj.min())
            lower.append(proj[0]*sqrt(n)/total(proj))
        row.update(kappa_lo=lower[1], kappa_hi=1/lower[0])
    return row, roots, z, s


def saved(ps, tag, job, workers):
    path = Path(f'{PREFIX}-{tag}.jsonl')
    rows = {}
    if path.exists():
        for line in path.read_text().splitlines():
            row = json.loads(line)
            rows[row['p']] = row
    todo = [p for p in ps if p not in rows]
    from concurrent.futures import as_completed
    with ThreadPoolExecutor(workers) as pool, path.open('a') as out:
        fs = {pool.submit(job,p):p for p in todo}
        errors = []
        for f in as_completed(fs):
            try:
                r = f.result()
            except Exception as exc:
                print('failed',fs[f],repr(exc),flush=True)
                errors.append(fs[f])
                continue
            rows[r['p']] = r
            out.write(json.dumps(r, separators=(',',':'), allow_nan=False)+'\n')
            out.flush()
    if errors:
        raise RuntimeError(f"incomplete rows {sorted(errors)}")
    if set(rows) != set(ps):
        raise ValueError('checkpoint selection mismatch')
    path.write_text(''.join(json.dumps(rows[p],separators=(',',':'),allow_nan=False)+'\n' for p in sorted(rows)))


def ladder():
    with (HERE/'paley-219-mass-trajectory-endpoints.csv').open() as f:
        ps = {int(r['order']) for r in csv.DictReader(f) if r['kind']=='prime' and int(r['order'])>20000}
    ps.add(51913)
    # Extra structural probes: 5-smooth n and p just above an even square.
    for base in (10**5,10**6,10**7):
        for test in (lambda x:smooth((x-1)//2), lambda x:x-isqrt(x)**2<=5):
            ps.add(next(x for x in range(base+1,32_000_000,4) if test(x) and prime(x)))
    return sorted(ps)


def large_row(p):
    r, roots, _, _ = run(p, True)
    return dict(**r, roots=roots)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--workers',type=int,default=2)
    args = parser.parse_args()
    saved(ladder(), 'ladder', large_row, args.workers)
