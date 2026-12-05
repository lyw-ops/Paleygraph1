"""Replay the shallow receiver return and actual midpoint lag loss."""

from runpy import run_path

from flint import arb, arb_mat, ctx


STRIP = run_path("coordination/drafts/round-296-diffuse-priced-receiver-negative-strip-check.py")
ZERO, ONE, trace, equal, at_most = (STRIP[k] for k in ("ZERO", "ONE", "trace", "equal", "at_most"))
column, same, choose_sites = (STRIP[k] for k in ("column", "same", "choose_sites"))


def dot(left, right):
    return sum((a * b for a, b in zip(left, right, strict=True)), ZERO)


def inner(left, right):
    return (left.transpose() * right)[0, 0]


def minus(left, right):
    return [a - b for a, b in zip(left, right, strict=True)]


def matrix(kernel, rows, columns):
    n = len(kernel)
    return arb_mat([[kernel[(i - j) % n] for j in columns] for i in rows])


def lag_data(path, factors, a, b, k, K):
    s, t = a - k, b - k
    A0, C0, _ = factors[s]
    A1, C1, _ = factors[t]
    phi = [u + v - w - z for u, v, w, z in zip(A1, C1, A0, C0, strict=True)]
    diff = minus(path[t], path[s])
    new_diff = minus(path[t + 1], path[s + 1])
    velocity_gap = minus(new_diff, diff)
    n = len(diff)
    floor_loss = (dot(diff, diff) - dot(phi, phi)) / 2
    mean_loss = sum(phi, ZERO)**2 / (2 * n)
    loss = dot(diff, diff) - dot(new_diff, new_diff)
    equal(loss, dot(velocity_gap, velocity_gap) + floor_loss + mean_loss)
    at_most(ZERO, floor_loss)
    at_most(ZERO, loss)

    V = minus(A1, A0)
    eta = [u + v for u, v in zip(V, K(V), strict=True)]
    mean = (sum(V, ZERO) - sum(velocity_gap, ZERO)) / n
    for actual, v, Kv in zip(eta, velocity_gap, K(velocity_gap), strict=True):
        equal(actual, mean + v + Kv)
    return V, eta, loss


def group_donors(case, U, h, D):
    groups = {}
    for i in range(1, case["n"]):
        if i in D or not -U[i] * h[i] > ZERO:
            continue
        sign = 1 if U[i] > ZERO else -1
        if abs(U[i]) > 5 * abs(h[i]) / 4:
            label = "above"
        elif abs(U[i]) < 3 * abs(h[i]) / 4:
            label = "below"
        else:
            label = "matched"
        groups.setdefault((sign, label), []).append(i)
    return {
        key: sorted(sites, key=lambda i: (-U[i] * h[i]).mid(), reverse=True)[:8]
        for key, sites in groups.items()
    }


def local_blocks(h, ker, F, gamma):
    ordered = sorted(F, key=lambda i: abs(h[i]).mid())
    blocks = []
    while ordered:
        first = ordered.pop(0)
        if ordered:
            second = ordered[0]
            cap = abs(ker[0]) + abs(ker[(first - second) % len(ker)])
            if cap < gamma and abs(h[second]) < 2 * abs(h[first]):
                blocks.append([first, ordered.pop(0)])
                continue
        blocks.append([first])
    return blocks


def check_group(case, D, F, U, h, observations):
    n, ker = case["n"], case["ker"]
    gamma = arb("0.10")
    blocks = local_blocks(h, ker, F, gamma)
    membership = {i: block for block, sites in enumerate(blocks) for i in sites}
    remote = sorted(set(range(n)).difference(D, F))
    M = arb_mat([
        [(ONE if i == j else ZERO)
         + (ker[(i - j) % n] if membership[i] == membership[j] else ZERO) for j in F]
        for i in F
    ])
    K_off = arb_mat([
        [ker[(i - j) % n] if membership[i] != membership[j] else ZERO for j in F]
        for i in F
    ])
    K_FD, K_Fremote = matrix(ker, F, D), matrix(ker, F, remote)
    hF = column([h[i] for i in F])
    pF = M.solve(hF)
    H = inner(hF, pF)
    assert H > ZERO
    hnorm_sq = inner(hF, hF)
    at_most(hnorm_sq / (1 + gamma), H)
    at_most(H, hnorm_sq / (1 - gamma))
    for pos, i in enumerate(F):
        assert pF[pos, 0] * h[i] > ZERO
        at_most(abs(pF[pos, 0] - h[i]), 2 * gamma * abs(h[i]) / (1 - gamma))

    end_work = -dot([h[i] for i in F], [U[i] for i in F])
    complements = []
    for V, eta, loss in observations:
        vF = column([V[i] for i in F])
        exterior = K_Fremote * column([V[i] for i in remote])
        off = K_off * vF
        eps = column([eta[i] for i in F]) - K_FD * column([V[i] - U[i] for i in D])
        W = -inner(hF, vF)
        equal(W - H, inner(pF, exterior) + inner(pF, off) - inner(pF, eps))
        square = inner(vF, M * vF) - 2 * W + H
        shifted = vF + pF
        forcing = exterior + off - eps
        same(M * shifted, -forcing)
        equal(square, inner(shifted, M * shifted))
        equal(square, inner(forcing, M.solve(forcing)))
        at_most((W - H)**2 / H, square)
        complements.append((square, loss))
    return end_work, H, complements[0]


def whole_exterior(case, D, U, h):
    n, ker, K = (case[key] for key in ("n", "ker", "K"))
    outside = sorted(set(range(n)).difference(D))
    restricted = [U[i] if i in D else ZERO for i in range(n)]
    outside_u = minus(U, restricted)
    phase = [a + b for a, b in zip(U, K(U), strict=True)]
    quadratic = dot(restricted, h)
    internal_sq = sum((h[i] ** 2 for i in D), ZERO)
    exterior_sq = sum((h[i] ** 2 for i in outside), ZERO)
    constant_sq = sum(restricted, ZERO)**2 / n
    equal(exterior_sq, dot(restricted, restricted) - internal_sq - constant_sq)

    response = [h[i] / (1 + ker[0]) if i in outside else ZERO for i in range(n)]
    feedback = dot(h, response)
    work = -dot(h, outside_u)
    phase_charge = dot(restricted, phase)
    equal(work - feedback, quadratic + internal_sq + constant_sq
          + exterior_sq - feedback - phase_charge)
    off_block = [a - ker[0] * b for a, b in zip(K(outside_u), outside_u, strict=True)]
    equal(work - feedback, dot(response, off_block) - dot(response, phase))
    return quadratic, work - feedback, phase_charge


def replay(case):
    n, a, b, T, x, y, K = (case[k] for k in ("n", "a", "b", "T", "x", "z", "K"))
    D = choose_sites(case, b - 2)
    factors = (trace(x, b + 1, ZERO, arb(n).sqrt()), trace(y, b + 1, ONE / (n * T), arb(n).sqrt()))
    U = minus(factors[0][b][0], factors[0][a][0])
    h = K([value if i in D else ZERO for i, value in enumerate(U)])
    observations = [
        lag_data(path, row, a, b, k, K)
        for path, row in zip((x, y), factors, strict=True) for k in (1, 2)
    ]
    groups = group_donors(case, U, h, D)
    assert groups
    for (sign, label), F in sorted(groups.items()):
        work, feedback, (energy, lag_loss) = check_group(case, D, F, U, h, observations)
        print(f"p={case['p']} sign={sign} ratio={label} sites={len(F)}",
              "endpoint work", work.str(10), "return", feedback.str(10),
              "cold lag input square", energy.str(10), "same-floor lag loss", lag_loss.str(10))
    quadratic, gap, phase = whole_exterior(case, D, U, h)
    print("receiver quadratic", quadratic.str(10), "whole exterior work minus return", gap.str(10),
          "finite phase term", phase.str(10))


if __name__ == "__main__":
    ctx.prec = 1024
    setup = run_path("research/paley-279-signed-retention-rate-gap-check.py")["setup"]()
    for prime, T in ((389, 6), (2069, 11)):
        replay(setup(dict(p=prime, T=T, eta="1/200")))
