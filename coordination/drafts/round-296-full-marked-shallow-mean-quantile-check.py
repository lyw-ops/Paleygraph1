"""Replay the cumulative shallow mean and spatial quantile test at p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    base = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    names = ("case", "u", "w", "shortage", "add", "dot", "mul", "equal", "advance")
    with redirect_stdout(StringIO()):
        data = observe(base["main"], names)
    case, initial, late, shortage, add, dot, mul, equal, advance = (data[name] for name in names)
    n, a, b, m, x, K, slopes, F = (case[key] for key in ("n", "a", "b", "m", "x", "K", "slopes", "F"))
    state = case["s"]
    T, G, receiver = state["T"], state["G"], set(state["S"])
    root_n = arb(n).sqrt()

    def square(row):
        return dot(row, row)

    def spatial_absolute(row):
        return sum(map(abs, row), zero)/root_n

    energies = [square(row) for row in x]
    mu = [((row[0]*row[0]+4).sqrt()+sum(map(abs, row[1:]), zero))/(2*root_n) for row in x]
    delta = [add(x[s+1], x[s], -one) for s in range(b)]
    kinetic = [square(row) for row in delta]
    gaps = [zero]+[sum(((mu[s+j]-mu[s])*(mu[s+j]-mu[s]) for s in range(a, m)), zero)
                   for j in range(1, a+1)]
    B_T = sum(gaps, zero)/a
    h = max(j for j in range((a+1)//2, a+1) if (gaps[j]-2*B_T).upper() < tolerance)
    assert (gaps[h]-2*B_T).upper() < tolerance
    eta = {s: (1-(energies[s+h]-energies[s])/(2*h)).sqrt() for s in range(a, m)}
    min_mu = min(value.lower() for value in mu[a:m+h])
    assert min_mu > zero
    rms_error = kinetic_error = summed_variation = zero
    for s in range(a, m):
        rms = (sum((value*value for value in mu[s:s+h]), zero)/h).sqrt()
        equal(eta[s]*eta[s]-rms*rms-sum(kinetic[s:s+h], zero)/(2*h))
        rms_error += (rms-mu[s])*(rms-mu[s])
        kinetic_error += (eta[s]-rms)*(eta[s]-rms)
        if s+1 < m:
            equal(eta[s+1]*eta[s+1]-eta[s]*eta[s]
                  -(mu[s+h]*mu[s+h]-mu[s]*mu[s])/h-(kinetic[s+h]-kinetic[s])/(2*h))
            summed_variation += abs(eta[s+1]-eta[s])
    assert (rms_error-sum(gaps[:h], zero)/h).upper() < tolerance
    assert (kinetic_error-sum((value*value for value in kinetic[a:m+h-1]), zero)
            /(16*min_mu*min_mu)).upper() < tolerance
    variation_budget = sum(((mu[s+h]+mu[s])*(mu[s+h]+mu[s]) for s in range(a, m-1)), zero)
    variation_budget = ((gaps[h]*variation_budget).sqrt()
                        +sum((abs(kinetic[s+h]-kinetic[s]) for s in range(a, m-1)), zero)/2)
    assert (summed_variation-variation_budget/(2*h*min_mu)).upper() < tolerance

    probe = {a: [value-sum(initial, zero)/n for value in initial]}
    full, shallow, removed = [zero]*n, [zero]*n, [zero]*n
    M_eta = M_true = velocity_work = sector_loss = row_budget = zero
    omitted_sites = 0
    for s in range(a, m):
        u = probe[s]
        probe[s+1] = advance(u, s)
        du = add(probe[s+1], u, -one)
        K_u = K(u)
        r = add(mul(slopes[s], u), K_u, -one)
        mean = dot(slopes[s], u)/root_n
        for value, change in zip(r, K(du), strict=True):
            equal(value-mean/root_n-2*change)
        full = add(full, r, eta[s])
        M_eta += eta[s]*mean
        M_true += mu[s]*mean
        velocity_work += dot(delta[s], du)
        sector_loss += square(u)-square(probe[s+1])+square(du)
        cut = receiver | {0} | {i for i in range(n)
                                if abs(x[b][i]) >= G/T or abs(x[s][i]) >= G*eta[s]/T}
        shallow = add(shallow, [zero if i in cut else r[i] for i in range(n)], eta[s])
        removed = add(removed, [r[i] if i in cut else zero for i in range(n)], eta[s])
        row_budget += 2*eta[s]*eta[s]*len(cut)/n
        omitted_sites += len(cut)

    boundary = add([eta[m-1]*value for value in probe[m]], probe[a], -eta[a])
    for s in range(a+1, m):
        boundary = add(boundary, probe[s], -(eta[s]-eta[s-1]))
    centered = add(full, [M_eta/root_n]*n, -one)
    for value in add(centered, K(boundary), -2):
        equal(value)
    for value in add(add(shallow, removed), full, -one):
        equal(value)
    removed_error = spatial_absolute(removed)
    assert (removed_error*removed_error-row_budget*sector_loss).upper() < tolerance
    deviation = spatial_absolute(add(shallow, [M_true/root_n]*n, -one))
    assert (deviation-removed_error-spatial_absolute(centered)-abs(M_eta-M_true)).upper() < tolerance

    terminal = dot(F[m], add(late, probe[m]))-shortage
    target = terminal+velocity_work+M_true
    scores = [terminal+velocity_work+root_n*value for value in shallow]
    low = sorted(value.lower() for value in scores)[n//2]
    high = sorted(value.upper() for value in scores)[n//2]
    median = arb((low+high)/2, ((high-low)/2).upper())
    discrepancy = max(abs(low-target).upper(), abs(high-target).upper())
    assert (discrepancy-2*deviation).upper() < tolerance
    print("p=181 h", h, "B_T", B_T.str(15), "energy weight variation", summed_variation.str(15),
          "omitted site-times", omitted_sites)
    print("weighted physical mean", M_true.str(15), "shallow mean absolute deviation", deviation.str(15))
    print("median local score", median.str(15), "exact terminal, velocity and mean sum", target.str(15))


if __name__ == "__main__":
    main()
