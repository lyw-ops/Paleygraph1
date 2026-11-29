# R236 paired ridge correction at moving widths

The derivatives of the two marked weights cancel in the paired boundary term. After extracting a primitive for the balanced part of the mass rate, the paired correction has a favorable sector-imbalance square and an adverse part strictly smaller than the weighted damping. The absorption holds over the whole stationary range \(E=O(T)\) for sufficiently large eligible primes. A single boundary and ridge residual then controls both the damping and imbalance branches. Its prime-uniform size remains open. [R236 mission](../coordination/missions/round-236/paired-ridge-signed-term.md)

## Exact weighted pair

Work on \(I=[t_*-1/16,t_*]\), where \(t_*=(\log(4T+1))/2\), \(T=\lceil n^{1/3}\rceil\), and \(n=(p-1)/2\) for eligible primes \(p\equiv1\pmod4\). At each width use the actual zero-floor stationary factors, the true bulk signs, and the same zero assignment for the two probes as in R235. Its notation is \(r=e^{-2t}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), \(\delta=\rho/\alpha\) and \(h=2r\). Write \(E=\|w\|^2\), \(E_s=\|P_sw\|^2\), \(y=k^2=1-g^2=rE/\rho^2\), and \(\xi=\log A_+(0)\), so that
\[
 a_s=A_{-s}(0)=e^{-s\xi},\qquad b_s=a_s^2,\qquad
 \xi'=\frac r{\rho^2}(E_+-E_-).
\]
All norms are counting norms. Write \(x_s\) for the scalar paired energy of R234, so \(x_++x_-=E\), and put \(\Delta_x=x_+-x_-\), \(\Delta_E=E_+-E_-\), and \(u_s=1-rx_s/\rho\). The scalar denominator \(u_s\) is at least \(g^2\) by R234. Retain the R235 ridge minimum \(m_s\), minimizer \(v_s\), complementary bulk mask \(C_s\), and weight \(\lambda_s=\rho^2g^2/(4\kappa^2r^2b_s)\). [Moving-width root derivative](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width) · [R234 fit](gpt-adaptive-paired-damping-234.md#stationary-quantities-and-uniform-sector-comparison) · [R235 notation](gpt-moving-mask-damping-budget-235.md#an-exact-combination-across-the-moving-masks)

The rank-one relation in R234 gives \((4J_s)^{-1}=r^2+m_s\) and \(h^2J_s=u_s/(1+x_s/\rho)\). Thus
\[
 b_s\lambda_s m_s=\frac{g^2}{4\kappa}\frac{x_s}{u_s}.
\]
Let \(A=1+E/\rho\). In R235 the continuous boundary function for sign \(s\) is \(H_s=(A/b_s-1)/16\). Differentiating with the marked weight still outside gives
\[
 b_s H_s'=\frac{A'+2sA\xi'}{16},\qquad \sum_s b_s H_s'=\frac{A'}8.
\]
This summation accounts for the derivatives of both marked weights. The functions \(H_s\) and \(b_s\) are absolutely continuous on \(I\). The fixed-mask identities below hold almost everywhere by the finite sign partition from R235. [R235 interval identity](gpt-moving-mask-damping-budget-235.md#exact-derivative-and-interval-identity)

Define
\[
 \mathcal D^b=\sum_s b_s\mathcal D_s,\quad
 \mathcal Q=\sum_s b_s\lambda_s\kappa\|C_s(v_s-j)\|^2,\quad
 S=\sum_s\frac{x_s}{u_s},\quad \mathcal U=\frac{g^2 S}{4\kappa}.
\]
Multiplying the two R235 identities by \(b_s\), adding, and using \(y'=-2gg'\) yields
\[
 \mathcal D^b+\mathcal Q+r\mathcal U+\mathcal R=\frac{A'}8+\frac{S}{16}y',
 \qquad
 \mathcal R=\frac{g^2\xi'}8\frac{\Delta_x}{u_+u_-} .                 \tag{1}
\]
Here \(x_+/u_+-x_-/u_-=\Delta_x/(u_+u_-)\) exactly. With \(u_{\mathrm{bal}}=1-rE/(2\rho)\), the balanced coefficient is \(S_{\mathrm{bal}}=E/u_{\mathrm{bal}}\). Taking the difference of the two fractions gives
\[
 S-S_{\mathrm{bal}}=\frac{r\Delta_x^2}{2\rho\,u_{\mathrm{bal}}u_+u_-}.
\]
Consequently the signed term after extracting \(S_{\mathrm{bal}}y'/16\) is exactly
\[
 \mathcal C:=\mathcal R-\frac{(S-S_{\mathrm{bal}})y'}{16}
 =\frac{r}{8\rho^2u_+u_-}\bigl(g^2\Delta_E\Delta_x-\nu\Delta_x^2\bigr),
 \qquad \nu=\frac{\rho y'}{4u_{\mathrm{bal}}}.                        \tag{2}
\]

## Absorption at the actual Paley parameters

The entry bound \(\max_{ij}|K_{ij}|\le\sqrt p/n\), the root lower bound \(u(0)\ge2\) for the stationary activation vector, and \(Kw=\delta Hu\) imply
\[
 \delta(2-2g/\sqrt n)\le (Kw)(0)\le 2g\sqrt{p/n}.
\]
Indeed \(\|w\|_1\le 2g\sqrt n\). Thus \(g\ge\delta/(\sqrt{p/n}+\delta/\sqrt n)\), whose right side tends to \(1/\sqrt2\) uniformly on \(I\). In particular \(y\le501/1000\) for all sufficiently large eligible primes. Also \(b_s\asymp1\) uniformly by the root bound on \(w\) from the same entry estimate. R232 gives \(y'=-2gy\beta'\) with \(|\beta'|\le1\), hence
\[
 \frac{\nu}{g^2}\le \frac{y}{g(2-y)}<\frac{12}{25} .                 \tag{3}
\]
Only an upper bound is needed in (3). [Paley entry bound](gpt-root-column-moment-trial-231.md#exact-mass-and-root-match) · [Width speed](gpt-moving-width-mass-growth-232.md#local-derivative-on-the-actual-moving-family)

For comparison with the sublinear argument, R234 yields
\[
 \sqrt{E_s}\le\sqrt{\delta x_s}+2\rho\sqrt{b_s\mathcal D_s}.
\]
Both sector pairs sum to \(E\), so this controls \(|x_s-E_s|\lesssim\sqrt{E\mathcal D^b}+\mathcal D^b\). Since \(\mathcal D_s\le\mathcal Z_s\le F_s\) and the R235 formula gives \(\sum_s b_s F_s\le E/(2\kappa\rho)\le E\) on these widths, this also gives the explicit bound
\[
 |\Delta_E-\Delta_x|\le16\sqrt{E\mathcal D^b}.                        \tag{4}
\]
Here the positive \(E_s-x_s\) is bounded by \(4\rho\sqrt{x_s b_s\mathcal D_s}+4\rho^2b_s\mathcal D_s\), the other difference has the opposite sign, and \(b_++b_-\ge2\) was used to bound \(\sum b_sF_s\). In particular the uncombined root-rate term in (1) obeys \(\mathcal R\ge c r\Delta_E^2-CrE\mathcal D^b\) by Young's inequality. The same form holds for \(\mathcal C\) by first writing the bracket in (2) as \((g^2-\nu)\Delta_x^2+g^2\Delta_x(\Delta_E-\Delta_x)\) and using (3) and (4). This gives absorption whenever \(E=o(T)\). The following pointwise comparison gives strict absorption over the full \(E=O(T)\) range.

Reserve the nonnegative term \(r g^2\Delta_x^2/(400\rho^2u_+u_-)\) in (2), which is at least \(r\Delta_x^2/1000\). By (3) the remaining coefficient of \(-\Delta_x^2\) is bounded above by \(g^2/2\) inside the bracket of (2). Suppose \(\Delta_x\ne0\), set \(d=|\Delta_x|/E\) and \(e=\operatorname{sgn}(\Delta_x)\Delta_E/E\), and consider the adverse case \(e<d/2\). In the sector with the smaller \(x_s\), write \(U=(1-d)/2=x_s/E\) and \(V=(1-e)/2=E_s/E\), so \(V>U\). The fit bound gives
\[
 b_s\mathcal D_s\ge\frac{E}{4\rho^2}(\sqrt V-\sqrt U)^2 .
\]
Put \(b=d/(d-e)\in(0,2)\) in this comparison only. Dividing the adverse term by \(b_s\mathcal D_s\), using \(rEg^2=\rho^2 y(1-y)\le1/4\) and \((\sqrt V+\sqrt U)^2\le2-d-e\), bounds the ratio by
\[
 \frac{(2-d-e)b(1-b/2)}{2u_+u_-}.                                   \tag{5}
\]
To bound (5), note \(u_+u_-=u_{\mathrm{bal}}^2-(\rho y)^2d^2/4\ge1-\rho y\ge499/1000\).

- For \(0<b\le3/8\), use \(2-d-e\le3\) and \(b(1-b/2)\le39/128\). This gives at most \((117/128)/(998/1000)\).
- For \(3/8\le b\le1/2\), the bound \(e\ge-1\) gives \(d\le b/(1-b)\), hence \(2-d-e=2+d(1/b-2)\le12/5\). Also \(b(1-b/2)\le3/8\), giving at most \((9/10)/(998/1000)\).
- For \(1/2\le b<2\), write \(2-d-e=2-(2-1/b)d\). For \(a=2-1/b\in[0,2]\) and \(v=\rho y/2\), the derivative of \((2-ad)/(u_{\mathrm{bal}}^2-v^2d^2)\) has numerator \(-a u_{\mathrm{bal}}^2+4v^2d-av^2d^2\), nondecreasing on \([0,1]\). The maximum is at an endpoint. At \(d=0\), (5) is at most \((1/2)/(1499/2000)^2\). At \(d=1\), it is at most \((3/4)/(998/1000)\).

All four displayed bounds are strictly less than \(19/20\). This proves \(\mathcal C\ge r\Delta_x^2/1000-(19/20)\mathcal D^b\), including the cases \(\Delta_x=0\) and \(e\ge d/2\) where the adverse term is absent. From (4), \(r\Delta_E^2\le2r\Delta_x^2+512rE\mathcal D^b\), and \(rE\le501/1000\). A convenient uniform consequence is
\[
 \boxed{\quad
 \mathcal D^b+\mathcal C\ge \frac{\mathcal D^b}{40}+\frac{r\Delta_E^2}{16000}.
 \quad}                                                            \tag{6}
\]
The constants apply uniformly for all sufficiently large eligible primes and \(t\in I\) where the derivatives exist. The Paley bound on \(y\) covers the full range under consideration. All inequalities retain the actual masks.

## Integrated boundary and ridge comparison

Use the primitive for the balanced mass rate
\[
 \mathcal P(t,y)=\frac{\rho(t)^2}{16r(t)}\int_0^y\frac{z}{1-\rho(t)z/2}\,dz,
 \qquad
 \mathcal V(t)=\frac{1+E(t)/\rho(t)}8+\mathcal P(t,y(t))
 =\frac18-\frac1{4r(t)}\log(1-\rho(t)y(t)/2).
\]
Then \(\partial_y\mathcal P=S_{\mathrm{bal}}/16\) at \(y(t)\), and \((\partial_t\mathcal P)_y\ge0\) since \(\rho\) increases and \(r\) decreases. The function \(\mathcal V\) is absolutely continuous. Equations (1) and (2) give, almost everywhere,
\[
 \mathcal V'=\mathcal D^b+\mathcal C+\mathcal Q+r\mathcal U+(\partial_t\mathcal P)_y.
\]
There is no boundary term at a bulk sign switch. Thus the single boundary and ridge residual
\[
 \mathfrak M_I=[\mathcal V]_I-\int_I\bigl(\mathcal Q+r\mathcal U+(\partial_t\mathcal P)_y\bigr)\,dt
\]
is nonnegative and satisfies
\[
 \frac1{40}\int_I\mathcal D^b\,dt+\frac1{16000}\int_I r\Delta_E^2\,dt\le\mathfrak M_I .             \tag{7}
\]
The full residual also gives an unconditional cap
\[
 E(t_*)\lesssim 1+(T^2\mathfrak M_I)^{1/3}.                             \tag{8}
\]
Indeed, take a width in \(I\) with \(E\) larger than a fixed constant. If \(|\Delta_E|\ge E/2\), then \(r\Delta_E^2\gtrsim E^2/T\gtrsim E^3/T^2\) by \(E=O(T)\). Otherwise the smaller Fourier-sector energy \(B=\min_s E_s\) is at least \(E/4\). The cubic maximum inequality of R234, applied at this width as in R235, gives \(\max_s\mathcal D_s\gtrsim E^3/T^2\). As \(b_s\asymp1\), the left side of (7) bounds a constant times \(\int_I E(t)^3/T^2\,dt\) whenever \(E(t_*)\) is sufficiently large. Here \(E(t)\asymp E(t_*)\) throughout the fixed-length interval by R235. This proves (8). Thus the single sufficient estimate \(\mathfrak M_I=o(T^{-1/2})\) gives the first credited tail through \(E(t_*)=o(\sqrt T)\). It needs no separate signed drift estimate. [R234 cubic damping comparison](gpt-adaptive-paired-damping-234.md#adaptive-width-comparison-and-the-original-width-refinement) · [R235 first-tail criterion](gpt-moving-mask-damping-budget-235.md#width-averaged-first-tail-test)

Subtracting \(\int_I(\mathcal C)_+\,dt\) from \(\mathfrak M_I\) gives a residual equivalent to the damping budget alone. The difference is \(\int_I(\mathcal D^b-(\mathcal C)_-)\,dt\) and lies between \(\frac1{20}\int_I\mathcal D^b\,dt\) and \(\int_I\mathcal D^b\,dt\). Here \((\mathcal C)_\pm\) denote the nonnegative positive and negative parts. Using this damping-equivalent residual in the R235 test still requires the independent R233 drift estimate.

The boundary minus ridge comparison in (7) still involves the actual \(v_s,C_s\). Indeed \((\partial_t\mathcal P)_y=O(rE^2)\), and \(|\mathcal V'|\lesssim E'\) follows from R235 and \(|y'|\le2y\), so the upper bound by the energy increment alone is still too coarse at critical scale. The prime-uniform residual and the separate positive-floor drift remain open, as does the first credited tail. The argument is deterministic.
