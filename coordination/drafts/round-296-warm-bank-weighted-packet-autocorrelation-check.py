"""Check the centered packet estimate and the probe-weighted physical identity."""

from runpy import run_path

from flint import acb, arb, ctx


PACK = run_path("coordination/drafts/round-296-warm-bank-twisted-coset-packet-bound-check.py")
CONTACT = PACK["CONTACT"]
ZERO, ONE = PACK["ZERO"], PACK["ONE"]
abs_square, near, at_most = PACK["abs_square"], PACK["near"], PACK["at_most"]


def projected_energy(row, support, q, offsets, exceptional):
    k = len(row)//q
    sections = [row[offset::q] for offset in offsets]
    transforms = [acb.dft(section) for section in sections]
    mass = sum((sum(section, ZERO)**2 for section in sections), ZERO)/k
    energy = sum((abs_square(value)/k for section in transforms for value in section), ZERO)
    exact = sum((abs_square(section[freq])/k
                 for section in transforms for freq in exceptional), ZERO)
    remaining = exceptional-{0}
    density = arb(len(remaining))/k
    diagonal = mass if 0 in exceptional else ZERO
    correlations, sizes, kernel = [], [], []
    for shift in range(1, k):
        correlations.append(sum((section[i]*section[(i+shift) % k]
                                 for section in sections for i in range(k)), ZERO))
        sizes.append(sum(offset+q*i in support and offset+q*((i+shift) % k) in support
                         for offset in offsets for i in range(k)))
        kernel.append(sum(((2*arb.pi()*(freq*shift % k)/k).cos() for freq in remaining), ZERO)/k)
    terms = [value-mass for value in correlations]
    reconstructed = diagonal+density*(energy-mass)
    reconstructed += sum((weight*value for weight, value in zip(kernel, terms, strict=True)), ZERO)
    near(reconstructed-exact)
    at_most(sum((value*value for value in kernel), ZERO), density*(ONE-density))
    upper = diagonal+density*(energy-mass)
    variance = sum((value*value for value in terms), ZERO).nonnegative_part()
    upper += (density*(ONE-density)*variance).sqrt()
    at_most(exact, upper)
    fraction = arb(max(sum(i % q == offset for i in support) for offset in offsets))/k
    at_most(exact, (fraction+density+(density*max(sizes)).sqrt())*energy)
    return exact, upper


def verify(case):
    p, n, K, dot, x = (case[key] for key in ("p", "n", "K", "dot", "x"))
    q, center, width = 8, 3, 6
    generator = case["gen"]
    power = next(j for j in range(1, q) if pow(generator, j*(p-1)//q, p) == 47)
    offset = center*pow(power, -1, q) % q
    epsilon = arb("0.49")
    exceptional, _ = PACK["packets"](p, q, generator, (offset,), epsilon)
    support = {i for i in range(1, n) if i % q == offset and i not in case["S"]}
    auxiliary = next(j for j in range(1, n//2) if case["symbol"][j] == -1 and j % (n//q))
    assert case["symbol"][power*(n//q)] == -1
    gain = (arb(q)/n).sqrt()
    w = [ZERO if i not in support else gain*(ONE+(2*arb.pi()*(auxiliary*i % n)/n).cos()/10)
         for i in range(n)]
    assert all(w[i] > ZERO for i in support)
    w_exceptional, _ = projected_energy(w, support, q, (offset,), exceptional)
    cold = CONTACT["trace"](x, case["b"], ZERO, arb(n).sqrt())
    for start in (3, 9):
        stop = start+width
        d = CONTACT["average"]([cold[s][1] for s in range(start, stop)])
        velocity = [(y-z)/width for z, y in zip(x[start], x[stop], strict=True)]
        u = [value if i in support else ZERO for i, value in enumerate(d)]
        z = [value-piece for value, piece in zip(d, u, strict=True)]
        u_exceptional, u_upper = projected_energy(u, support, q, (offset,), exceptional)
        drift_mean = sum(velocity, ZERO)/n
        negative_v = [(v-kv-drift_mean)/2 for v, kv in zip(velocity, K(velocity), strict=True)]
        bulk_mean = sum(d, ZERO)*sum(w, ZERO)/n
        weighted_core = dot(w, u)
        exterior = dot(w, K(z))
        within = dot(w, K(u))
        near(exterior-(weighted_core-within-bulk_mean+2*dot(w, negative_v)))
        ordinary_upper = epsilon*(dot(u, u)*dot(w, w)).sqrt()
        exceptional_product = (u_exceptional*w_exceptional).nonnegative_part().sqrt()
        exact_upper = ordinary_upper+exceptional_product
        at_most(within, exact_upper)
        at_most(weighted_core-exact_upper-bulk_mean+2*dot(w, negative_v), exterior)
        print(f"clocks=[{start},{stop}) cold weighted mass={weighted_core.str(9)}",
              f"exterior={exterior.str(9)}",
              f"cold exceptional energy={u_exceptional.str(9)} center bound={u_upper.str(9)}")


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    verify(setup(dict(p=97, T=4, eta="1/200")))
