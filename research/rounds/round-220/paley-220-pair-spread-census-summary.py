"""Collect sorted census tables, compare both R219 archives and print descriptive statistics."""
import argparse
import csv
import json
from math import hypot,isqrt,sqrt
from pathlib import Path
from collections import Counter,defaultdict

import numpy as np

HERE = Path(__file__).resolve().parent
P = HERE / 'paley-220-pair-spread-census'


def read(tag):
    return [json.loads(line) for line in Path(f'{P}-{tag}.jsonl').read_text().splitlines()]


def csvrows(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def write(name,rows):
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with Path(f'{P}-{name}.csv').open('w') as f:
        w=csv.DictWriter(f,fields,lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def comparison(rows):
    byp={r['p']:r for r in rows}
    out=[]
    def add(archive,p,col,ours,old):
        out.append(dict(archive=archive,p=p,quantity=col,current=ours,round219=old,abs_diff=abs(ours-old)))
    for s in csvrows(HERE/'paley-219-zero-floor-proof-fixed.csv'):
        if s['kind']!='prime':
            continue
        p=int(s['q'])
        r=byp[p]
        add('fixed',p,'energy_4T',r['energy_b'],float(s['norm_sq_at_b']))
        if s['lp_pair_norm_sq']:
            for name,key in [('kappa','lp_theta_minus_over_sqrt_n'),('norm_sq','lp_pair_norm_sq')]:
                add('fixed',p,name,r[name],float(s[key]))
            add('fixed',p,'theta_plus_normalized',r['theta_plus']/sqrt(r['n']),float(s['lp_theta_plus_over_sqrt_n']))
            add('fixed',p,'relative_gap',r['gap_rel'],float(s['lp_product_over_n_minus_1']))
    for s in csvrows(HERE/'paley-219-mass-trajectory-endpoints.csv'):
        if s['kind']!='prime':
            continue
        p=int(s['order'])
        r=byp[p]
        n=r['n']
        add('endpoints',p,'root_y_4T',r['root_y_b'],float(s['root']))
        add('endpoints',p,'bulk_norm_4T',sqrt(max(0.,r['energy_b']-r['root_y_b']**2/n)),float(s['y0_l2']))
        for c,k in [('Z0.005','hinge005'),('Z0.1','hinge1')]:
            add('endpoints',p,c,r[k]*n**(7/6),float(s[c]))
            add('endpoints',p,c+'_normalized',r[k],float(s[c])/n**(7/6))
    return out


def maxval(a,k):
    r=max(a,key=lambda r:r[k])
    return f"{r[k]:.8g}@{r['p']}"


def span(a,k):
    return '/'.join(f'{f(r[k] for r in a):.9g}' for f in (min,max))


def isprime(q):
    return q==2 or (q>2 and q%2==1 and all(q%i for i in range(3,isqrt(q)+1,2)))


def summary(a,l,check,report):
    def say(*args):
        print(*args,file=report)
    say('complete',len(a),min(r['p'] for r in a),max(r['p'] for r in a),Counter(r['kind'] for r in a),Counter(r['mod8'] for r in a))
    say('proxy selection',len(l))
    for k in ('norm_sq','kappa','rho','product','deficit_minus','deficit_plus','energy_b','hinge005','hinge1'):
        say(k,'high',', '.join(f"{r[k]:.9g}@{r['p']}" for r in sorted(a,key=lambda r:-r[k])[:5]),
            'low',', '.join(f"{r[k]:.9g}@{r['p']}" for r in sorted(a,key=lambda r:r[k])[:3]))
    for k in ('gap_abs','gap_rel','schur_error','basis_error','residual'):
        r=max(a,key=lambda r:abs(r[k]))
        say('LP check',k,r['p'],r[k])
    say('minimum retained dual',min((r['min_dual'],r['p']) for r in a if r.get('min_dual') is not None))
    def bins(a,intervals):
        fit=[]
        for lo,hi in intervals:
            g=[r for r in a if lo<=r['p']<hi]
            if not g:
                continue
            rms=sqrt(np.mean([(r['product']-1)**2 for r in g]))
            rad=max(abs(r['product']-1) for r in g)
            pgeom=np.exp(np.mean(np.log([r['p'] for r in g])))
            say(lo,hi,len(g),*(maxval(g,k) for k in ('norm_sq','kappa','rho','product')),
                'product range',span(g,'product'),'rms',rms,'radius',rad,'pgeomean',pgeom,
                'norm median',np.median([r['norm_sq'] for r in g]),'max norm/n16',max(r['norm_sq']/r['n']**(1/6) for r in g))
            if lo>=256:
                fit.append((pgeom,rms,rad))
        if len(fit)>=3:
            x,y,z=np.log(fit).T
            say('descriptive exponents (rms,max)',np.polyfit(x,y,1)[0],np.polyfit(x,z,1)[0])
    bins(a,[(5,64),(64,256),(256,1024),(1024,4096),(4096,8192),(8192,16384),(16384,25001)])
    say('proxy bins')
    bins(l,[(25001,200000),(200000,2000000),(2000000,10000000),(10000000,32000001)])
    say('original 219 ladder neighborhood')
    for base in [10**5,10**6,10**7]:
        g=[r for r in l if base<=r['p']<=base+200]
        say(base,len(g),*[span(g,k) for k in ('norm_sq','kappa','rho','product','deficit_minus','deficit_plus','residual','hinge005','hinge1')],
            'cone band',min(r['rho']*r['kappa_lo'] for r in g),max(r['rho']*r['kappa_hi'] for r in g))
    for name,cond in [('subgroup>=9',lambda r:max(r['subgroup_plus'],r['subgroup_minus'])>=9),
                     ('plus>=9',lambda r:r['subgroup_plus']>=9),('minus>=9',lambda r:r['subgroup_minus']>=9),
                     ('smooth5',lambda r:r['smooth5']),('square gap<=5',lambda r:r['square_gap']<=5),
                     ('p=12q+1',lambda r:(r['p']-1)%12==0 and isprime((r['p']-1)//12)),
                     ('1mod8',lambda r:r['mod8']==1),('5mod8',lambda r:r['mod8']==5)]:
        for label,group in [('whole',a),('above4096',[r for r in a if r['p']>=4096]),('orbits',l)]:
            g=[r for r in group if cond(r)]
            if g:
                say(name,label,len(g),maxval(g,'norm_sq'),span(g,'product'),maxval(g,'product'),
                    'subgroups',maxval(g,'subgroup_plus'),maxval(g,'subgroup_minus'))
    for arc in ['fixed','endpoints']:
        g=[r for r in check if r['archive']==arc]
        say(arc,'count',len(set(r['p'] for r in g)))
        for key in dict.fromkeys(r['quantity'] for r in g):
            w=max((r for r in g if r['quantity']==key),key=lambda r:r['abs_diff'])
            say(key,w['abs_diff'],w['p'])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--partial',action='store_true')
    args=parser.parse_args()
    groups=defaultdict(list)
    for tag in ('small','selected','extended','ladder','structure','outlier'):
        for r in read(tag):
            roots=r.pop('roots')
            assert len(roots)==4*r['T']
            assert sum((hypot(v,2)+v)/2 for v in roots)/len(roots)==r['rho']
            assert r['T']**3>=r['n']>(r['T']-1)**3
            assert abs(r['kappa']*r['rho']-r['product'])<1e-13
            if 'kappa_hi' in r:
                assert r['kappa_hi']>=r['kappa_lo']-1e-12
            groups[tag].append(r)
    small=sorted(groups['small'],key=lambda r:r['p'])
    if not args.partial:
        assert [r['p'] for r in small]==[p for p in range(5,25001,4) if isprime(p)]
    proxy={r['p']:r for tag in ('ladder','structure','outlier') for r in groups[tag]}
    large=[proxy[p] for p in sorted(proxy)]
    primary={**proxy,**{r['p']:r for r in small+groups['selected']+groups['extended']}}
    for p,r in primary.items():
        if p in proxy and r['kind'].startswith('LP'):
            shadow=proxy[p]
            r['orbit8T_norm_sq']=shadow['norm_sq']
            r['orbit8T_product']=shadow['product']
            r['orbit8T_residual']=shadow['residual']
            for c in ('kappa_lo','kappa_hi'):
                r[c]=shadow[c]
            assert r['kappa_lo']-1e-10<=r['kappa']<=r['kappa_hi']+1e-10
        r['selections']='+'.join(k for k,v in groups.items() if any(s['p']==p for s in v))
    rows=[primary[p] for p in sorted(primary)]
    check=comparison(rows)
    if args.partial:
        import sys
        summary(small,large,check,sys.stdout)
    else:
        write('rows',rows)
        write('crosscheck',check)
        with Path(f'{P}-summary.txt').open('w') as f:
            summary(small,large,check,f)


if __name__=='__main__':
    main()
