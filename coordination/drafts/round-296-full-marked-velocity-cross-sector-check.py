"""Check near-zero velocity and the signed cross-sector reduction at p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    base = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    with redirect_stdout(StringIO()):
        data = observe(base["main"], ("case", "a", "m", "x", "u", "K", "add", "mul", "dot", "equal", "advance"))
    case, a, m, x, K = (data[key] for key in ("case", "a", "m", "x", "K"))
    add, mul, dot, equal, advance = (data[key] for key in ("add", "mul", "dot", "equal", "advance"))
    n = case["n"]
    b = case["b"]
    velocities = [add(y, x_value, -one) for x_value, y in zip(x[:-1], x[1:], strict=True)]
    u = [z-sum(data["u"], zero)/n for z in data["u"]]
    same_floor_energy = cross_floor_energy = diagonal = cross = original = skew = zero

    def square(v):
        return dot(v, v)

    def channels(v):
        k = K(v)
        return [[entry/2 for entry in add(v, k, sign)] for sign in (one, -one)]

    def soft_energy(v, slope, sectors):
        total = sum((dot([one-sign*d for d in slope], mul(c, c))
                     for sign, c in zip((one, -one), sectors, strict=True)), zero)
        defect = add(K(v), mul(slope, v), -one)
        diagonal_loss = dot([one-d*d for d in slope], mul(v, v))
        equal(2*total-square(defect)-diagonal_loss)
        return total

    for s in range(a, m):
        velocity = velocities[s]
        h = [(z*z+4).sqrt() if i == 0 else abs(z) for i, z in enumerate(x[s])]
        next_h = [(z*z+4).sqrt() if i == 0 else abs(z) for i, z in enumerate(x[s+1])]
        B = [(l+r)/(p+q) if p+q > zero else one
             for l, r, p, q in zip(x[s], x[s+1], h, next_h, strict=True)]
        midpoint = [2*z-v for z, v in zip(velocities[s+1], velocity, strict=True)]
        for actual, predicted in zip(K(mul(B, velocity)), midpoint, strict=True):
            equal(actual-predicted)
        d = case["slopes"][s]
        vp, vm = channels(velocity)
        up, um = channels(u)
        same_floor_energy += soft_energy(velocity, B, (vp, vm))
        cross_floor_energy += soft_energy(velocity, d, (vp, vm))
        soft_energy(u, d, (up, um))
        u_next = advance(u, s)
        original += dot(velocity, add(u_next, u, -one))
        diagonal -= (dot(vp, mul([one-z for z in d], up))+
                     dot(vm, mul([one+z for z in d], um)))/2
        cross += (dot(vp, mul(d, um))-dot(vm, mul(d, up)))/2
        skew += dot(velocity, add(K(mul(d, u)), mul(d, K(u)), -one))/4
        u = u_next
    equal(original-diagonal-cross)
    equal(cross-skew)

    fast_count = crossing_count = 0
    fast_energy = crossing_energy = zero
    radius = 4
    for s in range(max(a, radius), min(m, b-radius+1)):
        for i in range(1, n):
            v = velocities[s][i]
            product = (-x[s-radius][i]*x[s+radius][i]).max(zero)
            curvature = zero
            for t in range(s-radius, s+radius-1):
                change = velocities[t+1][i]-velocities[t][i]
                curvature += change*change
            if abs(x[s][i]) <= abs(v):
                assert (v*v-product/4-64*curvature).upper() < tolerance
                fast_count += 1
                fast_energy += v*v
            if any(x[s][i]*x[t][i] <= zero for t in range(s-2, s+3)):
                assert (v*v-product-256*curvature).upper() < tolerance
                crossing_count += 1
                crossing_energy += v*v
    assert fast_count and crossing_count
    print("near-zero fast sites", fast_count, "squared velocity", fast_energy.str(15))
    print("sites passing two-sided sign test", crossing_count, "squared velocity", crossing_energy.str(15))
    for name, value in (("same-floor weighted energy", same_floor_energy),
                        ("cross-floor weighted energy", cross_floor_energy),
                        ("centered signed velocity", original), ("same-sector work", diagonal),
                        ("cross-sector work", cross)):
        print(name, value.str(16))


if __name__ == "__main__":
    main()
