# F_{r^2} = F_r[i]/(i^2 - nr), nr a nonresidue mod r. Check s(x)=chi_q(1-x) on the norm-one subgroup N and N^2.
def run(r):
    nr = next(a for a in range(2, r) if pow(a, (r-1)//2, r) == r-1)
    mul = lambda x, y: ((x[0]*y[0] + nr*x[1]*y[1]) % r, (x[0]*y[1] + x[1]*y[0]) % r)
    def pw(x, e):
        z = (1, 0)
        while e:
            if e & 1: z = mul(z, x)
            x = mul(x, x); e >>= 1
        return z
    q = r*r
    chi = lambda x: 0 if x == (0, 0) else (1 if pw(x, (q-1)//2) == (1, 0) else -1)
    els = [(a, b) for a in range(r) for b in range(r) if (a, b) != (0, 0)]
    N = [x for x in els if pw(x, r+1) == (1, 0)]
    N2 = sorted(set(mul(x, x) for x in N))
    s = lambda x: chi(((1 - x[0]) % r, (-x[1]) % r))
    sN2 = sorted(set(s(x) for x in N2 if x != (1, 0)))
    sRest = sorted(set(s(x) for x in N if x not in N2))
    allsq = all(chi(x) == 1 for x in N)
    # longest constant -1 run chi(1-z^k), k=1..L over z in Q
    g = next(x for x in els if all(pw(x, (q-1)//pp) != (1, 0) for pp in set(p for p in range(2, q) if (q-1) % p == 0 and all(p % d for d in range(2, int(p**.5)+1)))))
    best = {1: 0, -1: 0}
    z = (1, 0); g2 = mul(g, g)
    for j in range(1, (q-1)//2):
        z = mul(z, g2); y = z; k = 0; sg = s(z)
        if sg == 0: continue
        while True:
            k += 1; y = mul(y, z)
            if s(y) != sg: break
        best[sg] = max(best[sg], k)
    print(f"r={r} (r mod 4={r%4}) |N|={len(N)} N in Q:{allsq} s on N^2\\1:{sRest and sN2} s on N\\N^2:{sRest} |N^2|={len(N2)} theta_-=(r+1)/2={(r+1)//2}  longest +1 run={best[1]} longest -1 run={best[-1]} sqrt(q)={r}")
for r in (5, 7, 11, 13, 17, 19, 23, 29):
    run(r)
