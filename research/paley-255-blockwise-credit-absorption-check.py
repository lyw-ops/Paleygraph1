"""R255 floating-point diagnostic. All coordinates use the counting inner product."""
import argparse
from math import isqrt, log, sqrt
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from theta import paley_sign, prime_field_generator


def ceil_cuberoot(n):
    t = round(n ** (1 / 3))
    while t ** 3 < n:
        t += 1
    while (t - 1) ** 3 >= n:
        t -= 1
    return t


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=2e-10, atol=2e-10)


def field_terms(symbol, positions, p, physical_charge, projected, mask, k,
                expected, N):
    # Do the actual transform on the additive prime field after the Mellin mask.
    n = len(k)
    f = np.zeros(p)
    f[positions] = (2 / sqrt(n)) * np.fft.ifft(mask * projected, norm="ortho").real
    ch = np.zeros(p)
    ch[positions] = physical_charge
    close(symbol @ f, 2 * (k[mask] @ projected[mask]))
    close(physical_charge.sum(), expected)
    g = f + symbol * ch
    c_hat = np.fft.fft(symbol, norm="ortho")
    close(abs(c_hat[1:]), 1.)
    close(c_hat[0], 0.)
    products = np.conj(c_hat) * np.fft.fft(g, norm="ortho")
    close(ch[1] + products.sum().real, symbol @ f + expected)
    biggest = np.sort(abs(products))[-N:].sum()
    bound = sqrt(N) * np.linalg.norm(f) + N / sqrt(p) * expected
    assert biggest <= bound + 1e-10
    # Find an offset passing the proved mean-square threshold. The minimizer
    # in the proof also qualifies. The shape here is a consecutive interval.
    count = int(sqrt(p)/log(2+p))
    if count:
        selected = np.arange(count)
        for shift in range(p):
            frequencies = (selected+shift) % p
            part = np.zeros(p, dtype=complex)
            part[frequencies] = c_hat[frequencies]
            cut_symbol = np.fft.ifft(part, norm="ortho")
            if ch @ abs(cut_symbol)**2 <= expected*count/p+1e-14:
                break
        else:
            raise AssertionError("no charge-weighted offset")
        cut_sum = products[frequencies].sum()
        close(cut_sum, np.vdot(cut_symbol, g))
        assert abs(cut_sum) <= sqrt(count)*np.linalg.norm(f) + sqrt(count/p)*expected+1e-9
    return biggest


def check(p, eta, check_fourier):
    c = paley_sign(p)
    n = len(c)
    T = ceil_cuberoot(n)
    a, b = isqrt(T), 4*T
    d = b-a
    scale = T**.25
    L, M = ceil_cuberoot(T), T**.2
    root = np.zeros(n)
    root[0] = 1
    width = np.full(n, 2/sqrt(n*T))
    width[0] = 2
    def K(x):
        return np.fft.fft(c*np.fft.ifft(x)).real

    k = K(root)
    z, cold = np.zeros(n), np.zeros(n)
    states = []
    occupation = np.zeros(n)
    for t in range(b):
        phi = np.hypot(z, width)
        if t == a:
            start = cold.copy()
        if t > a:
            occupation += (phi+z)/2
        states.append(z)
        z = (z + K(phi))/2
        cold = (cold + K(np.hypot(cold, 2*root)))/2
    g = np.maximum(-cold-abs(start)-occupation-eta*d/sqrt(n), 0.)
    g[0] = 0
    H = np.linalg.norm(g)
    v = g/H if H else g
    S = v > 0
    outside = ~S
    outside[0] = False
    D, DI = eta*d*v.sum()/sqrt(n), eta*(d-1)*v.sum()/sqrt(n)
    C = occupation @ v
    close(H, -cold@v-abs(start)@v-D-C)

    # First backward pass fixes the observation-selected partition.
    u = v-v.mean()
    back = {}
    obs = np.zeros(b)
    global_loss = 0.
    for t in range(b-1, a, -1):
        back[t] = u
        phi = np.hypot(states[t], width)
        h = K(u)
        mh = states[t]/phi*h
        prior = (u+mh-mh.mean())/2
        delta = u-prior
        observed = np.square(width/phi*h).sum()
        close(u@u-prior@prior, delta@delta + observed/2+n*mh.mean()**2/2)
        global_loss += observed
        if t >= a+2:
            eps_prev = width[0]/np.hypot(states[t-1][0], width[0])
            obs[t] = eps_prev**2*((k@prior)**2+prior[0]**2)
        u = prior
    assert global_loss <= 2+1e-10
    B = start@u + abs(start)@v
    times = np.arange(a+2,b)
    residue_mass = np.bincount(times%L, weights=obs[times], minlength=L)
    offset = residue_mass.argmin()
    assert residue_mass[offset] <= obs.sum()/L+1e-12
    cuts = [a+1, *(t for t in times if t%L == offset), b]
    mask_mellin = np.fft.ifft(S*k, norm="ortho").conj()
    if check_fourier:
        generator = prime_field_generator(p)
        positions = np.array([pow(generator, 2*i, p) for i in range(n)])
        symbol = -np.ones(p)
        symbol[(1-positions)%p] = 1
        symbol[1] = 0
        close(symbol[positions], c)
    kept, tight, ext, discarded = [], [], [], []
    signed_blocks, abel_blocks, omitted_marks = [], [], []
    root_total = bulk_total = charge_total = 0.
    fourier_abs = 0.
    eps_row = 0.
    for lo, end in zip(cuts, cuts[1:]):
        w = (width/2)**2
        Z, Q, V = (np.zeros((2,n)) for _ in range(3))
        ell = np.zeros(n)
        corr = np.zeros(2)
        derivative = np.zeros(2)
        pos_sum = np.zeros(n)
        block_root = 0.
        for t in range(lo, end):
            ut = back[t]
            h = K(ut)
            phi = np.hypot(states[t], width)
            plus, minus = (phi+states[t])/2, (phi-states[t])/2
            mh = states[t]/phi*h
            mu = mh.mean()
            delta = (ut-mh+mu)/2
            obs_h = width/phi*h
            ell += obs_h**2
            obs_root = obs_h[0]
            block_root += obs_root
            bulk_total += width[1:]/2 @ obs_h[1:]
            pos_sum += plus
            for j, (s, q, act) in enumerate(((1,minus[0],plus),(-1,plus[0],minus))):
                row = 2*s*q*k*act/phi*h
                extra = q*(2*(k@delta-s*delta[0])+s*mu)
                eps_row = max(eps_row, abs(row.sum()+extra-obs_root))
                Z[j] += row
                Q[j] += k**2 / w * (q*act)**2
                V[j] += q*ut
                corr[j] += extra
                derivative[j] += q*(k[outside]@(-2*delta[outside]+mu))
        root_total += block_root
        signed_blocks.append(Z[:,1:].sum(axis=1))
        abel_blocks.append(corr)
        omitted_marks.append(Z[:,0])
        close(Z.sum(axis=1)+corr, block_root)
        charge = v*(pos_sum+eta*(end-lo)/sqrt(n))/2
        charge_total += charge.sum()
        rows = []
        for j, s in enumerate((1,-1)):
            ratio = np.zeros(n)
            ratio[S] = Q[j,S]/(4*charge[S])
            low = S & (ratio<=M)
            hi = S & ~low
            proj = (V[j]-V[j].mean()+s*K(V[j]))/2
            paired = 2*(k[outside]@proj[outside])
            sector = c==s
            field = np.fft.ifft(V[j], norm="ortho")
            close(2/sqrt(n)*((s-k[0]-sqrt(n)*mask_mellin[sector])@field[sector]).real, paired)
            close(Z[j,outside].sum(), paired+derivative[j])
            assert np.all(Z[j,S]**2 <= Q[j,S]*ell[S]+2e-13)
            assert np.all(charge[S]+Z[j,S]+ratio[S]*ell[S] >= -2e-12)
            outside_sum = Z[j,outside].sum()
            F = outside_sum + (Z[j,hi]+charge[hi]).sum()
            debit = ratio[low]@ell[low]
            U = charge[low].sum()
            close(F+U+Z[j,low].sum(), Z[j,1:].sum()+charge.sum())
            assert abs(Z[j,low].sum()) <= 2*sqrt(M*U*ell[low].sum())+1e-11
            rows.append((F, F-debit, outside_sum, U))
            if check_fourier:
                mass = (1+hi.astype(int))*v/2
                def density(values):
                    return abs(np.fft.ifft(np.sqrt(values), norm="ortho"))**2
                ch = density(mass*eta*(end-lo)/sqrt(n))
                for t in range(lo,end):
                    act = (np.hypot(states[t],width)+states[t])/2
                    ch += density(mass*act)
                N = max(1, int(T**1.25 / log(2+T)))
                fourier_abs += field_terms(symbol, positions, p, ch, proj, outside|hi,
                                           k, charge.sum()+charge[hi].sum(), N)
        for dest, values in zip((kept,tight,ext,discarded),zip(*rows)):
            dest.append(values)
    close(z@v, states[a+1]@u+root_total+bulk_total)
    close(charge_total, (C+DI)/2)
    F, tight, ext, U = map(np.asarray,(kept,tight,ext,discarded))
    signed, abel, marks = map(np.asarray, (signed_blocks, abel_blocks, omitted_marks))
    blocks = np.arange(len(F))
    for schedule in (blocks%2, F.argmax(axis=1), tight.argmax(axis=1), U.argmin(axis=1)):
        pick = (blocks, schedule)
        close((signed[pick]+abel[pick]+marks[pick]).sum(),root_total)
        # Compare the retained test to the exact finite signed hinge, including
        # mixed-sign Abel, mark, bulk, prefix and endpoint corrections.
        unspent = B+D-DI/2+C/2
        correction = (z-cold)@v + (start-states[a+1])@u-bulk_total-(abel[pick]+marks[pick]).sum()
        covered_Z = signed[pick].sum()+charge_total-F[pick].sum()-U[pick].sum()
        close(H, -unspent-F[pick].sum()-U[pick].sum()-covered_Z+correction)
        assert abs(covered_Z) <= 2*sqrt(2*M*U[pick].sum())+1e-9
    assert (F-tight).max(axis=1).sum() <= 2*M+1e-9
    assert eps_row < 2e-10
    best = F.max(axis=1).sum()
    fixed = F.sum(axis=0).max()
    Ustar = U.min(axis=1).sum()
    Ufixed = U.sum(axis=0).min()
    diff = U[:,0]-U[:,1]
    close(Ufixed-Ustar,(abs(diff).sum()-abs(diff.sum()))/2)
    W = B+D-DI/2+C/2
    data = [H,B,D,C,ext.max(axis=1).sum(),tight.max(axis=1).sum(),W+best,
            best-fixed,Ustar,Ufixed-Ustar,*tight.sum(axis=0)]
    print(p, eta, int(S.sum()), offset, len(F),
          *(f"{x/scale:.7f}" for x in data),
          int(np.count_nonzero(tight[:,1]>tight[:,0]+1e-12)),
          f"{eps_row:.2e}", f"{fourier_abs:.7g}" if check_fourier else "-", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--primes", type=int, nargs="+", default=[5,53,997,9413,65537,100049])
    p.add_argument("--eta", type=float, default=.005)
    p.add_argument("--fourier", action="store_true", help="also replay charged additive pairs")
    args = p.parse_args()
    if args.eta <= 0:
        p.error("eta must be positive")
    print("p eta |S| offset blocks H B D C extMax tightMax W+maxF gain Ustar Ufix-Ustar "
          "tightPlusTotal tightMinusTotal tightMinusBlocks rowErr FourierAbsBoth")
    for prime in args.primes:
        check(prime, args.eta, args.fourier)


if __name__ == "__main__":
    main()
