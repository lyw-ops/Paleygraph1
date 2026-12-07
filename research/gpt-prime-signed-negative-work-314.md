# Frozen terminal-mask work for the genuine cold orbit

Author: Codex research worker `/root/r314_work`.

For the true ordinary prime orbit, both marked velocity terms in the
frozen-mask commutator together cost (O(b^{3/8})=o(sqrt T)). The
same bound holds for either genuine square orientation and for any fixed
off-mark mask. The moving positive-to-negative crossing charge is (O(1)).
The remaining signed sum includes the bulk boundary commutator, the
leading marked terms, and the exact mean subtraction. The restricted
squared movement is bounded by (O(sqrt T)). Its little-oh bound and
the ordinary-prime endpoint estimate remain open.

## Scope and exact work identities

Let (q=pequiv1mod4) be prime, or let (q=r^2) with (r) an odd
prime power for a square control. Put (n=(q-1)/2),
(T=lceil n^{1/3}ceil), (b=4T), (j=mathbf1/sqrt n), (J=jj^*),
and (I_*=widehat{(mathbb F_q^	imes)^2}setminus{0}).
Use the ordinary Paley multiplier (K), with symbol (chi(1-u))
on the nonzero squares. The reversed control uses its negative for all
updates and formulas below. Thus (K=K^*), (Kj=0) and (K^2=I-J)
under either orientation. All norms and pairings are counting norms.
Let
[
 x_0=0,qquad
 phi_t=Phi(x_t),qquad phi_t(0)=sqrt{4+x_t(0)^2},quad
 phi_t(i)=|x_t(i)| (i
e0),qquad
 H_t=Kphi_t,quad x_{t+1}=(x_t+H_t)/2.
]
Write (delta_t=x_{t+1}-x_t), (E_t=|x_t|^2),
(mu_t=langle j,phi_tangle/2), and let (p_t=(x_t)_+) and
(v_t=(x_t)_-) off the mark, extended by zero at the mark.
Here (N_t=|v_t|^2). Every (x_t) is centered.

Let (D=D_b) be the diagonal indicator of (i
e0, x_b(i)<0), and
let (A_t) be the moving diagonal indicator of (i
e0, x_{t+1}(i)<0).
For any off-mark mask (M) define
[
 W_t(M)=	frac12sum_i M_{ii}(H_t(i)^2-x_t(i)^2).
]
The midpoint identity gives
[
 W_t(D)=|Dx_{t+1}|^2-|Dx_t|^2+|Ddelta_t|^2,qquad
 sum_{t<b}W_t(D)=N_b+V(D),quad
 V(D)=sum_{t<b}|Ddelta_t|^2.                                      	ag{1}
]
R311 (5) gives (W_t(A_t)=N_{t+1}-N_t+L_t^-), where
[
 L_t^-=|v_{t+1}-v_t|^2+2langle p_t,v_{t+1}angle .
]
One can verify this by (W_t(A_t)=langle v_{t+1},x_t-H_tangle)
on the bulk and (x_t=p_t-v_t) there. Set (F_t=|Dx_t|^2-N_t).
Subtracting gives the exact signed comparison
[
 W_t(D)-W_t(A_t)=F_{t+1}-F_t+|Ddelta_t|^2-L_t^-,
 qquad
 sum_{t<b}[W_t(D)-W_t(A_t)]=V(D)-sum_{t<b}L_t^- .                 	ag{2}
]
Both endpoints of (F_t) vanish. No positive part is applied to either
time sum. Ordinary and reversed masks are computed from their own true
endpoints. Reversal negates (x_t,H_t) and preserves (phi_t)
because (Phi) is even.
[R311 signed moving work](gpt-one-sided-cold-energy-reduction-311.md#c-negative-energy-gained-in-one-step)

## Velocity, crossing and marked angle estimates

The unmasked midpoint identity, with the constant mode retained, is
[
 E_h+sum_{t<h}|delta_t|^2=2sum_{t<h}(1-mu_t^2).
                                                                    	ag{3}
]
In particular (E_hle2h), (sum_{t<h}mu_t^2le h), and the
one-step version gives
(mu_t^2=1-langle x_t,delta_tangle-|delta_t|^2).

For lag (uge1), put (g_t=x_{t+u}-x_t) and
(f_t=phi_{t+u}-phi_t). The midpoint recursion and (K^2=I-J) give
[
 |g_t|^2-|g_{t+1}|^2
 =|delta_{t+u}-delta_t|^2+	frac12|J f_t|^2+
   	frac12(|g_t|^2-|f_t|^2).                                  	ag{4}
]
The last difference is nonnegative sitewise. Hence
(|g_t|^2le E_ule2u) and
(sum_{tge0}|delta_{t+u}-delta_t|^2le2u), interpreted via
finite sums. At (u=1), the speed is nonincreasing. The R271
lag-averaging bound follows by comparing (delta_k) to
(ardelta_{k,h}=h^{-1}sum_{u<h}delta_{k+u}) for
(lfloor t/2floorle kle t). The squared norm of each
(ardelta_{k,h}) is at most (2/h). Jensen and (4) give
(sum_k|delta_k-ardelta_{k,h}|^2le h^{-1}sum_{u<h}2ule h)
over the indicated block. Taking (h=max(1,lfloorsqrt tfloor)) and
using monotone speed proves
[
 |delta_t|^2=O((1+t)^{-1/2}),quad
 V(D)=O(sqrt b),quad mu_t^2=O((1+t)^{1/4}).                       	ag{5}
]
The mean estimate follows from (3) and
(|x_t||delta_t|ll(1+t)^{1/4}).
[R271 lag-averaging estimate](gpt-independent-audit-271.md)

With (z_t=operatorname{arsinh}(x_t(0)/2)), the mark contributes
(4(cosh(z_{t+1}-z_t)-1)ge2|z_{t+1}-z_t|^2) to (4) at
lag one. A bulk site contributes
(2[p_t(i)v_{t+1}(i)+v_t(i)p_{t+1}(i)]) to that same term.
Thus every interval (sle t<h) satisfies
[
 2sum_{t=s}^{h-1}left(
    |z_{t+1}-z_t|^2+langle p_t,v_{t+1}angle+
    langle v_t,p_{t+1}angleight)
 le |delta_s|^2.                                                	ag{6}
]
The moving crossing charge through any horizon is at most
(|delta_0|^2=1-1/n). It follows that the moving signed work
equals (N_b+sum_{t<b}|v_{t+1}-v_t|^2+O(1)).
The crossing product in the identity
(|Ddelta_t|^2=|D(p_{t+1}-p_t)|^2+|D(v_{t+1}-v_t)|^2
+2langle Dp_t,Dv_{t+1}angle+2langle Dv_t,Dp_{t+1}angle)
has the same bound after summing. The other movement terms in this
identity can include both signs of a terminally negative site.
[R312 marked angle identity](gpt-genuine-square-critical-comb-margin-312.md#soft-mark-lag-estimate)

## The subcritical marked part of the frozen commutator

For (D) fixed, the reflection identity gives the exact relation
[
 2 W_t(D)=langle H_t,[D,K]phi_tangle-Q_t,qquad
 Q_t=langle Jphi_t,Dphi_tanglege0,qquad [D,K]=DK-KD.           	ag{7}
]
Indeed (KH_t=(I-J)phi_t), and (Dphi_t^2=Dx_t^2)
coordinatewise. Write (C_t^{mathrm{bulk}}) for the sum
[
 sum_{substack{iin D, j'in I_*setminus D}}
    K_{ij'}igl(H_t(i)phi_t(j')-H_t(j')phi_t(i)igr).
]
Here (iin D) means (D_{ii}=1). The rest of the commutator has
(j'=0). Let (k=Ke_0), (a_t=phi_t(0)), (r_t=x_t(0)),
(alpha_t=langle k,Dx_tangle), and
(eta_t=langle k,Dphi_tangle). Then the exact marked part is
[
 C_t^0
 =a_tlangle k,DH_tangle-H_t(0)eta_t
 =(a_talpha_t-r_teta_t)
    +2a_t(alpha_{t+1}-alpha_t)-2(r_{t+1}-r_t)eta_t.             	ag{8}
]
Replacing (H_t) by (x_t) here pays only the last two terms.
In particular the leading mark (a_t) retains the full soft value.

The two-lift Jacobi formula gives (k_0=-1/n) for the ordinary kernel
and (|k|_inftylesqrt q/n) for either orientation. The two
nontrivial lifted sums at a nonroot site have modulus (sqrt q);
the trivial pair gives (-1,-1). Since (|phi_t|_1=2sqrt nmu_t),
we obtain (|alpha_t|,|eta_t|,|H_t(0)|le Cmu_t).
Also (r_t=H_t(0)-2delta_t(0)) and (|delta_t|le1) imply
(|r_t|+a_tle C(1+mu_t)). These constants are absolute.
[R308 two-lift Jacobi formula](gpt-review-direct-optimizer-energy-308.md#the-square-witnesses-and-their-two-contacts)

Put (
u_t=1+mu_t+mu_{t+1}). Because (r_t=2sinh z_t) and
(a_t=2cosh z_t), the mean value bound on the interval between
(z_t,z_{t+1}) gives
[
 |r_{t+1}-r_t|+|a_{t+1}-a_t|
 le C
u_t |z_{t+1}-z_t|.
]
Here the maximum of (cosh) on that interval occurs at an endpoint
and (|sinh|lecosh). On (sle t<2s), (sge1), (3) and (5)
give (sum 
u_t^2ll s) and (max 
u_t^2ll s^{1/4}).
Consequently (sum 
u_t^4ll s^{5/4}). By (5), (6) and Cauchy,
[
 sum_{sle t<2s}
u_t^2 |z_{t+1}-z_t|
 ll (s^{5/4}s^{-1/2})^{1/2}=s^{3/8}.
]
Summing dyadic blocks through the same horizon, including the bounded
initial time, proves
[
 sum_{t<b}|r_{t+1}-r_t|,|eta_t|
 +sum_{t<b}|a_{t+1}-a_t|,|alpha_{t+1}|=O(b^{3/8}).               	ag{9}
]
The first error in (8), which is only needed signed, satisfies
[
 sum_{t<b}a_t(alpha_{t+1}-alpha_t)
 =a_{b-1}alpha_b-sum_{t=0}^{b-2}(a_{t+1}-a_t)alpha_{t+1}.
]
Here (alpha_0=0), and the boundary cost is
(O((1+mu_{b-1})mu_b)=O(b^{1/4})) by (5). Thus the full signed
marked velocity correction is (O(b^{3/8})). This proof uses the
genuine pointwise kernel bound and the soft mark. It requires no
parity estimate at growing depth and no uniform bound on the mark
height.

## The remaining signed estimate and both square controls

Combining (1), (7), and (8) gives
[
 2[N_b+V(D_b)]
 =sum_{t<b}igl(C_t^{mathrm{bulk}}+a_talpha_t-r_teta_t-Q_tigr)
   +O(b^{3/8}).                                                     	ag{10}
]
An (o(sqrt T)) upper bound for the signed sum in (10) would prove
both (N_b=o(sqrt T)) and (V(D_b)=o(sqrt T)) on all genuine ordinary
primes. Conversely both bounds together give that upper bound. With
only (5), the restricted movement may still cost the full target
scale. The first unpaid signed quantity in (10) is the cumulative
bulk boundary commutator combined with the leading marked term and
the exact mean subtraction. The proof of (9) pays the temporal
part only. Reversal preserves the squared fields and changes the mask,
so (9) itself holds for both square orientations. It gives no
critical upper or lower bound on either square terminal energy.

**Binary64 diagnostics.** The table uses the same horizon and a
separately frozen terminal mask for each orientation. Values are
divided by (sqrt T). The marked correction is the signed difference
(sum_{t<b}(C_t^0-a_talpha_t+r_teta_t)).

| Field | Orientation | (N_b) | (V(D_b)) | Marked correction |
|---|---|---:|---:|---:|
| (31^2) | ordinary | 0.699 | 0.296 | 1.328 |
| (31^2) | reversed | 2.348 | 0.339 | 1.375 |
| (103^2) | ordinary | 0.574 | 0.207 | 0.926 |
| (103^2) | reversed | 2.422 | 0.228 | 0.934 |
| (317^2) | ordinary | 0.424 | 0.146 | 0.655 |
| (317^2) | reversed | 2.301 | 0.156 | 0.655 |
| (1009^2) | ordinary | 0.299 | 0.099 | 0.446 |
| (1009^2) | reversed | 2.174 | 0.105 | 0.447 |
| (10009) | ordinary | 0.645 | 0.209 | 0.931 |
| (100049) | ordinary | 0.463 | 0.145 | 0.655 |
| (1032193) | ordinary | 0.314 | 0.098 | 0.444 |

The maximum absolute residual in (1) and in summed R311 (5) was
below (7cdot10^{-15}) over the 14 saved rows. For example, at the
ordinary (1009^2) control the leading marked term and mean
subtraction are approximately (70.999) and (68.785) in the
scaled units. This illustrates the cancellation retained in (10).
The finite measurements use the signs of floating-point states and
provide no interval enclosure or asymptotic rate.
[Replay script](paley-314-prime-signed-work-check.py) and
[full rows](paley-314-prime-signed-work-check.jsonl).

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B \
  research/paley-314-prime-signed-work-check.py \
  square=31 square=103 square=317 square=1009 \
  prime=10009 prime=100049 prime=1032193
```

The R311 implication to the original first credited tail still uses
(a=lfloorsqrt Tfloor), (b=4T), the warm bulk floor (1/(nT)),
both endpoints, complete credit, and each fixed (eta>0).
This draft pays the marked velocity correction and the crossing loss.
The ordinary-prime endpoint, the original credited tail, and ordinary
theta remain open.
