"""Replay the complementary Gram symbol for two actual signed-defect contacts."""
import json
from pathlib import Path
import runpy

from flint import acb, arb, ctx


HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE / "paley-signed-defect-mixed-convolution-check.py"))
PROFILE = BASE["PROFILE"]
CONTACT = BASE["SHIFTS"]["contact"]
FT = BASE["unitary_transform"]


def replay(sign, side, endpoint):
    n = len(sign)
    root_n = arb(n).sqrt()
    root_T = arb(PROFILE["cube_ceiling"](n)).sqrt()
    early, late = arb(1) / 16, arb(1) / 2
    a = endpoint - early / root_T
    q, u_early, x, tau = CONTACT(sign, side, a, root_n)
    _, u, _, _ = CONTACT(sign, side, endpoint - late / root_T, root_n)
    b = {i: (tau / x) * value for i, value in u_early.items() if i}
    mu = sum(q.values()) / root_n
    assert mu > 0
    h = dict.fromkeys(range(n), arb(0))
    for i, bi in b.items():
        for j, uj in u.items():
            h[(i + j) % n] += bi * uj
    phi, qhat, hhat = (FT(row, n, root_n) for row in (u, q, h))
    residual = [phi[k] * qhat[k] - (a * int(k == 0) - phi[k] / root_n + hhat[k] / root_n)
                for k in range(n)]
    error = max(abs(x).upper() for x in residual)
    assert all(x.contains(0) for x in residual) and error < arb("1e-8")
    eps = (sum(x ** 2 for x in b.values()) * sum(x ** 2 for x in u.values())).sqrt()
    max_h = max(x.upper() for x in h.values())
    assert all(x >= 0 for x in h.values()) and max_h < eps

    # On every translate, test the characteristic function of a fixed positional
    # energy mask against the actual EARLY positive part, not an exact endpoint row.
    take = sorted((i for i in range(n) if sign[i] == side and i < (-i) % n),
                  key=lambda i: float(abs(phi[i]).mid()), reverse=True)[:8]
    mask = set(take) | {(-i) % n for i in take}
    energy = sum(phi[i] ** 2 for i in mask)
    phase = acb.dft([phi[i] ** 2 / energy if i in mask else 0 for i in range(n)],
                    inverse=True)
    assert all(value.imag.contains(0) for value in phase)
    phase = [n * value.real for value in phase]
    samples = [sum(value * phase[(i - k) % n] ** 2 for i, value in q.items())
               * energy / root_n for k in range(n)]
    assert all(value < a + eps for value in samples)
    return {"prime": 2*n+1, "sign": side, "offsets": ["1/16", "1/2"],
            "symbol_residual_upper": str(error), "mask_size": len(mask),
            "max_scaled_sample_upper": str(max(x.upper() for x in samples)),
            "one_sided_bound_lower": str((a+eps).lower())}


if __name__ == "__main__":
    ctx.prec = 192
    prime = 997
    saved = json.loads((HERE / "paley-uncapping-cap-loss-witnesses.json").read_text())
    witness = max((x for x in saved if x["p"] == prime), key=lambda x: x["cap"])
    theta, _, _ = PROFILE["CAPS"]["check"](witness)
    sign = PROFILE["CAPS"]["paley_sign"](prime)
    root_n = arb(len(sign)).sqrt()
    for side in (1, -1):
        lower = PROFILE["rational_ball"](theta[side][0]) / root_n
        upper = root_n / PROFILE["rational_ball"](theta[-side][0])
        print(json.dumps(replay(sign, side, lower.union(upper))), flush=True)
