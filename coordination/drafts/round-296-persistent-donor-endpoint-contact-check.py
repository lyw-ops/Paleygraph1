"""Replay paired cross-floor contact and the finite donor secants."""

from contextlib import redirect_stdout
from io import StringIO
from runpy import run_path

from flint import arb, ctx


ZERO, ONE = arb(0), arb(1)
TOL = arb("1e-50")


def dot(left, right):
    return sum((x*y for x, y in zip(left, right, strict=True)), ZERO)


def subtract(left, right):
    return [x-y for x, y in zip(left, right, strict=True)]


def equal(left, right):
    error = left-right
    assert error.contains(0) and abs(error).upper() < TOL, error


def activation(positive, state):
    return [2*p-x for p, x in zip(positive, state, strict=True)]


def paired_contact(state, floors, root):
    a, b = state["a"], state["b"]
    maximum = ZERO
    for early_state, early_plus in floors:
        for late_state, late_plus in floors:
            contacts, extra = ZERO, ZERO
            for k in (1, 2):
                s, t = a-k, b-k
                x, y, C, c = early_state[s], late_state[t], early_plus[s], late_plus[t]
                Dx = subtract(early_state[s+1], x)
                Dy = subtract(late_state[t+1], y)
                phi, varphi = activation(C, x), activation(c, y)
                mu, nu = sum(phi, ZERO)/(2*root), sum(varphi, ZERO)/(2*root)
                contact = dot(subtract(C, x), c)+dot(C, subtract(c, y))
                assert contact > ZERO
                end = dot(early_state[s+1], late_state[t+1])-dot(x, y)
                remainder = dot(Dx, Dy)+2*mu*nu
                equal(contact, end+remainder)
                contacts += contact
                extra += remainder
            end = dot(early_state[a], late_state[b])-dot(early_state[a-2], late_state[b-2])
            equal(contacts, end+extra)
            maximum = maximum.max(contacts/2)
    print("largest paired mean contact across floors", maximum.str(12))


def donor_secants(state, floors, donors, psi, root):
    a, b = state["a"], state["b"]
    ratio, defect = ZERO, ZERO
    for orbit, positive in floors:
        selected_loss = ZERO
        for k in (1, 2):
            s, t = a-k, b-k
            phi = activation(positive[t], orbit[t])
            earlier = activation(positive[s], orbit[s])
            dphi, dx = subtract(phi, earlier), subtract(orbit[t], orbit[s])
            next_dx = subtract(orbit[t+1], orbit[s+1])
            delta = subtract(next_dx, dx)
            mean_gap = sum(dphi, ZERO)/(2*root)
            loss = (dot(dx, dx)-dot(dphi, dphi))/2
            equal(dot(dx, dx)-dot(next_dx, next_dx),
                  dot(delta, delta)+2*mean_gap**2+loss)
            restricted = ZERO
            for j in donors:
                depth = state["U"][j]
                assert depth > ZERO and -dx[j] > depth/4
                positive_ratio = positive[s][j].max(positive[t][j])/depth
                ratio = ratio.max(positive_ratio)
                secant = dphi[j]/dx[j]
                assert secant+ONE >= ZERO or abs(secant+ONE).upper() < TOL
                defect = defect.max(abs(secant+ONE))
                equal((secant+ONE)*dx[j], 2*(positive[t][j]-positive[s][j]))
                assert (abs(secant+ONE)-8*positive_ratio).upper() < TOL
                mask = psi[j]/depth
                restricted += mask**2*(dx[j]**2-dphi[j]**2)/2
            assert restricted.lower() > -TOL and (restricted-loss).upper() < TOL
            selected_loss += restricted
        print("masked donor activation loss per illustrative lag", (selected_loss/2).str(12))
    assert ratio < arb("0.4") and defect < arb("0.581")
    print("finite maximum positive factor / |U|", ratio.str(12),
          "maximum same-floor |secant+1|", defect.str(12))


def main():
    ctx.prec = 1024
    observe = run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
    earlier = run_path("coordination/drafts/round-296-persistent-donor-depth-band-check.py")
    with redirect_stdout(StringIO()):
        case = observe(earlier["main"], ("state", "psi", "donors"))
    state, psi, donors = (case[k] for k in ("state", "psi", "donors"))
    floors = [(state["x"], state["cold"]), (state["z"], state["warm"])]
    root = arb(state["n"]).sqrt()
    paired_contact(state, floors, root)
    donor_secants(state, floors, donors, psi, root)


if __name__ == "__main__":
    main()
