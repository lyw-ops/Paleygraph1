"""Replay the clipped mean and signed energy boundary on the true p=181 orbit."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    base = run_path("coordination/drafts/round-296-full-marked-mixed-boundary-loss-check.py")
    names = ("case", "u", "w", "shortage", "add", "dot", "equal", "advance")
    with redirect_stdout(StringIO()):
        data = observe(base["main"], names)
    case, initial, late, shortage, add, dot, equal, advance = (data[name] for name in names)
    n, a, b, m, x, K, slopes, F = (case[key] for key in ("n", "a", "b", "m", "x", "K", "slopes", "F"))
    original = case["s"]
    T, G, receiver = original["T"], original["G"], set(original["S"])
    root_n = arb(n).sqrt()

    def square(row):
        return dot(row, row)

    potentials = [[(row[0]*row[0]+4).sqrt(), *(abs(value) for value in row[1:])] for row in x]
    mu = [sum(row, zero)/(2*root_n) for row in potentials]
    energies = [square(row) for row in x]
    kinetic = [square(add(x[s+1], x[s], -one)) for s in range(b)]
    bound_mu = max(value.upper() for value in mu)
    marked = [K(row)[0] for row in x]
    for s in range(b):
        equal(marked[s+1]-(marked[s]+potentials[s][0])/2+mu[s]/root_n)
        lower = 2*(1-bound_mu/root_n)*(1-one/2**(s+1))
        assert (lower-marked[s+1]).upper() < tolerance
    min_mu = min(value.lower() for value in mu[a:m])
    assert min_mu > zero

    probe = [value-sum(initial, zero)/n for value in initial]
    mean_coefficients, spatial_coefficients = {}, {}
    loss = zero
    for s in range(a, m):
        next_probe = advance(probe, s)
        K_probe = K(probe)
        sectors = [[value/2 for value in add(probe, K_probe, sign)] for sign in (one, -one)]
        spatial = [sum(((slopes[s][i]-sign)*row[i]/root_n
                        for sign, row in zip((one, -one), sectors, strict=True)), zero) for i in range(n)]
        local_loss = sum(((1-sign*slopes[s][i])*row[i]*row[i]
                          for sign, row in zip((one, -one), sectors, strict=True) for i in range(n)), zero)
        equal(local_loss-square(probe)+square(next_probe)-square(add(next_probe, probe, -one)))
        mean_coefficients[s] = dot(slopes[s], probe)/root_n
        spatial_coefficients[s] = spatial
        equal(mean_coefficients[s]-sum(spatial, zero))
        loss += local_loss
        probe = next_probe
    terminal_probe = add(late, probe)
    terminal = dot(F[m], terminal_probe)-shortage
    original_mean = sum((mu[s]*mean_coefficients[s] for s in range(a, m)), zero)

    for width in (2, 3, 5):
        coefficients, block_means = [], []
        block_count_square = squared_kinetic_change = zero
        before_cut = after_cut = all_shallow = signed_covariance = zero
        omitted_sites = 0
        for left in range(a, m, width):
            right = min(left+width, m)
            length = right-left
            energy_change = energies[right]-energies[left]
            eta = (1-energy_change/(2*length)).sqrt()
            mean_square = sum((mu[s]*mu[s] for s in range(left, right)), zero)/length
            rms = mean_square.sqrt()
            average = sum(mu[left:right], zero)/length
            mean_variance = sum(((mu[s]-average)*(mu[s]-average) for s in range(left, right)), zero)
            rms_variance = sum(((mu[s]-rms)*(mu[s]-rms) for s in range(left, right)), zero)
            assert (rms_variance-2*mean_variance).upper() < tolerance
            equal(eta*eta-mean_square-sum(kinetic[left:right], zero)/(2*length))
            squared_kinetic_change += length*(eta-rms)*(eta-rms)

            shallow = zero
            for s in range(left, right):
                omit = receiver | {0} | {i for i in range(n) if
                                         abs(x[b][i]) >= G/T or abs(x[s][i]) >= G*eta/T}
                kept = sum((spatial_coefficients[s][i] for i in range(n) if i not in omit), zero)
                shallow += kept
                block_count_square += 2*eta*eta*len(omit)/n
                omitted_sites += len(omit)
                before_cut += eta*mean_coefficients[s]
            coeff = shallow/(2*length*(1+eta))
            equal(eta*shallow-shallow+coeff*energy_change)
            coefficients.append(coeff)
            block_means.append(left)
            all_shallow += shallow
            after_cut += eta*shallow
            signed_covariance += coeff*energy_change

        kinetic_budget = sum((value*value for value in kinetic[a:m]), zero)/(16*min_mu*min_mu)
        assert (squared_kinetic_change-kinetic_budget).upper() < tolerance
        removed = before_cut-after_cut
        assert (removed*removed-block_count_square*loss).upper() < tolerance
        endpoint = terminal-energies[m]*coefficients[-1]+energies[a]*coefficients[0]
        interior = sum((energies[t]*(coefficients[i]-coefficients[i-1])
                        for i, t in enumerate(block_means[1:], start=1)), zero)
        equal(terminal+after_cut-endpoint-interior-all_shallow)
        equal(after_cut-all_shallow+signed_covariance)
        print("width", width, "removed site-times", omitted_sites,
              "mean approximation", before_cut.str(15), "shallow energy form", after_cut.str(15))
        print("shallow constant readout", all_shallow.str(15),
              "signed energy correction", (-signed_covariance).str(15),
              "terminal energy adjustment", (-energies[m]*coefficients[-1]).str(15))
    print("original centered mean", original_mean.str(15), "minimum physical mean", min_mu.str(15))


if __name__ == "__main__":
    main()
