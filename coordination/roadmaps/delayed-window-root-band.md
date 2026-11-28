# The damping-width band of the stationary rooted observation

The stationary support gives a mode-by-mode identity for the rooted inverse. It retains the actual activations on both sides of the sign partition and subtracts a nonnegative term from the observed constant. One positive inverse solve also bounds the entire band below the damping width, without numerical eigenvalue thresholds. The deductions await independent review.

## The exact input in each observation band

Use \(w,\rho,h,\kappa,j,g\) from the [paired root observation](delayed-window-paired-root-observation.md). Thus \(\delta=1-\rho=h/2,\ \kappa=1-\delta^2\). On a fixed sign \(s\) write \(P=P_s,\ q=P e_0,\ Q=Q_s^\perp,\ C=S_s^c,\ \mathcal A=PQP\) on \(V_s\), and \(M=h^2 I+4\kappa\mathcal A\). Let \(a_+=(\Phi(w)+w)/2,\ a_-=(\Phi(w)-w)/2\) be the genuine stationary activations. Their common mass paired with \(j\) is \(g\). Put \(x=P a_s,\ a_C=Q a_{-s}\), and \(a_0=a_{-s}(0)\). The fixed-point projection relations give \(P a_{-s}=\delta x\) and \(P_{-s}a_s=\delta P_{-s}a_{-s}\). Hence, using that \(a_s=0\) on \(C\),

\[
a_0 q=\delta x-P a_C,\qquad
\delta a_C=-\rho g\,Q j-\kappa Q x .
\tag{1}
\]

For the second identity, write \(a_s=g j+x+\delta P_{-s}a_{-s}\), \(a_{-s}=g j+\delta x+P_{-s}a_{-s}\), and eliminate the last sector on \(C\). These exact identities use the zero bulk floor at the genuine stationary point.

Let \((v_i,\lambda_i)\) be orthonormal observation eigenpairs. At \(\lambda_i>0\) take the unit left observation row \(u_i=Qv_i/\sqrt{\lambda_i}\) and write \(x_i=\langle v_i,x\rangle,\ b_i=\langle u_i,a_C\rangle,\ \gamma_i=\langle u_i,Qj\rangle\). The \(u_i\) are orthonormal. At \(\lambda_i=0\) set \(b_i=\gamma_i=0\). For a Borel band \(B\subseteq[0,1]\), let \(\mathcal Z_s(B)\) denote its contribution to the rooted inverse. Equation (1) and a two-component orthogonal change of coordinates give

\[
\boxed{\quad
4a_0^2\mathcal Z_s(B)=
\sum_{\lambda_i\in B}\left[
 |x_i|^2+\kappa^{-1}|b_i|^2
 -\frac{\rho^2g^2}{\kappa}\,
    \frac{|\gamma_i|^2}{\delta^2+\kappa\lambda_i}
\right].\quad}
\tag{2}
\]

Indeed \(a_0\langle v_i,q\rangle=\delta x_i-\sqrt{\lambda_i}b_i\). Its square divided by \(\delta^2+\kappa\lambda_i\), plus the square of \(\sqrt{\kappa\lambda_i}x_i+\delta b_i/\sqrt\kappa\) divided by the same denominator, is \(|x_i|^2+\kappa^{-1}|b_i|^2\). The second part of (1) gives the latter numerator as \(\rho^2g^2|\gamma_i|^2/\kappa\). The same formula at a zero eigenvalue follows from the first part of (1). In particular
\(4a_0^2\mathcal Z_s(\{0\})=\|\mathbf1_{\{0\}}(\mathcal A)x\|^2\).

If \(B=[0,u]\) with \(u=o(h^2)\), the part of the inverse response on that band supplied by the observed opposite activation has squared norm at most \(O(u/h^2)\|a_C\|^2\). The factor on \(x_i\) after applying the inverse square root differs from one by \(O(u/h^2)\). Consequently at critical energy \(\|w\|^2=O(\sqrt T)\), the ultra-narrow band test \(\mathcal Z_s([0,u])=o(\sqrt T)\) is equivalent to \(\|\mathbf1_{[0,u]}(\mathcal A)P_sw\|^2=o(\sqrt T)\). Wider bands require keeping the two sources in (2).

There is also an exact identity for the damping-weighted inverse norm. Let \(N=M/4\), let \(t=P Qj\), and let \(v_{\rm const}=-\rho g N^{-1}t\). This last vector is in \(V_s\) and minimizes \(\delta^2\|v\|^2+\kappa\|Q(v+\rho g j/\kappa)\|^2\) over \(V_s\). Eliminating \(a_C\) from (1) gives \(N x=\delta a_0 q-\rho g t\), so

\[
\mathcal D_s=h^2\|M^{-1}q\|^2
=\frac{\|x-v_{\rm const}\|^2}{4a_0^2}.
\tag{3}
\]

Thus near-damping root response can be tested by comparing the true favorable activation with the ridge fit for the constant on its observed complement.

## Band bounds from one positive inverse solve

Let \(\mu_s\) be the spectral measure at \(q\), \(\mathcal Z_s=\int (h^2+4\kappa\lambda)^{-1}\,d\mu_s\), and \(\mathcal L_s=\mathcal Z_s([0,h^2])\). In this measure \(\mathcal D_s\) is the rooted inverse integrand multiplied by \(h^2/(h^2+4\kappa\lambda)\). Comparing that factor to \(1/(1+4\kappa)\) on the two sides of \(h^2\) gives

\[
\max\left(0,\frac{(1+4\kappa)\mathcal D_s-\mathcal Z_s}{4\kappa}\right)
\ \le\ \mathcal L_s\ \le\
\min\left(\mathcal Z_s,(1+4\kappa)\mathcal D_s\right).
\tag{4}
\]

This bound applies whether the observed operator has a kernel or only small positive eigenvalues. For a rounded inverse proposal \(y\), the norm error is at most \(h^{-2}\|q-My\|\). From the same residual, the quadratic enclosure for \(\mathcal Z_s\) is
\(2\langle q,y\rangle-\langle y,My\rangle\) plus an error in \([0,h^{-2}\|q-My\|^2]\). Both inputs to (4) can therefore be certified with one proposal and outward Fourier transforms.

The same derivative can be taken away from the prescribed damping. With the stationary sign set held fixed, write
\(Z_s(r)=\langle q,(r I+4\kappa\mathcal A)^{-1}q\rangle\) and
\(D_s(r)=r\|(r I+4\kappa\mathcal A)^{-1}q\|^2\). Then
\(Z_s(h^2)=\int_{h^2}^{\infty}D_s(r)\,dr/r\). Bounds on \(D_s(h^2)\) control the bottom band via (4). The interval from \(h^2\) up to \(T^{-1/2+\epsilon}\) still matters for this band-by-band test, since excluding eigenvalues above \(T^{-1/2+\epsilon}\) costs only \(O(T^{1/2-\epsilon})\).

A stronger bound at one width would suffice for the whole rooted inverse. Cauchy–Schwarz gives

\[
\mathcal Z_s^2\le \|q\|^2\|M^{-1}q\|^2=h^{-2}\|q\|^2\mathcal D_s .
\]

Thus \(\mathcal D_{s_*}=o(T^{-1})\) on the selected sign would imply the original whole-window energy criterion. By (3) this amounts to \(\|x-v_{\rm const}\|=o(T^{-1/2})\) in counting norm. This is a stronger sufficient demand than the full rooted inverse bound. The finite runs do not establish it uniformly.

There is a weaker alternative if the rooted mass near zero can be controlled at fixed widths. Split at \(0<u<1\) and apply Cauchy–Schwarz only on \([0,u]\) to get

\[
\mathcal Z_s\ \le\ \frac{\|q\|^2}{4\kappa u}
+h^{-1}\sqrt{\mu_s([0,u])\,\mathcal D_s}.
\tag{5}
\]

Consequently it also suffices to have \(\mathcal D_{s_*}=O(T^{-1})\) and \(\lim_{u\downarrow0}\limsup_{p\to\infty}\mu_{s_*}([0,u])=0\) through the target primes. Divide (5) by \(\sqrt T\), let \(p\) grow at fixed \(u\), and then send \(u\) to zero. This version uses only absence of limiting rooted mass at zero, with no power-law exponent, together with the damping norm bound.

In fact, under \(\mathcal D_{s_*}=O(T^{-1})\), a failure would require positive rooted mass at the wider scale \(T^{-1/2}\). If \(\mathcal Z_{s_*}\ge c\sqrt T\) on a sequence, then for sufficiently small fixed \(a>0\) and sufficiently large fixed \(b'>0\) there must be

\[
\mu_{s_*}([aT^{-1/2},b'T^{-1/2}])\gg 1
\]

on that sequence. The contribution below \(aT^{-1/2}\) is at most \((1+4\kappa aT^{-1/2}/h^2)\mathcal D_{s_*}\), by the same multiplier comparison as (4). For sufficiently small \(a\) this is below \(c\sqrt T/4\) at large \(T\). The contribution above \(b'T^{-1/2}\) is at most \(\|q\|^2\sqrt T/(4\kappa b')\), below \(c\sqrt T/4\) when \(b'\) is large. In the remaining band the integrand is at most \(\sqrt T/(4\kappa a)\), proving the claimed mass lower bound. In particular the conditional test can be reduced to ruling out this fixed-order rooted mass at an intermediate band.

The normalized projection of \(q\) onto that band would have root value bounded below by a positive constant and observed norm \(O(T^{-1/4})\). Such a vector \(v\) needs \(\|\widehat v\|_1^2\gg n\), from the Fourier formula for its root value. It also needs \(\|v\|_1^2\gg n\), since \(Kv=s v\) and \(|K_{0i}|=O(n^{-1/2})\). Thus a failure under this conditional damping bound needs a diffuse vector in both bases, with its \(\ell_1\) mass asymptotically carried by the stationary same-sign set because \(\|Qv\|_1=O(\sqrt n\,T^{-1/4})\).

## Outward checks on the true signs and a reduced mask

The [checker](../../research/paley-delayed-root-band-check.py) certifies the stationary bulk signs, encloses \(\mathcal D_s\) and \(\mathcal Z_s\), and reports (4). It checks \(N x=\delta a_0q-\rho g t\) in floating point. Its optional mask uses only sites in the exact stationary complement whose opposite sign is already certified after the first Picard step.

```sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-root-band-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-root-band-check.py \
  --primes 100049 --square-roots 313
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-root-band-check.py \
  --primes 1000033 --square-roots
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-root-band-check.py \
  --primes 997 8209 22769 --square-roots --stable-first
```

Both stationary signs were enclosed on eight primes through \(1000033\) and four square controls. Selected outward intervals for the contribution of \([0,h^2]\) are:

| Field order | Positive-side interval | Negative-side interval |
| ---: | :--- | :--- |
| 8209 | \([0,0.024753987]\) | \([0,0.052389676]\) |
| 22769 | \([0,0.024998116]\) | \([0,0.030904438]\) |
| 100049 | \([0,0.020918774]\) | \([0,0.019127858]\) |
| 1000033 | \([0,0.008656421]\) | \([0,0.007565401]\) |
| \(97^2\) | \([1.908463304,2.731582110]\) | \([0,0.072279258]\) |
| \(313^2\) | \([2.851658104,3.707744849]\) | \([0,0.032163793]\) |

For \(p=1000033\), the two total rooted inverses are at most \(0.703423260\) and \(0.701473716\). Retaining only the sites whose first-step signs already agree with the stationary opposite signs changes the bottom band substantially on the finite primes. At \(p=22769\) this smaller observation gives lower bounds \(18.349810039\) and \(17.923080230\), compared with the two stationary upper bounds in the table. Thus that mask deletion can hide the observations responsible for the finite damping-width difference. These are finite exact enclosures on the indicated masks. The all-prime damping estimate and the intermediate rooted mass test remain open.
