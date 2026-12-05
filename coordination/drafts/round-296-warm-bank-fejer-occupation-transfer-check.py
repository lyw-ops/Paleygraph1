"""Check the two band estimates on genuine cold and warm endpoints."""

from runpy import run_path

from flint import acb, arb, ctx


ZERO, ONE = arb(0), arb(1)
TOLERANCE = arb("1e-48")


def dot(first, second):
    return sum((x*y for x, y in zip(first, second, strict=True)), ZERO)


def norm(row):
    return dot(row, row).sqrt()


def sub(first, second):
    return [u-v for u, v in zip(first, second, strict=True)]


def mean(rows):
    return [sum(column, ZERO)/len(rows) for column in zip(*rows, strict=True)]


def equal(left, right):
    error = left-right
    assert error.contains(0) and abs(error).upper() < TOLERANCE, error


def fold(case, q, root):
    n, p = case["n"], case["p"]
    base = pow(case["gen"], (p-1)//q, p)
    power = next(k for k in range(1, q) if pow(base, k, p) == root)
    inverse = pow(power, -1, q)
    root_size = arb(n//q).sqrt()

    def groups(row):
        return [sum(row[(inverse*c) % q::q], ZERO)/root_size for c in range(q)]

    signs = [case["symbol"][(k*power % q)*(n//q)] for k in range(q)]
    return groups, signs


def fejer(q, width):
    multiplier = [(ONE-arb(min(k, q-k))/width).max(ZERO) for k in range(q)]
    kernel = [entry.real.nonnegative_part() for entry in acb.dft(multiplier, inverse=True)]
    equal(sum(kernel, ZERO), ONE)
    equal(kernel[0], arb(width)/q)

    def apply(row):
        return [dot(row, [kernel[(c-j) % q] for j in range(q)]) for c in range(q)]

    return kernel, multiplier, apply


def positive_case(case):
    q = 18
    groups, signs = fold(case, q, 101)
    warm, y = case["warm"], case["z"]
    for width in (4, 7):
        kernel, multiplier, band = fejer(q, width)
        negative_weight = sum((value for value, sign in zip(multiplier, signs, strict=True) if sign == -1), ZERO)
        if width == 4:
            equal(negative_weight, ZERO)
        else:
            assert negative_weight.lower() > ZERO
        for s in (case["a"]-1, case["b"]-1):
            a = groups(sub(warm[s], y[s]))
            shift = groups(sub(y[s+1], y[s]))
            a_hat, shift_hat = acb.dft(a), acb.dft(shift)
            for u, sign in enumerate(signs):
                if sign == 1:
                    equal(abs(a_hat[u]-shift_hat[u]), ZERO)
            defect = (sum((abs(a_hat[u])**2 for u, sign in enumerate(signs) if sign == 1), ZERO)/q).sqrt()
            mass = sum(a, ZERO)
            mu = mass/arb(q).sqrt()
            energy_cap = ((1+negative_weight)*mu**2+mass*norm(kernel)*defect)/kernel[0]
            assert (dot(a, a)-energy_cap).upper() < TOLERANCE
            for u, value in enumerate(band(a)):
                assert (kernel[0]*a[u]-value).upper() < TOLERANCE
            print(f"p=181 q=18 width={width} clock={s}",
                  "negative depth square", dot(a, a).str(10), "upper cap", energy_cap.str(10))


def negative_case(case):
    q, width = 8, 3
    groups, signs = fold(case, q, 47)
    assert all(signs[u] == -1 for u in range(q) if 0 < min(u, q-u) < width)
    kernel, multiplier, band = fejer(q, width)
    mu = {}
    positive = {}
    l, r = case["a"]+1, case["b"]-1
    h = r-l
    for label, states, activations in (("warm", case["z"], case["warm"]),
                                       ("cold", case["x"], case["cold"])):
        z = [groups(row) for row in states]
        c = [groups(row) for row in activations]
        a = [sub(cf, zz) for cf, zz in zip(c, z, strict=True)]
        c_mean = mean(c[l:r])
        mu[label] = sum(c_mean, ZERO)/arb(q).sqrt()
        positive[label] = band(c_mean)
        drift = band(sub(z[r], z[l]))
        for u, value in enumerate(positive[label]):
            equal(value, mu[label]/arb(q).sqrt()-drift[u]/h)

        u = [((2*arb.pi()*j/q).cos()) for j in range(q)]
        inverse = [value/multiplier[1] for value in u]
        endpoint = dot(u, sub(a[r], a[l]))
        occupation = sum((dot(inverse, band(c[s])) for s in range(l+1, r+1)), ZERO)
        equal(endpoint, occupation)

        minimum_smoothed = min(value.lower() for value in positive[label])
        peak_cap = max(value.upper() for value in positive[label])/kernel[0]
        radius = 0
        while radius < q//2:
            tail = sum((value for j, value in enumerate(kernel) if min(j, q-j) > radius), ZERO)
            if (minimum_smoothed-tail*peak_cap).lower() > ZERO:
                break
            radius += 1
        local = [sum((c_mean[k] for k in range(q) if min((k-j) % q, (j-k) % q) <= radius), ZERO)
                 for j in range(q)]
        assert all(value.lower() > ZERO for value in local)
        receiver = set(case["S"])
        outside = mean([groups([value.nonnegative_part() if i not in receiver else ZERO
                               for i, value in enumerate(row)]) for row in states[l:r]])
        outside_neighbor = [sum((outside[k] for k in range(q)
                                 if min((k-j) % q, (j-k) % q) <= radius), ZERO) for j in range(q)]
        assert all(value.lower() > ZERO for value in outside_neighbor)
        print(f"p=97 {label}, q=8 [{l},{r}), radius={radius}",
              "minimum smoothed occupation", minimum_smoothed.str(10),
              "minimum neighboring mass", min(local).str(10),
              "minimum literal mass outside receiver", min(outside_neighbor).str(10),
              "signed flux", endpoint.str(10))

    warm_delta = sub(case["z"][r], case["z"][l])
    cold_delta = sub(case["x"][r], case["x"][l])
    mixed_drift = band(groups(sub(warm_delta, cold_delta)))
    for u, value in enumerate(sub(positive["warm"], positive["cold"])):
        equal(value, (mu["warm"]-mu["cold"])/arb(q).sqrt()-mixed_drift[u]/h)


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    positive_case(setup(dict(p=181, T=5, eta="119/1000")))
    negative_case(setup(dict(p=97, T=4, eta="1/200")))
