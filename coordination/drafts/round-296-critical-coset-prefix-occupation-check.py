"""Check physical contact and the early critical-period quotient on actual orbits."""

import argparse
from math import isqrt, sqrt
from pathlib import Path
from runpy import run_path

from flint import arb, ctx


def main():
    ctx.prec = 1024
    zero, one, tolerance = arb(0), arb(1), arb("1e-50")
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    case = setup(dict(p=181, T=5, eta="1/200"))
    n, T, a, b, K, dot = (case[key] for key in ("n", "T", "a", "b", "K", "dot"))
    phases = ((case["x"], case["cold"], one),
              (case["z"], case["warm"], one+arb(n-1)/(n*T)))
    receiver = set(case["S"])

    def equal(left, right):
        error = left-right
        assert error.contains(0) and abs(error) < tolerance, error

    def diff(left, right):
        return [x-y for x, y in zip(left, right, strict=True)]

    def sign(value):
        if value > 0:
            return one
        if value < 0:
            return -one
        assert value == zero, value
        return zero

    checked_clocks = checked_shifts = checked_probes = 0
    for order in (5, 6, 9):
        period = n//order

        def project(row):
            means = [sum(row[c::period], zero)/order for c in range(period)]
            return [means[i % period] for i in range(n)]

        prefix = zero
        for floor, (states, plus, weights) in enumerate(phases):
            z = [project(state) for state in states]
            velocity_cost = covariance = zero
            for t in range(b):
                state, activation_p = states[t], plus[t]
                activation_m = diff(activation_p, state)
                projected_p, projected_m = project(activation_p), project(activation_m)
                positive_negative = dot(projected_p, projected_m)
                mu2 = sum(activation_m, zero)**2/n
                delta = diff(states[t+1], state)
                step = diff(z[t+1], z[t])
                change = dot(z[t+1], z[t+1])-dot(z[t], z[t])
                defect_step = diff(delta, step)
                defect_next = diff(states[t+1], z[t+1])
                defect_old = diff(state, z[t])
                equal(2*(positive_negative-mu2), change+dot(step, step))
                equal(2*positive_negative, 2*weights-dot(defect_next, defect_next)
                      +dot(defect_old, defect_old)-dot(defect_step, defect_step))
                for c in range(period):
                    equal(projected_m[c]-(-z[t][c]).max(zero),
                          projected_m[c].min(projected_p[c]))
                checked_clocks += 1

                if t < a:
                    contacts = [sum((activation_m[i]*activation_p[(i-shift) % n]
                                     for i in range(n)), zero) for shift in range(n)]
                    subgroup = sum(contacts[::period], zero)/order
                    global_mean = sum(contacts, zero)/n
                    equal(subgroup, positive_negative)
                    equal(global_mean, mu2)
                    covariance += subgroup-global_mean
                    velocity_cost += dot(step, step)
                    equal(2*covariance, dot(z[t+1], z[t+1])+velocity_cost)
                    checked_shifts += n
            if floor == 0:
                prefix = covariance

        cold = case["x"]
        z = [project(row) for row in cold[:a+1]]
        lower_readout = None
        for offset in sorted({i % period for i in receiver}):
            sites = set(range(offset, n, period))
            e = [one/arb(order).sqrt() if i in sites else zero for i in range(n)]
            adjoint = e
            minority = direct = zero
            for t in reversed(range(a)):
                response = K(adjoint)
                source = diff(project([abs(value) for value in cold[t]]),
                              [abs(value) for value in z[t]])
                bump = (cold[t][0]**2+4).sqrt()-abs(cold[t][0])
                minority += dot(response, source)/2
                direct += bump*response[0]/2
                adjoint = [(x+sign(y)*k)/2
                           for x, y, k in zip(adjoint, z[t], response, strict=True)]
            value = dot(e, cold[a])
            equal(value, minority+direct)
            assert abs(direct) < arb(a)/arb(order).sqrt()+tolerance
            if lower_readout is None or value < lower_readout:
                lower_readout = value

            U = case["U"]
            up = sum((U[i].max(zero) for i in sites), zero)
            down = sum(((-U[i]).max(zero) for i in sites), zero)
            variance = sum(((U[i]-(up-down)/order)**2 for i in sites), zero)
            assert 4*up*down/order-variance < tolerance
            receiving = receiver & sites
            donors = {i for i in sites if U[i] < 0}
            matches = sum(len(receiving & {(i-shift) % n for i in donors})
                          for shift in range(0, n, period))
            assert matches == len(receiving)*len(donors)
            checked_probes += 1

        print(f"order={order} cold prefix covariance={prefix.str(12)} "
              f"lowest receiving-coset early mean={lower_readout.str(12)}")
    print(f"{checked_clocks} clock identities, {checked_shifts} shifted contacts, "
          f"{checked_probes} early adjoints and physical variance checks")


def binary64_comparison():
    import numpy as np
    from scipy.fft import irfft, rfft

    control = run_path(str(Path(__file__).with_name("round-296-square-order-control-check.py")))
    cases = ((10009, 103), (100049, 317), (1032193, 1009), (10000121, 3167))
    for prime, base in cases:
        for field_order, square in ((prime, False), (base*base, True)):
            symbol = control["square_symbol"](base) if square else control["prime_symbol"](prime)
            n = len(symbol)
            half = -symbol[:n//2+1]
            T = control["window"](n)
            a = isqrt(T)
            m_crit = n/sqrt(field_order)
            orders = [m for m in range(int(m_crit/2)+1, int(2*m_crit)+1) if n % m == 0]
            if not orders:
                print(f"field={field_order} a={a}: no subgroup order in the comparison band")
                continue
            x = np.zeros(n)
            contacts = dict.fromkeys(orders, 0.0)
            speeds = dict.fromkeys(orders, 0.0)
            for _ in range(a):
                activation = np.abs(x)
                activation[0] = np.hypot(x[0], 2.0)
                minus, plus = (activation-x)/2, (activation+x)/2
                mu2 = minus.sum()**2/n
                next_x = (x+irfft(half*rfft(activation), n=n))/2
                velocity = next_x-x
                for m in orders:
                    a_m = minus.reshape(m, n//m).mean(axis=0)
                    c_m = plus.reshape(m, n//m).mean(axis=0)
                    v_m = velocity.reshape(m, n//m).mean(axis=0)
                    contacts[m] += m*np.dot(a_m, c_m)-mu2
                    speeds[m] += m*np.dot(v_m, v_m)
                x = next_x
            for m in orders:
                z_m = x.reshape(m, n//m).mean(axis=0)
                np.testing.assert_allclose(2*contacts[m], m*np.dot(z_m, z_m)+speeds[m],
                                           atol=1e-12, rtol=1e-9)
            peak = max(orders, key=contacts.__getitem__)
            message = f"field={field_order} a={a} peak_order={peak} B/a={contacts[peak]/a:.8g}"
            if square:
                comb = (base+1)//2
                message += f" subfield_B/a={contacts[comb]/a:.8g}"
            print(message, flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary64-comparison", action="store_true")
    if parser.parse_args().binary64_comparison:
        binary64_comparison()
    else:
        main()
