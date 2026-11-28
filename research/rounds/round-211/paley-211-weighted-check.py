"""Exact weighted/centered checks for R211, using independently built fields.

Run .venv/bin/python -B research/paley-211-weighted-check.py from the checkout.
Requires python-flint. All checks and enclosure endpoints are integer/rational.
"""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import isqrt

from flint import fmpz, fmpz_mat, fmpz_poly, fq_default_ctx


TICKS = 10**8


def field_graph(p, degree):
    q = p**degree
    field = fq_default_ctx(p, degree, "u")
    elements = [field(list(coefficients))
                for coefficients in product(range(p), repeat=degree)]
    assert len(set(elements)) == q
    squares = {x*x for x in elements if not x.is_zero()}

    def chi(x):
        if x.is_zero():
            return 0
        return 1 if x in squares else -1

    factors = [int(prime) for prime, _ in fmpz(q-1).factor()]
    candidates = (x for x in elements if not x.is_zero() and
                  all(x**((q-1)//prime) != field.one() for prime in factors))
    if q == 49:
        generator = next(x for x in candidates if x*x+x+field(3) == field.zero())
    else:
        generator = next(candidates)
    vertices = [(generator**2)**j for j in range((q-1)//2)]
    assert len(vertices) == len(set(vertices)) and set(vertices) == squares
    n = len(vertices)
    curve_weights = [(t, chi(t)*chi(t-field.one())) for t in elements]
    trace = {a: sum(weight * chi(t-a) for t, weight in curve_weights)
             for a in elements}
    assert trace[field.zero()] == trace[field.one()] == -1
    assert sum(value*value-q for a, value in trace.items()
               if a not in {field.zero(), field.one()}) == -3
    assert all(trace[1/a] == chi(a)*trace[a] for a in elements if not a.is_zero())
    assert all(tau*tau <= 4*q for tau in trace.values())
    tau_row = [trace[a] for a in vertices]
    signs = [chi(field.one()-a) for a in vertices]
    assert signs[0] == 0 and signs.count(1) == (q-5)//4
    neighbors = [sum(1 << j for j in range(n) if signs[(j-i) % n] == 1)
                 for i in range(n)]
    d = (q-5)//4
    centered = [0]*n  # nC, constructed independently from common-neighbor counts.
    for j in range(1, n):
        if signs[j] == 1:
            centered[j] = n*(neighbors[0] & neighbors[j]).bit_count() - d*d
            assert 8*centered[j] == n*tau_row[j] - 6*n - 8
    centered_sum = sum(t*t-q for t in tau_row[1:])
    edge_sum = sum(t*t-q for t, sign in zip(tau_row, signs) if sign == 1)
    assert centered_sum == edge_sum+sum(t*t-q for t, sign in zip(tau_row, signs)
                                        if sign == -1)
    print(f"q={q} trivial centered sums (Q, plus)=({centered_sum}, {edge_sum})")
    return field, vertices, trace, tau_row, neighbors, centered


def rooted_cliques(neighbors):
    """Bron-Kerbosch on cliques containing the identity exponent."""
    def expand(clique, possible, excluded):
        if not (possible | excluded):
            yield tuple(sorted(clique))
            return
        pivot_set = possible | excluded
        pivot = (pivot_set & -pivot_set).bit_length()-1
        options = possible & ~neighbors[pivot]
        while options:
            bit = options & -options
            options -= bit
            vertex = bit.bit_length()-1
            yield from expand(clique+(vertex,), possible & neighbors[vertex],
                              excluded & neighbors[vertex])
            possible -= bit
            excluded |= bit

    yield from expand((0,), neighbors[0], 0)


def rooted_translate(clique, n):
    return {tuple(sorted((j-root) % n for j in clique)) for root in clique}


def moments(clique, q, tau_row, neighbors, centered):
    n = len(tau_row)
    assert len(set(clique)) == len(clique)
    assert all(i == j or neighbors[i] & (1 << j) for i in clique for j in clique)
    counts = Counter((j-i) % n for i in clique for j in clique)
    k = len(clique)
    assert counts[0] == k and sum(counts.values()) == k*k
    assert all(counts[a] == counts[-a % n] for a in counts)
    moment = sum(count*tau_row[ratio]**2 for ratio, count in counts.items() if ratio)
    direct = sum(tau_row[(j-i) % n]**2 for i in clique for j in clique if i != j)
    assert moment == direct
    energy = sum(count**2 for count in counts.values())
    block = [[centered[(j-i) % n] for j in clique] for i in clique]
    indicator = Fraction(sum(map(sum, block)), n*q*k)
    trace_counts = Counter()
    for ratio, count in counts.items():
        if ratio:
            trace_counts[tau_row[ratio]] += count
    assert sum(trace_counts.values()) == k*(k-1)
    assert sum(t*t*count for t, count in trace_counts.items()) == moment
    return moment, energy, block, indicator, dict(sorted(trace_counts.items()))


def positive_definite(matrix):
    """Bareiss pivots give signs of all leading principal determinants."""
    previous = 1
    for i in range(len(matrix)):
        pivot = matrix[i][i]
        if pivot <= 0:
            return False
        for j in range(i+1, len(matrix)):
            for h in range(i+1, len(matrix)):
                value = matrix[j][h]*pivot - matrix[j][i]*matrix[i][h]
                matrix[j][h], remainder = divmod(value, previous)
                assert remainder == 0
        previous = pivot
    return True


def top_ticks(block, normal):
    def above(tick):
        return positive_definite([
            [tick*normal*(i == j)-TICKS*entry for j, entry in enumerate(row)]
            for i, row in enumerate(block)])

    row_bound = max(sum(abs(value) for value in row) for row in block)
    low, high = 0, row_bound*TICKS//normal+1
    assert not above(low) and above(high)  # Trace zero and the absolute row bound.
    while high-low > 1:
        mid = (low+high)//2
        if above(mid):
            high = mid
        else:
            low = mid
    return low, high


def exact_below(block, upper):
    # charpoly(t) is monic and nonnegative-coefficient, so no t>0 is a root.
    shifted = fmpz_mat([[entry-upper*(i == j) for j, entry in enumerate(row)]
                        for i, row in enumerate(block)])
    polynomial = shifted.charpoly()
    return all(coefficient >= 0 for coefficient in polynomial.coeffs()), polynomial[0] == 0


def report(clique, q, tau_row, neighbors, centered):
    moment, energy, block, indicator, profile = moments(clique, q, tau_row, neighbors, centered)
    ticks = top_ticks(block, len(tau_row)*q)
    print(f"  exponents={clique}; k={len(clique)} W={moment} W/q²={Fraction(moment, q*q)}"
          f" E={energy} signed indicator/q={indicator} top ticks={ticks} traces={profile}"
          f" charpoly(nC)={fmpz_mat(block).charpoly()}")
    return moment, ticks


def finite_cases():
    cases = ((37, 1), (41, 1), (97, 1), (5, 2), (7, 2), (5, 3), (853, 1))
    exact_maximum = {25: 25, 41: 41, 49: 73}
    for p, degree in cases:
        q = p**degree
        field, vertices, trace, tau_row, neighbors, centered = field_graph(p, degree)
        n = len(vertices)
        locations = {x: i for i, x in enumerate(vertices)}
        if q == 853:
            clique = tuple(sorted(locations[field(x)] for x in [1, 56, 220, 221, 378, 419]))
            report(clique, q, tau_row, neighbors, centered)
            continue
        rooted = set(rooted_cliques(neighbors))
        orbits = {min(rooted_translate(clique, n)) for clique in rooted}
        seen = set()
        counts = Counter()
        work = []
        exact_attained = False
        for clique in sorted(orbits):
            translates = rooted_translate(clique, n)
            assert seen.isdisjoint(translates)
            seen.update(translates)
            assert len(translates)*n % len(clique) == 0
            counts[len(clique)] += len(translates)*n//len(clique)
            moment, _, block, _, _ = moments(clique, q, tau_row, neighbors, centered)
            common = (1 << n)-1
            for v in clique:
                common &= neighbors[v]
            assert not common
            ticks = top_ticks(block, n*q)
            if q in exact_maximum:
                below, attained = exact_below(block, exact_maximum[q])
                assert below
                exact_attained |= attained
            work.append((moment, ticks, clique))
        assert seen == rooted
        if q in exact_maximum:
            assert exact_attained
            print(f"  exact all-clique top/q={Fraction(exact_maximum[q], n*q)}")
        print(f"  maximal counts={dict(sorted(counts.items()))}; orbits={len(orbits)}")
        max_moment = max(work)
        max_top = max(work, key=lambda row: (row[1], row[0], row[2]))
        print("  Frobenius maximizer")
        report(max_moment[2], q, tau_row, neighbors, centered)
        if max_top != max_moment:
            print("  signed top enclosure maximizer")
            report(max_top[2], q, tau_row, neighbors, centered)
        if degree == 2:
            subfield = tuple(i for i, a in enumerate(vertices) if a**p == a)
            assert len(subfield) == p-1
            root_tau = prime_traces(p)
            assert all(trace[field(a)] == 2*p-root_tau[a]**2 for a in range(2, p))
            print("  full subfield")
            report(subfield, q, tau_row, neighbors, centered)
            if q == 49:
                _, _, block, _, _ = moments(subfield, q, tau_row, neighbors, centered)
                expected = fmpz_poly([-73, 1])*fmpz_poly([-19, 1])
                expected *= fmpz_poly([-25, 1])**2*fmpz_poly([71, 1])**2
                assert fmpz_mat(block).charpoly() == expected
            print("  truncated subfield")
            truncated = tuple(sorted(locations[field(x)] for x in range(1, prime_size(q)+1)))
            moment, _ = report(truncated, q, tau_row, neighbors, centered)
            assert moment == square_moments(p, root_tau, prime_size(q))[0]
        if q == 49:
            four = (0, 6, 12, 18)
            _, _, block, _, _ = moments(four, q, tau_row, neighbors, centered)
            assert block[0] == [0, -25, 23, -25]
            assert exact_below(block, 73) == (True, True)
            assert [sum(entry*(-1)**j for j, entry in enumerate(row))
                    for row in block] == [73*(-1)**j for j in range(4)]
            completion_row = centered.copy()
            replacements = {2: -1, 3: -9, 5: -9, 9: 23, 10: -1, 11: -9}
            assert set(replacements) == {j for j in range(1, n//2+1)
                                         if not neighbors[0] & (1 << j)}
            for j, value in replacements.items():
                completion_row[j] = completion_row[-j] = value
            completion = [[completion_row[(j-i) % n] for j in range(n)] for i in range(n)]
            assert exact_below(completion, 73) == (True, True)
            print("  signed four-vertex witness matching the full completion")
            report(four, q, tau_row, neighbors, centered)
        if q == 37:
            subgroup = tuple(sorted(locations[field(x)] for x in [1, 10, 26]))
            print("  odd subgroup")
            _, _, block, indicator, _ = moments(subgroup, q, tau_row, neighbors, centered)
            assert indicator == Fraction(-28, 333)
            assert exact_below(block, 28) == (True, True)
            report(subgroup, q, tau_row, neighbors, centered)


def prime_size(q):
    k = (isqrt(2*q-1)-1)//2
    assert k*(k+1) <= (q-1)//2 < (k+1)*(k+2)
    return k


def prime_traces(p):
    chi = [-1]*p
    chi[0] = 0
    for x in range(1, p):
        chi[x*x % p] = 1
    terms = [(t, chi[t]*chi[t-1]) for t in range(2, p)]
    return [sum(weight*chi[(t-a) % p] for t, weight in terms) for a in range(p)]


def square_moments(r, root_tau, k):
    q = r*r
    counts = Counter(y*pow(x, -1, r) % r for x in range(1, k+1) for y in range(1, k+1))
    assert counts[1] == k
    taus = {a: 2*r-root_tau[a]**2 for a in range(2, r)}
    moment = sum(counts[a]*taus[a]**2 for a in taus)
    energy = sum(count**2 for count in counts.values())
    signed_total = sum(counts[a]*taus[a] for a in taus)
    b = Fraction(3, 4)+Fraction(2, q-1)
    indicator = (Fraction(signed_total, 8*k)-b*(k-1))/q
    assert (moment-2*q*k*(k-1))**2 <= 64*r*(q*k)**2
    assert (signed_total-r*k*(k-1))**2 <= 9*r**3*k*k
    assert energy*(r-1) >= k**4
    return moment, energy, indicator


def square_cases():
    for r in (5, 7, 13, 19, 101, 103, 1009, 1019):
        root_tau = prime_traces(r)
        for k in (prime_size(r*r), r-1):
            moment, energy, score = square_moments(r, root_tau, k)
            if k == r-1:
                n = (r*r-1)//2
                expected = (Fraction(r*r+7, 8)+Fraction(1, n)-Fraction(r*r+1, r+1))/(r*r)
                assert score == expected
            print(f"r={r} (mod 4={r % 4}) k={k} W={moment} W/q²={Fraction(moment, r**4)}"
                  f" E={energy} indicator/q={score}")


if __name__ == "__main__":
    finite_cases()
    square_cases()
