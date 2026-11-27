"""Compare frozen records, R219 outputs and non-identical experiments."""
import csv
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

here=Path('research')
def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def rows(stem):
    with (here/('paley-219-'+stem+'.csv')).open() as f:
        return list(csv.DictReader(f))
def k(r):
    return r['kind'],int(r['order']),int(r['side'])
def frozen_hashes():
    manifest=json.loads(Path('coordination/round-219-inflight.json').read_text())
    records=[]
    def walk(x):
        if isinstance(x,dict):
            if 'sha256' in x and 'path' in x:
                records.append((x['path'],x['sha256']))
            records.extend(x.get('final_hashes',{}).items())
            for v in x.values():
                walk(v)
        elif isinstance(x,list):
            for v in x:
                walk(v)
    walk(manifest)
    for p,h in records:
        print('manifest',p,digest(p))
        assert digest(p)==h
    for path in sorted(Path('coordination/missions/round-219').glob('*.md')):
        for p,h in re.findall(r'^- (\S+) \(SHA-256 ([a-f0-9]{64})\)',path.read_text(),re.M):
            assert digest(p)==h
    before=json.loads(Path('coordination/shared-obligations/round-219-before.json').read_text())
    assert before['coordinator_sha256']==digest('coordination/round-218.json')
    assert before['comparison']==json.loads(Path('coordination/drafts/round-219-dependency-assessment.json').read_text())['comparison']
    print('path-addressed manifest hashes',len(records),'analysis replay',digest(here/'paley-219-audit-analysis.txt'))
def replay():
    for name,cols in [('cone',('instance','vector')),('d2',('p',)),('schur',('kind','q'))]:
        original={tuple(r[i] for i in cols):r for r in rows('zero-floor-proof-'+name)}
        rerun=rows('audit-'+name)
        assert len(original)==len(rerun)
        for r in rerun:
            s=original[tuple(r[i] for i in cols)]
            assert all(r[c]==s[c] for c in r if c!='seconds'),(name,r)
        print('matching replay excluding seconds',name,len(original))
def stats():
    steps=defaultdict(list)
    for r in rows('mass-trajectory-steps'):
        steps[k(r)].append(r)
    endpoints={k(r):r for r in rows('mass-trajectory-endpoints')}
    orig=rows('zero-floor-proof-fixed')
    new=rows('audit-fixed')
    for r in orig+new:
        key=r['kind'],int(r['q']),int(r['side'])
        if key not in steps:
            continue
        s=steps[key]
        b=int(r['b'])
        D2=float(r['norm_sq_end'])
        vals=np.array([[float(row[c]) for c in ('g','partial','energy','step_sum')] for row in s])
        ratios=[vals[-1,3]/D2,2*np.sum((vals[:-1,0]-1)**2)/D2,
                np.max(vals[:,1])/(2.5*D2), np.max(vals[:,2])/(4*D2)]
        errors=[float(s[b][c])-float(r[f]) for c,f in [('partial','sum_mass_deficit_before_b'),('energy','norm_sq_at_b'),('negative','neg_part_sq_at_b')]]
        print('budgets',key,' '.join('%.7f'%x for x in ratios),'endpoint max error',max(map(abs,errors)))
        assert max(ratios)<1
        assert max(map(abs,errors))<1e-6
    late={int(r['p']):r for r in rows('mass-trajectory-long') if int(r['t'])==131072}
    for r in new:
        p=int(r['q'])
        print('late',p,late[p]['energy'],r['norm_sq_end'],r['lp_pair_norm_sq'],r['lp_theta_minus_over_sqrt_n'],r['residual_at_end'])
    overlap=[]
    for r in rows('zero-floor-proof-cone'):
        kind,id,*orientation=r['instance'].split('_')
        key=kind,int(id),-1 if 'reverse' in orientation else 1
        if key not in endpoints:
            continue
        end=endpoints[key]
        n,b=int(r['n']),int(r['b'])
        for eta in ('0.0','0.005','0.1'):
            actual=(float(steps[key][b]['negative'])*n if eta=='0.0' else float(end['Z'+eta]))/n**(7/6)
            overlap.append(abs(actual-float(r['actual_eta'+eta+'_over_n76'])))
            assert actual>=float(r['lower_eta'+eta+'_over_n76'])-1e-8
    print('cone vs trajectory fields',len(overlap),'max deviation',max(overlap))
    for base in (10**4,10**5,10**6,10**7):
        group=[s for (kind,p,_),s in steps.items() if kind=='prime' and base<=p<base*2]
        bins=np.array([16,32,64,128])
        means=[np.mean([float(r['deficit']) for s in group for r in s[u:2*u]]) for u in bins]
        print('pooled slope',base,np.polyfit(np.log(bins),np.log(means),1)[0])
    for r in rows('zero-floor-proof-cone'):
        if r['vector'] in ('subfield_annihilator','planted_block'):
            print('capture',r['instance'],*[float(r['lower_eta'+e+'_over_n76'])/float(r['actual_eta'+e+'_over_n76']) for e in ('0.0','0.005','0.1')])
    for upper in (False,True):
        ks=[k for k in steps if k[0]=='prime' and (k[1]>10**7 if upper else k[1]<2000)]
        results=[]
        for key in ks:
            s=steps[key]
            T=int(s[0]['T'])
            r=s[4*T]
            results.append([float(r['energy'])/np.sqrt(T),float(r['negative'])/np.sqrt(T),-float(r['ymin'])/T])
        print('forms c,a,b',np.min(results,axis=0),np.max(results,axis=0))
    r=next(r for r in endpoints.values() if r['order']=='10000121')
    print('top raw',r['Z0.005'])
if __name__=='__main__':
    frozen_hashes()
    replay()
    stats()
