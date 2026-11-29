# R239 Opposite-sign energy in the transformed upper row

A genuine upper row with appreciable same-sign transfer into its nonnegative lower donor must also produce opposite-sign response energy when the two effective supports obey the stated upper bound. The odd cubic moment forces this energy, while the fourth moment locates it on a definite amplitude band. This gives a strict donor energy surplus for the full upper row at bounded effective-support product. A subpiece near the upper trim also gives a fixed gap when it contains almost all the upper energy. [R239 mission](../coordination/missions/round-239/signed-odd-donor-surplus.md)

## The actual rows and the contracted moments

Use the R238 positive-floor family at eligible primes \(p\equiv1\pmod4\), with \(n=(p-1)/2\), \(E=\|w\|_2^2\), and \(t\in[t_*-1/8,t_*]\). The floor satisfies \(0<\tau=o(T^{-1/2})\). Assume the zero-floor endpoint energy is \(\gtrsim\sqrt T\), so \(E\asymp E_*\) on the interval and \(E=O(T)\). Denote the true sign-\(s\) upper row by \(F_s\) and its same-sign lowest retained donor by \(d_s\), using the R237 cuts and actual weights \(u_i\). Let \(f\) retain \(F_s\) on any subset of its support. Set
\[
 A=\|f\|_2^2,\qquad U=\|F_s\|_2^2,\qquad B=\|d_s\|_2^2,
 \qquad P=s\langle f,Kd_s\rangle,\qquad
 a=\sqrt\epsilon+(1+E)^{-1/4}+p^{-\nu/2}.
\]
Norms are counting norms except when marked by the subscript \(n\). The R238 restriction and bounded total energy give
\[
 |P-A|\lesssim a\sqrt{AE},\qquad B\lesssim E,\qquad
 \|d_s\|_1\lesssim\sqrt n .
\tag{1}
\]
In particular, for \(A\ge c_0 E\), choosing a sufficiently small fixed \(\epsilon>0\) before the prime limit gives \(P\ge A/2\), \(B\ge P^2/A\gtrsim_{c_0} E\), and \(q=P/\sqrt{AB}\gtrsim_{c_0}1\). The estimates below retain the tolerance \(a\) when a further smallness requirement on the cutoff is needed. [R238 restricted transfer](gpt-same-sign-amplitude-transfer-238.md#restricted-transfer-and-donor-energy)

Write \(R_f=\|f\|_1^2/A\) and \(R_d=\|d_s\|_1^2/B\) for the two effective supports when \(A,B>0\). With the normalized counting convention for the next two rows, put
\[
 Y=\sqrt n\,sKf/\sqrt A,\qquad D=\sqrt n\,d_s/\sqrt B,\qquad
 L=\sqrt{n/R_d}.
\]
Then \(\mathbb E YD=q\), \(D\ge0\), \(\|D\|_{1,n}=L^{-1}\), and \(\|D\|_{2,n}=1\). Also \(\mathbb E Y^2\le1\) by \(K^2=H\).

For an arbitrary nonzero real \(f\), the R226 degree-three comparison gives
\[
 |\mathbb E Y^3|\le C_3p^{-1/2}R_f^{3/2}.
\]
Indeed, writing \(\phi_i(j)=nK_{ij}/\sqrt p\), one has \(Y_j=(p/n)^{1/2}\sum_i (sf_i/\sqrt A)\phi_i(j)\). The independent cosines have a jointly symmetric distribution, so every degree-three monomial has zero expectation, including repetitions. The absolute \(O(p^{-1/2})\) error for each ordered triple is summed against the product of the absolute coefficients. The factor \((p/n)^{3/2}\) is bounded. The counting conversion of the same fourth-moment comparison gives
\[
 \mathbb E Y^4\le C_4(1+p^{-1/2}R_f^2).
\tag{2}
\]
Both estimates are uniform for the coefficients of the actual selected row. [R226 column moments](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns) · [R237 weighted fourth moment](gpt-middle-band-bilinear-237.md#two-sided-bound-in-counting-norms)

## Opposite-sign energy and its amplitude band

Let \(Y_+=\max(Y,0)\) and \(Y_-=\max(-Y,0)\). Hölder and interpolation give \(\|D\|_{3/2,n}\le L^{-1/3}\) and, when \(q>0\),
\[
 q\le\mathbb E Y_+D\le \|Y_+\|_{3,n} L^{-1/3},
 \qquad \mathbb E Y_+^3\ge q^3 L .
\]
Hence \(\mathbb E Y_-^3\ge q^3L-|\mathbb E Y^3|\). Applying Cauchy–Schwarz to the product \(Y_-\cdot Y_-^2\) gives the parameterized bound
\[
 \boxed{\quad
 \frac{\|(sKf)_-\|_2^2}{A}
 =\mathbb E Y_-^2
 \ge
 \frac{(q^3L-C_3p^{-1/2}R_f^{3/2})_+^2}
      {C_4(1+p^{-1/2}R_f^2)} .\quad}
\tag{3}
\]
Here \(x_+=\max(x,0)\) for scalar \(x\). In particular, for \(q\ge q_0>0\) the odd error is negligible compared with \(L\) if \(R_f^3R_d=o(p^2)\). Then the lower bound has order at least \((n/R_d)/(1+p^{-1/2}R_f^2)\), with a constant depending on \(q_0\).

Suppose \(R_f=o(\sqrt p)\) and \(R_f^2R_d\le M_0p^{3/2}\) for a fixed \(M_0\). The cubic condition follows from
\[
 R_f^3R_d/p^2\le M_0 R_f/\sqrt p.
\]
The trivial \(R_d\le n\) gives
\[
 1+p^{-1/2}R_f^2\lesssim_{M_0} L^2.
\]
Thus there is a fixed \(\gamma=\gamma(q_0,M_0)>0\) with \(\|(sKf)_-\|_2^2\ge\gamma A\). In the R238 application \(R_f\le|\mathcal H|\lesssim p^{1/2-2\theta}\), so the cubic condition is uniform in the retained subpiece under this product bound.

These hypotheses locate the leakage more precisely. For sufficiently large \(p\), \(\mathbb E Y_-^3\ge(q_0^3/2)L\) and \(\mathbb E Y_-^4\lesssim_{M_0}L^2\). Values \(Y_-<cL\) cost at most \(cL\) in the cubic by \(\mathbb E Y_-^2\le1\). Values \(Y_->CL\) cost at most \(\mathbb E Y_-^4/(CL)\). Choose fixed \(c>0\) small and \(C\) large in terms of \(q_0,M_0\). The remaining band has cubic \(\gtrsim_{q_0,M_0} L\), hence squared energy bounded below by a positive constant since \(Y_-\le CL\) there. In counting units this gives a set of \(\asymp_{q_0,M_0}R_d\) coordinates with
\[
 c\sqrt{A/R_d}\le (sKf)_-\le C\sqrt{A/R_d},
\tag{4}
\]
carrying \(\gtrsim_{q_0,M_0}A\) energy. The lower and upper counts follow from the squared energy bound on this set and \(\|Kf\|_2^2\le A\). The conclusion survives deletion of any \(o(R_d)\) coordinates since each removed value in (4) costs \(O(A/R_d)\). In the actual upper band, \(R_d\to\infty\) follows already from \(q\lesssim\sqrt{R_fR_d/p}\) by the Paley entry bound, so the root can be deleted.

## The top-cutoff regime

Fix \(0<\lambda<C_1\), where \(C_1\) is the R236 upper-trim coefficient. Suppose all coordinates of \(f\) have original amplitude \(|w_i|\ge\lambda((1+E)/\sqrt p)^{1/4}\). This height lies inside the upper band for large primes since \(A_H/((1+E)/\sqrt p)^{1/4}\lesssim p^{-1/24+\theta}\). The actual \(u_i\) on the selected support are at least this height. Therefore \(\|f\|_1\le A/[\lambda((1+E)/\sqrt p)^{1/4}]\), whence
\[
 R_f\lesssim \lambda^{-2}\sqrt{1+E}\,p^{1/4}.
\]
If \(A\ge c_0 E\), (1) gives \(R_d\lesssim_{c_0} n/E\). Thus \(R_f^2R_d\lesssim_{\lambda,c_0}p^{3/2}\). The odd error is \(O_\lambda(p^{-1/8}(1+E)^{3/4})=o(\sqrt E)\) uniformly for \(E=O(T)\), directly confirming the odd comparison at this trim. The effective support of the donor also has the matching lower bound. In fact
\[
 q^4\le \|Y\|_{4,n}^{\,4}\|D\|_{4/3,n}^{\,4}
     \lesssim (1+p^{-1/2}R_f^2)R_d/n
\]
by (2) and interpolation, which together with \(q\gtrsim_{c_0}1\) gives \(R_d\gtrsim_{c_0,\lambda} n/E\). In this regime the amplitude band (4) has counting heights \(\asymp_{c_0,\lambda}E/\sqrt n\), and the donor itself has mass \(\|d_s\|_1=\sqrt{B R_d}\gtrsim_{c_0,\lambda}\sqrt n\).

## Donor surplus and near saturation

In either fixed-leakage regime above, decrease \(\gamma\) if needed so \(0<\gamma<1\). Because \(d_s\ge0\), (3) gives
\[
 P\le\|(sKf)_+\|_2\sqrt B\le \sqrt{(1-\gamma)AB},
 \qquad
 B\ge \frac{(1-O(a/\sqrt{c_0}))^2}{1-\gamma}\,A ,
\tag{5}
\]
where the factor before squaring is taken positive by (1). In particular, for every fixed \(M_0,c_0>0\) there is a cutoff size \(\epsilon_0>0\) such that the following bound holds for each fixed \(0<\epsilon\le\epsilon_0\) and all sufficiently large eligible primes. If \(f=F_s\), \(U\ge c_0E\), and \(R_f^2R_d/p^{3/2}\le M_0\), then \(B-U\gtrsim_{c_0,M_0}E\).

There is also a parameterized obstruction for the whole upper row. Set \(M=R_f^2R_d/p^{3/2}\) and \(\zeta=(B-U+C'aE)/U\), using the constant \(C'\) of the R238 squared-distance bound. The bound gives \(\zeta\ge\|(sKf)_-\|_2^2/U\) since \(d_s\ge0\). If \(q\ge q_0>0\), either \(M\gtrsim_{q_0}\sqrt p/R_f\) or \(\zeta\gtrsim_{q_0}(1+M)^{-1}\). Indeed, if the cubic error in (3) is greater than \(q_0^3 L/2\), then \(R_f^3 R_d/p^2=(R_f/\sqrt p)M\gtrsim_{q_0}1\). Otherwise dividing (3) by \(L^2\) gives the second bound, using \(R_d\le n\). Thus whole-upper near saturation with \(U\ge c_0E\), \(a\to0\), and \(B-U=o(E)\) forces \(M\to\infty\). In the ordered cutoff formulation, the fixed-\(M_0\) assertion excludes bounded product and vanishing donor excess at arbitrarily small fixed cutoffs.

For a proper subpiece the other upper coordinates can compensate for its opposite-sign response, and the compensation costs energy. Since \(d_s\ge0\) and the negative-part map is 1-Lipschitz in counting norm,
\[
 \begin{aligned}
 \|(sKf)_-\|_2
 &\le \|K(F_s-f)\|_2+\|K F_s-sd_s\|_2\\
 &\le \sqrt{U-A}+\sqrt{B-U+C'aE} .
 \end{aligned}
\]
Here \(C'\) is large enough for the R238 squared-distance identity. Consequently
\[
 \sqrt{\gamma A}\le \sqrt{U-A}+\sqrt{B-U+C'aE},
 \qquad (U-A)+(B-U)_+\ge \tfrac{\gamma}{2}A-C'aE .
\tag{6}
\]
For fixed \(c_0,\lambda\) in the top-cutoff regime, (6) excludes simultaneous \(o(E)\) upper-complement energy and donor excess in the ordered cutoff limit. If the whole upper row is near saturation, the unsquared form requires \(U-A\ge\gamma A-o(E)\) for every such energetic subpiece. These implications concern the actual recipient \(d_s\) and the genuine sign split. [R238 squared distances and signed drift](gpt-same-sign-amplitude-transfer-238.md#restricted-transfer-and-donor-energy)

This argument imposes an additional amplitude and support requirement on near saturation. It needs a fixed positive upper energy share and does not control the large-product case or signed imbalance carried entirely by the lower rows. The R238 signed difference in the weighted drift integral and the separate sufficient ridge residual remain open. No numerical evidence enters the argument.
