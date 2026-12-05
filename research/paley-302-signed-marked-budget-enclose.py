"""Enclose a finite positive signed budget on a genuine prime orbit with Arb."""
import math
import sys
from pathlib import Path

from flint import acb, arb, ctx

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from theta import paley_sign


def enclose(p):
    ctx.prec = 128
    symbol = list(map(int, paley_sign(p)))
    n = len(symbol)
    T = round(n ** (1/3))
    T += T**3 < n
    assert (T-1)**3 < n <= T**3
    root = arb(n).sqrt()
    z = [arb(0)]*n
    rho = arb(0)
    r = arb(0)
    total = arb(0)
    for t in range(4*T):
        phi = [abs(v) for v in z]
        phi[0] = (4+z[0]**2).sqrt()
        error = arb(0, rho.upper())
        twice_mu = sum(phi)/root + error
        total += r-twice_mu
        r = (r+phi[0]+error-twice_mu/root)/2
        spectrum = acb.dft(phi)
        image = acb.dft([s*v for s,v in zip(symbol, spectrum)], inverse=True)
        local = [(a+v.real)/2 for a,v in zip(z,image)]
        # The true map applied to these point centers is real and lies in local.
        # It is 1-Lipschitz in counting norm. Recentring adds at most this radius.
        rho = (rho + root*max(v.rad() for v in local)).upper()
        z = [v.mid() for v in local]
        if (t+1)%32 == 0:
            print('completed update', t+1, 'l2 radius', rho, flush=True)
    print('p,n,T,b', p,n,T,4*T,'S_b',total,'S_b/sqrtT',total/arb(T).sqrt())
    assert arb('0.01063743') < total < arb('0.01063746')


if __name__ == '__main__':
    enclose(209953)
