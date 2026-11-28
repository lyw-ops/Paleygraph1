# The time moment of the credit on the actual curvature receiver

This draft continues the [block contact estimate](delayed-window-block-contact.md) and the [local curvature identity](delayed-window-covariance-thresholds.md#time-curvature-in-the-original-unfiltered-covariance). The curvature can be written using one signed time moment of the actual positive credit and an explicit start term. The marked source and the spatial constant projection can be removed below the covariance scale. The deductions await independent review.

## A balanced source and the local endpoint terms

Use the original positive-floor orbit, with \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(\tau=1/T\), and \(w_0=1\), \(w_i=\tau/n\) off the root. Work in counting units and retain the original \(B=B_\eta\), its support \(S\), the receiver weight \(m=m_\eta\), and \(C=\sum_{a<s<b}A_{+,s}\). Set \(M=1+\max_{t\le b}\|z_t\|^2\), \(j=\mathbf1/\sqrt n\), \(J=jj^\mathsf T\), \(P_\pm=(I-J\pm K)/2\), and \(v_t=z_{t+1}-z_t\). The weights and source are

\[
\kappa_s=\frac{2(s-a)-d}{d}\quad(a<s<b),\qquad
W=\sum_{a<s<b}\kappa_s A_{+,s},\qquad W^\circ=\mathbf1_{\{i\ne0\}}W.
\tag{1}
\]

The weights sum to zero and \(|W_i|\le C_i\). Equivalently, \(W\) is the difference of a late and an early weighted credit with nonnegative weights \((s-a)/d\) and \((b-s)/d\), respectively. The source is independent of the receiver threshold.

Put \(Y=\mathscr C/d\) for the exact signed curvature from the original identity. Use \(c_s=(2(s-a)-1-d)/d\) for \(a<s\le b\), so that \(Y=\sum_{s=a+1}^b c_s v_{s-1}\). The [shifted velocity formula](delayed-window-exterior-velocity.md#an-exterior-formula-for-the-remaining-velocity-variance) gives

\[
v_{s-1}=-P_-A_{+,s}+(A_{+,s}-A_{+,s-1})-P_+(v_s-v_{s-1})-(g_s-g_{s-1})j,
\qquad g_s=\langle j,A_{+,s}\rangle.
\]

This follows from \(P_-\Delta A_{-,s-1}=P_-A_{+,s}\), \(P_+A_{-,s}=P_+v_s\), and \(J A_{-,s}=g_s j\). Sum the differences by parts and use \(c_s=\kappa_s-1/d\) on the charged times. With \(c_b=1-1/d\), the exact result is

\[
\begin{aligned}
Y={}&-P_-W+c_b(A_{+,a}+A_{+,b})-\frac{2C}{d}+R,\\
R={}&-c_bP_-A_{+,b}+P_-C/d\\
&-P_+\left[c_b(v_b+v_a)-\frac2d\sum_{a<s<b}v_s\right]\
&-\left[c_b(g_b+g_a)-\frac2d\sum_{a<s<b}g_s\right]j.
\end{aligned}
\tag{2}
\]

In particular the start contribution enters \(Y\) with a positive sign. Since \(P_-A_{+,b}=-P_-v_b\), \(P_-C=P_-(A_{-,b-1}-A_{-,a})\), and \(\sum_{a<s<b}v_s=z_b-z_{a+1}\), the nonconstant part of \(R\) has norm \(O(T^{-1/8}+\sqrt M/d)\), using the uniform speed bound at \(a\). The coefficient of \(j\) in \(R\) is \(O(\sqrt M)\) from \(4g_s^2\le\|\phi_s\|^2=\|z_s\|^2+4\sum_iw_i\).

## Removing the marked source and constant sector

By (3) of the [block contact draft](delayed-window-block-contact.md#the-mixed-contact-identity), every charged prefix \(I\) has

\[
\left|\sum_{s\in I}\big(A_{+,s}(0)-r_*\big)\right|+
\left|\sum_{s\in I}(g_s-1)\right|\ll M+|I|\tau ,
\qquad r_*=\overline A_+(0).
\]

The weights in (1) have bounded total variation and zero sum, so summation by parts bounds \(|W_0|+|\langle j,W\rangle|\ll M+d\tau=O(M)\). The entry bound \(|K_{ij}|\le\sqrt p/n\) and \(|S|/n\le M/(\eta^2d^2)\) give

\[
\|(K(W-W^\circ)+JW)\mathbf1_S\|\ll \frac{M^{3/2}}{\eta d}.
\tag{3}
\]

This uses the actual time balance to reduce both coefficients before applying the spatial entry bound. On \(S\), \(W=W^\circ\) and \(-2P_-W=(K-I)W^\circ+K(W-W^\circ)+JW\). Also \(A_{+,b}(i)\le\sqrt{\tau/n}\) on \(S\) and \(\|C\mathbf1_S\|\le\sqrt M\). Insert these bounds into (2).

Write \(O(m)=\sum_i m_i\overline A_+(i)\overline A_-(i)\), \(w(m)=\sum_i m_iw_i\), and \(V(m)=\operatorname{Var}_{m,[a,b)}(v)\). The original exact identity has last term \(-2\langle B,Y\rangle/d\). Since \(\|B\|\le\sqrt M\) and \(M=O(T)\) by the energy budget, (2)–(3) prove

\[
\boxed{\begin{aligned}
\Gamma(m_\eta)={}& F_\eta+O\left(\frac{\sqrt M}{d}T^{-1/8}+\frac{M^2}{\eta d^2}\right),\\
F_\eta={}&4(O(m_\eta)-w(m_\eta))+2V(m_\eta)\\
&-\frac1d\left\langle B_\eta,(K-I)W^\circ+2(1-1/d)A_{+,a}\right\rangle .
\end{aligned}}
\tag{4}
\]

For each fixed \(\eta>0\) the error is \(o(T^{-1/2})\) whenever \(M=o(T^{3/4})\). At \(M=O(\sqrt T)\) the same holds uniformly for \(\eta\ge T^{-1/2+\epsilon}\), for any fixed \(\epsilon>0\). Thus the upper bound on the original covariance is equivalent, in this energy range, to \((F_\eta)_+=o(T^{-1/2})\). The receiver, credit, initial positive activation and the nonnegative overlap and kinetic terms all come from the original window. There is one transported vector \(W^\circ\) for every threshold. Between consecutive receiver breakpoints \(F_\eta\) is affine in \(\eta\).

## A direct comparison to the signed block displacement

Use a partition of the original interval into blocks of length in \([L,2L]\), with \(L=\lfloor a/2\rfloor\) for large \(T\). In the notation of (7) of the [block contact draft](delayed-window-block-contact.md#a-signed-block-test-for-the-overlap), the global signed displacement \(\mathcal L\) bounds \(O(m_\eta)\) up to \(O(\tau+\max_{h\le a}\|z_h\|^2/d)\). The [early velocity bound](delayed-window-zero-floor-curvature.md#the-early-energy-controls-the-whole-velocity-charge) bounds \(V(m_\eta)\) by \(O(\max_{h\le a}\|z_h\|^2/d)\) for all such masks. Therefore, if \(M=o(T^{3/4})\) and \(\max_{h\le a}\|z_h\|^2=o(\sqrt T)\), (4) gives the one-sided bound

\[
\Gamma(m_\eta)\le 4\mathcal L-\frac1d\langle B_\eta,(K-I)W^\circ\rangle+o(T^{-1/2})
\qquad(\eta>0\text{ fixed}).
\tag{5}
\]

The nonnegative start pairing in (4) can only improve this upper bound. This identifies a comparison between a localized signed Paley transport and a global displacement on the same trajectory. For an upper bound at a particular threshold, (4) can retain the actual weighted overlap and start pairing in place of the global upper bound (5). In either case the sufficient tail bound also needs \(\|Q_\eta\mathbf1_S\|^2=o(\sqrt T)\) from the [original receiver inequality](delayed-window-masked-covariance.md#a-receiver-weight-that-keeps-the-credit-explicit). The prime-uniform comparison, early energy and excess negative occupation are still open.

## Floating-point replay and a finite outward obstruction

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-curvature-credit-check.py \
  --primes 5 997 12553 22769 100049 1000033 --square-roots 31 151 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-curvature-credit-check.py \
  --through 25000 --eta 0.0001 --certify-start-term
```

The exact identity and root removal calculation were replayed at six primes and six square orientations. The largest selected absolute residual of (2) was below \(5.6\cdot10^{-15}\). The scan covered 1,372 primes through 25,000 and all breakpoints above \(\eta=10^{-4}\), with 1,367 nonempty receivers. At tolerance \(10^{-12}\), no scanned threshold had positive \(\sqrt T F_\eta\) or negative \(\sqrt T\langle B_\eta,(K-I)W^\circ\rangle/d\). Four primes had a positive reading when the start term was omitted. These scan results are floating point.

For \(p=53\) and \(\eta=1/10000\), a separate 128-bit Arb replay propagates enclosures directly along the orbit, with the exact Paley signs and outward DFTs. It verifies the receiver support \(\{3,6,20,23\}\) in the checker's character coordinates, and gives the following outward intervals.

| Quantity | Interval |
| --- | --- |
| \(\sqrt T\,\Gamma(m_\eta)\) | \((-0.020820,-0.020819)\) |
| \(\sqrt T\,F_\eta\) | \((-0.002152,-0.002151)\) |
| \(\sqrt T\,F_\eta\) after deleting the start term | \((0.005558,0.005559)\) |

This rules out an exact finite nonpositive sign for the version of (4) with the start term deleted. It does not obstruct the prime-uniform little-oh or the credited tail. [Replay and certificate](../../research/paley-delayed-curvature-credit-check.py)
