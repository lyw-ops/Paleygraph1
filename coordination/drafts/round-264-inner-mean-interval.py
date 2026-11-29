"""Post-dispatch Arb enclosures for the R264 inner mean pairing."""

import json
from math import isqrt

import numpy as np
from flint import acb, arb, ctx


def vector(values):
    return np.array(list(values), dtype=object)


def norm(values):
    return sum((value**2 for value in values), arb(0)).sqrt()


def sign(value):
    if value > 0:
        return 1
    if value < 0 or value.is_zero():
        return -1
    raise ArithmeticError(f"Unresolved sign {value}")


def trial_projection(matrix, apply, test, cutoff):
    """Enclose the true symmetric interval projector on a single test."""
    values, directions = np.linalg.eigh(matrix)
    reconstruction = vector(arb(0) for _ in test)
    inside = reconstruction.copy()
    error = arb(0)
    for value, direction in zip(values, directions.T, strict=True):
        trial = vector(arb(float(coordinate)) for coordinate in direction)
        trial_value = arb(float(value))
        coefficient = trial @ test
        gap = abs(abs(trial_value) - cutoff)
        assert gap > 0
        error += abs(coefficient) * norm(apply(trial) - trial_value * trial) / gap
        reconstruction += coefficient * trial
        if abs(trial_value) < cutoff:
            inside += coefficient * trial
    error += norm(test - reconstruction)
    assert error < arb("1e-10")
    return inside, error


def enclose_prime(p):
    n = (p - 1) // 2
    assert p % 4 == 1 and all(p % d for d in range(2, isqrt(p) + 1))
    generator = next(g for g in range(2, p) if len({pow(g, i, p) for i in range(p - 1)}) == p - 1)
    squares = {i * i % p for i in range(1, p)}
    symbol = [0] + [1 if (1 - pow(generator, 2 * i, p)) % p in squares else -1 for i in range(1, n)]
    assert symbol[1:] == symbol[:0:-1]

    def kernel(values):
        transform = acb.dft(list(values))
        weighted = [coefficient * value for coefficient, value in zip(symbol, transform, strict=True)]
        return vector(value.real for value in acb.dft(weighted, inverse=True))

    def center(values):
        return values - values.sum() / n

    T = next(t for t in range(1, n + 1) if t**3 >= n)
    a, b = isqrt(T), 4 * T
    l = a + 1
    m = b - l
    root_n = arb(n).sqrt()
    unit_mean = vector([1 / root_n] * n)
    zero = vector([arb(0)] * n)
    floor = vector([arb(4)] + [arb(4) / (n * T)] * (n - 1))
    cold = [zero.copy()]
    warm = zero.copy()
    occupation = zero.copy()
    for time in range(b + 1):
        state = cold[-1]
        activation = vector([(4 + state[0]**2).sqrt(), *map(abs, state[1:])])
        cold.append((state + kernel(activation)) / 2)
        if time < b:
            warm_activation = vector((value**2 + weight).sqrt()
                                     for value, weight in zip(warm, floor, strict=True))
            if time >= l:
                occupation += (warm + warm_activation) / 2
            warm = (warm + kernel(warm_activation)) / 2

    threshold = arb(b - a) / (200 * root_n)
    gap = -cold[b] - abs(cold[a]) - occupation - threshold
    hinge = vector([arb(0)] + [value if sign(value) > 0 else arb(0) for value in gap[1:]])
    H = norm(hinge)
    assert H > 0
    v = hinge / H
    w = center(v)
    support = [index for index in range(1, n) if hinge[index] > 0]
    assert all(sign(cold[time][index]) < 0 for time in range(l, b) for index in support)

    slopes = vector([cold[b][0] / activation[0]] + [arb(sign(value)) for value in cold[b][1:]])
    mean_row = center(slopes * unit_mean)
    terminal_mean = (activation @ unit_mean) / 2
    delta = cold[b + 1] - cold[b]
    expected_delta = (kernel(activation) - center(slopes * center(activation))) / 2 - terminal_mean * mean_row
    assert all(value.contains(0) and value.rad() < arb("1e-36")
               for value in delta - expected_delta)

    def pencil_factor(values):
        return kernel(values) - center(slopes * center(values))

    def pencil(values):
        return pencil_factor(kernel(pencil_factor(values)))

    root = zero.copy()
    root[0] = arb(1)
    midpoint_column = np.array([float(value) for value in kernel(root)])
    indices = np.arange(n)
    midpoint_kernel = midpoint_column[(indices[:, None] - indices[None, :]) % n]
    midpoint_center = np.eye(n) - 1.0 / n
    midpoint_slopes = np.array([float(value) for value in slopes])
    midpoint_factor = midpoint_kernel - midpoint_center @ (midpoint_slopes[:, None] * midpoint_center)
    midpoint_matrix = midpoint_factor @ midpoint_kernel @ midpoint_factor
    cutoff = arb(T)**-2 / arb(T + 2).log()**2
    projected, error = trial_projection(midpoint_matrix, pencil, w, cutoff)

    mean = m * terminal_mean * (mean_row @ projected + arb(0, (norm(mean_row) * error).upper()))
    inner = -m * (delta @ projected + arb(0, (norm(delta) * error).upper()))
    drift = (cold[b] - cold[l]) @ v - m * (delta @ v)
    debit = (cold[l] + abs(cold[a]) + occupation + threshold) @ v
    expected_sign = 1 if p == 97 else -1
    assert sign(mean) == sign(inner) == expected_sign
    return dict(p=p, T=T, H=str(H), mean=str(mean), inner=str(inner),
                debit=str(debit), signed_replacement=str(drift), projection_error=str(error),
                none_visits=True)


def main():
    ctx.prec = 384
    for prime in (97, 149, 389):
        print(json.dumps(enclose_prime(prime), sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
