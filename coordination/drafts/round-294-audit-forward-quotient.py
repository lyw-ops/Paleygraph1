from runpy import run_path
from contextlib import redirect_stdout
from io import StringIO
from flint import arb,ctx
ctx.prec=1024
Z=arb(0)
B=run_path("research/paley-292-joint-pooled-window-credit-verify.py")
field=run_path("research/paley-281-signed-even-bottom-overlap-check.py")["returned_fields"]
with redirect_stdout(StringIO()):
    f=field(B["run"],["s","y","tests","a","m","b","n","x","mark_test","F","cap","physical_mark","heavy","spatial","slopes"])
y,n,m,a,ts=f["y"],f["n"],f["m"],f["a"],f["tests"]
half=n//2
sgn=f["s"]["symbol"][half]
floor=arb(1)/(5*n)
support=f["s"]["S"]
zero=B["zero"]
ct=[(sum(row[::2],Z)-sum(row[1::2],Z)) for row in ts]
ct=ct[:m]+[sum(ct[m:],Z)]
def positive(x):
    if x>0:return True
    assert x<=0
    return False
def largest(xs):
    out=Z
    for x in xs:out=out.max(x)
    return out
def sums(row,prior,sign,indices,s):
    vals=[(i,sign*row[i]) for i in indices if positive(sign*row[i])]
    elig=[(i,v) for i,v in vals if not (sign==1 and s>a and i in support)]
    fresh=[i for i,v in elig if prior is not None and not positive(sign*prior[i])]
    if fresh:
        removed=largest([v+largest([u for j,u in elig if j!=i]) for i,v in elig if i in fresh])
    else:removed=largest([v for i,v in elig])
    return sum((v for i,v in vals),Z),sum((v for i,v in elig),Z)-removed,len(fresh)>0
# A pure order-two state has values (+x,-x). Each source below is advanced
# independently forward to every later gathered test on the physical slopes.
gam=[];src=[];mass=[];fresh_count=mixed=0
for s in range(m):
    row=y[s]
    p=(sum(row[::2],Z)/half,sum(row[1::2],Z)/half)
    zero(p[0]+p[1])
    ds=[];rs=[];us=[];vs=[]
    for c in range(2):
        ids=range(c,n,2)
        total1,trim1,r1=sums(row,y[s-1] if s else None,1,ids,s)
        total2,trim2,r2=sums(row,y[s-1] if s else None,-1,ids,s)
        fresh_count+=bool(r1 or r2)
        u,v=total1.min(total2),trim1.min(trim2)
        if s:
            assert v>0 and u>v
            mixed+=1
        us.append(u);vs.append(v)
        bumps=sum(((row[i]**2+4*floor).sqrt()-abs(row[i]) for i in ids),Z)/half
        t=abs(p[c])+bumps-2*floor.sqrt()
        if s:
            ds.append(t/p[c] if abs(t)<abs(p[c]) else p[c]/t)
        else:ds.append(Z)
        rs.append(t-ds[-1]*p[c])
        zero(rs[-1]**2-(1-ds[-1]**2)*(t**2-p[c]**2).max(Z))
    g=(1+sgn*(ds[0]+ds[1])/2)/2
    gam.append(g); mass.append((us,vs))
    mark=(row[0]**2+4).sqrt()-(row[0]**2+4*floor).sqrt()
    src.append([sgn*(us[0]-us[1])/(2*half),sgn*(vs[0]-vs[1])/(2*half),sgn*(rs[0]-rs[1])/4,sgn*mark/(4*half)])
    zero(g*p[0]+src[-1][0]+src[-1][2]+src[-1][3]-sum(y[s+1][::2],Z)/half)
response=[]; per=[]
for s in range(m):
    amp=arb(1);r=Z
    for j in range(s+1,m+1):
        r+=ct[j]*amp
        if j<m:amp*=gam[j]
    response.append(r)
    per.append([r*v for v in src[s]])
total=[sum(col,Z) for col in zip(*per)]
cost=sum((abs(r)/(2*half)*sum((u-v for u,v in zip(*uv)),Z) for r,uv in zip(response,mass)),Z)
suffix=sum((B["dot"](ts[j],B["add"](f["x"][j],f["x"][m],-1)) for j in range(m+1,f["b"]+1)),Z)
warm=sum((B["dot"](ts[j],y[min(m,j)]) for j in range(f["b"]+1)),Z)
coldwarm=sum((B["dot"](ts[j],B["add"](f["x"][min(j,m)],y[min(j,m)],-1)) for j in range(f["b"]+1)),Z)
zero(warm-total[0]-total[2]-total[3])
zero(f["heavy"]-suffix-coldwarm-total[0]-total[2]-total[3])
s=17
assert all(y[s][i]<0 for i in support)
assert per[s][0]>0 and per[s][1]>0
print("physical parity eigenvalue, nonempty hinge sites, strictly mixed visits, fresh cells",sgn,len(support),mixed,fresh_count)
for name,v in zip(["mix","trim","floor","mark","abs deletion","prefix","late trim","17 full","17 trim","suffix","cold minus warm","warm","overall"],total+[cost,sum((v[0] for v in per[:2]),Z),sum((v[1] for v in per[2:]),Z),*per[s][:2],suffix,coldwarm,warm,f["heavy"]+f["spatial"]+f["physical_mark"]]):
    print(name,v.str(18))

