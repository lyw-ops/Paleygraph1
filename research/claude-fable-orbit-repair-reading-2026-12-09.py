"""Coordinator reading of 2026-12-09 (not a round output, unaudited): exact repair of cold-orbit rows.

Binary64, no roundoff control. Run: .venv/bin/python -B research/claude-fable-orbit-repair-reading-2026-12-09.py
About four minutes, about 1 GB. Prints one JSON line per field and depth.
"""
import importlib.util, json, math, os, sys
import numpy as np
spec = importlib.util.spec_from_file_location("chk", os.path.join(os.path.dirname(os.path.abspath(__file__)), "paley-336-k1-limit-energy-check.py"))
chk = importlib.util.module_from_spec(spec); spec.loader.exec_module(chk)
CH = (1,2,4,8,16,32,64,128,256,512,1024,2048)
def run(p,k,depth):
    f = chk.Field(p,k); n=f.n; rn=math.sqrt(n)
    z = np.zeros(n)
    for t in range(depth+1):
        phi = chk.phi_cold(z)
        if t in CH:
            g = phi.sum()/(2*rn)
            Ap=(phi+z)/2; Am=(phi-z)/2
            out={"q":f.label(),"N":t,"a":float(z[0]),"g":g}
            for name,A,sgn in (("minus",Am,+1),("plus",Ap,-1)):
                # P_sgn A = ((I-J)A + sgn K A)/2 ; row = A - P_sgn A has P_sgn row = 0
                PA = (A - A.mean() + sgn*f.K(A))/2
                row = A - PA
                nu = np.maximum(-row,0.0)
                mu = nu.max(); s = rn*mu
                lb = (row[0]+mu)/(g+s)
                nut = rn*nu
                tail = {str(th): int((nut>th).sum()) for th in (0.02,0.05,0.1,0.2,0.4)}
                # mixed cost with c=1/sqrt2 at best t on a grid
                best = min(th + math.sqrt(2)/rn*np.maximum(nut-th,0).sum() for th in np.linspace(0,max(s,1e-9),60))
                out[name]={"sup":s,"l2def":float(np.linalg.norm(PA)),"lb":lb,"root":float(row[0]),"mixed":best,"lb_mixed":float(row[0])/(g+best),"tail":tail,"argmax":int(nu.argmax())}
            out["kappa_lo"]=out["minus"]["lb"]; out["kappa_hi"]=1/out["plus"]["lb"]
            out["sqrtn"]=rn
            print(json.dumps(out)); sys.stdout.flush()
        z = (z + f.K(phi))/2
for p,k,d in ((10141,1,2048),(100801,1,2048),(1008001,1,1024),(337,2,2048),(1249,2,1024),(10001881,1,512)):
    run(p,k,d)
