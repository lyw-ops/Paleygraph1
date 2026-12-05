"""Check the endpoint soft-Gram transfer on the genuine p=181 warm orbit."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from runpy import run_path

from flint import acb, arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    with redirect_stdout(StringIO()):
        data = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, y, a, m = (data[key] for key in ("n", "y", "a", "m"))
    symbol = data["f"]["s"]["symbol"]
    floor = one/(5*n)

    def equal(lhs, rhs):
        error = lhs-rhs
        assert error.contains(0) and abs(error) < tolerance, error

    def dot(left, right):
        return sum((x*y for x, y in zip(left, right, strict=True)), zero)

    def norm(row):
        return dot(row, row).nonnegative_part().sqrt()

    def project(row, mask):
        spectrum = acb.dft(row)
        values = acb.dft([u if keep else acb(0) for u, keep in zip(spectrum, mask, strict=True)], inverse=True)
        assert all(v.imag.contains(0) and abs(v.imag) < tolerance for v in values)
        return [v.real for v in values]

    for e in (2, 9):
        size = n//e
        grid_symbol = [symbol[u*n//e] for u in range(e)]
        negative = [s == -1 for s in grid_symbol]
        exact = [negative[u] and gcd(u, e) == 1 for u in range(e)]
        endpoint = []
        for times in (range(a-2, a), range(m-2, m)):
            rows, weights, costs = [], [], []
            for s in times:
                warm = y[s]
                activation = [(v*v+4*(one if i == 0 else floor)).sqrt() for i, v in enumerate(warm)]
                A = [(p-v)/2 for p, v in zip(activation, warm, strict=True)]
                C = [(p+v)/2 for p, v in zip(activation, warm, strict=True)]
                mu = sum(A, zero)/arb(n).sqrt()
                equal(sum(C, zero)/arb(n).sqrt(), mu)
                delta = [v-u for u, v in zip(warm, y[s+1], strict=True)]
                negative_means, positive_means, negative_weights = [], [], []
                cost = zero
                for c in range(e):
                    negative_mean = sum(A[c::e], zero)/size
                    positive_mean = sum(C[c::e], zero)/size
                    z = sum(warm[c::e], zero)/size
                    equal(z, positive_mean-negative_mean)
                    beta = 2*floor.sqrt()-sum(((v*v+4*floor).sqrt()-abs(v) for v in warm[c::e]), zero)/size
                    target = abs(z)-beta
                    slope = z*target/(z*z).max(target*target) if s else zero
                    w = (1+slope)/2
                    assert (w*negative_mean*negative_mean-2*negative_mean*(positive_mean+beta)).upper() < tolerance
                    assert ((1-w)*positive_mean*positive_mean-2*positive_mean*(negative_mean+beta)).upper() < tolerance
                    cost += size*negative_mean*(positive_mean+beta)
                    negative_means.append(negative_mean)
                    positive_means.append(positive_mean)
                    negative_weights.append(w)
                cross = size*dot(negative_means, positive_means)
                assert (cross-mu*mu-norm(delta)*(norm(A)+norm(C))).upper() < tolerance
                rows.append(negative_means)
                costs.append(cost)
                weights.append(negative_weights)
            mean = [(x+y_value)/2 for x, y_value in zip(*rows, strict=True)]
            q = project(mean, negative)
            average_weights = [(x+y_value)/2 for x, y_value in zip(*weights, strict=True)]
            energy = size*sum((w*v*v for w, v in zip(average_weights, q, strict=True)), zero)
            bound = zero
            for row, cost in zip(rows, costs, strict=True):
                error = [v-u for v, u in zip(q, row, strict=True)]
                bound += 2*cost+size*dot(error, error)
            assert (energy-bound).upper() < tolerance
            endpoint.append((q, average_weights, energy))
            print("order", e, "times", list(times), "soft Gram energy", energy.str(15))
            if e == 9:
                original = project(mean, exact)
                proper = [r and not x for r, x in zip(negative, exact, strict=True)]
                coupled = project([w*v for w, v in zip(average_weights, original, strict=True)], proper)
                assert norm(coupled) > zero
                print("Gram output on proper-divisor modes", (arb(size).sqrt()*norm(coupled)).str(15))

        if e == 2:
            eigenvalues = [sum(weights_at_time, zero)/2 for _, weights_at_time, _ in endpoint]
            cutoff = sum(eigenvalues, zero)/2
            assert (eigenvalues[0] < cutoff < eigenvalues[1]) or (eigenvalues[1] < cutoff < eigenvalues[0])
            probe = [-sum((row[c] for row in data["ts"][m:]), zero) for c in (0, 1)]
            assert norm(probe) > zero
            full = kept = removed = zero
            for sign, (q, _, energy), eigenvalue in zip((-1, 1), endpoint, eigenvalues, strict=True):
                equal(energy, size*dot(q, q)*eigenvalue)
                paired = sign*size*dot(probe, q)
                full += paired
                if eigenvalue < cutoff:
                    kept += paired
                else:
                    removed += paired
                    assert (size*dot(q, q)-energy/cutoff).upper() < tolerance
            equal(full-kept, removed)
            print("parity soft eigenvalues", *(value.str(15) for value in eigenvalues),
                  "full / retained / discarded signed test", *(v.str(15) for v in (full, kept, removed)))


if __name__ == "__main__":
    main()
