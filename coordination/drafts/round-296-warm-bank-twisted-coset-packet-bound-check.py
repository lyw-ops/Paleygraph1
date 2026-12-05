"""Check twisted Paley packets and the signed exterior pairing on a cold orbit."""

from runpy import run_path

from flint import acb, arb, ctx


PRIME = run_path("coordination/drafts/round-296-prime-receiver-coset-gap-check.py")
CONTACT = run_path("coordination/drafts/round-296-full-marked-near-time-warm-debit-check.py")
ZERO, ONE = PRIME["Z"], PRIME["ONE"]
char, generator, near = PRIME["char"], PRIME["generator"], PRIME["near"]
at_most = PRIME["at_most"]


def abs_square(value):
    return value.real*value.real+value.imag*value.imag


def packets(p, q, g, offsets, epsilon):
    n = (p-1)//2
    k = n//q
    assert n == q*k
    signs = [[char(1-pow(g, r+2*k*t, p), p) for t in range(q)]
             for r in range(2*k)]
    twists = {(left-right) % q for left in offsets for right in offsets}
    coefficients = {}
    for shift in sorted(twists):
        roots = [acb(ZERO, 2*arb.pi()*(shift*t % q)/q).exp() for t in range(q)]
        coefficients[shift] = [sum((s*root for s, root in zip(row, roots, strict=True)), acb(0))
                               for row in signs]
        squares = [abs_square(value) for value in coefficients[shift]]
        near(sum(squares, ZERO)-(p if shift else p-2*q))
        at_most(sum((v*v*v for v in squares), ZERO), 15*p*q*q+12*arb(p).sqrt()*q**5)
    threshold = epsilon*q/len(offsets)
    E = set()
    for nu in range(k):
        amplitudes = [abs(values[2*nu]) for values in coefficients.values()]
        if any(v > threshold for v in amplitudes):
            E.add(nu)
        else:
            assert all(v < threshold for v in amplitudes)
    print(f"p={p} q={q} residues={offsets} exceptional packets={len(E)}/{k}")
    return E, signs[::2]


def verify_exterior(case, q, offsets, epsilon):
    p, n, K, dot, x = (case[key] for key in ("p", "n", "K", "dot", "x"))
    k = n//q
    E, signs = packets(p, q, case["gen"], offsets, epsilon)
    assert 0 < len(E) < k
    cold = CONTACT["trace"](x, case["b"], ZERO, arb(n).sqrt())
    for start, stop in ((3, 9), (9, 15)):
        d = CONTACT["average"]([cold[s][1] for s in range(start, stop)])
        v = [(last-first)/(stop-start) for first, last in zip(x[start], x[stop], strict=True)]
        F = {i for i in range(1, n) if i % q in offsets and i not in case["S"]}
        u = [value if i in F else ZERO for i, value in enumerate(d)]
        z = [value-part for value, part in zip(d, u, strict=True)]
        restricted = {offset: acb.dft(u[offset::q]) for offset in offsets}
        energy = [sum((abs_square(values[nu]) for values in restricted.values()), ZERO)/k
                  for nu in range(k)]
        norm_square = dot(u, u)
        near(sum(energy, ZERO)-norm_square)
        exceptional = sum((energy[nu] for nu in E), ZERO)
        count_bound = arb(len(E))/k*sum((sum(u[offset::q], ZERO)**2 for offset in offsets), ZERO)
        at_most(exceptional, count_bound)

        rebuilt = ZERO
        for nu in range(k):
            for t in range(q):
                freq = nu+t*k
                amplitude = sum((values[nu]*acb(ZERO, -2*arb.pi()*(freq*offset % n)/n).exp()
                                 for offset, values in restricted.items()), acb(0))
                rebuilt += signs[nu][t]*abs_square(amplitude)/n
        pairing = dot(u, K(u))
        near(pairing-rebuilt)
        at_most(pairing, epsilon*norm_square+(ONE-epsilon)*exceptional)
        u_mass = sum(u, ZERO)
        u_negative = [(part-kpart-u_mass/n)/2
                      for part, kpart in zip(u, K(u), strict=True)]
        at_most((ONE-epsilon)*(norm_square-exceptional)-u_mass**2/n,
                2*dot(u_negative, u_negative))

        drift = sum(v, ZERO)/n
        negative_v = [(part-kpart-drift)/2 for part, kpart in zip(v, K(v), strict=True)]
        correction = sum(d, ZERO)*u_mass/n
        exterior = dot(u, K(z))
        near(exterior-(norm_square-pairing-correction+2*dot(u, negative_v)))
        lower = (ONE-epsilon)*(norm_square-exceptional)-correction-2*norm_square.sqrt()*dot(v, v).sqrt()
        at_most(lower, exterior)
        signed_lower = (ONE-epsilon)*(norm_square-exceptional)-correction+2*dot(u, negative_v)
        at_most(signed_lower, exterior)
        print(f"clocks=[{start},{stop}) core energy={norm_square.str(8)}",
              f"exceptional energy={exceptional.str(8)} exterior pairing={exterior.str(8)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    verify_exterior(setup(dict(p=97, T=4, eta="1/200")), 8, (2,), arb("0.49"))
    packets(1249, 104, generator(1249), (0, 1, 3), arb("0.41"))
