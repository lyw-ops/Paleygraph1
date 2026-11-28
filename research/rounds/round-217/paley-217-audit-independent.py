"""Exact, standalone checks for the R217 audit. Run with python3 -B."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import comb, isqrt


def character_rows(r, square):
    """Row b contains chi(a+b*u), for u^2 a nonsquare. Row 0 embeds F_r."""
    base = [0] * r
    for a in range(1, r):
        base[a] = 1 if pow(a, (r - 1) // 2, r) == 1 else -1
    if not square:
        return [base]
    d = base.index(-1)
    return [[base[(a*a - d*b*b) % r] for a in range(r)] for b in range(r)]


def traces(rows):
    """Sum chi(v)chi(v-1)chi(v-t) over the actual field, t in F_r."""
    r = len(rows[0])
    result = [0] * r
    for row in rows:
        coeff = [s * row[a-1] for a, s in enumerate(row)]
        for t in range(1, r):
            result[t] += sum(c * row[a-t] for a, c in enumerate(coeff))
    return result


def shifted_positive(matrix, tick, q):
    """Sylvester's criterion for 1000 H - tick q I, via Bareiss minors."""
    n = len(matrix)
    a = [[1000*v - (tick*q if i == j else 0) for j, v in enumerate(row)]
         for i, row in enumerate(matrix)]
    previous = 1
    for k in range(n):
        pivot = a[k][k]
        if pivot <= 0:
            return False
        for i in range(k+1, n):
            for j in range(i, n):
                entry = pivot*a[i][j] - a[i][k]*a[j][k]
                quotient, remainder = divmod(entry, previous)
                assert remainder == 0
                a[i][j] = a[j][i] = quotient
        previous = pivot
    return True


def sector_checks(rows, reps, ticks, full):
    r = len(rows[0])
    q = r * len(rows)
    nonsquares = [(row, a) for row in rows for a, s in enumerate(row) if s == -1]
    labels = reps + [-x for x in reps]
    packed = {}
    for x in labels:
        signs = [row[(a-x) % r] for row, a in nonsquares]
        assert 0 not in signs
        packed[x] = int("".join("1" if s == 1 else "0" for s in signs), 2)

    def gram(x, y):
        return len(nonsquares) - 2*(packed[x] ^ packed[y]).bit_count()

    assert 2*len(nonsquares) == q-1
    for sign, tick in zip((1, -1), ticks):
        matrix = [[gram(x, y) + sign*gram(x, -y) for y in reps] for x in reps]
        assert all(matrix[i][j] == matrix[j][i] for i in range(len(reps))
                   for j in range(i))
        if full and sign == 1:
            assert tick == 0 and all(sum(row) == 0 for row in matrix)
            assert all(sum(row[(a-x) % r] for x in labels) == 0
                       for row, a in nonsquares)
        else:
            # The stated positive lower bounds are strict at these examples.
            assert shifted_positive(matrix, tick, q)
            assert not shifted_positive(matrix, tick+1, q)


def audit_hinges(rows, trace, reps, full, ticks, expected):
    r = len(trace)
    q = r * len(rows)
    chi = rows[0]
    h = len(reps)
    clique = {x % r for x in reps + [-x for x in reps]}
    assert len(clique) == 2*h and all(chi[x] == 1 for x in clique)
    assert all(chi[(x-y) % r] == 1 for x, y in combinations(clique, 2))
    assert (4*h*(2*h+1) <= q-1) == (not full) and 16*h*h >= q
    # Count on physical vertices first, omitting equal and antipodal pairs.
    physical = Counter(x*pow(y, -1, r) % r for x in clique for y in clique
                       if x != y and (x+y) % r)
    assert sum(physical.values()) == 4*h*(h-1)
    base_mask = {t for t in range(r) if chi[t] == chi[(1-t) % r]
                 == chi[(1+t) % r] == 1}
    assert set(physical) <= base_mask
    # Only these base parameters can be occupied in either extension.
    # Work on classes for J, then compare to the sum on physical lifts.
    by_class = [F(0), F(0)]
    by_lift = [F(0), F(0)]
    scale = (3*h-5)**2
    for t in sorted(base_mask):
        assert physical[t] == physical[r-t] and physical[t] % 2 == 0
        m = physical[t] // 2
        image = {t*y % r for y in clique}
        assert sum(x in image for x in reps) == m
        diagonal = cross = total = 0
        for x in reps:
            prefix = row_diagonal = half_cross = zeros = 0
            for y in reps:
                if y == x:
                    continue
                a, b = chi[(x-t*y) % r], chi[(x+t*y) % r]
                value = (1+a)*(1+b)-1
                # Negating y swaps a,b. Negating x also multiplies by chi(-1).
                assert value == (1+chi[(-x-t*y) % r])*(1+chi[(-x+t*y) % r])-1
                if x in image:
                    zeros += int(a*b == 0)
                    assert (a+b, a*b) in ((1, 0), (2, 1))
                half_cross += value*prefix
                prefix += value
                row_diagonal += value*value
            if x in image:
                assert zeros == 1 and prefix == 3*h-5
            total += prefix**2
            diagonal += row_diagonal
            cross += 2*half_cross
        assert total == diagonal+cross and total >= m*scale
        credit_numerator = min(20*scale, total)
        for i, sign in enumerate((1, -1)):
            u = F((trace[t] + sign*trace[-t])**2, q)
            hinge = max(F(0), u-F(11, 2))
            majorant = F(16, 3267)*u**3
            weighted = max(m-20, 0)*hinge
            assert 0 <= u <= 16 and hinge <= majorant
            assert weighted*scale <= majorant*(diagonal+cross-credit_numerator)
            by_lift[i] += weighted/(2*q)
            if 2*t < r:
                by_class[i] += weighted/q
    assert by_class == by_lift == [F(v, q*q) for v in expected]
    sector_checks(rows, reps, ticks, full)
    print(q, "full" if full else "window", "h", h, "hinges", *by_class,
          "sector ticks", *ticks)


def finite_checks():
    for r, reps, ticks in ((113, [1, 8, 52], (353, 495)),
                           (137, [1, 8, 17], (326, 525))):
        rows = character_rows(r, False)
        audit_hinges(rows, traces(rows), reps, False, ticks, (0, 0))
    cases = {
        103: (((141, 429), (7625360, 158103)), ((0, 411), (41130490, 891126))),
        109: (((145, 431), (8424884, 518763)), ((0, 415), (45612785, 2519706))),
    }
    for r, settings in cases.items():
        rows = character_rows(r, True)
        upstairs = traces(rows)
        downstairs = traces(character_rows(r, False))
        assert all(upstairs[t] == 2*r-downstairs[t]**2 for t in range(2, r))
        half = (r-1)//2
        ranked = sorted(range(2, half+1), key=lambda t: (-abs(upstairs[t]+upstairs[-t]), t))
        window = max(h for h in range(1, half+1) if 4*h*(2*h+1) <= r*r-1)
        for h, (ticks, nums) in zip((window, half), settings):
            audit_hinges(rows, upstairs, [1] + ranked[:h-1], h == half, ticks, nums)


def catalan(j):
    return comb(2*j, j)//(j+1)


def sum_moments(moments):
    return [sum(comb(k, i)*moments[i]*moments[k-i] for i in range(k+1))
            for k in range(len(moments))]


def shifted_moments(moments, offset, sign=1):
    return [sum(comb(k, i)*offset**(k-i)*sign**i*moments[i] for i in range(k+1))
            for k in range(len(moments))]


def bernstein_integral(moments, function):
    """Start with moments of (4+V)/8. Peel off factors of (1-x) exactly."""
    m = len(moments)-1
    weights = [v * 8**(m-i) for i, v in enumerate(shifted_moments(moments, 4))]
    value = probability = 0
    for k in range(m+1):
        j = m-k
        mass = comb(m, j)*weights[j]
        assert mass >= 0
        probability += mass
        value += mass*function(F(8*j, m)-4)
        weights = [a-b for a, b in zip(weights, weights[1:])]
    assert probability == 8**m
    return value/probability


def distance(lo, hi):
    return 0 if lo <= 0 <= hi else min(abs(lo), abs(hi))


def lower_integrals(n):
    # Fold the symmetric grid onto the positive quadrant. Signs give two
    # absolute-sum intervals and four identical copies for squared variables.
    totals = [0, 0, 0]
    for i in range(2*n):
        for j in range(i, 2*n):
            weight = isqrt(4*n*n-(i+1)**2)*isqrt(4*n*n-(j+1)**2)
            if j != i:
                weight *= 2
            plus = i+j
            minus = max(0, j-i-1)
            even = distance(4*n*n-(i+1)**2-(j+1)**2, 4*n*n-i*i-j*j)
            odd = max(0, j*j-(i+1)**2)
            for k, (den, factor, points) in enumerate((
                (n, 2, (plus, minus)), (n*n, 4, (even,)), (n*n, 4, (odd,)),
            )):
                totals[k] += factor*weight*sum(max(0, 2*d*d-11*den*den) for d in points)
    return [F(49*v, 2*(44*n*n)**2*scale**2)
            for v, scale in zip(totals, (n, n*n, n*n))]


def analytic_checks():
    moments = sum_moments([0 if i % 2 else catalan(i//2) for i in range(513)])
    assert moments[6] == 70
    contact = F(33, 4)
    assert (contact-F(11, 2))/contact**3 == F(16, 3267)
    assert F(16*moments[6], 3267*48) == F(70, 9801) < F(3, 400)
    prime = bernstein_integral(moments, lambda v: max(0, v*v-F(11, 2)))
    squared = [catalan(i) for i in range(129)]
    even = shifted_moments(sum_moments(squared), 4, -1)
    row = bernstein_integral(even, lambda v: max(0, abs(v)-F(7, 5)))
    assert int(prime*10**6) == 243091 and prime < F(61, 250)
    assert int(row*10**6) == 977760
    odd = [sum(comb(k, i)*(-1)**i*squared[i]*squared[k-i] for i in range(k+1))
           for k in (2, 4, 6)]
    assert even[2] == 6 and odd == [2, 12, 100]
    assert (odd[2]-F(11, 2)*odd[1])/256 == F(17, 128)
    assert F(17, 2048) > F(3, 400)
    assert (F(3, 400)-F(61, 12000))*36 == F(87, 1000)
    assert F(21, 2)/16 == F(21, 32)
    integrals = lower_integrals(128)
    floors = [int(x*10**6) for x in integrals]
    assert floors == [222421, 2324644, 327617]
    upper_budget = F(5, 16)-F(5, 4)*integrals[0]
    lower_hinge = min(integrals[1:])/8
    assert upper_budget < F(3448, 100000) < F(4095, 100000) < lower_hinge
    print("Bernstein floors per million", int(prime*10**6), int(row*10**6))
    print("Lower integrals", *integrals)
    print("Lower floors per million", *floors)
    print("Largest-size prime budget upper / square hinge lower", upper_budget, lower_hinge)


if __name__ == "__main__":
    finite_checks()
    analytic_checks()
    print("R217 independent exact checks passed.")
