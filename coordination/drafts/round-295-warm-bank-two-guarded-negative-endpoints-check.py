"""Replay the geometric warm bank and both guarded endpoints on p=181."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    with redirect_stdout(StringIO()):
        fixture = run_path("coordination/drafts/round-294-audit-forward-quotient.py")
    n, a, m, y, floor, tests, eigenvalue, check = (fixture[name] for name in
        ("n", "a", "m", "y", "floor", "ct", "sgn", "zero"))
    assert (n, a, m, eigenvalue) == (90, 2, 18, -1)
    assert all(tests[j] == zero for j in range(a+1, m))

    def parity(row):
        return (sum(row[::2], zero)-sum(row[1::2], zero))/n

    bulk = [[(value**2+4*floor).sqrt() for value in row] for row in y]
    mark = [(row[0]**2+4).sqrt()-bulk[s][0] for s, row in enumerate(y)]
    height = [[abs(value) for value in row] for row in y]
    z = [parity(row) for row in y]
    readout = sum((tests[j]*z[j] for j in range(m+1)), zero)
    work, floor_work, mark_work = (zero,)*3
    response = tests[m]
    for s in reversed(range(m)):
        check(response-sum((tests[j]/2**(j-s-1) for j in range(s+1, m+1)), zero))
        force = parity(bulk[s])+mark[s]/n
        check(z[s+1]-(z[s]+eigenvalue*force)/2)
        work += response*eigenvalue*parity(height[s])/2
        floor_work += response*eigenvalue*(parity(bulk[s])-parity(height[s]))/2
        mark_work += response*eigenvalue*mark[s]/(2*n)
        response = tests[s]+response/2
    check(readout-work-floor_work-mark_work)

    tau = arb("0.006")
    frozen, endpoint_drift, initial_loss = (zero,)*3
    pruned, positive_term, guard_debit = (zero,)*3
    rows = []
    for endpoint, positions, span in ((a-1, range(1, a+1), 0), (m-1, (m,), 2)):
        anchor = height[endpoint]
        weight = sum((tests[j] for j in positions), zero)*eigenvalue
        frozen += weight*parity(anchor)
        for j in positions:
            initial_loss += eigenvalue*tests[j]*parity(anchor)/2**j
            for s in range(j):
                endpoint_drift += eigenvalue*tests[j]*(parity(height[s])-parity(anchor))/2**(j-s)

        positive = [value.max(zero) for value in y[endpoint]]
        negative = [(-value).max(zero) for value in y[endpoint]]
        activation = [(v+f)/2 for v, f in zip(y[endpoint], bulk[endpoint], strict=True)]
        check(parity(activation)+mark[endpoint]/(2*n)+z[endpoint+1]-z[endpoint])
        positive_term += weight*parity(positive)
        retained = []
        for i, value in enumerate(negative):
            if value.lower() > tau and all(y[t][i] < 0 for t in range(endpoint-span, endpoint+span+1)):
                retained.append(value)
            else:
                assert value.upper() < tau or any(y[t][i] > 0 for t in range(endpoint-span, endpoint+span+1))
                retained.append(zero)
        removed = [x-y for x, y in zip(negative, retained, strict=True)]
        pruned += weight*parity(retained)
        guard_debit += weight*parity(removed)
        rows.append(sum(value != 0 for value in retained))
    check(work-frozen-endpoint_drift+initial_loss)
    check(frozen-pruned-positive_term-guard_debit)
    check(readout-pruned-positive_term-guard_debit-endpoint_drift+initial_loss-floor_work-mark_work)

    lag = 18
    means = [(sum(row, zero)+mark[s])/(2*arb(n).sqrt()) for s, row in enumerate(bulk)]
    lag_energies = [sum(((y[s+lag][i]-y[s][i])**2 for i in range(n)), zero) for s in range(3)]
    for s in range(2):
        drop = lag_energies[s]-lag_energies[s+1]
        assert (drop-2*(means[s+lag]-means[s])**2).lower() > -tol
    print("gathered readout", readout.str(15), "geometric absolute-height work", work.str(15))
    print("guarded negative counts", rows, "signed endpoint work", pruned.str(15),
          "positive terms", positive_term.str(15))


if __name__ == "__main__":
    main()
