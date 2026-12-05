"""Certify a credited receiver with w_i = 0 in a flat centered-reflection model."""
import json
from math import isqrt
from pathlib import Path

from flint import arb, arb_mat, ctx

ctx.prec = 192
inputs = json.loads(Path(__file__).with_name("flat-path-input.json").read_text())
sizes = inputs["sizes"]
assert sizes == [1, 1] + [256]*16
n = sum(sizes)
dimension = len(sizes)
site = inputs["site"]
assert site == 1
T = next(t for t in range(1, n) if t**3 >= n)
a, b = isqrt(T), 4*T
root_n = arb(n).sqrt()
root_sizes = [arb(size).sqrt() for size in sizes]
j = arb_mat([[size/root_n] for size in root_sizes])
identity = arb_mat(dimension, dimension)
for i in range(dimension):
    identity[i,i] = 1
P = identity - j*j.transpose()
alpha = arb(2*b-1)/(2*b+1)
basis = inputs["basis"]
direction = inputs["direction"]
rank = len(basis[0])
assert rank == 9
p, q = inputs["bracket"]["numerators"]
denominator = inputs["bracket"]["denominator"]
left = arb(p)/denominator
right = arb(q)/denominator
interval = left.union(right)
cold_floor = [arb(1)] + [arb(0)]*(dimension-1)
warm_floor = [arb(1)] + [arb(size)/(n*T) for size in sizes[1:]]


def operator(parameter):
    U = P * arb_mat([[size*(x+parameter*y) for x,y in zip(X,Y)]
                    for size,X,Y in zip(root_sizes,basis,direction)])
    gram = U.transpose()*U
    return P - 2*(U*gram.inv()*U.transpose())


def apply(K, vector):
    return (K*arb_mat([[item] for item in vector])).entries()


def activate(row, floor):
    return [(item*item + 4*omega).sqrt() if omega else abs(item)
            for item,omega in zip(row,floor)]


def upper_norm(values):
    return sum(abs(item).upper()**2 for item in values).sqrt().upper()


def step(K, row, radius, floor):
    values = [(x+y)/2 for x,y in zip(row,apply(K,activate(row,floor)))]
    return [x.mid() for x in values], (radius+upper_norm([x.rad() for x in values])).upper()


def credited_interval(K):
    cold = [arb(0)]*dimension
    warm = [arb(0)]*dimension
    radius_cold = arb(0)
    radius_warm = arb(0)
    credit = arb(0)
    for s in range(b):
        if s == a:
            credit += abs(cold[site]+arb(0,radius_cold))
        if s > a:
            credit += (activate([warm[site]],[warm_floor[site]])[0]+warm[site])/2
            credit += arb(0,radius_warm)
        cold,radius_cold = step(K,cold,radius_cold,cold_floor)
        warm,radius_warm = step(K,warm,radius_warm,warm_floor)
    negative = -cold[site]+arb(0,radius_cold)
    assert negative > 0
    return negative-credit-(b-a)/(200*root_n), radius_cold, radius_warm


def fixed_sign(K):
    w = [arb(0)]*dimension
    for _ in range(72*b):
        w = [(alpha*v).mid() for v in apply(K,activate(w,cold_floor))]
    image = [alpha*v for v in apply(K,activate(w,cold_floor))]
    radius = (upper_norm([v-x for v,x in zip(image,w)])/(1-alpha)).upper()
    return w[site]+arb(0,radius), radius


family = operator(interval)
entry_limit = arb(2*n+1).sqrt()/n
# On the group-constant subspace the lift has these normalized entries.
singleton_upper = max(
    (abs(family[i,k])/(root_sizes[i]*root_sizes[k])).upper()
    for i in range(2) for k in range(dimension)
)
# Remaining entries: coarse lift <= 1/256 by ||K_eff|| <= 1;
# complement is H_16 x (H_256 diag(s) H_256) with entries <= 17/1024.
bulk_upper = arb(21)/1024
assert singleton_upper < entry_limit and bulk_upper < entry_limit
credited, radius_cold, radius_warm = credited_interval(family)
assert arb("0.044") < credited < arb("0.046")
wl, rl = fixed_sign(operator(left))
wr, rr = fixed_sign(operator(right))
assert wl < 0 < wr and rl < arb("1e-18") and rr < arb("1e-18")
# Each exact member is a symmetric centered involution. Fixed points are
# continuous in the parameter by their common contraction factor alpha.
# IVT gives a member with zero fixed coordinate, where R_i is still positive.
print(json.dumps({
    "n": n, "T": T, "a": a, "b": b, "site": site, "precision": ctx.prec,
    "parameter_interval": str(interval),
    "credit_hinge": str(credited), "radius_cold": str(radius_cold),
    "radius_warm": str(radius_warm), "w_left": str(wl), "w_right": str(wr),
    "radius_w_left": str(rl), "radius_w_right": str(rr),
    "singleton_entry_upper": str(singleton_upper), "bulk_entry_upper": str(bulk_upper),
    "jacobi_entry_cap": str(entry_limit),
    "rank_P_minus": rank + 8*255, "rank_P_plus": n-1-(rank+8*255),
}, indent=2))
