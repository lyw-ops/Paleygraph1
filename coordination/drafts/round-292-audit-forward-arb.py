from runpy import run_path
from flint import arb
from math import gcd
mod=run_path("research/paley-292-joint-pooled-window-credit-verify.py")
s,fields,timing,proj,_=mod["setup"]()
K,x,y,A,n,a,b=(s[t] for t in ("K","x","z","neg","n","a","b"))
add,mul,dot,zero=(mod[t] for t in ("add","mul","dot","zero"))
z=arb(0)
low=[n//gcd(n,k)<=10 for k in range(n)]
keep=lambda v:proj(v,low)
mask=fields["mask"]
t=mul(fields["nu"],K(mul(mask,add(x[a-1],x[b-1],-1))))
kt=K([v if v!=0 and -x[b][i]>s["theta"] and -x[b][i]<=s["G"]*arb(6).sqrt()*s["theta"] else z for i,v in enumerate(t)])
odd=range(1,n,2)
avg=sum((mask[i] for i in odd),z)/len(odd)
omega=sum(((mask[i]-avg)*kt[i] for i in odd),z)
par=[1 if i%2==0 else -1 for i in range(n)]
def observe(v):
    return -omega*dot(v,par)/n
def activation_window(end):
    # Exact order two has symbol -1. Evaluate K Pi_2 at the odd class.
    return -sum((observe(A[j]) for j in range(end-2,end)),z)/2
pieces={name:[z]*n for name in ("mark","bulk","entry","Fentry","extra","source1")}
F=single=[z]*n
history={name:[z] for name in pieces}
for j in range(b):
    cold=[(x[j][0]**2+4).sqrt(),*map(abs,x[j][1:])]
    warm=[(v*v+(4 if i==0 else arb(4)/(5*n))).sqrt() for i,v in enumerate(y[j])]
    d=[(u+v)/(e+f) for u,v,e,f in zip(x[j],y[j],cold,warm)]
    rho=add(cold,mul(d,x[j]),-1)
    advance=lambda v:[w/2 for w in add(v,K(mul(d,v)))]
    high=lambda v:add(v,keep(v),-1)
    mark=K([rho[0]/2]+[z]*(n-1))
    bulk=K([z]+[v/2 for v in rho[1:]])
    inj=dict(mark=mark,bulk=bulk,entry=advance(high(x[j])),Fentry=advance(high(F)),extra=advance(high(add(x[j],F,-1))),source1=advance(high(single)))
    F=add(advance(F),mark) if j<b-2 else advance(F)
    single=add(advance(single),mark) if j==1 else advance(single)
    for name in pieces:
        pieces[name]=keep(add(advance(pieces[name]),inj[name]))
        history[name].append(observe(pieces[name]))
    for residual in add(keep(x[j+1]),add(add(pieces["mark"],pieces["bulk"]),pieces["entry"]),-1):
        zero(residual)
def endpoint(series,end):
    return (series[end-1]+series[end])/2
def paired(series):
    return endpoint(series,a)-endpoint(series,b)
values={name:paired(series) for name,series in history.items()}
B=activation_window(a)-activation_window(b)
zero(B-values["entry"]-values["mark"]-values["bulk"])
zero(values["entry"]-values["Fentry"]-values["extra"])
for end in (a,b):
    zero(activation_window(end)-sum((endpoint(history[key],end) for key in ("entry","mark","bulk")),z))
print("positive-prefix and pre-subtraction terminal activation contributions",activation_window(a).str(14),activation_window(b).str(14))
print("paired window",B.str(14))
for name,val in values.items(): print(name,val.str(14))
assert values["source1"]>arb("0.00006288") and values["mark"]+values["bulk"]<0 and B>0

