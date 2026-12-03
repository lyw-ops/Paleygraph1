"""Exact rational scalar checks for (1), (3), and (8), with no orbit data."""

from fractions import Fraction as Q


def check_scalar(x, y, cold, warm, cold_phi, warm_phi):
    assert cold_phi >= 0 and cold_phi**2 == x**2 + 4 * cold
    assert warm_phi > 0 and warm_phi**2 == y**2 + 4 * warm
    denominator = cold_phi + warm_phi
    slope = (x + y) / denominator
    floor_source = 4 * (warm - cold) / denominator
    intercept = cold_phi - slope * x
    h = 1 - slope**2
    defect = (y - x)**2 + 4 * (warm - cold) - (warm_phi - cold_phi)**2
    assert h > 0 and defect >= 0
    assert warm_phi - cold_phi == slope * (y - x) + floor_source
    cold_at_y = warm_phi if cold else abs(y)
    cold_denominator = cold_phi + cold_at_y
    cold_slope = (x + y) / cold_denominator if cold_denominator else Q(0)
    assert (slope - cold_slope) * (y - x) == warm_phi - cold_at_y - floor_source
    if cold == 0:
        gap = 4 * warm + defect
        assert h * denominator**2 == gap
        assert intercept**2 / h == defect**2 / (4 * gap)
        assert floor_source**2 / h == 16 * warm**2 / gap
        if x <= 0:
            twice_paid = (1 + slope) * (y - x) + floor_source - (warm_phi - abs(y))
            assert twice_paid == 2 * max(y, 0)
    else:
        assert cold == warm == 1 and floor_source == 0
        assert h * denominator**2 == 16 + defect
        assert intercept**2 / h == 4 + defect / 4


def main():
    parameters = (Q(1, 4), Q(1, 2), Q(1), Q(2), Q(4))
    counts = {0: 0, 1: 0}
    for cold, warm in ((Q(0), Q(1, 4)), (Q(0), Q(1, 16)), (Q(1), Q(1))):
        for v in parameters:
            y, warm_phi = warm / v - v, warm / v + v
            # Include both signs, equality of states, and zero at the hard floor.
            for u in parameters:
                if cold:
                    rows = [(cold / u - u, cold / u + u)]
                else:
                    rows = [(x, abs(x)) for x in (-u, Q(0), u, y)]
                for x, cold_phi in rows:
                    check_scalar(x, y, cold, warm, cold_phi, warm_phi)
                    counts[cold] += 1
    print(f"exact scalar checks: bulk {counts[0]}, common mark {counts[1]}")


if __name__ == "__main__":
    main()
