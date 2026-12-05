"""Check the real lag reference and price-weighted Hölder bound at p=97,181."""

from contextlib import redirect_stdout
from io import StringIO
import json
from itertools import combinations
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    base = run_path("research/paley-292-joint-pooled-window-credit-verify.py")
    archive = run_path("research/paley-291-weighted-shallow-receiver-load-verify.py")
    r279, r280, r281, r282, r283 = [archive["module"](i) for i in range(279, 284)]
    records = list(map(json.loads, r283["bind"]().splitlines()))
    dot, add, mul, check_zero, above = (base[key] for key in ("dot", "add", "mul", "zero", "above"))

    def norm(row):
        return dot(row, row).sqrt()

    def first_norm(row):
        return sum(map(abs, row), zero)

    def fourth_norm(row):
        return sum(((x*x)*(x*x) for x in row), zero).sqrt().sqrt()

    for prime, T, eta in ((97, 4, "1/200"), (181, 5, "119/1000")):
        stored = next(r for r in records if (r["p"], r["M"], r["eta"]) == (prime, 2, eta))
        with redirect_stdout(StringIO()):
            state = r279["setup"]()(dict(p=prime, T=T, eta=eta))
            result = r281["returned_fields"](r283["control"], ("data", "Z", "charge"),
                                            state, 2, stored, r282, r281, r279["stages"], r280)
        n, a, b, x, A, v, H, S, U, K = (state[key] for key in ("n", "a", "b", "x", "neg", "v", "H", "S", "U", "K"))
        mask, Y = result["data"]["mask"], result["Z"]
        assert a == 2 and len(S) == 2 and all(value == 0 for value in state["u2"])
        prefix = K(state["B"])
        price = [state["theta"]+state["beta"][i]-prefix[i] for i in range(n)]
        check_zero(dot(v, price)-result["charge"])
        threshold = [price[i]+3*H*v[i]/4 for i in range(n)]
        assert all(threshold[i] > 0 for i in S)
        w = [H*v[i]*v[i]/threshold[i] if i in S else zero for i in range(n)]
        over = [i for i in S if above(Y[i], threshold[i])]
        assert len(over) == (2 if prime == 97 else 0)
        over_mass = sum((v[i]*v[i] for i in over), zero)

        ell = b-a
        activation = [[(row[0]*row[0]+4).sqrt(), *map(abs, row[1:])] for row in x]
        means = [sum(row, zero)/(2*arb(n).sqrt()) for row in activation]
        lag = [add(x[s+ell], x[s], -one) for s in range(a+1)]
        mean_gaps = [abs(means[s+ell]-means[s]) for s in range(a)]
        for s in range(a):
            difference = add(activation[s+ell], activation[s], -one)
            velocity = add(lag[s+1], lag[s], -one)
            transformed = K(difference)
            drop = dot(lag[s], lag[s])-dot(lag[s+1], lag[s+1])
            check_zero(drop-dot(velocity, velocity)-(dot(lag[s], lag[s])-dot(transformed, transformed))/2)
            assert (drop-2*mean_gaps[s]*mean_gaps[s]).lower() >= -tol

        full_bounds = []
        for L in (1, 2):
            start = min(range(a-L, a), key=lambda s: mean_gaps[s].upper())
            assert (dot(lag[a-L], lag[a-L])-dot(lag[a], lag[a])
                    -2*L*mean_gaps[start]*mean_gaps[start]).lower() >= -tol
            reference = mul(mask, add(A[start+ell], A[start], -one))
            physical = mul(mask, U)
            error = add(physical, reference, -one)
            assert (arb(n).sqrt()*(means[start+ell]+means[start])-first_norm(reference)).lower() > 0
            for i in S:
                check_zero(threshold[i]*w[i]-H*v[i]*v[i])
            for count in range(1, len(S)+1):
                for subset in combinations(S, count):
                    probe = [w[i] if i in subset else zero for i in range(n)]
                    kf = K(probe)
                    original = dot(probe, Y)
                    reference_work = -dot(kf, reference)
                    correction = -dot(kf, error)
                    check_zero(original-reference_work-correction)
                    first_term = norm(probe)*norm(error)
                    second_term = (first_norm(reference)*norm(reference)).sqrt()*fourth_norm(kf)
                    assert (first_term-abs(correction)).lower() >= -tol
                    assert (second_term-abs(reference_work)).lower() >= -tol
                    assert (first_term+second_term-abs(original)).lower() >= -tol
                    if set(subset) == set(S):
                        full_bounds.append((first_term+second_term)/H)
        print("p", prime, "over-threshold squared mass", over_mass.str(15),
              "price-weighted first norm", first_norm(w).str(15),
              "normalized bounds at L=1,2", *(value.str(15) for value in full_bounds))


if __name__ == "__main__":
    main()
