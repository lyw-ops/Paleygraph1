"""Check physical-row subtraction and Gram annular filtering on p=181."""

from contextlib import redirect_stdout
from inspect import getsourcelines
from io import StringIO
from runpy import run_path
import sys

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    tolerance = arb("1e-50")
    prior = run_path("coordination/drafts/round-295-joint-cold-sign-gram-correction-cut-check.py")
    replay = prior["main"]
    lines, start = getsourcelines(replay)
    capture_line, = [start + i for i, line in enumerate(lines)
                     if line.strip() == "positive(pivot-certificate)"]
    fields = ("sigma", "gram", "identity", "pivot", "WU", "row_shift", "Bt", "rows", "E",
              "x", "velocity", "z", "test", "dot", "same", "check_zero")
    records = {}

    def capture(frame, event, arg):
        if event == "line" and frame.f_lineno == capture_line:
            loc = frame.f_locals
            records[loc["j"]] = tuple(loc[key] for key in fields)
        return capture

    code = replay.__code__

    def trace(frame, event, arg):
        if event == "call" and frame.f_code is code:
            return capture

    # The imported replay also temporarily installs a trace function. Preserve
    # this local callback when that nested trace is restored.
    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        with redirect_stdout(StringIO()):
            replay()
    finally:
        sys.settrace(previous_trace)

    assert sorted(records) == [0, 1, 2, 18]
    G, ell, kappa = arb(7).log(), one/1024, one/4
    pair_identity = arb_mat([[1, 0], [0, 1]])

    def positive_two(matrix):
        return matrix[0, 0].lower() > 0 and matrix.det().lower() > 0

    full_total = final_total = gram_tail_total = physical_tail_total = zero
    for j in (1, 2, 18):
        sigma, gram, identity, pivot, WU, row_shift, Bt, rows, E, x, vel, z, test, dot, same, check_zero = records[j]
        state_sq, speed_sq = dot(x, x), dot(vel, vel)
        has_two_rows = positive_two(rows.transpose()*rows - (state_sq/(G*G))*pair_identity)
        selected = rows if has_two_rows else x
        selected_t = selected.transpose()
        cross = selected_t*E
        metric = selected_t*row_shift*selected
        moment_solve = metric.solve(cross)
        velocity_rows = Bt*selected
        deficit = pivot - sigma*sigma*cross.transpose()*moment_solve
        assert positive_two(deficit)
        velocity_bound = (2*(G if has_two_rows else one)/sigma)**2 * speed_sq/state_sq
        velocity_gap = velocity_bound*metric - velocity_rows.transpose()*velocity_rows
        if has_two_rows:
            assert positive_two(velocity_gap)
        else:
            assert velocity_gap[0, 0].lower() > -tolerance

        row_solution = row_shift.solve(E)
        same(Bt*row_solution, -WU)
        adjusted = WU+velocity_rows*moment_solve
        same(-adjusted, Bt*(row_solution-selected*moment_solve))
        low_tail = (gram+ell*identity).solve(ell*WU)
        assert positive_two(ell/(4*sigma**4)*pair_identity-low_tail.transpose()*low_tail)

        def annulus(columns):
            low_pass = (gram+kappa*identity).solve(kappa*columns)
            return low_pass - (gram+ell*identity).solve(ell*low_pass)

        def pairing(left, right):
            return sigma*sigma*dot(left.transpose()*test, pivot.solve(right.transpose()*z))

        kept_gram = annulus(WU)
        kept_velocity = annulus(velocity_rows*moment_solve)
        final_columns = annulus(adjusted)
        full = pairing(WU, WU)
        final = pairing(final_columns, final_columns)
        gram_tail = pairing(WU-kept_gram, WU) + pairing(kept_gram, WU-kept_gram)
        physical_tail = -pairing(kept_velocity, kept_gram) - pairing(final_columns, kept_velocity)
        check_zero(full-final-gram_tail-physical_tail)
        full_total += full
        final_total += final
        gram_tail_total += gram_tail
        physical_tail_total += physical_tail
        print("injection", j, "physical columns", selected.ncols(), "signed physical tail", physical_tail.str(12))
        if j == 18:
            x_metric = dot(x, row_shift*x)
            x_solve = x.transpose()*E/x_metric
            x_velocity = Bt*x
            assert (4*speed_sq*x_metric - sigma*sigma*state_sq*dot(x_velocity, x_velocity)).lower() > -tolerance
            assert positive_two(pivot-sigma*sigma*E.transpose()*x*x_solve)
            single_columns = annulus(WU+x_velocity*x_solve)
            same(-(WU+x_velocity*x_solve), Bt*(row_solution-x*x_solve))
            print("late single-column work", pairing(single_columns, single_columns).str(13))

    for name, value in (("original correction", full_total), ("annular row-subtracted correction", final_total),
                        ("signed Gram tail", gram_tail_total), ("signed physical tail", physical_tail_total)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
