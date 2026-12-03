"""Check the physical row certificate and filtered correction on p=181."""

from contextlib import redirect_stdout
from inspect import getsourcelines
from io import StringIO
from runpy import run_path
import sys

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-sign-grams-check.py")
    replay = prior["main"]
    lines, start = getsourcelines(replay)
    capture_line, = [start + i + 1 for i, line in enumerate(lines)
                     if line.strip() == "correction_matrix = arb_mat([[1, 0], [0, 1]])-ut*solved_columns"]
    fields = ("n", "P", "K", "D", "identity", "sigma", "gram_four", "U", "constant", "normalized_q",
              "correction_matrix", "solved_columns", "z", "test", "dot", "same", "check_zero")
    records = {}

    def capture(frame, event, arg):
        if event == "line" and frame.f_lineno == capture_line:
            loc = frame.f_locals
            records[loc["j"]] = tuple(loc[key] for key in fields)
        return capture

    def trace(frame, event, arg):
        if event == "call" and frame.f_code is replay.__code__:
            return capture

    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        with redirect_stdout(StringIO()):
            replay()
    finally:
        sys.settrace(previous_trace)

    fixture = run_path("coordination/drafts/round-294-joint-positive-cold-support-check.py")
    observer = run_path("research/paley-281-signed-even-bottom-overlap-check.py")
    with redirect_stdout(StringIO()):
        cold = observer["returned_fields"](fixture["main"], ("cold",))["cold"]
    assert sorted(records) == [0, 1, 2, 18]
    kappa = one/4
    pair_identity = arb_mat([[1, 0], [0, 1]])

    def positive(matrix):
        assert matrix[0, 0].lower() > 0 and matrix.det().lower() > 0

    def smallest(matrix):
        diff = matrix[0, 0]-matrix[1, 1]
        off = matrix[0, 1]
        return (matrix[0, 0]+matrix[1, 1] - (diff*diff+4*off*off).sqrt())/2

    full_total = filtered_total = removed_total = zero
    for j, values in sorted(records.items()):
        n, P, K, D, identity, sigma, gram, U, constant, q, pivot, WU, z, test, dot, same, check_zero = values
        B = K-D*P
        Bt = B.transpose()
        E = arb_mat([[constant[i, 0], q[i, 0]] for i in range(n)])
        same(Bt*B, gram)
        same(Bt*E, -U)
        row_shift = B*Bt+sigma*sigma*identity
        same(pivot, sigma*sigma*E.transpose()*row_shift.solve(E))
        x = arb_mat([[value] for value in cold[j]])
        velocity = arb_mat([[value] for value in cold[j+1]])-x
        phi = [abs(value) for value in cold[j]]
        phi[0] = (cold[j][0]*cold[j][0]+4).sqrt()
        rows = arb_mat([[(value-x[i, 0])/2, (value+x[i, 0])/2] for i, value in enumerate(phi)])
        height_gram = rows.transpose()*rows
        check_zero(height_gram[0, 0]+height_gram[1, 1]-dot(x, x)-2)
        plus_velocity, minus_velocity = (P+K)*velocity, (P-K)*velocity
        same(Bt*rows, arb_mat([[plus_velocity[i, 0], minus_velocity[i, 0]] for i in range(n)]))
        moments = rows.transpose()*E
        check_zero(moments[0, 0]-moments[1, 0])
        check_zero(moments[1, 1]-moments[0, 1]-dot(q, x))
        certificate = (sigma*sigma/(4*dot(velocity, velocity)+sigma*sigma*(dot(x, x)+2))
                       * (moments.transpose()*moments))
        positive(pivot-certificate)

        filtered_WU = (gram+kappa*identity).solve(kappa*WU)
        tail = WU-filtered_WU
        positive(pair_identity/(4*kappa) - tail.transpose()*tail)
        full = sigma*sigma*dot(WU.transpose()*test, pivot.solve(WU.transpose()*z))
        filtered = sigma*sigma*dot(filtered_WU.transpose()*test, pivot.solve(filtered_WU.transpose()*z))
        removed = sigma*sigma*(dot(tail.transpose()*test, pivot.solve(WU.transpose()*z))
                               + dot(filtered_WU.transpose()*test, pivot.solve(tail.transpose()*z)))
        check_zero(full-filtered-removed)
        full_total += full
        filtered_total += filtered
        removed_total += removed
        if j > 0:
            assert smallest(certificate).lower() > 0
            print("injection", j, "pivot min", smallest(pivot).str(10),
                  "certified lower bound", smallest(certificate).str(10))

    for name, value in (("full rank-two work", full_total), ("filtered rank-two work", filtered_total),
                        ("signed tail", removed_total)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
