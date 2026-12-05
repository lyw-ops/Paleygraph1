"""Replay actual time-averaged and stationary cross correlations."""
import argparse
import json
import math
import runpy

import numpy as np
from scipy.fft import fft, ifft, irfft, rfft

symbols=runpy.run_path("coordination/drafts/round-296-square-order-control-check.py")


def evaluate(kind, base):
    sign=symbols["square_symbol" if kind=="square" else "prime_symbol"](base)
    n=len(sign)
    T=symbols["window"](n)
    b=4*T
    delayed=math.isqrt(T)
    c=1/(2*b-1)
    alpha=(2*b-1)/(2*b+1)
    t=1/(2*b)
    half=sign[:n//2+1]
    floor=np.full(n,2/math.sqrt(n*T))
    floor[0]=2

    def K(row):
        return irfft(half*rfft(row),n=n)

    def cold_phi(row):
        active=np.abs(row)
        active[0]=math.hypot(2,row[0])
        return active

    warm=np.zeros(n)
    cold=np.zeros(n)
    warm_sum=np.zeros(n)
    act_sum=np.zeros(n)
    old_warm=np.zeros(n)
    old_warm_sum=np.zeros(n)
    old_act_sum=np.zeros(n)
    for s in range(b):
        if s==delayed:
            old_warm=warm.copy()
            old_warm_sum=warm_sum.copy()
            old_act_sum=act_sum.copy()
        warm_phi=np.hypot(warm,floor)
        warm_sum+=warm
        act_sum+=warm_phi
        warm=(warm+K(warm_phi))/2
        cold=(cold+K(cold_phi(cold)))/2
    w=cold.copy()
    for step in range(35*b):
        update=alpha*K(cold_phi(w))
        if step%32==0 and np.linalg.norm(update-w)<2e-12:
            break
        w=update
    residual=float(np.linalg.norm(alpha*K(cold_phi(w))-w))
    u=cold_phi(w)
    X=(u-w)/2
    D=(u+w)/2
    g=float(u.sum()/(2*math.sqrt(n)))
    d_minus=(X-X.mean()-K(X))/2
    d_plus=(D-D.mean()+K(D))/2

    def corr(x,y):
        return ifft(fft(x).conjugate()*fft(y)).real

    data={}
    for a,za,za_sum,ac_sum in ((0,np.zeros(n),np.zeros(n),np.zeros(n)),
                               (delayed,old_warm,old_warm_sum,old_act_sum)):
        d=b-a
        avz=(warm_sum-za_sum)/d
        avu=(act_sum-ac_sum)/d
        Xi=(avu-avz)/2
        Di=(avu+avz)/2
        gbar=float(avu.sum()/(2*math.sqrt(n)))
        left=corr(Xi,D)
        right=corr(Di,X)
        diff=(warm-za)/d
        expected_left=t*corr(Xi,d_minus)+corr(diff,d_plus)
        expected_right=t*corr(Di,d_plus)-corr(diff,d_minus)
        error=max(np.max(np.abs(left-g*gbar-expected_left)),
                  np.max(np.abs(right-g*gbar-expected_right)))
        assert error<1e-8
        centered=left+right-2*g*gbar
        rms=float(np.linalg.norm(centered)/math.sqrt(n))
        data[a]=dict(rms=rms,contrast=float(centered[0]),scaled_ratio=float(centered[0]/rms/T**0.25),
                     mean_deficit=1-g*gbar,error=float(error),
                     rms_times_b_div_W=float(rms*b/np.linalg.norm(w)))
    print(json.dumps(dict(kind=kind,base=base,n=n,T=T,b=b,
                          residual=residual,energy=float(w@w),g=g,windows=data)),flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("fields",nargs="+")
    args=parser.parse_args()
    for spec in args.fields:
        kind,base=spec.split(":")
        evaluate(kind,int(base))
