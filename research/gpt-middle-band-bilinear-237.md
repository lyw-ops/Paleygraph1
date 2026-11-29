# R237 weighted Jacobi estimates on the middle amplitudes

The prime fourth-moment bound yields a bilinear saving for an upper part of the genuine middle band against a specified range of lower amplitudes. An upper piece with effective support below the square-root scale has a small self-pairing by coherence. Its pairing with the lower piece can be small even when the product of the two effective supports is larger than the field order. After these deletions, a surviving mixed pairing requires a positive amount of energy below a second explicit amplitude cutoff. The lower self-pairing remains open. [R237 mission](../coordination/missions/round-237/middle-band-bilinear.md)

## Two-sided bound in counting norms

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\), and \(K\) the Jacobi operator of R236. For a real row \(v\), write \(R(v)=\|v\|_1^2/\|v\|_2^2\) if \(v\ne0\), and \(R(0)=0\). All norms are counting norms unless an average is displayed. Put \(\phi_i(j)=nK_{ij}/\sqrt p\), and \(F_v(j)=\sum_i v_i\phi_i(j)\). The ordered degree-four comparison of R226 gives

\[
 \mathbb E_j F_v(j)^4\le \tfrac34\|v\|_2^4+C p^{-1/2}\|v\|_1^4 .
\]

The independent cosine fourth moment supplies the first term. The uniform error per tuple is multiplied by the absolute product of its four actual weights. This applies to real signs and to rows selected from the stationary solution. Since \(Kv=(\sqrt p/n)F_v\) and \(n\asymp p\),

\[
 \|Kv\|_4\lesssim n^{-1/4}\bigl(\|v\|_2+p^{-1/8}\|v\|_1\bigr).
\]

Hölder's inequality and \(\|f\|_{4/3}\le \|f\|_1^{1/2}\|f\|_2^{1/2}\) give

\[
 \boxed{\quad
 |\langle f,Kv\rangle|
 \lesssim \|f\|_2\|v\|_2
 \left[\left(\frac{R(f)}n\right)^{1/4}
       +\left(\frac{R(f)R(v)^2}{p^{3/2}}\right)^{1/4}\right].\quad}       \tag{1}
\]

The transpose bound holds with \(f\) and \(v\) exchanged, since \(K\) is symmetric. The separate entry bound gives \(C p^{-1/2}\sqrt{R(f)R(v)}\|f\|_2\|v\|_2\). In the moment error of (1) it is preferable to square the smaller effective support. If \(R(f)=o(n)\), a sufficient scale is \(R(f)R(v)^2=o(p^{3/2})\) with that orientation. [R226 column moments](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns) · [Earlier counting fourth-moment bound](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md#four-shift-upper-bound)

For each fixed integer \(m\ge2\), the same comparison gives \(\mathbb E F_v^{2m}\lesssim_m\|v\|_2^{2m}+p^{-1/2}\|v\|_1^{2m}\). The independent bound follows by expansion, since every odd cosine moment vanishes and the even cosine moments are bounded by those of a standard Gaussian. Applying the dual exponent to \(2m\) in counting units gives the relative factor

\[
 C_m\left(\frac{R(f)}n\right)^{(m-1)/(2m)}
       \left(1+p^{-1/(4m)}R(v)^{1/2}\right).
\]

Thus these termwise bounds have the same symmetric effective-support threshold \(o(\sqrt p)\). When \(R(f)\ge\sqrt p\), the moment-error factor, up to a constant depending on \(m\), equals
\(p^{-1/2}\sqrt{R(f)R(v)}(\sqrt p/R(f))^{1/(2m)}\). Degree four gives the smallest such error factor in this range. The accuracy of a structured moment estimate remains a separate question.

## Genuine amplitude cuts and their mixed pairing

Use the positive-floor family of R236 over \(I=[t_*-1/8,t_*]\), where \(t_*=(\log(4T+1))/2\), \(T=\lceil n^{1/3}\rceil\), and \(0<\tau=o(T^{-1/2})\) is fixed across each field's interval. Write \(w=\tanh(t)Ku\), \(u=\Phi_\tau(w)\), \(E=\|w\|_2^2\), and \(E_*=\|w(t_*,0)\|_2^2\) for the zero-floor endpoint energy. On a sequence with \(E_*\gtrsim\sqrt T\), R232 and R233 give \(E(t)\asymp E_*\) throughout \(I\), and \(E=O(T)\). Let \(z=u\mathbf1_{M_\epsilon(t)}\) for the actual R236 middle band, with fixed \(\epsilon>0\), lower amplitude \(\epsilon E/\sqrt n\), and upper amplitude \(\eta=C_1((1+E)/\sqrt p)^{1/4}\). [R236 middle-band reduction](gpt-smoothed-high-sign-drift-236.md#the-remaining-middle-band-jacobi-quadratic)

Fix \(0<\nu<\theta<1/24\) and put

\[
 b_E=\sqrt{1+E}\,p^{-1/4},\qquad A_H=b_Ep^\theta,\qquad
 A_C=b_Ep^{-2\theta+\nu} .
\]

The cuts use \(|w_i|\), while the weights remain \(u_i\). Split \(z\) into \(z_H\) at \(|w_i|\ge A_H\), \(z_C\) at \(A_C\le|w_i|<A_H\), and \(z_D\) at \(|w_i|<A_C\), all inside \(M_\epsilon(t)\). Set \(z_L=z_C+z_D\). The thresholds are ordered uniformly for sufficiently large primes. Indeed \(E=O(p^{1/3})\) gives \(A_H/\eta\lesssim p^{\theta-1/24}\), while \(A_C/(\epsilon E/\sqrt n)\gtrsim_\epsilon p^{1/12-2\theta+\nu}\).

If a piece has \(|w_i|\ge A\), then \(u_i\ge A\) on it and \(\|f\|_1\le\|f\|_2^2/A\). Since \(\|u\|_2^2=E+O(1)\), this implies

\[
 R(z_H)\lesssim p^{1/2-2\theta},\qquad
 R(z_C)\lesssim p^{1/2+4\theta-2\nu} .                              \tag{2}
\]

The entry bound proves \(|\langle z_H,Kz_H\rangle|\lesssim p^{-2\theta}E_*\). With \(f=z_C\) and \(v=z_H\), (1) and (2) give

\[
 |\langle z_C,Kz_H\rangle|
 \lesssim \|z_C\|_2\|z_H\|_2
       \bigl(p^{-1/8+\theta-\nu/2}+p^{-\nu/2}\bigr)
 \lesssim p^{-\nu/2}E_* .                                         \tag{3}
\]

The arithmetic part of (3) gives a saving even for certain support products exceeding \(p\). For instance, if the genuine pieces have effective supports \(R(z_H)\asymp p^{1/2-2\theta}\) and \(R(z_L)\asymp p^{1/2+3\theta}\), their product has order \(p^{1+\theta}\) and (1) gives relative saving \(O(p^{-\theta/4})\).

More generally, the lower amplitude of \(z_L\) and the mass bound \(\|u\|_1\lesssim\sqrt n\) imply \(R(z_L)\le |\operatorname{supp} z_L|\lesssim n/(\epsilon E)\). Formula (1) makes the full mixed pairing \(o(E_*)\) uniformly on any range where \(R(z_H)^2R(z_L)=o(p^{3/2})\). Substituting only the height bound \(R(z_H)\lesssim(1+E)/A_H^2\) and the lower-band support cap into that product gives \(O_\epsilon(nE/A_H^4)\). This substitution yields a little-oh only when \(A_H^4/(E/\sqrt p)\to\infty\), above the order of the R236 upper trim. For the full pair below the trim, the saving depends on the actual effective supports.

## What a nonvanishing signed integral requires

Write \(\Gamma(t)=\operatorname{sech}^2(t)/4\), as in R236. The uniform arithmetic savings above give

\[
 \begin{aligned}
 \int_I \Gamma\langle z,Kz\rangle\,dt
 &=\int_I\Gamma\bigl(\langle z_L,Kz_L\rangle
                       +2\langle z_H,Kz_D\rangle\bigr)\,dt
    +O\bigl(p^{-\nu/2}E_*/T\bigr).                                 \tag{4}
 \end{aligned}
\]

The original signed weight is retained. For any piece \(f(t)\) write \(e_I(f)=E_*^{-1}\int_I\|f(t)\|_2^2\,dt\). The interval is of fixed length and \(\Gamma\asymp T^{-1}\). By (4), \(\|K\|_{2\to2}\le1\), and Cauchy–Schwarz in width,

\[
 \frac T{E_*}|\Delta_{1/8}\Psi_\tau(t_*)|
 \lesssim \epsilon+ E_*^{-1/2}+p^{-\nu/2}
          +e_I(z_L)+e_I(z_D)^{1/2}.                              \tag{5}
\]

For a subsequence with absolute relative drift bounded below, take \(\epsilon\) sufficiently small and fixed before the prime limit. Then \(e_I(z_L)\) is bounded below since \(e_I(z_D)\le e_I(z_L)\). This forces a positive fraction of the endpoint scale in the width-averaged lower-middle energy. The same bound holds on a subset of widths of measure bounded below, since each piece has pointwise energy \(O(E_*)\). If the signed mixed integral is bounded below at relative scale, then \(e_I(z_D)\) is bounded below by (3) and Cauchy–Schwarz. At critical \(E_*\asymp\sqrt T\), the two amplitudes separating these statements have orders \(p^{-1/6+\theta}\) and \(p^{-1/6-2\theta+\nu}\). The R233 transfer gives the same conclusion from ordinary root drift. In the R235 test a critical-or-larger sequence with the required small damping budget forces the relative drift lower bound used here. [R233 transfer](gpt-positive-floor-root-drift-233.md#absolute-and-relative-transport-near-the-prescribed-width) · [R235 averaged test](gpt-moving-mask-damping-budget-235.md#width-averaged-first-tail-test)

There is a sharper necessary condition for the mixed part at a set of widths of positive measure. If \((T/E_*)|\int_I\Gamma\langle z_H,Kz_L\rangle\,dt|\) is bounded below, then \(|\langle z_H,Kz_L\rangle|\gtrsim E_*\) on such widths by the uniform \(O(E_*)\) bound on the integrand without \(\Gamma\). Each piece then has counting energy \(\gtrsim E_*\). The first term of (1) is \(o(1)\) with \(f=z_L\), since \(R(z_L)\lesssim n/(\epsilon E)\). Consequently these widths necessarily satisfy

\[
 R(z_H)^2 R(z_L)\gtrsim p^{3/2},\qquad
 R(z_L)\gtrsim p^{1/2+4\theta}.                                  \tag{6}
\]

The fourth-moment argument also specifies which arithmetic contributions a mixed pairing of this size would need. At these widths put \(v=z_H/\|z_H\|_2\) and \(F(j)=\sum_i v_i\phi_i(j)\). The normalized mixed pairing is bounded below in absolute value. Hölder on \(z_L/\|z_L\|_2\) then gives \(\mathbb E F^4\gtrsim n/R(z_L)\). In the fourth-moment expansion the whole sub-sum with a repeated index is \(O(1+p^{-1/2}R(z_H))=O(1)\). The comparison main term is bounded because \(\|v\|_2=1\). The repeated-index error follows by bounding the sum of absolute coefficient products for each of the six possible equal pairs by \(\|v\|_2^2\|v\|_1^2\). As \(n/R(z_L)\gtrsim \epsilon E\to\infty\), this proves

\[
 \sum_{i_1,i_2,i_3,i_4\ \mathrm{distinct}}
      v_{i_1}v_{i_2}v_{i_3}v_{i_4}
      \mathbb E_j\prod_{a=1}^4\phi_{i_a}(j)
 \gtrsim \frac n{R(z_L)} .                                      \tag{7}
\]

This is a signed aggregate over distinct centers from the genuine upper piece. The individual \(O(p^{-1/2})\) bound reduces (7) to the support restriction (6). Estimates (6) and (7) also hold with \(z_L\) replaced by \(z_D\) on the same widths for sufficiently large \(p\), since (3) is \(o(E_*)\). [Earlier distinct-center test for the delayed receiver](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md#the-required-contribution-from-four-distinct-centers)

The bound (7) persists after omitting short shift relations. If the coefficients of a nonzero relation \(\sum_a c_a i_a=0\) in the cyclic character group are integers with \(\sum_a c_a=0\) and \(\max |c_a|\le D\), a chosen nonzero coefficient map has fibers of length at most \(D\). Fix the other two indices and apply Cauchy–Schwarz to the weighted pushforwards of two indices with nonzero coefficients. The sum of their weights under the relation is at most \(D\|v\|_2^2\). Summation of the remaining two weights and the \(O(D^3)\) coefficient vectors costs \(O(D^4 R(z_H))\) in total. Each distinct moment is \(O(p^{-1/2})\), hence the deletion costs \(O(D^4p^{-2\theta})\) by (2). Uniformly on the widths in (7), \(D=o(p^{1/24+\theta/2})\) makes that deletion \(o(n/R(z_L))\), since \(n/R(z_L)\gtrsim_\epsilon E\gtrsim p^{1/6}\). [Earlier short-relation deletion](../coordination/roadmaps/delayed-window-receiver-fourth-moment.md#short-relations-can-also-be-removed)

The weighted lower self-pairing and the cross to the lowest remaining middle amplitudes in (4) still need a prime-uniform signed estimate. The R236 pseudo-row concerns only contracted scalar moment data. This derivation uses uniform inequalities throughout. The full paired ridge residual of R236 is a separate sufficient route. The first credited tail and the subsequent ordered Jacobi pairing remain open. [R236 scalar-moment limitation](gpt-smoothed-high-sign-drift-236.md#limitation-of-the-complete-scalar-moments) · [R236 ridge residual](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison)
