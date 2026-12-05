"""Independent finite checks for the Abel sign-cone review. Run with python -B."""
from itertools import combinations, product
from math import isqrt

import numpy as np
from flint import acb, arb, ctx, fmpq, fmpq_mat

ctx.prec = 160


def field_symbol(p, degree):
    """Enumerate the multiplicative group and test square membership directly."""
    assert p >= 3 and all(p % d for d in range(2, isqrt(p) + 1))
    q = p**degree
    squares_mod_p = {i*i % p for i in range(1, p)}
    nonsquare = next(i for i in range(1, p) if i not in squares_mod_p)

    def mul(x, y):
        b, a = divmod(x, p)
        d, c = divmod(y, p)
        return (a*c + nonsquare*b*d) % p + p*((a*d + b*c) % p)

    candidates = range(2, p) if degree == 1 else range(p, q)
    for g in candidates:
        powers = [1]
        x = g
        while x != 1:
            powers.append(x)
            x = mul(x, g)
        if len(powers) == q-1:
            break
    else:
        raise ValueError("no generator")
    squares = set(powers[::2])
    symbol = []
    for x in powers[::2]:
        b, a = divmod(x, p)
        diff = (1-a) % p + p*((-b) % p)
        symbol.append(0 if diff == 0 else 1 if diff in squares else -1)
    assert symbol[0] == 0 and symbol[1:] == symbol[:0:-1]
    return symbol


def multiplier(symbol, row):
    spectrum = acb.dft(row)
    signed = [z*e for z, e in zip(spectrum, symbol)]
    return [z.real for z in acb.dft(signed, inverse=True)]


def euclidean(row):
    return sum(x*x for x in row).sqrt()


def actual_mask(symbol, h):
    n = len(symbol)
    rho = arb(h-1)/h
    weight = 1-rho
    steps = 40*h
    state = [arb(0)]*n
    average = state.copy()
    radius = mean_error = arb(0)
    root_n = arb(n).sqrt()
    for _ in range(steps):
        average = [a+weight*x for a, x in zip(average, state)]
        mean_error += weight*radius
        phi = [abs(x) for x in state]
        phi[0] = (4+state[0]**2).sqrt()
        image = [(x+y)/2 for x, y in zip(state, multiplier(symbol, phi))]
        radius = (radius + root_n*max(z.rad() for z in image)).upper()
        state = [z.mid() for z in image]
        weight *= rho
    tail = rho**steps * arb(2*(steps+h-1)).sqrt()
    error = (tail + mean_error).upper()
    margin = min(abs(x).lower() for x in average[1:])-error
    assert margin > 0
    signs = np.array([1] + [1 if x > 0 else -1 for x in average[1:]])
    return signs, margin, tail, radius, mean_error, average, error


def propose(symbol, signs, kappa):
    n = len(signs)
    symbol = np.array(symbol)
    v = np.zeros(n)
    for _ in range(400):
        source = signs*v
        source[0] += 1
        y = np.fft.irfft(symbol[:n//2+1]*np.fft.rfft(source), n)/kappa
        tau = 0.
        for _ in range(64):
            free = signs*(y-tau) > 0
            free[0] = True
            t = np.mean(y[free])
            if np.array_equal(signs[1:]*(y[1:]-t) > 0, free[1:]):
                tau = t
                break
            tau = t
        else:
            raise AssertionError("projection proposal")
        new = np.where(free, y-tau, 0)
        if np.linalg.norm(new-v) < 3e-16:
            return new, free
        v = new
    return v, free


def dyadic_center(values):
    """Exact fixed-denominator row, with exact integer mean repair at the mark."""
    scale = 2**96
    integers = [int((arb(x).mid()*scale).floor().unique_fmpz()) for x in values]
    integers[0] = -sum(integers[1:])
    row = [arb(k)/scale for k in integers]
    assert sum(row).is_zero() and all(x.is_exact() for x in row)
    return row


def project_image(row, signs, free, symbol, kappa):
    src = [x*int(d) for x, d in zip(row, signs)]
    src[0] += 1
    y = [z/kappa for z in multiplier(symbol, src)]
    tau = sum(z for z, f in zip(y, free) if f)/int(np.sum(free))
    signed = [(z-tau)*int(d) for z, d in zip(y[1:], signs[1:])]
    slack = min((z if f else -z).lower() for z, f in zip(signed, free[1:]))
    assert slack > 0
    return [z-tau if f else arb(0) for z, f in zip(y, free)], slack


def certify_response(symbol, signs, h, T, q, average, mean_radius):
    kappa = arb(h+1)/(h-1)
    trial, free = propose(symbol, signs, float(kappa))
    row = dyadic_center(trial)
    for _ in range(12):
        projected, slack = project_image(row, signs, free, symbol, kappa)
        row = dyadic_center(projected)
    assert all(x*int(d) >= 0 for x, d in zip(row[1:], signs[1:]))
    projected, slack = project_image(row, signs, free, symbol, kappa)
    residual = euclidean([x-y for x, y in zip(row, projected)]).upper()
    distance = (residual/(1-1/kappa)).upper()
    # Both the input coordinate and the centering threshold move by at most
    # distance/kappa. This certifies the actual zeros of the exact solution.
    assert slack > 2*distance/kappa
    denominator = 1+2*int(signs[0])*(row[0]+arb(0, distance))
    assert denominator > 0
    norm = euclidean(row)+arb(0, distance)
    energy = 4*norm**2/(denominator*arb(T).sqrt())
    assert residual < (arb(4)/10**14 if q == 10193 else arb(7)/10**15)
    if q == 10193:
        assert arb(87433359)/10**8 < energy < arb(87433361)/10**8
    else:
        assert arb(90854328)/10**8 < energy < arb(90854330)/10**8
    scale = 2/denominator.sqrt()
    # Use the trial row as the center and add the affine solution's counting
    # norm error only once. Interval arithmetic also includes scale uncertainty.
    difference_norm = euclidean([x-scale*y for x, y in zip(average, row)])
    difference_norm += arb(0, (mean_radius+scale*distance).upper())
    average_norm = euclidean(average)+arb(0, mean_radius)
    ratio = difference_norm/average_norm
    tabulated = 83315 if q == 10193 else 78144
    assert arb(2*tabulated-1)/2000000 < ratio < arb(2*tabulated+1)/2000000
    print("relative distance", ratio, flush=True)
    print("s", signs[0], "inactive", sum(~free), "residual", residual,
          "distance", distance, "energy", energy, flush=True)


def field_check(p, degree):
    symbol = field_symbol(p, degree)
    n, q = len(symbol), p**degree
    T = next(t for t in range(1, n+1) if t**3 >= n)
    window = (arb(T)**(arb(3)/4))*arb(T+2).log()/2
    h = int(window.ceil().unique_fmpz())
    print("field", q, "n,T,h", n, T, h, flush=True)
    signs, margin, tail, radius, mean_error, average, error = actual_mask(symbol, h)
    assert margin > (arb(569)/10**7 if degree == 1 else arb(970)/10**8)
    print("margin lower", margin.lower(), "tail", tail, "state radius", radius,
          "mean error", mean_error, flush=True)
    for s in (1, -1):
        signs[0] = s
        certify_response(symbol, signs, h, T, q, average, error)


def dense_tiny():
    """Enumerate faces exactly on F9, including masks unrelated to its orbit."""
    symbol = field_symbol(3, 2)
    assert symbol == [0, -1, 1, -1]
    n = 4
    # Exact inverse length-four DFT of this real even symbol.
    k = [fmpq(x, 4) for x in (-1, -1, 3, -1)]
    one = fmpq(1)
    cols = lambda seq: fmpq_mat(n, 1, seq)
    actual = actual_mask(symbol, 2)[0]
    counts = dict(cases=0, with_inactive=0, strict_inactive=0, actual=0)
    for side, *mask in product((1, -1), repeat=5):
        K = fmpq_mat([[side*k[(i-j) % n] for j in range(n)] for i in range(n)])
        D = fmpq_mat([[mask[i]*int(i == j) for j in range(n)] for i in range(n)])
        kappa = 3   # h=2
        A = kappa*fmpq_mat([[int(i == j) for j in range(n)] for i in range(n)])-K*D
        b = K*cols([1, 0, 0, 0])
        winners = []
        for size in range(n):
            for support in combinations(range(1, n), size):
                I = (0, *support)
                # Principal bordered system with the equality multiplier retained.
                matrix = fmpq_mat([[A[i,j] for j in I]+[-one] for i in I]
                                  + [[one]*len(I)+[0]])
                sol = matrix.solve(fmpq_mat(len(I)+1, 1, [b[i,0] for i in I]+[0]))
                v = cols([sol[I.index(i),0] if i in I else 0 for i in range(n)])
                g = A*v-b
                if any(mask[i]*v[i,0] <= 0 for i in support):
                    continue
                slacks = [mask[i]*(g[i,0]-g[0,0]) for i in range(1, n) if i not in I]
                if any(t < 0 for t in slacks):
                    continue
                if support:
                    U = fmpq_mat([[int(i == j)-int(i == 0) for j in support]
                                  for i in range(n)])
                    assert U*(U.transpose()*A*U).solve(U.transpose()*b) == v
                # Independent projection equation in dense physical coordinates.
                y = (K*D*v+b)/kappa
                tau = y[0,0]-v[0,0]
                assert sum(v[i,0] for i in range(n)) == 0
                assert all(v[i,0] == mask[i]*max(0,mask[i]*(y[i,0]-tau))
                           for i in range(1,n))
                if side == 1 and g[0,0] != 0 and any(t > 0 for t in slacks) and not counts.get('example'):
                    print("exact example", "side", side, "mask", mask, "v", list(v.entries()),
                          "g", list(g.entries()), flush=True)
                    counts['example'] = 1
                winners.append(slacks)
        assert len(winners) == 1
        counts['cases'] += 1
        counts['with_inactive'] += bool(winners[0])
        counts['strict_inactive'] += any(t > 0 for t in winners[0])
        counts['actual'] += int(np.array_equal(mask[1:], side*actual[1:]))
    print("dense F9 exact KKT", counts, flush=True)


if __name__ == "__main__":
    dense_tiny()
    field_check(10193, 1)
    field_check(103, 2)
