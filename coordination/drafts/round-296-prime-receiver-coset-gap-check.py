"""Check the genuine prime coset spectrum and its physical p=97 receiver."""

from contextlib import redirect_stdout
from fractions import Fraction
from io import StringIO
from itertools import combinations
from math import gcd, isqrt
from runpy import run_path

from flint import acb, acb_mat, arb, arb_mat, ctx


Z, ONE, TOL = arb(0), arb(1), arb("1e-50")


def near(value):
    assert value.contains(0) and abs(value).upper() < TOL, value


def at_most(left, right):
    assert (left-right).upper() < TOL, (left, right)


def char(value, p):
    euler = pow(value % p, (p-1)//2, p)
    assert euler in (0, 1, p-1)
    return -1 if euler == p-1 else euler


def generator(p):
    assert p % 4 == 1
    assert all(p % d for d in range(2, isqrt(p)+1))
    for g in range(2, p):
        if len({pow(g, k, p) for k in range(p-1)}) == p-1:
            return g
    raise AssertionError("missing primitive root")


def coset_data(p, h, g):
    n = (p-1)//2
    k, remainder = divmod(n, h)
    assert remainder == 0
    counts = [sum(char(1-pow(g, r+2*k*j, p), p) for j in range(h))
              for r in range(2*k)]
    assert sum(count*count for count in counts) == p-2*h
    assert sum(counts) == -1
    assert all(counts[-r % (2*k)] == (-1)**r*counts[r] for r in range(2*k))
    for j, value in enumerate(counts[::2]):
        if 2*j % k:
            assert 2*value*value <= p-2*h

    positives = sum(char(1-pow(g, 2*k*j, p), p) == 1 for j in range(h))
    assert counts[0] == 2*positives-h+1
    if h % 2 == 0:
        assert 4*positives >= h-2
    else:
        opposite = counts[n % (2*k)]
        assert opposite >= h-1-4*positives+char(2, p)
        assert (counts[0]-opposite)**2 <= p
    return counts[::2], positives


def entries(column):
    return [column[i, 0] for i in range(column.nrows())]


def verify_coset(p, h):
    ctx.prec = 512
    g = generator(p)
    n = (p-1)//2
    k = n//h
    counts, positives = coset_data(p, h, g)
    assert 2*h*h*20**2 >= 21**2*p
    floor = ONE/42  # sigma=1/20 gives sigma/(2(1+sigma)).
    eigenvalues = [(ONE+arb(value)/h)/2 for value in counts]
    assert all(value >= floor for mode, value in enumerate(eigenvalues) if 2*mode != k)

    # Check each exact eigenvalue on the actual complex coset character in Arb.
    symbol = [char(1-pow(g, 2*j, p), p) for j in range(n)]
    angles = 2*arb.pi()/n
    first = [sum((s*(angles*(h*i*j % n)).cos() for j, s in enumerate(symbol)), Z)/n
             for i in range(k)]
    C = acb_mat([[(first[(i-j) % k]+(ONE if i == j else Z))/2
                  for j in range(k)] for i in range(k)])
    for mode, eigen in enumerate(eigenvalues):
        roots = [acb(Z, 2*arb.pi()*(mode*j % k)/k).exp() for j in range(k)]
        character = acb_mat([[value] for value in roots])
        errors = C*character-character*eigen
        for value in entries(errors):
            near(value.real)
            near(value.imag)
    if k % 2 == 0 and h % 2 == 0:
        points = [(h//2+h*j) % n for j in range(k)]
        signs = {point: (-1)**j for j, point in enumerate(points)}
        assert all(signs[-point % n] == -sign for point, sign in signs.items())
    print(f"p={p}, coset size={k}, annihilator={h}, positives in trivial packet={positives}, "
          f"packet counts={counts}")


def verify_actual_receiver():
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    with redirect_stdout(StringIO()):
        case = setup(dict(p=97, T=4, eta="1/200"))
    n, b, K, x, S, root = (case[key] for key in ("n", "b", "K", "x", "S", "gen"))
    S = sorted(S)
    h = gcd(n, *(i-S[0] for i in S))
    assert (S, h, n//h) == ([16, 32], 16, 3)
    counts, _ = coset_data(97, h, root)
    gap = min((ONE+arb(value)/h)/2 for value in counts)
    r = [-x[b][i] for i in S]
    vector = [-value if i in S else Z for i, value in enumerate(x[b])]
    kr = K(vector)
    C_r = [(rj+kr[i])/2 for i, rj in zip(S, r, strict=True)]
    energy = sum((xj*yj for xj, yj in zip(r, C_r, strict=True)), Z)
    norm_r = sum((xj*xj for xj in r), Z).sqrt()
    at_most(gap*norm_r*norm_r, energy)
    phi = [(value*value+4).sqrt() if i == 0 else abs(value) for i, value in enumerate(x[b])]
    outside = [Z if i in S else value for i, value in enumerate(phi)]
    velocity = [(k-v)/2 for k, v in zip(K(phi), x[b], strict=True)]
    coupling = K(outside)
    for i, Cr in zip(S, C_r, strict=True):
        near(Cr-velocity[i]+coupling[i]/2)
    norm_outside = sum((v*v for v in outside), Z).sqrt()
    norm_velocity = sum((v*v for v in velocity), Z).sqrt()
    at_most(gap*norm_r, norm_velocity+norm_outside/2)
    print("actual p=97 receiver", S, "coset gap", gap.str(12),
          "receiver norm", norm_r.str(12), "exterior activation", norm_outside.str(12))


def verify_two_cosets(p, h):
    ctx.prec = 512
    g = generator(p)
    n = (p-1)//2
    k = n//h
    assert n % h == 0
    counts, _ = coset_data(p, h, g)
    symbol = [char(1-pow(g, 2*j, p), p) for j in range(n)]
    angles = 2*arb.pi()/n
    # The offsets 0 and 1 have difference of order h on the quotient.
    kernel = [sum((s*(angles*(r*(-1+h*i) % n)).cos() for r, s in enumerate(symbol)), Z)/n
              for i in range(k)]
    certified = ONE
    for j in range(k):
        packet = [j+k*t for t in range(h)]
        diagonal = (ONE+arb(counts[j])/h)/2
        cross = sum((acb(Z, -angles*r).exp()*(symbol[r]+1) for r in packet), acb(0))/(2*h)
        direct = sum((acb(Z, -2*arb.pi()*(j*i % k)/k).exp()*value
                       for i, value in enumerate(kernel)), acb(0))/2
        near((cross-direct).real)
        near((cross-direct).imag)
        if 2*j == k:
            continue
        margin = diagonal-ONE/h
        assert margin > Z
        gap = diagonal-abs(cross)
        arc_bound = margin*(ONE-(arb.pi()*margin/2).cos())/2
        at_most(arc_bound, gap)
        certified = certified.min(gap)
    print(f"p={p}, two cosets of size {k}, quotient order={h}, "
          f"smallest nonexceptional eigenvalue={certified.str(12)}")


def verify_three_cosets():
    ctx.prec = 512
    p, h, k = 1249, 104, 6
    g = generator(p)
    alpha = Fraction(2, 5)
    alpha_next = alpha**2/2
    offsets = (0, 1, 2)
    for left, right in combinations(offsets, 2):
        order = h//gcd(h, left-right)
        assert order >= max(4/alpha, 4/alpha_next)
    sine = (arb.pi()/20).sin()
    sine_next = (arb.pi()/100).sin()
    gap = (arb(2)/625)*(sine_next**2/2)*(sine**2/3)

    for j in range(k):
        if 2*j == k:
            continue
        positive = {t for t in range(h) if char(1-pow(g, 2*(j+k*t), p), p) == 1}
        assert Fraction(len(positive), h) >= alpha
        for left, right in combinations(offsets, 2):
            residues = [(s*(left-right)) % h for s in range(h)]
            good_shifts = [s for s, r in enumerate(residues)
                           if Fraction(min(r, h-r), h) >= alpha/8]
            overlap = max(sum((t+s) % h in positive for t in positive) for s in good_shifts)
            assert Fraction(overlap, h) >= alpha_next

        gram = [[sum((acb(Z, 2*arb.pi()*(t*(left-right) % h)/h).exp()
                      for t in positive), acb(0))/h for right in offsets] for left in offsets]
        for i in range(len(offsets)):
            gram[i][i] -= gap
        for size in range(1, len(offsets)+1):
            minor = acb_mat([row[:size] for row in gram[:size]]).det()
            assert minor.real > Z
            near(minor.imag)
    print(f"p={p}, three cosets with offsets {offsets}, "
          f"all nonexceptional positive-packet Gram blocks exceed {gap.str(12)}")


if __name__ == "__main__":
    for prime, order in ((97, 16), (257, 16), (401, 25)):
        verify_coset(prime, order)
    verify_two_cosets(1249, 104)
    verify_three_cosets()
    verify_actual_receiver()
