"""File provenance, census reductions, all prefix rate tests, matched proof diagnostics."""
import csv, datetime, hashlib, json, math, re
from collections import Counter
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import importlib.util

R=Path('research')
A='paley-220-audit-'
C='paley-220-pair-spread-census-'
P='paley-220-pair-spread-proof-'
def read(name):
    with (R/name).open() as f:
        return list(csv.DictReader(f))
def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def load(path):
    return json.loads(Path(path).read_text())
manifest=load('coordination/round-220-inflight.json')
hashes={}
def walk(x):
    if isinstance(x,dict):
        if 'path' in x and 'sha256' in x:
            hashes[x['path']]=x['sha256']
        hashes.update(x.get('final_hashes',{}))
        for v in x.values(): walk(v)
    if isinstance(x,list):
        for v in x: walk(v)
walk(manifest)
assert all(digest(k)==v for k,v in hashes.items())
print('manifest matched',len(hashes),[len(l['final_hashes']) for l in manifest['lanes']])
for m in Path('coordination/missions/round-220').glob('*.md'):
    pairs=re.findall(r'^- (\S+) \(SHA-256 ([a-f0-9]{64})\)',m.read_text(),re.M)
    assert all(digest(k)==v for k,v in pairs)
    print(m.name,len(pairs))
s=load('coordination/shared-obligations/round-220-before.json')
assert digest('coordination/round-219.json')==s['coordinator_sha256']
assert s['comparison']==load('coordination/drafts/round-220-dependency-assessment.json')['comparison']
for lane in manifest['lanes']:
    print(lane['call_id'],datetime.datetime.fromtimestamp(lane['started_utc_epoch'],datetime.timezone.utc))
allrows=read(C+'rows.csv')
rows={int(r['p']):r for r in allrows}
assert len(rows)==len(allrows)
sieve=np.ones(25001,bool)
sieve[:2]=False
for k in range(2,159):
    if sieve[k]: sieve[k*k::k]=False
ps=[p for p in range(5,25001,4) if sieve[p]]
assert sorted(p for p in rows if p<=25000)==ps
print('complete',len(ps),ps[-1],Counter(rows[p]['kind'] for p in ps))
def vals(group,k):
    return np.array([float(rows[p][k]) for p in group])
for k in ('norm_sq','kappa','rho','product','energy_b','hinge005','hinge1','deficit_minus','deficit_plus'):
    v=vals(ps,k)
    print(k,[(ps[j],v[j]) for j in np.argsort(-v)[:5]],'low',ps[v.argmin()],min(v))
edges=[5,64,256,1024,4096,8192,16384,25001]
stats=[]
for a,b in zip(edges,edges[1:]):
    group=[p for p in ps if a<=p<b]
    v=vals(group,'product')-1
    fit=(np.log(group).mean(),np.log(np.mean(v*v))/2,np.log(max(abs(v))))
    stats.append(fit)
    print('bin',a,len(group),1+v.min(),1+v.max(),np.exp(fit[1]),np.median(vals(group,'norm_sq')),max(vals(group,'norm_sq')/vals(group,'n')**(1/6)))
x,y,z=np.array(stats[-5:]).T
print('fit',np.polyfit(x,y,1)[0],np.polyfit(x,z,1)[0])
def smooth(n):
    for d in (2,3,5):
        while n%d==0: n//=d
    return n==1
for name,f in [('plus',lambda p:int(rows[p]['subgroup_plus'])>=9),('minus',lambda p:int(rows[p]['subgroup_minus'])>=9),
               ('smooth',lambda p:smooth((p-1)//2)),('square',lambda p:p-math.isqrt(p)**2<=5),
               ('12q',lambda p:p%12==1 and sieve[(p-1)//12])]:
    group=[p for p in ps if f(p)]
    v=vals(group,'norm_sq')
    print('family',name,len(group),group[v.argmax()],max(v),np.ptp(vals(group,'product')),min(vals(group,'product')),max(vals(group,'product')),
          min(vals([p for p in group if p>=4096],'product')),max(vals([p for p in group if p>=4096],'product')))
# Reconstruct all prefix means only from saved signed roots, even on the top rung.
endpoint=[]; prefix=[]; energies=[]; meanerr=0; proxy_endpoint=[]; nested=[]
for path in R.glob(C+'*.jsonl'):
    for line in path.open():
        r=json.loads(line)
        p=r['p']; T=r['T']
        roots=np.array(r['roots'])
        assert len(roots)==4*T
        N=np.arange(1,len(roots)+1)
        rho=np.cumsum((np.hypot(roots,2)+roots)/2)/N
        meanerr=max(meanerr,abs(rho[-1]-r['rho']))
        if r['kind'].startswith('LP'):
            x=r['norm_sq']; prod=r['kappa']*rho
            eps=2*np.sqrt(x*(x+1))/N
            used=np.maximum(prod-1,1/prod-1)/eps
            prefix.append((max(used),p,int(1+np.argmax(used))))
            endpoint.append((used[-1],p))
            energies.append((r['energy_b']/(4*x),p))
            for eta,col in ((.005,'hinge005'),(.1,'hinge1')):
                nested.append(r[col]*r['n']**(1/6)-r['energy_b'])
        else:
            proxy_endpoint.append(p)
print('rate endpoint,prefix,energy_fraction_max,hinge_minus_energy_max,meanerr',len(endpoint),max(endpoint),max(prefix),max(energies),max(nested),meanerr)
top=[p for p in rows if p>1e7]
print('top saved',len(top),min(vals(top,'rho')*vals(top,'kappa_lo')),max(vals(top,'rho')*vals(top,'kappa_hi')))
for k in ('norm_sq','product','rho','energy_b','deficit_minus','deficit_plus','hinge005','hinge1','residual'):
    print('top',k,min(vals(top,k)),max(vals(top,k)))
extra=[p for p in rows if p>25000 and rows[p]['kind'].startswith('LP')]
print('large overlap',len(extra),[(k,max(abs(vals(extra,k)-vals(extra,'orbit8T_'+k)))) for k in ('norm_sq','product')])
for tag,keys in [('sectionE',['p','vector']),('pairs',['instance','floor','pair']),('capped',['instance','cap']),('planted',['n','alpha_target','seed']),
                 ('peaks',['instance']),('squares',['r']),('profile',['instance','floor_exponent']),('cocliques',['r'])]:
    exact=lambda r:tuple(r[k] for k in keys)
    orig={exact(r):r for r in read(P+tag+'.csv')}
    replay=read(A+tag+'.csv')
    diff=0; worst=(0,'')
    for r in replay:
        ref=orig[exact(r)]
        for k in r.keys()-{'seconds'}:
            if r[k]!=ref[k]:
                diff+=1
                worst=max(worst,(abs(float(r[k])-float(ref[k])),k))
    print('replay',tag,len(replay),len(orig),diff,worst)
for p in (1009,1013,4861,10009,100049,100069,1000033):
    r=rows[p]
    only=lambda tag:[v for v in read(P+tag+'.csv') if v.get('instance')==f'prime_{p}' or v.get('p')==str(p)]
    opt=[v for v in only('pairs') if v['pair']=='lp_optimal' and v['floor']=='0']
    peak=only('peaks'); E=only('sectionE'); floor=only('profile')
    print('shared',p,r['kind'],*[float(r[k]) for k in ('norm_sq','kappa','rho','energy_b')],
          'opt,peak,root,4T differences',
          float(opt[0]['pair_norm_sq'])-float(r['norm_sq']) if opt else None,
          float(peak[0]['norm_sq'])-float(r['norm_sq']) if peak else None,
          float(E[0]['rho_b'])-float(r['rho']) if E else None,
          float(floor[0]['zero_floor_energy_at_b'])-float(r['energy_b']) if floor else None)
e=read(P+'sectionE.csv')
print('Section E max residual,min slack,max scaled difference',max(abs(float(r['pairing_residual'])) for r in e),min(float(r['min_slack']) for r in e),max(abs(float(r['abs_m_minus_rho_b']))*math.sqrt(int(r['T'])) for r in e))
for k in ('u_L4_gap_lhs_over_sqrtL_norm','v_L4_gap_lhs_over_sqrtL_norm'):
    print('peak',k,max((float(r[k]),r['instance']) for r in read(P+'peaks.csv') if r[k]))
for k in ('max_identity_residual','min_slack_of_bound_t_ge_1'):
    print('pairs',k,(max if k=='max_identity_residual' else min)(float(r[k]) for r in read(P+'pairs.csv')))
for k in ('small','upper'):
    v=np.loadtxt(R/(A+k+'.txt'))
    print('independent',k,len(v),np.abs(v[:,1:7]).max(axis=0))
print('rankings byte identical',digest(R/(A+'rankings.txt'))==digest(R/(C+'summary.txt')))
for tag in ('fixed','endpoints'):
    cross=[r for r in read(C+'crosscheck.csv') if r['archive']==tag]
    print('old rows',tag,len(set(r['p'] for r in cross)))
for p in (29,97):
    spec=importlib.util.spec_from_file_location('inde',R/(A+'independent.py'))
    ind=importlib.util.module_from_spec(spec);spec.loader.exec_module(ind)
    s=ind.character(p);n=len(s);h=n//2
    for sign in (1,-1):
        js=np.flatnonzero(s[:h+1]==sign)
        Cmat=np.cos(2*np.pi*np.outer(np.arange(1,h+1),js)/n)
        kwargs=dict(A_ub=-Cmat,b_ub=np.ones(h),bounds=(None,None))
        opt=linprog(-np.ones(len(js)),**kwargs)
        kwargs.update(A_eq=[np.ones(len(js))],b_eq=[-opt.fun])
        widths=[-linprog(-e,**kwargs).fun-linprog(e,**kwargs).fun for e in np.eye(len(js))]
        print('face width',p,sign,max(widths))

