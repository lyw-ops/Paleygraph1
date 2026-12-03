"""Bounded scalar and physical replay. Run from the checkout root."""
from contextlib import redirect_stdout
from fractions import Fraction
from functools import cmp_to_key
from io import StringIO
from itertools import product
from runpy import run_path
import sys


def secant(z0, z1):
    # The intervals in the physical fixture have certified signs in each
    # nontrivial branch. Equal-endpoint rational examples include the origin.
    if z0 >= 0 and z1 >= 0 and (z0 > 0 or z1 > 0):
        return 1
    if z0 <= 0 and z1 <= 0 and (z0 < 0 or z1 < 0):
        return -1
    if z0 == 0 and z1 == 0:
        return 0
    assert z0*z1 < 0
    return (abs(z1)-abs(z0))/(z1-z0)


def scalar_checks():
    cases = 0
    for pp, pn, dp, dn in product(map(Fraction, range(5)), repeat=4):
        slope = secant(pp-pn, pp+dp-pn-dn)
        share = ((1-slope)*dp+(1+slope)*dn)/2
        assert share == min(pp+dp, pn+dn)-min(pp, pn)
        cases += 1
    counted = 0
    for h, domain in [(1, range(-3, 4)), (2, range(-1, 2))]:
        s = 2*h
        for y in product(domain, repeat=4*h+1):
            if y[s] == 0:
                continue
            visits = [r for r in range(s-h, s) if y[s]*y[r] <= 0]
            if not visits:
                continue
            u = visits[-1]
            delta = [b-a for a, b in zip(y, y[1:])]
            first = Fraction(y[u+1], delta[u])
            assert 0 < first <= 1
            assert first*delta[u]+sum(delta[u+1:s]) == y[s]
            curvature = sum((b-a)**2 for a, b in zip(delta, delta[1:]))
            assert y[s]**2 <= 4*max(0, -y[0]*y[-1])+16*(2*h)**3*curvature
            counted += 1
    print("exact secants and recent scalar paths", cases, counted)


def physical():
    from flint import arb
    with redirect_stdout(StringIO()):
        data = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    y, n, m, a, response, eig = (data[k] for k in ("y", "n", "m", "a", "response", "sgn"))
    zero = data["zero"]
    Z = arb(0)
    support = set(data["support"])
    dissipation_checks = 0
    smallest = None
    for lag in [1, 3, 4, 6, 8]:
        for v in range(m-lag):
            gap = Z
            for i in range(n):
                left, right = y[v][i], y[v+lag][i]
                chord = right-left
                next_chord = y[v+lag+1][i]-y[v+1][i]
                gap += chord**2-next_chord**2-(next_chord-chord)**2-2*(-left*right).max(Z)
            assert gap > 0
            smallest = gap if smallest is None else smallest.min(gap)
            dissipation_checks += 1
    print("physical chord loss inequalities and smallest excess", dissipation_checks, smallest.str(15))
    for h in [1, 2]:
        V = [[Z for _ in range(n)] for _ in range(m-1)]
        direct = persistent = old = gross = rounded_step_error = Z
        active = first_fractional = switches = 0
        for s in range(2, m):
            def compare(i, j):
                x, z = abs(y[s][i]), abs(y[s][j])
                if x > z:
                    return -1
                if x < z:
                    return 1
                # Inversion symmetry follows from the zero start, even
                # convolution and symmetric weights at every physical step.
                assert i == j or (i+j) % n == 0
                return (i > j)-(i < j)

            for c in range(2):
                Q = eig*(1 if c == 0 else -1)*response[s]/n
                masses = []
                for sign in [1, -1]:
                    eligible = []
                    visits = {}
                    for i in range(c, n, 2):
                        if sign == 1 and s > a and i in support:
                            continue
                        if sign*y[s][i] <= 0:
                            continue
                        assert sign*y[s][i] > 0
                        eligible.append(i)
                        for u in reversed(range(max(0, s-h), s)):
                            if sign*y[u][i] <= 0:
                                visits[i] = u
                                break
                            assert sign*y[u][i] > 0
                    eligible.sort(key=cmp_to_key(compare))
                    top_recent = next((i for i in eligible if i in visits), None)
                    if top_recent is not None:
                        eligible.remove(top_recent)
                    left = eligible[1:]
                    P = sum((sign*y[s][i] for i in left if i not in visits), Z)
                    D = sum((sign*y[s][i] for i in left if i in visits), Z)
                    masses.append((P, D, [(i, visits[i]) for i in left if i in visits]))
                (pp, dp, pos), (pn, dn, neg) = masses
                asec = secant(pp-pn, pp+dp-pn-dn)
                change = (pp+dp).min(pn+dn)-pp.min(pn)
                old += Q*(pp+dp).min(pn+dn)
                persistent += Q*pp.min(pn)
                direct += Q*change
                gross += abs(Q)*change
                switches += (pp-pn)*(pp+dp-pn-dn) < 0
                for sign, entries in [(1, pos), (-1, neg)]:
                    weight = (arb(1)-sign*asec)/2
                    for i, u in entries:
                        first = y[u+1][i]/(y[u+1][i]-y[u][i])
                        zero(y[s][i]-first*(y[u+1][i]-y[u][i])-
                             sum((y[r+1][i]-y[r][i] for r in range(u+1, s)), Z))
                        active += 1
                        first_fractional += first < 1
                        rounded_step_error += Q*weight*sign*(1-first)*(y[u+1][i]-y[u][i])
                        for r in range(u, s):
                            V[r][i] += Q*weight*sign*(first if r == u else 1)
        reverse = sum((V[r][i]*(y[r+1][i]-y[r][i])
                       for r in range(m-1) for i in range(n)), Z)
        zero(reverse-direct)
        zero(old-persistent-direct)
        if h == 1:
            zero(old-sum((v[1] for v in data["per"][2:]), Z))
            assert direct < 0 and rounded_step_error != 0 and not rounded_step_error.contains(0)
        else:
            assert direct < 0 and gross > 5*abs(direct)
        print("interval enlarged bank, h, surviving recent site-times, fractional first steps, minority switches",
              h, active, first_fractional, switches)
        for label, value in [("Wprime", old), ("persistent", persistent), ("signed deletion", direct),
                             ("absolute cell deletion", gross), ("reversal error", direct-reverse),
                             ("using a whole first step minus correct", rounded_step_error)]:
            print(label, value.str(15))


if __name__ == "__main__":
    scalar_checks()
    if sys.argv[1:] == ["--interval"]:
        physical()
    else:
        assert sys.argv[1:] == []
