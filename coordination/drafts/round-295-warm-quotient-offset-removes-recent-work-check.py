"""Replay the all-recent offset on the genuine enlarged p=181 warm bank."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tol = arb(0), arb(1), arb("1e-50")
    prior = run_path("coordination/drafts/round-295-warm-quotient-mean-damping-check.py")
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    names = ("n", "m", "class_size", "z", "marked", "floor", "eigenvalue", "injections", "masses",
             "recent", "t0", "slopes", "signed_readout", "check")
    with redirect_stdout(StringIO()):
        fixture = observe(prior["main"], names)
    n, m, class_size, z, mark, f, eigenvalue, tests, masses, recent, t0, slopes, readout, check = (
        fixture[name] for name in names
    )
    assert (n, m, class_size, eigenvalue) == (90, 18, 45, -1)

    def evaluate(use_offset):
        raw, trimmed, prefix, caps, regular, marked = (zero,)*6
        probes_loss, slope_bound, offset_energy, height_energy = (zero,)*4
        response = tests[m]
        active_times = []
        for s in reversed(range(m)):
            values = recent[s] if use_offset else (zero, zero)
            if any(value != 0 for value in values):
                offset = 2*max(values, key=lambda value: value.lower())
                active_times.append(s)
            else:
                offset = zero
            offset_energy += n*offset**2
            height_energy += class_size*sum((value**2 for value in values), zero)
            group = []
            targets = []
            for c in range(2):
                t = t0[s][c]+2*values[c]-offset
                targets.append(t+2*(masses[s][0][c]/class_size-values[c]))
                mean = z[s][c]
                if offset != 0:
                    assert (abs(mean)-t).lower() > 0
                    slope = mean*t/(mean**2).max(t**2)
                else:
                    slope = slopes[s][c]
                group.append(slope)
                r = t-slope*mean
                loss = one-slope**2
                slack = (t**2-mean**2).max(zero)
                check(r**2-loss*slack)
                assert ((2*f.sqrt()+offset)**2-slack).lower() > -tol
                q = eigenvalue*(1-2*c)*response/n
                probes_loss += class_size*loss*q*q
                slope_bound += class_size*(2*f.sqrt()+offset)**2
                raw += q*(masses[s][0][c]-class_size*values[c])
                regular += class_size*q*r/2
                if c == 0:
                    marked += q*mark[s]/2
                if s >= 2:
                    trimmed += q*(masses[s][1][c]-class_size*values[c])
                    caps += q*(masses[s][0][c]-masses[s][1][c])
                else:
                    prefix += q*masses[s][0][c]

            centered_force = targets[0]-targets[1]
            original_force = t0[s][0]-t0[s][1]+2*(masses[s][0][0]-masses[s][0][1])/class_size
            check(centered_force-original_force)
            check(z[s+1][0]-(z[s][0]+eigenvalue*(centered_force+mark[s]/class_size)/2)/2)
            response = tests[s]+(one+eigenvalue*sum(group, zero)/2)*response/2

        check(readout-raw-regular-marked)
        check(raw-trimmed-prefix-caps)
        assert (8*height_energy-offset_energy).lower() > -tol
        assert abs(regular).upper() < (probes_loss*slope_bound).sqrt().lower()/2
        return trimmed, prefix, caps, regular, marked, offset_energy, active_times

    old, offset = evaluate(False), evaluate(True)
    assert len(offset[-1]) == 1 and offset[-2].lower() > 0
    check(sum(old[:5], zero)-sum(offset[:5], zero))
    print("active offset steps", offset[-1], "squared offset cost", offset[-2].str(15))
    print("original trimmed and new persistent signed work", old[0].str(15), offset[0].str(15))
    print("new floor and direct mark", offset[3].str(15), offset[4].str(15))
    print("same gathered warm readout", readout.str(15))


if __name__ == "__main__":
    main()
