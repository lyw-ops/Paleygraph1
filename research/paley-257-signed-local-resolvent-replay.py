"""R257 double-precision diagnostics. Full cyclic FFTs and six orthonormal cell coordinates."""
import argparse
from math import isqrt, sqrt
from pathlib import Path
import sys

import numpy as np
from scipy.fft import irfft, rfft

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from theta import paley_sign, prime_field_generator


def window(n):
    t = round(n ** (1 / 3))
    t += t**3 < n
    assert (t - 1)**3 < n <= t**3
    return t, isqrt(t), 4*t


def check(x, y, tol=3e-10):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def orbit(apply, widths, root, normalized_constant, T, a, b, eta, save_states):
    cold = np.zeros_like(widths)
    warm = cold.copy()
    occupation = cold.copy()
    total_phi = cold.copy()
    states = []
    for t in range(b):
        phi = np.hypot(warm, widths)
        if t == a:
            start = cold.copy()
        if t == a + 1:
            warm_start = warm.copy()
        if a < t:
            occupation += (phi + warm)/2
            total_phi += phi
            if save_states:
                states.append(warm.copy())
        cold = (cold + apply(np.hypot(cold, 2*root)))/2
        warm = (warm + apply(phi))/2
    hinge = np.maximum(-cold - abs(start) - occupation - eta*(b-a)*normalized_constant, 0)
    hinge[0] = 0
    H = np.linalg.norm(hinge)
    v = hinge / H if H else hinge
    check(warm + occupation - warm_start, (total_phi + apply(total_phi))/2)
    return cold, warm, start, warm_start, occupation, total_phi, H, v, states


def primes(p, eta, cap, forward_only, bands, returns):
    assert p % 4 == 1 and all(p % j for j in range(2, isqrt(p) + 1))
    n = (p - 1)//2
    T, a, b = window(n)
    c = paley_sign(p)
    sign = c[:n//2+1]
    def apply(x):
        return irfft(sign*rfft(x), n=n)
    root = np.zeros(n)
    root[0] = 1
    k = apply(root)
    square_mult = rfft(k*k)
    check(square_mult[0], 1-1/n)
    assert abs(square_mult[1:]).max() <= (1+sqrt(p))/n + 1e-13
    check(k[0], -1/n)
    assert abs(k).max() <= sqrt(p)/n + 1e-14
    # Compare selected nonidentity multipliers directly to the exact cubic sum (3).
    if p <= 100049:
        powers = np.arange(p, dtype=np.int64)
        chi = -np.ones(p, dtype=int)
        chi[powers[1:]**2 % p] = 1
        chi[0] = 0
        generator = pow(int(prime_field_generator(p)), 2, p)
        for index in sorted({1, max(1,n//4), n//2}):
            hpos = pow(generator, index, p)
            cubic = (((powers*(1-powers)) % p)*((1-hpos*powers) % p)) % p
            trace_sum = int(np.sum(chi[cubic]))
            check(square_mult[index], (trace_sum-2)/(2*n))
    check(apply(k), root - 1/n)
    widths = np.full(n, 2/sqrt(n*T))
    widths[0] = 2
    jj = np.ones(n)/sqrt(n)
    cold, warm, start, warm_start, occ, W, H, v, states = orbit(
        apply, widths, root, jj, T, a, b, eta, not forward_only)
    support = np.flatnonzero(v)
    D = eta*(b-a)*(jj @ v)
    Cv = occ @ v
    debit_start = abs(start) @ v
    check(H, -cold @ v - debit_start - Cv - D)
    # L2-normalized order-two physical mode. Both full frequency arrays are even.
    alt = np.ones(n)
    alt[1::2] = -1
    mass = (v @ jj)*(W @ jj)
    parity = (v @ alt)*(W @ alt)/n if sign[-1] == 1 else 0.
    coarse = mass/2 + parity
    sector = v @ ((W+apply(W))/2)
    pref = (start + abs(start)) @ v
    check(H + pref + D + sector, (warm-cold+start-warm_start) @ v)
    print('prime', p, 'T,S', T, len(support), 'E/sqrtT,H/scale',
          f'{cold@cold/sqrt(T):.7f}', f'{H/T**.25:.7f}',
          'coarse,D,rest /scale', *(f'{x/T**.25:.7f}' for x in (coarse,D,sector-coarse)), flush=True)
    # Low physical orders are a positive averaging kernel on the frequency group.
    check(sign[-1], 1 if p % 8 == 1 else -1)
    parity_v = ((v @ jj)*jj + (v @ alt)*alt/n)
    parity_credit = parity_v @ occ
    check(coarse - parity_credit, parity_v @ (warm-warm_start))
    assert parity_credit >= -1e-12
    length = max(1, min(n//2, int(sqrt(T))))
    fejer = np.maximum(1 - np.arange(len(sign))/length, 0)
    smoothed_v = irfft(fejer*rfft(v), n=n)
    flux = (W+apply(W))/2
    smoothed_flux = smoothed_v @ flux
    smoothed_credit = smoothed_v @ occ
    drift = smoothed_flux-smoothed_credit
    check(drift, smoothed_v @ (warm-warm_start))
    assert smoothed_credit >= -1e-12
    bound = v.sum()*sqrt(length/n)*np.linalg.norm(warm-warm_start)
    assert abs(drift) <= bound + 1e-10
    print('  parity,parity_drift,Fejer_drift,bound /scale',
          *(f'{x/T**.25:.7g}' for x in (parity, coarse-parity_credit, drift, bound)), flush=True)
    if bands:
        # The terminal is known now. Re-evolve only when forward rows were not stored.
        raw_mass = projected_mass = 0.
        z = np.zeros(n)
        for t in range(b):
            if states and t > a:
                z = states[t-a-1]
            phi = np.hypot(z, widths)
            if a < t and (phi[0]-z[0])/2 <= 2:
                levels = (phi+z)*sqrt(n)/2
                mask = k*((v>0) & (levels >= .05) & (levels <= 10))
                projected = (mask+apply(mask)-mask.mean())/2
                raw_mass += mask @ mask
                projected_mass += projected @ projected
            if not states:
                z = (z+apply(phi))/2
        references = {53: (4.1909043,.8770917), 997: (.42702755,.15858843),
                      9413: (.005574352,.002746271), 100049: (2.75764e-7,1.37908e-7)}
        if eta == .005 and p in references:
            np.testing.assert_allclose(sqrt(T)*np.array([raw_mass,projected_mass]),
                                       references[p], rtol=6e-6, atol=1e-13)
        print('  band raw,projected *sqrtT', f'{raw_mass*sqrt(T):.8g}',
              f'{projected_mass*sqrt(T):.8g}', flush=True)
    if forward_only:
        return
    rho = min(.5, T**(-1/3))
    size = int(rho*n/sqrt(p))
    # A singleton is also admissible using its exact diagonal even at small p.
    if size == 0:
        assert 1/n <= rho
        size = 1
    size = 1 if returns else min(size, cap)
    coherent = transverse = replacement = paid = orth_error = 0.
    if returns:
        # Same actual slopes for all singleton adjoints.
        averages = []
        for z in reversed(states):
            m = z/np.hypot(z,widths)
            discrepancy = irfft(square_mult*rfft(m), n=n) - (1-1/n)*m.mean()
            assert np.linalg.norm(discrepancy) <= (1+sqrt(p))/n*np.linalg.norm(m-m.mean()) + 1e-10
            averages.append((m.mean(), apply((m-m.mean())*k)))
    summed_row = np.zeros(n)
    exact = exterior = correct = lead = marked = increment = other = cross = 0.
    max_local = observation = 0.
    for offset in range(0,len(support),size):
        B = support[offset:offset+size]
        F = np.ones(n, dtype=bool)
        F[0] = F[B] = False
        C = k[(B[:,None]-B[None,:]) % n]
        check(np.diag(C), -np.ones(len(B))/n)
        other_receiver = (v > 0) & F
        eye = np.eye(len(B))
        piece = np.zeros(n)
        piece[B] = v[B]
        row = piece - piece.mean()
        local_loss = 0.
        for index, z in enumerate(reversed(states)):
            phi = np.hypot(z, widths)
            slope = z/phi
            q = (phi[0]-z[0])/2
            h = apply(row)
            mh = slope*h
            prev = (row + mh - mh.mean())/2
            delta = row - prev
            ell = (1+slope[B])*k[B]
            response = np.linalg.solve(eye-slope[B,None]*C, ell)
            # Incidence via full convolution; input is zero outside the piece.
            packed = np.zeros(n)
            packed[B] = response
            corrected = slope*apply(packed)
            packed[B] = ell
            leading = slope*apply(packed)
            local = q * (ell @ h[B])
            corr = q * (corrected[F] @ h[F])
            m = q*slope[0]*h[0]*(k[B] @ response)
            inc = 2*q*(response @ apply(delta)[B])
            max_local = max(max_local, abs(local-corr-m-inc))
            ext = q * (((1+slope[F])*k[F]) @ h[F])
            exact += ext + local
            exterior += ext
            correct += corr
            lead += q * (leading[F] @ h[F])
            marked += m
            increment += inc
            if returns:
                j = int(B[0])
                col = np.roll(k,j)
                alpha = row[j]/(1-1/n)  # includes v_j, as does h here
                rem = h-alpha*col
                orth_error = max(orth_error, abs(col @ rem))
                effective = (1+slope[F])*k[F] + slope[F]*col[F]*ell[0]
                value = q*alpha*(effective @ col[F])
                mean, distinct = averages[index]
                substitute = q*alpha*(distinct[j] + (1-1/n)*mean*ell[0])
                coherent += value
                replacement += substitute
                paid += abs(value-substitute)
                transverse += q*(effective @ rem[F])
            other += q * (((1+slope[other_receiver])*k[other_receiver] +
                           corrected[other_receiver]) @ h[other_receiver])
            cross += q * np.linalg.norm(C*slope[B,None] - C*slope[B])
            local_loss += delta @ delta + ((widths/phi*h) @ (widths/phi*h) + n*mh.mean()**2)/2
            row = prev
        check(local_loss + row@row, piece@piece - n*piece.mean()**2)
        summed_row += row
        observation += local_loss
    raw = telescope = abel = 0.
    row = v - v.mean()
    for z in reversed(states):
        phi = np.hypot(z,widths)
        slope = z/phi
        q = (phi[0]-z[0])/2
        h = apply(row)
        mh = slope*h
        prev = (row + mh - mh.mean())/2
        delta = row-prev
        raw += q * (((1+slope[1:])*k[1:]) @ h[1:])
        telescope += ((widths**2/(2*phi)) @ h)
        abel += (q*(2*((k @ delta)-delta[0])+mh.mean()) +
                 q*(1+slope[0])*k[0]*h[0] +
                 ((widths[1:]**2/(2*phi[1:])) @ h[1:]))
        row = prev
    check(max_local, 0)
    check(exact, raw)
    check(row, summed_row)
    check(exact, exterior + correct + marked + increment)
    check(raw + abel, telescope)
    check(warm @ v, warm_start @ row + telescope)
    Bprefix = start @ row + debit_start
    paired = Bprefix + D + Cv + exterior + lead
    # Test the exact signed residual of the fully charged leading expression.
    err = ((warm-cold) @ v + (start-warm_start) @ row - abel
           - marked - increment + lead-correct)
    check(H + paired, err)
    if returns:
        check(orth_error, 0)
        check(exterior+lead, coherent+transverse)
        print('  singleton coherent,replacement,transverse,abs_error /scale',
              *(f'{x/T**.25:.8g}' for x in (coherent,replacement,transverse,paid)), flush=True)
    assert observation <= 1+1e-9
    print('  pieces', (len(support)+size-1)//size, 'transfer_max', f'{max_local:.2g}',
          'ext,corr,lead,other,mark,inc,paired /scale',
          *(f'{x/T**.25:.7g}' for x in (exterior,correct,lead,other,marked,increment,paired)),
          'noncommutation', f'{cross:.5g}', flush=True)


def six(m):
    assert m >= 4 and (m & (m-1)) == 0
    n = 2*m*m
    T, a, b = window(n)
    sz = np.sqrt(np.array([1,m-1,m//2,m//2,n//2-m,n//2-m]))
    j = sz/sqrt(n)
    root = np.array([1.,0.,0.,0.,0.,0.])
    A = np.array([1,1,0,0,0,0])
    B = np.array([0,0,1,1,0,0])
    V = (A-m/n)*sz/sqrt(m*(1-m/n))
    U = (root-A/m)*sz/sqrt(1-1/m)
    N = (B-m/(n-m)*(1-A))*sz
    N /= np.linalg.norm(N)
    W = np.array([0,0,0,0,1,-1])*sz/sqrt(n-2*m)
    diff = np.array([0,0,1,-1,0,0])*sz/sqrt(m)
    delta, xi = -.6/sqrt(m), -.8/sqrt(m)
    L = np.cos(delta)*N-np.sin(delta)*U
    R = np.cos(delta)*U+np.sin(delta)*N
    Rp, Dp = np.cos(xi)*R+np.sin(xi)*diff, np.cos(xi)*diff-np.sin(xi)*R
    outer = np.outer
    K = (np.cos(1/T)*(outer(V,V)-outer(L,L)) - np.sin(1/T)*(outer(V,L)+outer(L,V))
         + outer(Rp,W)+outer(W,Rp)+outer(Dp,Dp))
    P = np.eye(6)-outer(j,j)
    Pplus = (P+K)/2
    check(K@K, P)
    check(K@Dp, Dp)
    widths = 2*sz/sqrt(n*T)
    widths[0] = 2
    cold, warm, start, warm_start, occ, total, H, v, states = orbit(
        lambda x: K@x, widths, root, j, T, a, b, .005, True)
    assert np.array_equal(v>0, B.astype(bool))
    row = P@v
    k = K@root
    forced = abs_inside = 0
    fixed = Pplus[:,2]*k[2]
    free = Pplus[:,3]*k[3]
    frac = np.clip(-(fixed@free)/(free@free), 0., 1.)
    minimum = np.linalg.norm(fixed + frac*free)**2
    for z in reversed(states):
        phi = np.hypot(z,widths)
        q = (phi[0]-z[0])/2
        normalized = (phi+z)/(2*j)
        sel = (normalized >= .07) & (normalized <= .28) & (q<=2) & (v>0)
        if sel[2] and not sel[3]:
            forced += 1
        slope = z/phi
        h = K@row
        abs_inside += q*sum(abs(((1+slope)*k*h)[2:4]))
        row = (row+P@(slope*h))/2
    observed = (forced/T, sqrt(T)*forced*minimum, abs_inside/T**.25)
    references = {1024: (.46093750,.00594580,.00155645),
                  16384: (.50430504,.00704244,.00024866),
                  262144: (.50552219,.00713574,.00003936),
                  1048576: (.50599815,.00715032,.00001563)}
    if m in references:
        check(observed, references[m], 5.1e-9)
    print('six', m, T, 'one_half/T, minimum*sqrtT, abs_inside/scale, H/scale',
          *(f'{x:.8f}' for x in (forced/T, sqrt(T)*forced*minimum,
                                   abs_inside/T**.25,H/T**.25)), flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--primes', type=int, nargs='+', default=[])
    parser.add_argument('--controls', type=int, nargs='+', default=[])
    parser.add_argument('--cap', type=int, default=16)
    parser.add_argument('--eta', type=float, default=.005)
    parser.add_argument('--forward-only', action='store_true')
    parser.add_argument('--bands', action='store_true')
    parser.add_argument('--returns', action='store_true')
    args = parser.parse_args()
    if args.cap < 1 or args.eta <= 0:
        parser.error('require a positive cap and threshold')
    for p in args.primes:
        primes(p, args.eta, args.cap, args.forward_only, args.bands, args.returns)
    for m in args.controls:
        six(m)
