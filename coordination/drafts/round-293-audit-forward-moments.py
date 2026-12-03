from runpy import run_path
from flint import arb,ctx
from math import gcd
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    a=run_path("coordination/drafts/round-292-audit-forward-arb.py")
s=a["s"]
n,x,y,K,omega,par,B,zero,add,mul,dot=(a[k] for k in ("n","x","y","K","omega","par","B","zero","add","mul","dot"))
z=arb(0)
def divs(d):
    return [j for j in range(1,d+1) if d%j==0]
ds=divs(n)
def exactorders(v):
    rows={}
    for d in ds:
        means=[sum(v[c::d],z)/(n//d) for c in range(d)]
        row=[means[i%d] for i in range(n)]
        for j in divs(d)[:-1]:
            row=add(row,rows[j],-1)
        rows[d]=row
    return rows
lo=[d for d in ds if d//gcd(d,2)<=10]
hi=[d for d in ds if d not in lo]
def proj(v):
    rows=exactorders(v)
    return [sum((rows[d][i] for d in lo),z) for i in range(n)]
def half(v):
    return [a/2 for a in v]
g=[-omega*v/n for v in par]
tests=[[z]*n for _ in range(21)]
for end,e in [(2,1),(20,-1)]:
    for t in [end-1,end]:
        tests[t]=add(tests[t],half(g),e)
lam=full=tests[-1]
alpha=[]; slope=[]; rho=[]; F=[[z]*n]
for j in range(20):
    cold=[(x[j][0]**2+4).sqrt(),*map(abs,x[j][1:])]
    warm=[(v*v+(4 if i==0 else arb(4)/(5*n))).sqrt() for i,v in enumerate(y[j])]
    d=[(v+w)/(c+e) for v,w,c,e in zip(x[j],y[j],cold,warm)]
    slope.append(d)
    r=add(cold,mul(d,x[j]),-1)
    rho.append(r);alpha.append(r[0]/2)
    src=mul(d,F[-1])
    if j<18: src[0]+=r[0]
    F.append(half(add(F[-1],K(src))))
    for val in add(x[j+1],half(add(x[j],K(add(mul(d,x[j]),r)))),-1): zero(val)
def adj(v,d):
    return half(add(v,mul(d,K(v))))
source=Fflux=flux=direct=extra=z
edgefields=[{} for _ in range(20)]
for j in reversed(range(20)):
    d=slope[j]
    k=K(lam)
    dk=K(add(full,lam,-1))
    if j<18: source+=alpha[j]*dk[0]
    else: extra+=alpha[j]*dk[0]
    extra+=dot(rho[j][1:],dk[1:])/2
    direct+=dot(rho[j],k)/2
    leak=add(adj(lam,d),proj(adj(lam,d)),-1)
    flux+=dot(x[j],leak); Fflux+=dot(F[j],leak)
    kd=exactorders(k)
    means=[sum(d[c::2],z)/(n//2) for c in range(2)]
    dev=[val-means[i%2] for i,val in enumerate(d)]
    for f in lo:
        part=exactorders(mul(dev,kd[f]))
        for e in hi: edgefields[j][e,f]=part[e]
    full=add(tests[j],adj(full,d))
    lam=add(tests[j],proj(adj(lam,d)))
zero(Fflux-source);zero(flux-source-extra);zero(B-flux-direct)
cuts=[0,2,6,10,14,15,18,20]
xr=[exactorders(v) for v in x[:20]]
moment=z
for b0,b1 in zip(cuts,cuts[1:]):
    for weights in [[1]*(b1-b0),[2*j+1-b1-b0 for j in range(b0,b1)]]:
        den=sum(w*w for w in weights)
        if not den:continue
        def contract(series):
            return [sum((w*a for w,a in zip(weights,col)),z) for col in zip(*series)]
        for e in hi:
            X=contract([xr[j][e] for j in range(b0,b1)])
            for f in lo:
                Y=contract([edgefields[j][e,f] for j in range(b0,b1)])
                moment+=dot(X,Y)/(2*den)
assert abs(moment-arb("0.0023622301228549"))<arb("1e-16")
print("precision",ctx.prec,"low orders",lo,"high orders",hi)
for k,v in [("signed order-pair moments",moment),("non-affine remainder",flux-moment),("F contraction and common source",source),("physical bulk and suffix correction",extra),("confined work",direct),("summed physical contraction",flux)]:
    print(k,v.str(17))
