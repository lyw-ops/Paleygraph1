"""Full-grid signed budget on genuine Paley fields, using the two side updates."""
import argparse
import math
import sys
from pathlib import Path

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from square_control import square_field_sign
from theta import paley_sign


CASES = (("prime", 10009, -.20543851), ("square", 103, .72072171),
         ("prime", 100049, -.01828823), ("square", 317, .91338372))


def trajectory(kind, base, expected, timeline=False):
    symbol = paley_sign(base) if kind == "prime" else square_field_sign(base)
    n = len(symbol)
    T = round(n ** (1 / 3))
    T += T**3 < n
    assert (T - 1)**3 < n <= T**3
    b = 4*T
    root = math.sqrt(n)
    half = symbol[:n//2+1]
    assert np.array_equal(symbol[1:], symbol[:0:-1])
    k = irfft(half, n=n)
    sides = np.array([[1.], [-1.]])
    x = np.zeros((2, n))
    mu_history, marks, gaps, kinetic = [], [], [], []
    side_error = step_error = 0.
    H = np.zeros(n)
    sum_x = np.zeros(n)
    sum_phi = np.zeros(n)
    for t in range(b):
        phi = np.abs(x)
        phi[:, 0] = np.hypot(2., x[:, 0])
        H = (H+phi[0])/2
        sum_x += x[0]
        sum_phi += phi[0]
        mu = phi.sum(axis=1)/(2*root)
        r = sides[:, 0]*np.sum(k*x, axis=1)
        y = (x + sides*irfft(half*rfft(phi), n=n))/2
        v = np.sum((y-x)**2, axis=1)
        r_next = sides[:, 0]*np.sum(k*y, axis=1)
        step_error = max(step_error, np.max(abs(r_next-(r+phi[:, 0])/2+mu/root)),
                         np.max(abs(np.sum((y-x)*(y+x), axis=1)-2+2*mu**2+v)))
        side_error = max(side_error, np.max(abs(y[0]+y[1])), abs(mu[0]-mu[1]),
                         abs(r[0]-r[1]))
        mu_history.append(mu)
        marks.append(phi[:, 0])
        gaps.append(r-2*mu)
        kinetic.append(v)
        if timeline:
            print(kind, base, t, 'r', *r, 'mu', *mu, 'signed', *(r-2*mu))
        x = y
    mus = np.array(mu_history)
    S = np.sum(gaps, axis=0)
    E = np.sum(x*x, axis=1)
    V = np.sum(kinetic, axis=0)
    variance = np.sum((1-mus)**2, axis=0)
    soft = np.sum(np.array(marks)-2, axis=0)
    endpoint = 2*r_next+2*mus.sum(axis=0)/root
    identity_error = max(abs(S+endpoint-(E+V)/2-variance-soft))
    scaled = S/math.sqrt(T)
    assert max(identity_error, step_error, side_error) < 3e-9
    if expected is not None:
        assert max(abs(scaled-expected)) < 1e-8
    X, F = sum_x/b, sum_phi/b
    cross = np.sum(X*x[0])
    overlap = (b/4)*np.sum((F[1:]-X[1:])*(F[1:]+X[1:]))
    mark_bias = b*X[0]**2/4
    terminal = E[0]/b
    denominator = F[0]+2*mus[:, 0].mean()
    net = cross+mark_bias+terminal-overlap
    assert abs(4*net/denominator-endpoint[0]-S[0]) < 1e-8
    full_work = F*H
    off = np.arange(n) != 0
    high = off & (root*F > math.log(2+T)) & (root*H > math.log(2+T))
    high_work = full_work[high].sum()
    prime_mark_work = np.sum(k[1:]*F[1:])
    assert abs(X[0]-(prime_mark_work+k[0]*F[0]-2*x[0,0]/b)) < 2e-12
    assert abs(cross+terminal-(np.sum(full_work)-F.sum()*H.sum()/n-terminal)) < 1e-9
    shell_work = None
    if kind == 'square':
        shell = off & (np.arange(n) % (base-1) == 0)
        shell_work = full_work[high & shell].sum()
    print(kind, base, 'high count, high work, all off work, high square shell work, mark Fourier',
          high.sum(), high_work, full_work[off].sum(), shell_work, prime_mark_work)
    print(kind, base, 'cross,overlap,bias,terminal,denom,net',
          cross, overlap, mark_bias, terminal, denominator, net)
    print(kind, base, 'n/T/b', n, T, b, 'S/sqrtT', *scaled,
          'E,V,var,soft,end', *(a[0] for a in (E,V,variance,soft,endpoint)),
          'errors', step_error, side_error, identity_error, flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--extra-pair', action='store_true',
                        help='also test the larger frozen R301 prime and square')
    parser.add_argument('--timeline', action='store_true')
    args = parser.parse_args()
    cases = CASES
    if args.extra_pair:
        cases += (('prime', 1032193, None), ('square', 1009, None))
    for case in cases:
        trajectory(*case, timeline=args.timeline)
