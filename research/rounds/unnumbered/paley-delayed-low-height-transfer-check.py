"""Check the early mass cap and the two height cuts on the credited orbit."""

import argparse
import json
from math import isqrt, sqrt
from pathlib import Path
import runpy

import numpy as np


HERE = Path(__file__).resolve().parent
PERSISTENCE = runpy.run_path(str(HERE / "paley-delayed-persistent-endpoint-split-check.py"))
ORBIT = PERSISTENCE["ORBIT"]
trace, dot, sq, total = (PERSISTENCE[name] for name in ("trace", "dot", "sq", "total"))
square_field_sign = PERSISTENCE["square_field_sign"]


def replay(n, sign, args):
    scale = round(n ** (1/3))
    scale += scale**3 < n
    a, b = isqrt(scale), 4*scale
    width = args.block or int(scale**(7/16))
    average_width = max(1, int(args.early_span*sqrt(scale)))
    q = (b-a)/sqrt(n)
    apply_k = ORBIT["kernel"](n, sign)
    floor, start, _, _, end, early, late, summary, _, _ = trace(
        n, sign, scale, a, b, max(width, average_width), apply_k,
    )
    early_average = np.mean([row[2] for row in early[:average_width]], axis=0)
    averaged_velocity = np.mean([row[3] for row in early[:average_width]], axis=0)
    early_mass = total(early_average)/sqrt(n)
    mass_bound = total(floor)+sq(start)/(2*average_width)
    assert early_mass**2 <= mass_bound+1e-12

    def jp(row):
        return total(row)/n

    def pplus(row):
        return (row-jp(row)+apply_k(row))/2

    average_projection_residual = sqrt(sq(pplus(early_average)-pplus(averaged_velocity)))
    assert average_projection_residual < 1e-10

    early, late = early[:width], late[-width:]
    early_lower = np.minimum.reduce([row[2] for row in early])
    early_upper = np.maximum.reduce([row[2] for row in early])
    late_lower = np.minimum.reduce([row[2] for row in late])
    late_upper = np.maximum.reduce([row[2] for row in late])
    maximum_activation = np.maximum(early_upper, late_upper)
    gain = np.maximum(late_lower-early_upper, 0)
    decline = np.maximum(early_lower-late_upper, 0)
    decline_min = np.minimum(decline, early_average)
    averaging_error = sqrt(sq(decline-decline_min))
    assert averaging_error <= sqrt(sq(early[0][2]-early_average))+1e-12
    credit = summary[0]
    mean_credit = credit/(b-a-1)
    credit_cut = args.credit_cap*scale**(-3/4)
    high_credit = mean_credit > credit_cut
    high_credit[0] = False
    early_overlap = dot(mean_credit, early_average)-mean_credit[0]*early_average[0]
    assert total(decline_min*high_credit) <= early_overlap/credit_cut+1e-10
    lower_source = max(args.source_floor/scale, np.nextafter(sqrt(floor[-1]), np.inf))

    def cut_source(row):
        retained = np.where((row >= lower_source) & ~high_credit, row, 0)
        retained[0] = 0
        assert np.all(retained <= row)
        return retained

    gain_keep = cut_source(gain)
    decline_keep = cut_source(decline_min)
    terminal_keep = cut_source(late_lower)
    assert total(decline_keep) <= sqrt(n)*early_mass+1e-12
    early_error = np.maximum.reduce([abs(row[0]-start) for row in early])
    late_error = np.maximum.reduce([abs(row[0]+row[3]-end) for row in late])
    late_speed = np.maximum.reduce([abs(row[3]) for row in late])
    error = early_error+late_error+late_speed+2*np.sqrt(floor)
    tail = np.maximum(np.maximum(-end, 0)-abs(start)-credit-args.eta*q, 0)
    tail[0] = 0
    reports = []
    for level in args.levels:
        receiver = np.where((tail > level*q) & (gain_keep > 0), np.maximum(tail-error, 0), 0)
        alpha = total(receiver)/scale
        report = dict(level=level, alpha=alpha, tail_at_level=sq(tail*(tail > level*q)),
                      persistent_receiver=sq(receiver))
        reports.append(report)
        if alpha == 0:
            continue
        assert np.all(receiver <= gain_keep+1e-12)
        y = apply_k(receiver)
        y_fourth = sqrt(sqrt(sq(y*y)))
        small = args.output_floor/scale
        debit = receiver+credit+np.maximum(start, 0)+args.eta*q
        for row in late:
            drift = row[2]-early[0][2]
            assert np.all(drift[receiver > 0] >= debit[receiver > 0]-1e-12)
            terminal_direct = dot(receiver, row[2]-jp(row[2])-2*pplus(row[2]))
            assert abs(terminal_direct+dot(y, row[2])) < 1e-10

        raw_growth = dot(-y, gain_keep)
        raw_decline = dot(y, decline_keep)
        bands = []
        for factor in args.band_factors:
            cap = factor*alpha**2*q
            high_state = maximum_activation > cap
            high_output = abs(y) > cap
            low_output = abs(y) < small
            high_occupation = credit > args.relative_credit*sqrt(scale)*maximum_activation
            band = ~high_state & ~high_output & ~low_output & ~high_occupation
            assert np.all(credit[band] <= args.relative_credit*sqrt(scale)*cap+1e-12)

            def comparable(row):
                return (row >= args.comparability*abs(y)) & (abs(y) >= args.comparability*maximum_activation)

            for row in (gain_keep, decline_keep, terminal_keep):
                norm = sqrt(sq(row))
                mass_cap = norm*sqrt(sq(maximum_activation))/cap
                assert total(row*high_state) <= mass_cap+1e-10
                state_bound = y_fourth*sqrt(mass_cap*norm)
                output_bound = norm*y_fourth**2/cap
                low_bound = small*total(row)
                assert dot(abs(y), row*high_state) <= state_bound+1e-10
                assert dot(abs(y), row*high_output) <= output_bound+1e-10
                assert dot(abs(y), row*low_output) <= low_bound+1e-10
                charge_bound = dot(credit, row)/(args.relative_credit*sqrt(scale))
                assert sq(row*high_occupation) <= charge_bound+1e-10
                shape_loss = args.comparability*(sq(y)+sqrt(sq(maximum_activation))*norm)
                assert dot(abs(y), row*~comparable(row)) <= shape_loss+1e-10

            positive = band & (y > 0) & (decline_keep > 0) & comparable(decline_keep)
            negative_growth = band & (y < 0) & (gain_keep > 0) & comparable(gain_keep)
            negative_terminal = band & (y < 0) & (terminal_keep > 0) & comparable(terminal_keep)
            minimum_drift = args.comparability**2*maximum_activation
            assert np.all((early_lower-late_upper)[positive] >= minimum_drift[positive]-1e-12)
            assert np.all((late_lower-early_upper)[negative_growth] >= minimum_drift[negative_growth]-1e-12)
            for mask, row in ((positive, decline_keep), (negative_growth, gain_keep),
                              (negative_terminal, terminal_keep)):
                assert dot(abs(y), row*mask) <= cap**2*total(mask.astype(float))+1e-10
            bands.append(dict(
                factor=factor, height=cap,
                signed=dot(y*band, decline_keep*comparable(decline_keep) - gain_keep*comparable(gain_keep)),
                positive_decline=dot(y, decline_keep*positive),
                negative_growth=dot(-y, gain_keep*negative_growth),
                negative_terminal=dot(-y, terminal_keep*negative_terminal),
                positive_decline_sites=int(total(positive.astype(float))),
                negative_terminal_sites=int(total(negative_terminal.astype(float))),
            ))
        report.update(raw_growth=raw_growth, raw_decline=raw_decline, bands=bands)
    return dict(
        T=scale, block_width=width, average_width=average_width,
        cut_credit_sites=int(total(high_credit.astype(float))),
        early_mass=early_mass, average_projection_residual=average_projection_residual,
        decline_average_error=averaging_error, reports=reports,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--primes", type=int, nargs="*", default=[])
    parser.add_argument("--square-roots", type=int, nargs="*", default=[])
    parser.add_argument("--eta", type=float, default=0.001)
    parser.add_argument("--early-span", type=float, default=0.75)
    parser.add_argument("--credit-cap", type=float, default=1.0)
    parser.add_argument("--source-floor", type=float, default=0.001)
    parser.add_argument("--output-floor", type=float, default=0.001)
    parser.add_argument("--relative-credit", type=float, default=4.0)
    parser.add_argument("--comparability", type=float, default=0.01)
    parser.add_argument("--block", type=int)
    parser.add_argument("--levels", type=float, nargs="+", default=[0, 0.02, 0.2])
    parser.add_argument("--band-factors", type=float, nargs="+", default=[4, 16, 64])
    args = parser.parse_args()
    if not args.primes and not args.square_roots:
        parser.error("supply at least one prime or square root")
    if not 0 < args.early_span <= 1 or (args.block is not None and args.block <= 0):
        parser.error("use an early span in (0, 1] and a positive block width")
    if min(args.eta, args.credit_cap, args.source_floor, args.output_floor, *args.band_factors) <= 0:
        parser.error("use positive cap and floor factors")
    if args.relative_credit <= 0 or not 0 < args.comparability <= 1:
        parser.error("use a positive relative credit and comparability in (0, 1]")
    if min(args.levels) < 0:
        parser.error("use nonnegative receiver levels")
    for p in args.primes:
        n, sign = ORBIT["field"](p)
        print(json.dumps(dict(order=p, **replay(n, sign, args))), flush=True)
    for root in args.square_roots:
        sign = square_field_sign(root)
        n = len(sign)
        for orientation in (1, -1):
            print(json.dumps(dict(order=root**2, orientation=orientation,
                                  **replay(n, orientation*sign[:n//2+1], args))), flush=True)


if __name__ == "__main__":
    main()
