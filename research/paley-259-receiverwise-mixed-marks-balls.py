"""Finite exact-input Arb enclosures for R259. Run with the repository .venv."""
from math import isqrt
from flint import arb, ctx


def check(p):
    assert p in (13,37,53) and p%4==1 and all(p%j for j in range(2,isqrt(p)+1))
    n=(p-1)//2
    T=next(j for j in range(1,n+1) if j**3>=n)
    a,b=isqrt(T),4*T
    gen=next(g for g in range(2,p) if len({pow(g,i,p) for i in range(p-1)})==p-1)
    sq={i*i%p for i in range(1,p)}
    symbol=[0 if x==1 else (1 if (1-x)%p in sq else -1)
            for x in (pow(gen,2*i,p) for i in range(n))]
    cos=[(arb(2*j)/n).cos_pi() for j in range(n)]
    k=[sum(symbol[i]*cos[i*j%n] for i in range(n))/n for j in range(n)]
    def K(u):
        return [sum(k[(i-j)%n]*u[j] for j in range(n)) for i in range(n)]
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))
    def root(x):
        return (x*x+4).sqrt()
    w=[arb(1)]+[arb(1)/(n*T)]*(n-1)
    warm=[arb(0)]*n
    cold=warm.copy()
    occ=warm.copy()
    data=[]
    for t in range(b):
        phi=[(x*x+4*wi).sqrt() for x,wi in zip(warm,w)]
        if t==a:
            prefix=cold.copy()
        if t>a:
            occ=[o+(x+y)/2 for o,x,y in zip(occ,warm,phi)]
            m=[x/y for x,y in zip(warm,phi)]
            qp=(phi[0]-warm[0])/2
            qm=(phi[0]+warm[0])/2
            lam=[qm*(1-z)/(qp*(1+z)+qm*(1-z)) for z in m]
            data.append((qp,qm,lam,m))
        warm=[(x+y)/2 for x,y in zip(warm,K(phi))]
        cc=[root(cold[0])]+[abs(x) for x in cold[1:]]
        cold=[(x+y)/2 for x,y in zip(cold,K(cc))]
    c=arb(b-a)/(200*arb(n).sqrt())
    gap=[arb(0)]+[-x-abs(y)-o-c for x,y,o in zip(cold[1:],prefix[1:],occ[1:])]
    assert all(x>0 or x<0 for x in gap[1:])
    g=[x if x>0 else arb(0) for x in gap]
    H=dot(g,g).sqrt()
    assert H>0
    v=[x/H for x in g]
    reps=[i for i in range(1,n//2+1) if g[i]>0]
    assert all((g[i]>0)==(g[-i]>0) for i in range(1,n))
    J=arb(0)
    ins=[]
    for j in reps:
        atom=sorted({j,(-j)%n})
        f=[v[i] if i in atom else arb(0) for i in range(n)]
        u=[x-sum(f)/n for x in f]
        ip=arb(0)
        im=arb(0)
        for it in reversed(range(len(data))):
            qp,qm,lam,m=data[it]
            h=K(u)
            mh=[x*y for x,y in zip(m,h)]
            mean=sum(mh)/n
            before=[(x+y-mean)/2 for x,y in zip(u,mh)]
            ip+=qp*sum((1+m[i])*k[i]*h[i] for i in atom)
            im-=qm*sum((1-m[i])*k[i]*h[i] for i in atom)
            if it:
                qo,mo,prev,_=data[it-1]
                r,s=dot(k,before),before[0]
                J+=(qo*(r-s)-mo*(r+s))*(prev[j]-lam[j])
            u=before
        ins.append((atom,ip,im))
    if p==37:
        assert len(ins)==1 and len(ins[0][0])==2
        assert all(arb('-0.009')<y<arb('-0.0016') for y in ins[0][1:])
    if p==13:
        assert len(ins)==1 and len(ins[0][0])==1 and arb('.00166')<J<arb('.00168')
    if p==53:
        assert arb('-.000085')<J<arb('-.000084')
    print('p',p,'J',J.str(12),'integrated (+,-)',
          [(B,ip.str(12),im.str(12)) for B,ip,im in ins])


if __name__=='__main__':
    ctx.prec=256
    for prime in (13,37,53):
        check(prime)
