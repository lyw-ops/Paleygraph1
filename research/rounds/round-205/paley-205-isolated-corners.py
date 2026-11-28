from collections import defaultdict
from fractions import Fraction as R
from itertools import product
from math import sqrt, floor, ceil
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
from flint import arb,ctx
ctx.prec = 144
S=10**12

def field_data(p, poly):
    e=len(poly)
    els=list(product(range(p), repeat=e))
    one=(1,)+(0,)*(e-1)
    def mul(u,v):
        w=[0]*(2*e-1)
        for i,a in enumerate(u):
            for j,b in enumerate(v): w[i+j]+=a*b
        for k in range(2*e-2,e-1,-1):
            for j,a in enumerate(poly): w[k-e+j]-=a*w[k]
        return tuple(a%p for a in w[:e])
    def sub(u,v): return tuple((a-b)%p for a,b in zip(u,v))
    sq={mul(u,u) for u in els if any(u)}
    def chi(u): return 0 if not any(u) else (1 if u in sq else -1)
    for gen in reversed(els):
        if not any(gen): continue
        orbit=[one]
        u=gen
        while u!=one:
            orbit.append(u)
            assert len(orbit)<len(els)
            u=mul(u,gen)
        if len(orbit)==len(els)-1: break
    else: raise AssertionError
    s=np.array([chi(sub(one,t)) for t in orbit])
    n=len(s)//2
    lifts=np.fft.fft(s)
    x=np.fft.fft(s[::2])
    assert np.max(np.abs(lifts[1:n]-np.conjugate(lifts[n+1:])))<1e-10
    assert max(np.abs(x[1:]-lifts[1:n].real))<1e-10
    # Direct augmented-line integer lower witness, with a nonsquare slope.
    v=[(u,sub(one,mul(gen,u))) for u in sq if sub(one,mul(gen,u)) in sq]
    v.append((next(iter(sq-{x for x,_ in v})),one))
    assert len(v)==n//2+1 and len(set(a for a,b in v))==len(set(b for a,b in v))==len(v)
    assert all(min(chi(sub(a,c)),chi(sub(b,d)))<0 for i,(a,b) in enumerate(v) for c,d in v[:i])
    return s[::2],x.real

def make(s,p,e):
    n=len(s)
    keys=[min(sgn*j*p**k%n for sgn in [-1,1] for k in range(e)) for j in range(n)]
    groups=defaultdict(list)
    for i in range(1,n):
        for j in range(1,n):
            if min(s[i],s[j])<0: groups[tuple(sorted((keys[i],keys[j])))].append((i,j))
    coords=np.array(list(product(range(n),repeat=2))).T
    # Fourier enclosures for every pair of frequencies, using Arb cosines.
    lo=[]; hi=[]
    for a in range(n):
        v=(arb.pi()*2*a/n).cos()*S
        lo.append(int(v.lower().floor().unique_fmpz()))
        hi.append(int(v.upper().ceil().unique_fmpz()))
    lo=np.array(lo);hi=np.array(hi)
    lows=[]; highs=[]; margins=[]; counts=[]
    for pts in groups.values():
        uv=np.array(pts)
        phase=uv@coords%n
        lows.append(lo[phase].sum(axis=0)); highs.append(hi[phase].sum(axis=0))
        margins.append(np.bincount(uv[:,0],minlength=n)[1:])
        counts.append(len(pts))
    return np.array(lows).T,np.array(highs).T,np.array(margins).T,np.array(counts)

def cert(model,t=None,nonnegative=False,ends=None):
    lo,hi,B,c=model
    n=len(B)+1
    lower=-hi; upper=-lo
    rhs=[R(1)]*len(lo)
    if t is not None:
        if ends is None:
            slope, intercept=R(0),2-R(n)/t
        else:
            aa,bb=ends
            slope=R(n)/(aa*bb);intercept=2-R(n)/aa-R(n)/bb
        sl=np.array([floor(S*slope*int(z)) for z in c])
        sh=np.array([ceil(S*slope*int(z)) for z in c])
        lower=np.vstack([lower,sl-B*S,B*S]); upper=np.vstack([upper,sh-B*S,B*S])
        rhs.extend([-slope-intercept]*len(B)+[R(1)]*len(B))
    nonnegative=nonnegative or t is not None
    mat=(upper+lower)/(2.*S)
    # Keep a single row for identical inequalities when proposing the LP solution.
    idx=np.unique(np.column_stack([mat,np.array(rhs,float)]),axis=0,return_index=True)[1]
    ans=linprog(-c,A_ub=mat[idx],b_ub=np.array(rhs,float)[idx],bounds=(0 if nonnegative else None,None),method="highs")
    assert ans.success,ans.message
    y=[(int(i),max(0,round(-z*S))) for i,z in zip(idx,ans.ineqlin.marginals) if -z*S>0.5]
    # Outward residual c - A^T y, independently of any LP tolerances.
    dual=1+sum(R(w,S)*rhs[i] for i,w in y)
    for j,cj in enumerate(c):
        lowres=int(cj)*S*S-sum(w*int(upper[i,j]) for i,w in y)
        highres=int(cj)*S*S-sum(w*int(lower[i,j]) for i,w in y)
        dual+=R(max(0 if nonnegative else -lowres,highres),S*S)
    z=[round(float(v)*S) for v in ans.x]
    assert not nonnegative or min(z)>=0
    eigen=sum((lo[:,j] if w>=0 else hi[:,j]).astype(object)*w for j,w in enumerate(z))
    den=max(S,ceil(R(-min(eigen),S)))
    gain=sum(int(cj)*w for cj,w in zip(c,z))
    if t is not None:
        rows=B.astype(object)@z
        den=max(den,max(rows))
        def ok(e): return (min(rows)-2*e)*(e+gain)+n*e*e>=0
        if not ok(den):
            a,b=den,max(2*den,2*gain)
            assert ok(b)
            while b-a>1:
                m=(a+b)//2
                if ok(m): b=m
                else: a=m
            den=b
        assert ok(den) and max(rows)<=den
    return R(den+gain,den),max(t,dual) if t is not None else dual

def tests(q,p,poly):
    s,x=field_data(p,poly);n=len(s);r=sqrt(q); d=(n//2)-1
    U=(s==1).astype(float);V=(s==-1).astype(float); A0=2.31;B0=-0.71
    row=A0*(np.outer(U,V)+np.outer(V,U))+B0*np.outer(V,V);row[0,0]=1
    ff=np.fft.fft2(row)
    a=(B0-2*A0)/4;b=B0/4;g=2*b-a
    F=1+g+b*(x[1:,None]+x[None,1:])+a*x[1:,None]*x[None,1:]
    G=1+(n-1)*a-(2*n-1)*b-((n-1)*b+a)*x[1:]
    k=1-n*(n-2)*a+2*n*(n-1)*b
    assert max(np.max(abs(ff[1:,1:]-F)),np.max(abs(ff[0,1:]-G)),np.max(abs(ff[1:,0]-G)),abs(ff[0,0]-k))<1e-8
    # Independent aggregate program directly in coupling entries.
    v=np.fft.fft(U).real
    Rmat=sparse.kron(sparse.eye(n),np.ones((1,n)))
    Cmat=sparse.kron(np.ones((1,n)),sparse.eye(n))
    eq=sparse.vstack([Rmat,Cmat,sparse.csr_matrix(np.outer(v,v).reshape(1,-1))])
    cost=np.zeros(n*n);cost[0]=-n
    ag=linprog(cost,A_eq=eq,b_eq=np.r_[np.ones(2*n),0],bounds=(0,None),method="highs")
    assert ag.success,ag.message
    xx=np.sort(v[1:]);yy=np.sort(v)
    M0=d*d+xx@xx[::-1];M1=yy@yy[::-1]
    agvalue=n if M0<1e-10 else n*(-M1)/(M0-M1)
    assert abs(-ag.fun-agvalue)<1e-7
    # Actual sign family in A and B, using direct Fourier basis columns.
    A=np.fft.fft2(np.outer(U,V)+np.outer(V,U)).real
    BB=np.fft.fft2(np.outer(V,V)).real
    ab=np.column_stack([A.ravel(),BB.ravel()])
    f=linprog(-ab[0],A_ub=-ab,b_ub=np.ones(n*n),bounds=(None,None),method="highs")
    assert f.success
    print("q",q,"family %.9f agg-direct %.9f extrema %.7f %.7f"%(1-f.fun,-ag.fun,min(x[1:]),max(x[1:])),flush=True)
    if q in (37,125):
        model=make(s,p,len(poly))
        t=R("52.772155") if q==125 else R("15.312335")
        for tag,kw in [("ordinary",{}),("nonnegative",{"nonnegative":True}),("overlap",{"t":t})]:
            lb,ub=cert(model,**kw)
            print(tag, "outward",floor(lb*10**8)/10**8,ceil(ub*10**8)/10**8,flush=True)

from itertools import combinations
from flint import fmpq
import ast
from pathlib import Path
audit=ast.parse(Path("research/paley-204-audit-matching.py").read_text())
words=next(ast.literal_eval(a.value) for a in audit.body if isinstance(a,ast.Assign) and any(isinstance(z,ast.Name) and z.id=="WITNESSES" for z in a.targets))
for q,p,poly in [(5,5,[0]),(13,13,[0]),(17,17,[0]),(25,5,[2,0]),(29,29,[0]),(37,37,[0]),(41,41,[0]),(49,7,[1,0]),(125,5,[1,1,0])]:
    n=(q-1)//2;e=len(poly)
    s,x=field_data(p,poly);d=n//2-1
    cs=[arb.cos_pi_fmpq(fmpq(2*j,n)) for j in range(n)]
    eig=[sum((cs[j*k%n] for j in range(n) if s[j]==1),arb(0))*S for k in range(n)]
    def rev(v):
        pp=list(zip(sorted(int(z.lower().floor().unique_fmpz()) for z in v),sorted(int(z.upper().ceil().unique_fmpz()) for z in v)))
        products=[(a*c,a*d,b*c,b*d) for (a,b),(c,d) in zip(pp,reversed(pp))]
        return sum(map(min,products)),sum(map(max,products))
    f0,f1=[val+(d*S)**2 for val in rev(eig[1:])]
    if f1<=0: ag=(n,n)
    else:
        h0,h1=rev(eig);assert h1<0
        ag=(R(n*(-h1),max(f1,0)-h1),R(n*(-h0),max(f0,0)-h0))
    if q==125: print("aggregate interval 125",floor(ag[0]*10**8)/10**8,ceil(ag[1]*10**8)/10**8)
    else:assert ag==(n,n)
    if q in (25,49):
        def unpack(t):return [t//(p**k)%p for k in range(e)]
        def pack(a):return sum((v%p)*p**k for k,v in enumerate(a))
        def sqr(t):
            a,b=unpack(t);return pack([a*a-poly[0]*b*b,2*a*b-poly[1]*b*b])
        sq={sqr(z) for z in range(1,q)}
        def diff(a,b):return pack([z-w for z,w in zip(unpack(a),unpack(b))])
        W=words[q]
        assert len({a for a,b in W})==len({b for a,b in W})==len(W)
        assert all(a in sq and b in sq for a,b in W)
        assert all(diff(a,c) not in sq or diff(b,d) not in sq for (a,b),(c,d) in combinations(W,2))
        assert len(W)==((p+1)//2)**2
        print("square checked words",q,len(W))
    if q in (13,25,49):
        ext={13:(-3,3),25:(-5,5),49:(R(-20,3),7)}[q];a,b=map(R,ext)
        modes=[sum(int(val)*cs[k*j%n] for j,val in enumerate(s)) for k in range(1,n)]
        if q in (13,25):
            assert any(u==int(a) for u in modes) and any(u==int(b) for u in modes)
            if q==13: assert all(u>=-3 and u<=3 for u in modes)
        else: assert all(3*u>=-20 for u in modes)
        lines=[(u*v-1,2+u+v) for u,v in [(a,a),(a,b),(b,b)]]+[(n-1-u,1-2*n-(n-1)*u) for u in (a,b)]+[(-n*(n-2),2*n*(n-1))]
        vals=[]
        for (h,k),(j,l) in combinations(lines,2):
            det=h*l-j*k
            if det:
                A,B=R(k-l,det),R(j-h,det)
                if all(1+u*A+v*B>=0 for u,v in lines): vals.append(1+lines[-1][0]*A+lines[-1][1]*B)
        print("rational corner optimum",q,max(vals))
    if q in (17,29,37,41,125):
        model=make(s,p,e)
        keys=[min(sgn*j*p**k%n for sgn in [-1,1] for k in range(e)) for j in range(n)]
        idx={}
        for i in range(1,n):
            for j in range(1,n):
                if min(s[i],s[j])<0:
                    key=tuple(sorted((keys[i],keys[j])));v=(max(s[i],s[j])>0)
                    assert idx.setdefault(key,v)==v
        mask=np.array(list(idx.values()))
        model2=[np.column_stack([ar[:,mask].sum(axis=1),ar[:,~mask].sum(axis=1)]) for ar in model[:3]]+[np.array([model[3][mask].sum(),model[3][~mask].sum()])]
        l,h=cert(model2)
        print("interval family",q,floor(l*10**8)/10**8,ceil(h*10**8)/10**8)
        if q==41:
            for nn in [False,True]:
                l,h=cert(model,nonnegative=nn);print("41",nn,floor(l*10**8)/10**8,ceil(h*10**8)/10**8)
