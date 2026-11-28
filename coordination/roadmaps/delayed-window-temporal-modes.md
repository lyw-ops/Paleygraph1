# Temporal modes of the covariance on the credited receiver

This draft continues the [masked covariance reduction](delayed-window-masked-covariance.md) on the original positive-floor orbit. The spatial receiver, its positive occupation credit, and the rectangular window are fixed as before. The covariance in that reduction can be tested using the first \(O(\sqrt T)\) time-cosine modes with an explicit cutoff error. A second consequence identifies how many integrated time-lag comparisons must give a signed excess if the covariance branch fails. The prime-uniform estimates remain open and the deductions await independent review.

## A signed lag sum with the actual occupation

Use \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), and \(\tau=1/T\). Let \(w_i\) be the original spatial weights and \(W_0=\sum_i w_i\). Write \(\phi_t(i)=\sqrt{z_t(i)^2+4w_i}\), \(v_t=z_{t+1}-z_t\), and \(\|x\|_m^2=\sum_i m_i|x_i|^2\) for any fixed coordinate mask \(0\le m_i\le1\). It may be selected from the full orbit, as is the case for the receiver in (6) of the masked covariance draft.

For a positive integer \(h\) use \(\Delta_h u_t=u_{t+h}-u_t\), and set

\[
\begin{aligned}
q_{t,h}(i)&=\phi_{t+h}(i)\phi_t(i)-z_{t+h}(i)z_t(i)-4w_i\ge0,\\
\Theta_{t,h}(m)&=\|K\Delta_h\phi_t\|_m^2-\|\Delta_h\phi_t\|_m^2 .
\end{aligned}
\]

The first line is the two-dimensional Cauchy–Schwarz loss. In activation variables it is

\[
q_{t,h}(i)=2\big(A_{+,t}(i)A_{-,t+h}(i)+A_{-,t}(i)A_{+,t+h}(i)-2w_i\big).
\]

Thus it retains both actual signed occupations. The recurrence gives the exact identity on every time interval \(r\le t\le s\):

\[
\begin{aligned}
\tfrac12\sum_{t=r}^s\Theta_{t,h}(m)
={}&\|\Delta_h z_{s+1}\|_m^2-\|\Delta_h z_r\|_m^2\\
&+\sum_{t=r}^s\|\Delta_h v_t\|_m^2+\sum_{t=r}^s\sum_i m_i q_{t,h}(i).
\end{aligned}
\tag{1}
\]

Indeed \(2\Delta_h z_{t+1}=\Delta_h z_t+K\Delta_h\phi_t\), and pointwise \(|\Delta_h z_t|^2-|\Delta_h\phi_t|^2=2q_{t,h}\). For the unmasked norm, \(K^2=I-J\) gives

\[
\sum_{t=r}^s\left(\|\Delta_h v_t\|^2+\sum_i q_{t,h}(i)+\tfrac12\|J\Delta_h\phi_t\|^2\right)
=\|\Delta_h z_r\|^2-\|\Delta_h z_{s+1}\|^2 .
\]

Each of these losses is nonnegative. Since \(\|\Delta_h z_r\|\le\|z_h\|\) by nonexpansiveness and the zero start, (1) yields the uniform **signed interval bound**

\[
\left|\sum_{t=r}^s\Theta_{t,h}(m)\right|\le2\|z_h\|^2 .
\tag{2}
\]

The lower bound drops the nonnegative endpoint and loss terms in (1). The upper bound inserts the full unmasked budget, which cancels the final endpoint. In particular this estimate uses the real orbit and can price short time differences using their actual early-prefix energy.

For the original rectangular covariance, centering expresses both squared norms as averages of squared pairwise differences, so

\[
\Gamma(m)=d^{-2}\sum_{h=1}^{d-1}L_h(m),\qquad
L_h(m)=\sum_{t=a}^{b-h-1}\Theta_{t,h}(m).
\tag{3}
\]

For comparison, the complete contribution of the \(q_{t,h}\) in (1) to (3) is exactly \(4(O(m)-\sum_i m_iw_i)\). The overlap on the left of (6) of the masked covariance draft therefore already pays for these activation-crossing terms. The next filter uses (2) to control short time differences while keeping the original credit fixed.

## Smoothing in time without changing the rectangular average

Index times temporarily by \(t=0,\ldots,d-1\) and reflect the \(d\) values to a sequence on the cycle of length \(2d\), with reflected index \(-1-t\). For an even nonnegative probability kernel \(k\) on this cycle, let \(S\) act by convolution with \(k\) on the reflected sequence and restriction to the original interval. Thus

\[
S_{t,s}=k_{t-s}+k_{t+s+1}.
\]

All indices of \(k\) are taken modulo \(2d\). This is a symmetric stochastic matrix. It commutes with \(K\), which acts on spatial coordinates. The original means \(\bar\phi,\bar z,\overline A_\pm\) are preserved. In the covariance test only \(\phi\) is filtered. The original endpoint terms and the original credit \(\sum_{a<t<b}A_{+,t}\) are retained.

Assume \(k_j\) is nonincreasing in the cyclic distance \(|j|_{2d}\), and put \(c=k*k\). The kernel \(c\) is also even and nonincreasing in distance. For a proof, write one factor as a nonnegative sum of indicators of centered intervals. If \(u\) decreases in distance, the forward difference of \(u*\mathbf1_{[-e,e]}\) at \(s\in[0,d-1]\) is \(u(s-e)-u(s+e+1)\ge0\), since \(|s-e|_{2d}\le |s+e+1|_{2d}\) for \(0\le e<d\). The full-cycle indicator contributes a constant.

Define \(\Gamma_S(m)=d^{-1}\sum_t(\|K(S\phi-\bar\phi)_t\|_m^2-\|(S\phi-\bar\phi)_t\|_m^2)\). The variance decrement is the usual symmetric stochastic identity using \(S^2\), whose entries are \(c_{t-s}+c_{t+s+1}\). Consequently

\[
\Gamma(m)-\Gamma_S(m)=\frac1d\sum_{h=1}^{d-1}
\sum_{t=0}^{d-h-1}\big(c_h+c_{2t+h+1}\big)\Theta_{a+t,h}(m).
\tag{4}
\]

For fixed \(h\), the constant term costs at most \(2c_h\|z_h\|^2\) by (2). The reflected term decreases and then increases as \(t\) runs over the interval, and is bounded by \(c_h\). Every superlevel set is a union of at most two intervals. Apply (2) and integrate its levels to bound the reflected term by \(4c_h\|z_h\|^2\). This gives

\[
\boxed{\quad
|\Gamma(m)-\Gamma_S(m)|
\le\frac6d\sum_{h=1}^{d-1}c_h\|z_h\|^2
\le\frac{6W_0}{d}\sum_j c_j |j|_{2d}.
\quad}
\tag{5}
\]

The last inequality uses \(\|z_h\|^2\le2W_0h\) and symmetry. The first bound in (5) can be used with a sharper estimate on early energies whenever one is available. No sign on individual coordinate covariances is assumed.

## A monotone kernel with finite cosine support

For \(1\le\ell\le d/4\) put

\[
D_\ell(u)=\left|\sum_{j=0}^{\ell-1}e^{iju}\right|^2,\qquad
\Psi_\ell(\theta)=\int_\theta^\pi \sin u\,D_\ell(u)^3\,du
\quad(0\le\theta\le\pi).
\]

The even periodic extension of \(\Psi_\ell\) is a cosine polynomial of degree at most \(3\ell-2\). This follows by integrating the odd sine polynomial \(\sin u\,D_\ell(u)^3\). It is nonnegative and nonincreasing on \([0,\pi]\). Use its grid values for \(k_j\), normalized to sum to one at the points \(\pi j/d\).

The bound \(D_\ell(u)\ll\min(\ell^2,u^{-2})\) gives \(\Psi_\ell(\theta)\ll\min(\ell^4,\theta^{-4})\), with the value at zero interpreted by continuity. For \(0\le\theta\le1/\ell\), integrate over \(1/\ell\le u\le2/\ell\) and use \(D_\ell(u)\gg\ell^2\) there to get \(\Psi_\ell(\theta)\gg\ell^4\). Hence the discrete normalization is \(\gg d\ell^3\), and the sum of the unnormalized weights times \(|j|_{2d}\) is \(O(d^2\ell^2)\) by splitting at \(d/\ell\). The normalized first moment of \(k\) is \(O(d/\ell)\), and the first moment of \(c=k*k\) is at most twice this by the triangle inequality on the cycle. By (5),

\[
|\Gamma(m)-\Gamma_S(m)|\ll \ell^{-1}.
\tag{6}
\]

Let

\[
\Phi_j=\frac{\sqrt2}{d}\sum_{t=0}^{d-1}\cos\big(\pi j(t+1/2)/d\big)\phi_{a+t}
\quad (1\le j<d),
\qquad
\lambda_j=\sum_{u=0}^{2d-1} k_u\cos(\pi ju/d).
\]

These time cosines are orthonormal with the constant for normalized counting measure. They are the eigenmodes of \(S\). Because \(3\ell-2<d\), sampling the cosine polynomial gives \(\lambda_j=0\) for \(3\ell-2<j<d\). Thus the exact filtered covariance is

\[
\Gamma_S(m)=\sum_{j=1}^{3\ell-2}\lambda_j^2
\big(\|K\Phi_j\|_m^2-\|\Phi_j\|_m^2\big).
\tag{7}
\]

Taking \(\ell=\lceil C\sqrt T\rceil\) for any fixed \(C>0\) bounds the error after multiplication by \(\sqrt T\) by \(O(1/C)\). An \(o(T^{-1/2})\) upper bound on the positive part of (7) for every fixed \(C\), followed by \(C\to\infty\), gives the covariance estimate needed in the original credited window. The receiver and occupation term of that sufficient test are unchanged. The formula provides a finite-band temporal test for the true Paley multiplier.

There is also a fixed-mode alternative when \(\mathcal M=1+\max_{t\le b}\|z_t\|^2=O(\sqrt T)\). Split the first estimate of (5) at \(\epsilon d\), and use the first moment of \(c\) for the upper tail. This gives

\[
\sqrt T\,|\Gamma(m)-\Gamma_S(m)|
\ll \max_{h\le\epsilon d}\frac{\|z_h\|^2}{\sqrt T}
+\frac{\mathcal M/\sqrt T}{\ell\,\epsilon}.
\tag{7a}
\]

If the limsup of the first term tends to zero as \(\epsilon\downarrow0\), the approximation error can be made arbitrarily small with a fixed \(\ell\). Conversely, suppose \(\Gamma(m)\ge\gamma/\sqrt T\) along a sequence with \(\mathcal M=O(\sqrt T)\) but each fixed filter has \((\Gamma_S(m))_+=o(T^{-1/2})\) there. For each \(\epsilon>0\) choose a sufficiently large fixed \(\ell\) in (7a). It forces \(\max_{h\le\epsilon d}\|z_h\|^2\gg_\gamma\sqrt T\) eventually, with a lower constant independent of \(\epsilon\). A diagonal subsequence then gives that much energy at actual times \(h=o(T)\). Hence the critical-energy covariance branch requires either an obstruction in a fixed cosine band or an earlier concentration of the orbit energy.

## How many lags a covariance obstruction needs

Write \(\mathcal M=1+\max_{t\le b}\|z_t\|^2\) and suppose a subsequence on the genuine receiver has \(\Gamma(m)\ge\gamma/\sqrt T\) with fixed \(\gamma>0\). By (2)–(3), at least \(\gg_\gamma T^{3/2}/\mathcal M\) different lags \(1\le h<d\) satisfy \(L_h(m)\gg_\gamma\sqrt T\). To see this, lags below half the required average contribute at most half of the total lower bound \(d^2\gamma/\sqrt T\). Each remaining lag costs at most \(2\mathcal M\) by (2). If \(\mathcal M=O(\sqrt T)\), a positive fraction of lags do so. A positive fraction can be retained with both \(h\) and \(d-h\) comparable to \(T\), by deleting short intervals at both ends of the lag range.

In the branch \(\mathcal M=o(T^{2/3})\), each such lag demands

\[
-\sum_{t=a}^{b-h-1}
\left\langle P_+\Delta_h\phi_t,\ m P_-\Delta_h\phi_t\right\rangle
\gg_\gamma\sqrt T .
\tag{8}
\]

For this step expand \(\Theta_{t,h}\) as in (8) of the masked covariance note, now with \(c_{t,h}=2(g_{t+h}-g_t)\) in place of its centered constant. The lag budget gives \(\sum_t c_{t,h}^2\le2\|z_h\|^2\). On the actual receiver, \(\sum m_i/n=O_\eta(\mathcal M/T^2)\), and \(\sum_t\|H\Delta_h\phi_t\|^2=O(d\mathcal M)\). The constant cross term summed in time is therefore \(O_\eta(\mathcal M^{3/2}/\sqrt T)=o(\sqrt T)\), and the constant square term is \(O_\eta(\mathcal M^2/T^2)=o(\sqrt T)\). These bounds are uniform in \(h\). Thus a single endpoint fluctuation or a small set of short lags cannot account for the covariance branch at critical energy.

The temporal statements use the reflection identities and the actual positive-floor orbit. The required uniform sign bound on the retained modes or lags, and the excess mean negative occupation on the same receiver, still require control through primes.

## Finite replay

The [checker](../../research/paley-delayed-temporal-modes-check.py) compares (3), (4) and (7) and tests the absolute bound (2) on every interval at every lag by the extrema of partial sums. It uses both the real receiver at \(\eta=0.005\) and a fixed coordinate mask. At \(5,997,22769,100049,1000033\) and both orientations of \(31^2,151^2,313^2,997^2\), the covariance identities agreed within \(4.6\cdot10^{-17}\) using floating-point FFTs. The chosen parameter was \(\ell=\min(\lfloor d/4\rfloor,\operatorname{round}\sqrt T)\).

| Order and multiplier | Time modes retained at most | \(\sqrt T\,\Gamma(m)\) | \(\sqrt T\,\Gamma_S(m)\) |
| --- | ---: | ---: | ---: |
| \(997,\ K\) | 7 | \(-0.01704215\) | \(-0.01048829\) |
| \(22769,\ K\) | 13 | \(-0.00513478\) | \(-0.00293862\) |
| \(100049,\ K\) | 16 | \(-0.00048632\) | \(-0.00027443\) |
| \(313^2,\ -K\) | 16 | \(-0.01103267\) | \(-0.01005487\) |
| \(1000033,\ K\) | 25 | \(-7.32930\cdot10^{-6}\) | \(-3.79848\cdot10^{-6}\) |

These finite values check the normalization and tapers. They do not establish the limiting covariance or control the occupation term.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1 \
  .venv/bin/python -B research/paley-delayed-temporal-modes-check.py \
  --primes 5 997 22769 100049 1000033 --square-roots 31 151 313 997
~~~
