"""Validate the three main CSVs and emit the report's summary statistics."""
import csv
import json
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PREFIX = 'paley-219-mass-trajectory-'
SUFFIX = {'prime':'primes','square':'squares','walsh':'walsh'}
ETAS = ('0.005','0.02','0.05','0.1')


def read(stem):
    with (HERE / (stem+'.csv')).open() as f:
        return list(csv.DictReader(f))


def key(row):
    return row['kind'],int(row['order']),int(row['side'])


def span(arr):
    return f'{np.min(arr):.8g}..{np.max(arr):.8g}'


def slope(x,y):
    return np.polyfit(np.log(x),np.log(y),1)[0]


def main():
    groups = defaultdict(list)
    steps = read(PREFIX+'steps')
    for row in steps:
        groups[key(row)].append(row)
    assert len(groups) == 40
    data = {}
    for k,rows in groups.items():
        fields = {name:np.array([float(r[name]) for r in rows]) for name in rows[0] if name!='kind'}
        T = int(rows[0]['T'])
        assert np.array_equal(fields['t'],np.arange(16*T+1))
        assert all(np.isfinite(arr).all() for arr in fields.values())
        assert np.max(np.abs(np.diff(fields['partial'])-fields['deficit'][:-1])) < 1e-12
        assert np.max(np.abs(fields['energy']-2*fields['partial']+fields['step_sum'])) < 1e-8
        data[k]=fields
    bulk = read(PREFIX+'bulk')
    endrows = read(PREFIX+'endpoints')
    ends = {key(r):r for r in endrows}
    assert set(ends)==set(groups) and len(ends)==len(endrows)
    for r in bulk:
        d=data[key(r)]
        t=int(r['t'])
        assert d['ymin'][t]-1e-12<=float(r['q0.01'])<=float(r['q0.99'])<=d['ymax'][t]+1e-12
        assert float(r['m2'])*(float(r['n'])-1)/float(r['n'])<=d['energy'][t]+1e-10
    print('Rows steps,bulk,endpoints',len(steps),len(bulk),len(ends))
    for fam,name in SUFFIX.items():
        saved = {(int(r.get('char',r.get('m_side'))),int(r.get('side',1))):r
                 for r in read('paley-218-tail-scaling-'+name)}
        matches = []
        for (kind,order,side),r in ends.items():
            if fam!=kind:
                continue
            old=saved[order,side]
            assert int(r['n'])==int(old['n']) and int(r['t'])==int(old['b'])
            delta=[abs(float(r[c])-float(old[c])) for c in r if c.startswith('y0_')]
            matches.extend((v,order,side,c) for v,c in zip(delta,[c for c in r if c.startswith('y0_')]))
            hinges=[float(r['Z'+eta]) for eta in ETAS]
            assert np.all(np.diff(hinges)<=0) and hinges[-1]>=0
        print('R218 differences',fam,len(matches),max(matches))
    print('max kernel error',max(float(r['kernel_check']) for r in endrows if r['kernel_check']))
    print('max energy identity',max(float(r['max_energy_identity']) for r in endrows))
    replay_differences = defaultdict(list)
    for fname in ('primes','controls'):
        with (HERE/f'paley-218-audit-{fname}.jsonl').open() as f:
            for old in map(json.loads,f):
                kind = old['kind'].split('-')[0]
                order = old.get('m_side',old.get('r',old.get('q')))
                k = (kind,order,old['side'])
                if k not in ends:
                    continue
                n,b,d = old['n'],old['b'],old['d']
                for field,ref in (('energy','z0b_sq'),('negative','x_l2sq_over_n'),
                                  ('partial','sum_1_minus_g2_zero')):
                    replay_differences[field].append(abs(data[k][field][b]-old[ref]))
                for eta in ETAS:
                    raw=float(ends[k]['Z'+eta])
                    replay_differences['Z/(d^2 sqrt n)'].append(abs(raw/(d*d*n**0.5)-old['zcond_'+eta]))
    print('audit endpoint errors',[(k,len(v),max(v)) for k,v in replay_differences.items()])
    late = read(PREFIX+'long')
    for r in late:
        p,t=int(r['p']),int(r['t'])
        d=data['prime',p,1]
        if t<len(d['t']):
            for col in ('energy','negative','ymin','ymax','g','partial','step'):
                assert abs(d[col][t]-float(r[col])) < 1e-9

    primes = sorted(k for k in data if k[0]=='prime')
    bins = [primes[i:i+4] for i in range(0,len(primes),4)]
    def at(k,name,factor):
        d=data[k]
        return d[name][int(factor*d['T'][0])]
    noise_rows = []
    for chunk in bins:
        size = np.mean([data[k]['n'][0] for k in chunk])
        print('\nprime rung',chunk[0][1],size)
        for label,arr in [
            ('S4',[at(k,'partial',4) for k in chunk]),('S16',[at(k,'partial',16) for k in chunk]),
            ('peakS',[data[k]['partial'].max() for k in chunk]),
            ('Splus4',[np.maximum(data[k]['deficit'][:int(4*data[k]['T'][0])],0).sum() for k in chunk]),
            ('E4',[at(k,'energy',4) for k in chunk]),('E16',[at(k,'energy',16) for k in chunk]),
            ('neg4',[at(k,'negative',4) for k in chunk]),('absmin4',[-at(k,'ymin',4) for k in chunk]),
            ('half speed budget',[at(k,'step_sum',4)/2 for k in chunk])]:
            print(label,span(arr),'mean',np.mean(arr),'width',np.ptp(arr))
        print('S4 within-class gaps',*[np.ptp([at(k,'partial',4) for k in chunk if k[1]%8==res])
                                           for res in (1,5)])
        for eta in ETAS:
            print('Z/n^(7/6)',eta,span([float(ends[k]['Z'+eta])/data[k]['n'][0]**(7/6) for k in chunk]))
        L=min(len(data[k]['t']) for k in chunk)
        D=np.stack([data[k]['deficit'][:L] for k in chunk])
        print('Pooled initial slopes at 2..8,8..16,16..32',
              *[slope(np.arange(i,j+1),D.mean(0)[i:j+1]) if (D.mean(0)[i:j+1]>0).all() else None
                for i,j in ((2,8),(8,16),(16,32))])
        print('dyadic u, mean, rms, between-prime rms, neg fraction')
        for u in (8,16,32,64,128,256,512,1024,2048):
            if 2*u>L:
                continue
            A=D[:,u:2*u]
            noise=np.mean((A-A.mean(axis=0))**2)**0.5
            print(u,A.mean(),np.mean(A*A)**0.5,noise,np.mean(A<0))
            noise_rows.append((size,u,noise))
        if chunk==bins[-1]:
            for start,stop in ((16,128),(32,128),(32,256),(64,256)):
                us=2**np.arange(int(np.log2(start)),int(np.log2(stop))+1)
                avgs=[D[:,u:2*u].mean() for u in us]
                print('signed bin slope',us,avgs,slope(us,avgs) if min(avgs)>0 else None)
            print('fixed times: t,g,E,neg,step,S')
            for t in (1,4,8,16,32,64,128,256):
                print(t,*[np.mean([data[k][name][t] for k in chunk])
                          for name in ('g','energy','negative','step','partial')])
    for min_u,max_u in ((32,128),(64,128),(64,512)):
        subset = np.array([row for row in noise_rows if row[0]>=5000 and min_u<=row[1]<=max_u])
        X=np.column_stack((np.ones(len(subset)),np.log(subset[:,:2])))
        beta=np.linalg.lstsq(X,np.log(subset[:,2]),rcond=None)[0]
        print('noise regression n,t coefficients',min_u,max_u,len(subset),beta[1:])

    print('\nControl onset: absolute t, median trajectory of nearest log-size rung')
    for k,d in sorted(data.items()):
        if k[0]=='prime' or (k[0]=='square' and k[2]==1):
            continue
        n=d['n'][0]
        chunk=min(bins,key=lambda c:abs(np.log(n/np.mean([data[j]['n'][0] for j in c]))))
        L=min(len(d['t']),*(len(data[j]['t']) for j in chunk))
        def gap(name):
            return d[name][:L]-np.median([data[j][name][:L] for j in chunk],axis=0)
        def first(x):
            hits=np.flatnonzero(x)
            return hits[0] if len(hits) else -1
        tc=first(gap('energy')>0.5)
        prime_D = np.median([data[j]['deficit'][:L] for j in chunk],axis=0)
        high = d['deficit'][:L] > 2*np.maximum(prime_D,0)
        onset_D = next((i for i in range(2,L-3) if high[i:i+4].all()),None)
        print(k,'ref',chunk[0][1],'sustained double deficit',onset_D,
              'mass diff>.02',first(np.abs(gap('g'))>.02),
              'extra depth>1',first(gap('ymin')< -1),'energy gap>0.5',tc,
              'scaled',tc/n**.25,'E4/S4/E16',at(k,'energy',4),at(k,'partial',4),at(k,'energy',16),
              'neg/sqrtT',at(k,'negative',4)/d['T'][0]**.5,
              '-min/T',-at(k,'ymin',4)/d['T'][0])
    print('Endpoint controls n,E/sqrtT,neg/sqrtT,-min/T,Z/n^(7/6) at each eta')
    for k,d in sorted(data.items()):
        if k in [('square',3163,1),('square',3163,-1),('walsh',2048,1),('prime',10000121,1)]:
            n,T=d['n'][0],d['T'][0]
            print(k,n,at(k,'energy',4)/T**.5,at(k,'negative',4)/T**.5,
                  -at(k,'ymin',4)/T,*[float(ends[k]['Z'+eta])/n**(7/6) for eta in ETAS])
    print('\nUpper-rung quantile/moment spreads: 4T,16T, within-order change')
    for col in ('q0.01','q0.1','q0.25','q0.5','q0.75','q0.9','q0.99','m1','m2','m3','m4'):
        vals = [[float(r[col]) for r in bulk if key(r) in bins[-1] and int(r['t'])==fac*int(r['T'])]
                for fac in (4,16)]
        print(col,span(vals[0]),span(vals[1]),np.abs(np.subtract(*vals)).max())


if __name__ == '__main__':
    main()
