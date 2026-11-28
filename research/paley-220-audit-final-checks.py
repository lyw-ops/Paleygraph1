"""Reconcile additional replay data, bound rounding errors, and compare earlier program text."""
from pathlib import Path
import csv, difflib, math
import numpy as np
R=Path('research')
def read(p):
    return list(csv.DictReader(p.open()))
for tag,src,keys in [('transition','planted',['n','alpha_target','seed']),('large-peaks','peaks',['instance']),('critical-floor','profile',['instance','floor_exponent'])]:
    original=read(R/f'paley-220-pair-spread-proof-{src}.csv')
    replay=read(R/f'paley-220-audit-{tag}.csv')
    key=lambda row:tuple(row[k] for k in keys)
    lookup={key(r):r for r in original}
    diff=[(key(r),k,r[k],lookup[key(r)][k]) for r in replay for k in r if k!='seconds' and r[k]!=lookup[key(r)][k]]
    print(tag,len(replay),len(diff),diff[:2])
p=read(R/'paley-220-pair-spread-proof-planted.csv')
print('max reflection and planted mass error',max(float(r['reflection_defect']) for r in p),max(abs(float(r['block_pos_mass'])-float(r['block_pos_mass_identity'])) for r in p if r['block_pos_mass']))
for r in read(R/'paley-220-pair-spread-proof-peaks.csv'):
    if r['instance'].startswith('prime'):
        print('max actual prime peak / Rayleigh',r['instance'],max(float(r[k]) for k in r if k.endswith('peak_norm_sq') and 'L6' in k),
              max(float(r[k]) for k in r if k.endswith('rayleigh') and r[k]))
print('max abs dual difference',max(abs(float(r.split()[-1])) for r in (R/'paley-220-audit-dual.txt').read_text().splitlines() if r.startswith('dual ')))
lines=lambda f:[l.strip() for l in f.read_text().splitlines() if l.strip() and not l.lstrip().startswith('#')]
for a in sorted(R.glob('paley-220-pair-spread-census-*.py')):
    aa=lines(a)
    best=(0,'','')
    for b in R.glob('paley-219-*.py'):
        bb=lines(b)
        block=difflib.SequenceMatcher(None,aa,bb,autojunk=False).find_longest_match()
        best=max(best,(block.size,b.name,' / '.join(aa[block.a:block.a+block.size])))
    print('exact consecutive stripped lines',a.name,best)
rows=read(R/'paley-220-pair-spread-census-rows.csv')
for col in ('gap_abs','gap_rel','residual','schur_error'):
    sm=[r for r in rows if int(r['p'])<=25000]
    r=max(sm,key=lambda r:abs(float(r[col])))
    print('census extremum',col,r['p'],r[col])
for r in rows:
    if int(r['p'])==24317:
        print('recomputed direct float product difference and stored gap',float(r['theta_plus'])*float(r['theta_minus'])-int(r['n']),r['gap_abs'])

