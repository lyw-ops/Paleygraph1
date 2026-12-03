"""Verify the endpoint sign Grams and signed rank-two corrections on p=181."""

from contextlib import redirect_stdout
from inspect import getsourcelines
from io import StringIO
from runpy import run_path
import sys

from flint import arb, arb_mat, ctx


def main():
    ctx.prec = 1024
    zero, one = arb(0), arb(1)
    prior = run_path("coordination/drafts/round-295-joint-cold-endpoint-spectral-cut-check.py")
    replay = prior["main"]
    lines, start = getsourcelines(replay)
    capture_line, = [start + i + 1 for i, line in enumerate(lines)
                     if line.strip() == "low = gram.solve(sigma*sigma*zj)"]
    keys = ("n", "projection", "kernel_on_projection", "sigma", "operator", "diagonal", "identity",
            "zj", "test", "q", "p", "low", "dot", "same", "check_zero")
    records = {}

    def on_line(frame, event, arg):
        if event == "line" and frame.f_lineno == capture_line:
            loc = frame.f_locals
            records[loc["j"]] = tuple(loc[key] for key in keys)
        return on_line

    def trace(frame, event, arg):
        if event == "call" and frame.f_code is replay.__code__:
            return on_line

    previous_trace = sys.gettrace()
    sys.settrace(trace)
    try:
        with redirect_stdout(StringIO()):
            replay()
    finally:
        sys.settrace(previous_trace)

    assert sorted(records) == [0, 1, 2, 18]
    base_total = rank_total = root_total = low_total = zero
    for j, values in sorted(records.items()):
        n, P, K, sigma, H, D, identity, z, test, q, p, low, dot, same, check_zero = values
        D = arb_mat(D)
        D[0, 0] = -1
        plus, minus = (P+K)/2, (P-K)/2
        positive, negative = (identity+D)/2, (identity-D)/2
        gram_plus, gram_minus = plus*negative*plus, minus*positive*minus
        gram_four = 4*(gram_plus+gram_minus)
        same(gram_plus*gram_minus, arb_mat(n, n))
        normalized_p = p/dot(p, p).sqrt()
        off_p = q-normalized_p*dot(q, normalized_p)
        normalized_q = off_p/dot(off_p, off_p).sqrt()
        constant = arb_mat([[one/arb(n).sqrt()] for _ in range(n)])
        d, mean, marked = (P*D*row for row in (normalized_p, constant, normalized_q))
        U = arb_mat([[mean[i, 0], marked[i, 0]] for i in range(n)])
        dt, ut = d.transpose(), U.transpose()
        exact_gram = H*H+sigma*sigma*identity
        same(gram_four, H*H+U*ut+d*dt)
        assert (one/(n*dot(p, p)) - dot(d, d)).lower() > 0

        gram_shift = gram_four+sigma*sigma*identity
        solved_state = gram_shift.solve(z)
        solved_columns = gram_shift.solve(U)
        correction_matrix = arb_mat([[1, 0], [0, 1]])-ut*solved_columns
        assert correction_matrix[0, 0].lower() > 0 and correction_matrix.det().lower() > 0
        base_state = sigma*sigma*solved_state
        correction_state = sigma*sigma*solved_columns*correction_matrix.solve(ut*solved_state)
        direct_two = (exact_gram+d*dt).solve(sigma*sigma*z)
        same(direct_two, base_state+correction_state)
        same(low-direct_two, exact_gram.solve(d*dot(d, direct_two)))
        same(base_state, ((4*gram_plus+sigma*sigma*identity).solve(sigma*sigma*plus*z)
                          +(4*gram_minus+sigma*sigma*identity).solve(sigma*sigma*minus*z)))

        base_work, rank_work, root_work = (dot(test, state) for state in
                                           (base_state, correction_state, low-direct_two))
        if j == 2:
            assert rank_work.upper() < 0
        if j == 18:
            assert rank_work.lower() > 0
        low_work = dot(test, low)
        check_zero(low_work-base_work-rank_work-root_work)
        base_total += base_work
        rank_total += rank_work
        root_total += root_work
        low_total += low_work
        print("injection", j, "base", base_work.str(11), "rank two", rank_work.str(11),
              "rank one root", root_work.str(11), "pivot determinant", correction_matrix.det().str(11))

    for name, value in (("Gram base", base_total), ("rank-two signed correction", rank_total),
                        ("root signed correction", root_total), ("original low-pass", low_total)):
        print(name, value.str(13))


if __name__ == "__main__":
    main()
