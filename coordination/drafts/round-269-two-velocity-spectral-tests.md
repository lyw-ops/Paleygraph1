# Two velocity tests on the same centered terminal compression

Prospective continuation pending independent review. This uses the exact centered identities and real marked determinant estimates in the [post-dispatch R268 draft](round-268-centered-plus-marked-band.md). The aim is to replace a separate smoothed-constant lower bound by a positive spectral test of the actual negative-coordinate outgoing velocity. Treat the critical-energy branch only. The true annulus, matching activity, and all signed debit terms remain in the first-tail comparison.

Retain \(G=\log(2+T)\), \(\rho=T^{-2}G^{-2}\), \(t=\rho/4\), \(Q_c=(P+K)/2\), and \(C_c=P_NQ_cP_N\) on the negative coordinates \(N\) of the actual terminal mask with positive binary mark. Set \(f=\phi^0(x_b)\), \(\mu=\langle j,f\rangle/2>0\), \(j_N=P_Nj\), \(\delta_N=P_N\delta_b\). The actual outgoing update gives
\[
 Q_cf=(f+x_b)/2+\delta_b-\mu j.
\]
On \(N\), \((f+x_b)/2=0\), so \(\mu j_N=\delta_N-P_NQ_cf\). Because \(P_NQ_c\) times its transpose is \(C_c\),
\[
 \left|
  \mu\|(C_c+tI)^{-1/2}j_N\|
       -\|(C_c+tI)^{-1/2}\delta_N\|
 \right|
 \le \|f\|\le\sqrt{E_b+4}.
 \tag{1}
\]
Thus at critical energy \(\mu^2/s=o(\sqrt T G^2)\) is equivalent to
\[
 \|(C_c+tI)^{-1/2}\delta_N\|^2=o(\sqrt T G^2),
 \tag{2}
\]
using the exact rank-one constant identity \(s^{-1}\asymp1+\langle j_N,(C_c+tI)^{-1}j_N\rangle\) and \(\mu=O(1)\). The bound \(\|\delta_N\|^2=O(T^{-1/2})\) pays the range \(\lambda\ge T^{-1}/G\) in (2) at \(O(\sqrt T G)\). Any exact zero atom of \(\delta_N\) remains in the test.

To use (2), put \(a_T=(\mu^2/s)/(\sqrt T G^2)>0\), so \(a_T\to0\). If \(\mu<T^{-1/4}\sqrt G\,a_T^{1/4}\), the genuine marked defect gives \(\|h^{\mathsf T}R\|\ll\rho^{-3/4}\) by the true resolvent interpolation. Then \(|\mathcal M|\ll m\mu\rho^{1/4}=O(a_T^{1/4}T^{1/4})\). On the other primes,
\[
 \sqrt\rho/s\le a_T^{1/2}.
\]
This is precisely the smallness used for the real determinant in the proof of (9) in the R268 draft. Keeping \(m\mu\sqrt\rho\ll\mu/G\) throughout that proof yields
\[
 |\mathcal M|
 \ll \frac{\mu}{G}
       \left(s^{-1/2}+\chi(X)\sqrt{[-\operatorname{Re}r]_+}
                   +\frac{\rho^{1/4}}s\right)+O(m\mu/\sqrt n),
 \qquad
 \chi(x)=\frac{W x}{(1+W^2)^2+x^2}.
\]
Here \(W=|\omega|/s\), \(X=\sqrt\rho|r|\), and \(r=q^{\mathsf T}R_cq\) is the full genuine centered-binary marked resolvent scalar. The first term is \(O(a_T^{1/2}T^{1/4})\). The third is smaller by \((\sqrt\rho/s)^{1/2}=o(1)\). This avoids a fixed lower bound on \(\mu\) or a separate assumed lower bound on \(s\).

Let \(F_c=Q_cP_NQ_c\) on the centered plus space, \(w_c=Q_ce\), \(\widehat r=w_c^{\mathsf T}(F_c-itI)^{-1}w_c\), and \(\widehat X=\sqrt\rho|\widehat r|/4\). In the remaining product, replacing \([-\operatorname{Re}r]_+\) by \(\operatorname{Re}\widehat r/4\) and \(X\) by \(\widehat X\) costs \(o(\sqrt T G^2)\) at its required squared scale, with the factor \(\mu^2\) included. Indeed the additive error in the first replacement costs \(O(\mu^2/s)=o(\sqrt T G^2)\) since \(\chi^2\le W^2/[4(1+W^2)^2]\). The normalized arguments \(X/(1+W^2)\) and \(\widehat X/(1+W^2)\) differ by \(O(\sqrt\rho/s)=o(1)\). They give comparable factors outside that small range. Inside it the product costs \(O(\mu^2\rho/s^3)=o(\sqrt T G^2)\).

Use the terminal trial and positive bulk restriction from the R268 draft to conclude that a second sufficient condition is
\[
 \mu^2\chi(\widehat X)^2
 \int_{T^{-5/2}G^{-2}<\lambda<T^{-1}/G}
       \frac{\lambda}{\lambda^2+t^2}\,d\nu_\xi(\lambda)
     =o(\sqrt T G^2),\qquad
 \xi=Q_cP_{B^\circ}\delta_b/c_-,
 \tag{3}
\]
where \(c_-=(f(0)-x_b(0))/2\) and \(B^\circ\) consists of strictly positive terminal bulk sites. In detail, the terminal negative-activation trial costs \(O(\sqrt T)\) in the unweighted positive form, the negative-coordinate velocity part costs \(O(T^{-1/2})\), and the root velocity costs \(O(\sqrt T G)\) in the weighted form, as in that draft. The upper tail of the velocity part also costs \(O(\sqrt T G)\) by \(\|\delta_b\|^2=O(T^{-1/2})\). The lower tail of the root moment costs \(O(\sqrt T G)\) using the full imaginary part in \(\widehat X\), and transfers to the velocity test by the same triangle inequalities. The extra factor \(\mu^2=O(1)\) preserves these prices. The spectral measure in (3) is the one at \(\xi\) for \(F_c\), or equivalently it can be computed using \(P_N\xi\) and the same \(C_c\) as (2) by singular-value transport.

Conditions (2) and (3) together would pay the complete true marked mean on the critical branch by the current draft estimates. Both are estimates on genuine outgoing-velocity components, with the actual terminal partition. A uniform proof of either is still needed. The original signed annular comparison remains after such a payment.

A local 1024-bit Arb/Acb calculation used the even coordinate basis and genuine trajectories of the [R268 replay](../../research/paley-268-schur-positive-marked-band-check.py), at \(p=53,181\) and \(\eta=119/1000\). It checked the vector identity in (1) by interval enclosure. The displayed values round the two actual tested moments, with the prefactor included in the last column.

| \(p\) | \(\langle j_N,(C_c+tI)^{-1}j_N\rangle\) | \(\lVert(C_c+tI)^{-1/2}\delta_N\rVert^2\) | Weighted positive bulk moment in (3) |
|---:|---:|---:|---:|
| 53 | 1.264935640685 | 0.009170300943 | \(2.510012503882\cdot10^{-7}\) |
| 181 | 1.830121329268 | 0.014873924884 | \(2.014106567558\cdot10^{-5}\) |

These two checks address the finite identities and their signs. The uniform velocity conditions require separate arguments.
