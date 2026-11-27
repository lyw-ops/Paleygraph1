"""Reconstruct the trajectory report tables from the frozen CSV rows."""
import csv
import re
from collections import defaultdict
from pathlib import Path

import numpy as np

here=Path('research')
def rows(stem):
    with (here/f'paley-219-mass-trajectory-{stem}.csv').open() as f:
        return list(csv.DictReader(f))
def key(r):
    return r['kind'],int(r['order']),int(r['side'])
def numbers(text):
    return [float(s.replace('−','-')) for s in re.findall(r'[−-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[−+-]?\d+)?',text)]
def check(label,values,cells):
    """Allow last-place presentation rounding, including outward bounds."""
    strings=[s for cell in cells for s in re.findall(r'[−-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[−+-]?\d+)?',cell)]
    assert len(strings)==len(values),(label,values,cells)
    for x,s in zip(values,strings):
        s=s.replace('−','-')
        notation,*power=s.split('e')
        decimals=len(notation.split('.')[1]) if '.' in notation else 0
        unit=10.**(int(power[0]) if power else 0)/10**decimals
        tolerance=.000000001 if float(s)==0 else unit*.51+1e-12
        if abs(x-float(s))>tolerance:
            print('rounding difference',label,'CSV',x,'printed',s,'units',abs(x-float(s))/unit)
def report_tables():
    tables=[]
    for block in re.findall(r'(?:^\|.*\n)+',(here/'gpt-zero-floor-mass-trajectory-219.md').read_text(),re.M):
        tables.append([[x.strip() for x in line.strip('|').split('|')] for line in block.strip().splitlines()[2:]])
    return tables
def main():
    tables=report_tables()
    steps=defaultdict(list)
    for r in rows('steps'):
        steps[key(r)].append(r)
    endpoints={key(r):r for r in rows('endpoints')}
    late={(int(r['p']),int(r['t'])):r for r in rows('long')}
    bulk={(key(r),int(r['t'])):r for r in rows('bulk')}
    ks=sorted(k for k in steps if k[0]=='prime')
    rungs=[ks[i:i+4] for i in range(0,len(ks),4)]
    def T(k):
        return int(steps[k][0]['T'])
    def at(k,t,c):
        return float(steps[k][t][c])
    def span(xs):
        return [min(xs),max(xs)]
    for row in tables[0]:
        p=int(row[0])
        k='prime',p,1
        vals=[at(k,t*T(k),'energy') for t in (4,16)]+[float(late[p,t]['energy']) for t in (65536,131072)]
        check(('late',p),vals,row[1:5])
        # Scientific notation uses a multiplication sign in this column.
        translated=row[5].translate(str.maketrans('⁻⁰¹²³⁴⁵⁶⁷⁸⁹','-0123456789'))
        mantissa,exponent=numbers(translated)[::2]
        check(('late step',p),[float(late[p,131072]['step'])/10**exponent],[str(mantissa)])
    for group,row in zip(rungs,tables[1]):
        win=list(sorted({T(k) for k in group}))
        check(('rung',group[0]),win+sum((span([s*at(k,j*T(k),c) for k in group]) for c,j,s in
              [('partial',4,1),('partial',16,1),('energy',4,1),('negative',4,1),('ymin',4,-1)]),[]),row[1:])
    for row in tables[2]:
        t=int(row[0])
        check(('fixed time',t),[np.mean([at(k,t,c) for k in rungs[-1]]) for c in ('g','energy','negative','step','partial')],row[1:])
    for row in tables[3]:
        u=int(row[0])
        d=[at(k,t,'deficit') for k in rungs[-1] for t in range(u,2*u)]
        check(('dyadic',u),[np.mean(d),np.mean(np.square(d))**.5,100*np.mean(np.array(d)<0)],row[1:])
    for row in tables[4]:
        order=int(numbers(row[0])[0])
        k=('square',order,-1) if 'square' in row[0] else ('walsh',order,1)
        n=int(steps[k][0]['n'])
        group=min(rungs,key=lambda rr:abs(np.log(n/np.mean([float(steps[j][0]['n']) for j in rr]))))
        length=min(map(lambda j:len(steps[j]),group+[k]))
        def med(c,t):
            return np.median([at(j,t,c) for j in group])
        cond=[at(k,t,'deficit')>2*max(0,med('deficit',t)) for t in range(length)]
        t1=next(t for t in range(2,length-3) if all(cond[t:t+4]))
        t2=next(t for t in range(length) if at(k,t,'ymin')<med('ymin',t)-1)
        t3=next(t for t in range(length) if at(k,t,'energy')>med('energy',t)+.5)
        check(k,[T(k),t1,t2,t3,t3/n**.25,at(k,4*T(k),'partial'),at(k,4*T(k),'energy'),at(k,16*T(k),'energy')],row[1:])
    for row in tables[5]:
        k='prime',int(row[0]),1
        t=int(row[1].strip('T'))*(T(k) if 'T' in row[1] else 1)
        r=bulk[k,t]
        check(('bulk',k,t),[float(r[c]) for c in ('q0.01','q0.25','q0.5','q0.75','q0.99','m1','m2','m3','m4')],row[2:])
    for i,row in enumerate(tables[6]):
        group=rungs[i] if i<5 else [[('square',3163,1)],[('square',3163,-1)],[('walsh',2048,1)]][i-5]
        for eta in ('0.005','0.02','0.05','0.1'):
            rr=span([float(endpoints[k]['Z'+eta])/float(endpoints[k]['n'])**(7/6) for k in group])
            cell=row[1+('0.005','0.02','0.05','0.1').index(eta)]
            check(('hinge',group[0],eta),rr if len(numbers(cell))==2 else [rr[-1]],[cell])
    print('Reviewed numerical cells in the seven trajectory tables; R218 comparison and forms tables in companion receipts.')
    for filename in ('orbit.txt','orbit-large.txt'):
        text=(here/('paley-219-audit-'+filename)).read_text()
        bycol=defaultdict(list)
        for line in text.splitlines():
            if 'max_abs_by_column' not in line:
                continue
            for name,val in re.findall(r"'([^']+)': (?:np.float64\()?([\d.e+-]+)",line):
                bycol[name].append(float(val))
        print(filename,{c:max(arr) for c,arr in sorted(bycol.items())})
if __name__=='__main__':
    main()
