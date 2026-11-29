"""Exact-input prime lag and terminal comparisons, using outward Arb arithmetic."""

import json
from math import isqrt

from flint import acb, arb, ctx


def dot(left, right):
    return sum((x * y for x, y in zip(left, right, strict=True)), arb(0))


def sub(left, right):
    return [x - y for x, y in zip(left, right, strict=True)]


def squared(values):
    return sum((x**2 for x in values), arb(0))


def recenter(values, inherited):
    radius = (inherited + squared([x.rad() for x in values]).sqrt()).upper()
    return [x.mid() for x in values], radius


def inflate(values, radius):
    return [x + arb(0, radius) for x in values]


def strict_positive(x):
    assert x > 0 or x < 0, x
    return x > 0


def positive_part(x):
    return x if strict_positive(x) else arb(0)


def check_zero(x):
    assert x.contains(0) and x.rad() < arb("1e-23"), x


def minimum(values):
    # The minimizer is certified strictly. No binary64 decisions.
    index = min(range(len(values)), key=lambda i: values[i].mid())
    assert all(i == index or values[index] < value for i, value in enumerate(values))
    return values[index]


def prime_case(p):
    assert p % 4 == 1 and all(p % k for k in range(2, isqrt(p) + 1))
    n = (p - 1) // 2
    generator = next(g for g in range(2, p) if len({pow(g, k, p) for k in range(p-1)}) == p-1)
    symbol = [pow((1 - pow(generator, 2*k, p)) % p, n, p) for k in range(n)]
    symbol = [v if v != p-1 else -1 for v in symbol]
    assert set(symbol) == {-1, 0, 1} and symbol.count(0) == 1 and symbol[1:] == symbol[:0:-1]
    T = next(k for k in range(1, n+1) if k**3 >= n)
    a, b = isqrt(T), 4*T
    l, L = a+1, 2
    theta = arb(b-a) / (200*arb(n).sqrt())
    bulk_width_sq = arb(4) / (n*T)

    def K(x):
        transformed = acb.dft(x)
        return [z.real for z in acb.dft([s*t for s, t in zip(symbol, transformed)], inverse=True)]

    def activation(x, warm):
        bulk = [(v**2 + bulk_width_sq).sqrt() for v in x[1:]] if warm else [abs(v) for v in x[1:]]
        return [(x[0]**2 + 4).sqrt(), *bulk]

    def step(x, phi, radius):
        return recenter([(u+v)/2 for u, v in zip(x, K(phi))], radius)

    zero = arb(0)
    cold = [zero]*n
    warm = cold.copy()
    cold_radius = warm_radius = zero
    occupation = cold.copy()
    states = {}
    for t in range(b+1):
        if t >= a:
            states[t] = inflate(cold, cold_radius)
        if t < b:
            phi_w = activation(warm, True)
            if t >= l:
                occupation = [c+(x+y)/2+arb(0, warm_radius) for c, x, y in zip(occupation, warm, phi_w)]
            warm, warm_radius = step(warm, phi_w, warm_radius)
        cold, cold_radius = step(cold, activation(cold, False), cold_radius)
    states[b+1] = inflate(cold, cold_radius)
    g = [zero] + [positive_part(-x-abs(y)-c-theta)
                  for x, y, c in zip(states[b][1:], states[a][1:], occupation[1:])]
    support = [i for i in range(1, n) if g[i] > 0]
    retained = [i for i in support if all(strict_positive(-states[s][i]-(g[i]+theta)/2)
                                          for s in range(b-L, b+1))]
    H = squared(g).sqrt()
    weighted = active_drops = all_drops = minimum_local_active = zero
    weak_square = strong_weight = zero
    active_times = []
    incidences = []
    # Verify the actual local loss and all other terms for every admissible
    # singleton in the earlier time range, including the outgoing endpoint.
    phis = {t: activation(states[t], False) for t in range(l, b+1)}
    velocities = {t: sub(states[t+1], states[t]) for t in range(l, b+1)}
    rho = arb(1)/10
    for t in range(l, b-L):
        x = states[t]
        visitors = [i for i in retained if strict_positive(x[i])]
        if visitors:
            active_times.append(t)
        for i in visitors:
            h = g[i] + theta
            weighted += h*x[i]
            if strict_positive(x[i] - rho*h):
                strong_weight += h**2
            else:
                weak_square += x[i]**2
            incidences.append([t, i])
        drops, localized = [], []
        for s in range(b-L, b+1):
            y = states[s]
            drop = squared(sub(y, x)) - squared(sub(states[s+1], states[t+1]))
            dv = sub(velocities[s], velocities[t])
            mean_loss = sum(sub(phis[s], phis[t]))**2/(2*n)
            root_loss = phis[s][0]*phis[t][0] - y[0]*x[0] - 4
            bulk_loss = sum(abs(v*w)-v*w for v, w in zip(y[1:], x[1:]))
            check_zero(drop - squared(dv) - mean_loss - root_loss - bulk_loss)
            local = -2*sum((x[i]*y[i] for i in visitors), zero)
            if visitors:
                assert drop > local > sum((x[i]*(g[i]+theta) for i in visitors), zero)
            drops.append(drop)
            localized.append(local)
        best = minimum(drops)
        all_drops += best
        if visitors:
            active_drops += best
            minimum_local_active += minimum(localized)
    if incidences:
        assert weighted > rho*strong_weight and weighted > weak_square/rho
    else:
        assert weighted.is_zero()
    assert all(strict_positive(-states[t][i]) for i in retained for t in range(b-L, b+1))
    data = dict(energy=squared(states[b]), H=H, cut_charge=squared([g[i] for i in support if i not in retained])/H,
                weighted_visits=weighted, min_drops_all=all_drops, min_drops_active=active_drops,
                min_receiver_losses_active=minimum_local_active, weak_square=weak_square, strong_weight=strong_weight)
    if p == 137:
        # Check the changing-lag bridge on the actual honest adjoint. The late
        # state is b at every time; shifting one step uses the state b+1.
        w = [v/H if i in retained else zero for i, v in enumerate(g)]
        u = [v-sum(w)/n for v in w]
        k = K([arb(1)]+[zero]*(n-1))
        drift = defects = first = zero
        for t in reversed(range(l, b)):
            x, phi = states[t], phis[t]
            m = [x[0]/phi[0]] + [1 if strict_positive(v) else -1 for v in x[1:]]
            row = K(u)
            tangent_error = [(ys-xs-mi*(y-v))/2 for ys, xs, mi, y, v in zip(phis[b], phi, m, states[b], x)]
            defects += dot(tangent_error, row)
            drift += dot(velocities[b], u)
            first += (phi[0]-x[0])*sum(k[i]*row[i] for i in range(1,n) if m[i]==1)
            z = [mi*r for mi, r in zip(m, row)]
            avg = sum(z)/n
            u = [(v+y-avg)/2 for v, y in zip(u, z)]
        flux = dot(sub(states[b], states[l]), u)
        check_zero(defects - drift + flux)
        assert not incidences and len(retained)==len(support)
        data.update(first_rectangle=first, signed_lag_defects=defects, terminal_velocity_sum=drift, left_flux=flux)
    print(json.dumps(dict(p=p, generator=generator, n=n, T=T, a=a, b=b, L=L, eta="1/200", rho="1/10",
                          bits=ctx.prec, support=len(support), retained=len(retained), active_times=active_times,
                          incidences=incidences, enclosures={k:v.str(12) for k,v in data.items()}),
                     sort_keys=True), flush=True)


if __name__ == "__main__":
    for prime in (137, 5077, 8669):
        ctx.prec = 512 if prime == 137 else 192
        prime_case(prime)
