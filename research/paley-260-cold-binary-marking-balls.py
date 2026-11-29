"""Outward enclosures on exact orbits. No binary64 orbit or masks are inputs."""
import json
from math import isqrt
from flint import acb, arb, ctx


def norm(x):
    return sum((z*z for z in x),arb(0)).sqrt()


def recenter(x, inherited):
    # Euclidean enclosure for a vector of point midpoints.
    return [z.mid() for z in x], (inherited+norm([z.rad() for z in x])).upper()


def inflate(x, radius):
    return [z+arb(0,radius) for z in x]


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),arb(0))


def check(p):
    n=(p-1)//2
    assert p%4==1 and all(p%j for j in range(2,isqrt(p)+1))
    gen=next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
    sq={j*j%p for j in range(1,p)}
    c=[0 if y==1 else 1 if (1-y)%p in sq else -1 for y in (pow(gen,2*j,p) for j in range(n))]
    assert c[1:]==c[:0:-1]
    T=next(j for j in range(1,n+1) if j**3>=n)
    a,b=isqrt(T),4*T
    def K(x):
        y=acb.dft(x)
        return [z.real for z in acb.dft([q*s for q,s in zip(y,c)],inverse=True)]
    def center(x):
        mean=sum(x)/n
        return [y-mean for y in x]
    def activation(x,warm):
        bulk=arb(4)/(n*T)
        return [(x[0]**2+4).sqrt()]+([(z*z+bulk).sqrt() for z in x[1:]]
                                        if warm else [abs(z) for z in x[1:]])
    def step(x,phi,r):
        return recenter([(z+y)/2 for z,y in zip(x,K(phi))],r)
    zero=arb(0)
    x=[zero]*n
    z=x.copy()
    xr=zr=zero
    occ=x.copy()
    rows=[]
    cold=[]
    for t in range(b):
        phi=activation(z,True)
        if t==a:
            prefix=inflate(x,xr)
        if t>a:
            # A_+ is 1-Lipschitz at the fixed warm width.
            occ=[s+(u+w)/2+arb(0,zr) for s,u,w in zip(occ,z,phi)]
            state=inflate(x,xr)
            cold.append(state)
            assert all(y>0 or y<0 for y in state[1:]),(p,t,'ambiguous cold slope')
            mask=[0]+[1 if y>0 else -1 for y in state[1:]]
            assert mask[1:]==mask[:0:-1]
            root=(state[0]**2+4).sqrt()
            rows.append((state[0],root,mask))
        x,xr=step(x,activation(x,False),xr)
        z,zr=step(z,phi,zr)
    end=inflate(x,xr)
    charge=arb(b-a)/(200*arb(n).sqrt())
    gap=[zero]+[-u-abs(w)-s-charge for u,w,s in zip(end[1:],prefix[1:],occ[1:])]
    assert all(y<0 or y>0 for y in gap[1:])
    S=[i for i,y in enumerate(gap) if y>0]
    g=[y if y>0 else zero for y in gap]
    H=norm(g)
    v=[y/H for y in g]
    visits=[[i for i in S if mask[i]==1] for _,_,mask in rows]
    k=K([arb(1)]+[zero]*(n-1))
    if p==137:
        assert S and not any(visits)
        u=center(v)
        plus=Q=mean=mark=boundary=zero
        for j in reversed(range(len(rows))):
            height,root,mask=rows[j]
            q=(root-height)/2
            obs=K(u)
            mh=[height/root*obs[0]]+[s*y for s,y in zip(mask[1:],obs[1:])]
            mu=sum(mh)/n
            plus+=2*q*sum(k[i]*obs[i] for i in range(1,n) if mask[i]>0)
            mean+=q*mu
            mark+=k[0]*2/root*obs[0]
            if j==len(rows)-1:
                boundary+=q*(dot(k,u)-u[0])
            u=[(x+y-mu)/2 for x,y in zip(u,mh)]
            R=dot(k,u)-u[0]
            if j:
                oldheight,oldroot,_=rows[j-1]
                Q+=((oldroot-oldheight)/2-q)*R
            else:
                boundary-=q*R
        B=dot(cold[0],u)+dot([abs(y) for y in prefix],v)
        C,D=dot(occ,v),charge*sum(v)
        residual=-B-C-D-plus-2*Q
        discrepancy=H-residual+2*boundary+mark+mean
        assert discrepancy.contains(0) and discrepancy.rad()<arb('1e-18'),discrepancy
        assert arb('.2397')<residual<arb('.2399')
        vals=dict(H=H,B=B,C=C,D=D,first_rectangle=plus,Q=Q,
                  charged_residual=residual,boundary=boundary,mark=mark,mean=mean)
        print(json.dumps(dict(p=p,generator=gen,n=n,T=T,l=a+1,b=b,eta='1/200',sites=S,
                              visit_times=[],bits=ctx.prec,
                              enclosures={k:y.str(12) for k,y in vals.items()})),flush=True)
        return
    assert len(visits[0])==2 and visits[0][1]==n-visits[0][0] and not any(visits[1:])
    i=visits[0][0]
    f=[v[j] if j in visits[0] else zero for j in range(n)]
    # The sole positive visit is at l. For both objectives only u_{l+1} is needed.
    # Fixed-negative on S first differs at l, so it shares this row exactly.
    def propagate(terminal):
        u,r=recenter(center(terminal),zero)
        Q=zero
        for j in range(len(rows)-1,0,-1):
            height,root,mask=rows[j]
            obs=K(u)
            mh=[height/root*obs[0]]+[s*y for s,y in zip(mask[1:],obs[1:])]
            pu=center(mh)
            u,r=recenter([(s+y)/2 for s,y in zip(u,pu)],r)
            oldheight,oldroot,_=rows[j-1]
            # R_+ observes k-e0, whose norm is at most two.
            observed=dot(k,u)-u[0]+arb(0,2*r)
            Q+=(oldroot-oldheight-root+height)*observed/2
        real=inflate(u,r)
        return real,inflate(K(u),r),Q
    uf,Lf,_=propagate(f)
    _,Lv,Q=propagate(v)
    height,root,mask=rows[0]
    minus=-(root+height)*sum(k[j]*Lf[j] for j in range(1,n) if mask[j]<0)
    # At l+1 the negative-terminal profile gains f: old minus new = -f.
    J=height*dot(k,uf)+root*uf[0]
    overlap=dot([y-w for y,w in zip(Lv,Lf)],Lf)
    defect=sum(cold[0][j]*Lv[j] for j in visits[0])
    vals=dict(x_old=cold[0][i],x_new=cold[1][i],gap=gap[i],H=H,
              second_rectangle=minus,J=J,Q=Q,omitted_basket=minus+2*J+2*Q,
              propagated_gram=overlap,fixed_negative_defect=defect)
    for key,y in vals.items():
        assert (y>0 or y<0) and y.rad()<arb('1e-24'),(key,y)
    print(json.dumps(dict(p=p,generator=gen,n=n,T=T,l=a+1,b=b,eta='1/200',sites=len(S),
                          sole_positive_atom=visits[0],bits=ctx.prec,
                          enclosures={k:y.str(12) for k,y in vals.items()})),flush=True)


if __name__=='__main__':
    for prime in (137,5077,6257,6673,10069):
        ctx.prec=512 if prime==137 else 160
        check(prime)
