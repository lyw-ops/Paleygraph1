# R247 finite secant and marked-column response

The actual two-width change of the normalized R246 scalar is comparable to a positive weighted squared difference of the two stationary states. On a short edge the bulk forcing of this difference is absorbed into that same norm, with a floor error \(O(\tau/r_*)\) after summing the fixed partition. For \(\tau=T^{-2}\), this proves equivalence between the soft scalar upper test and the rooted two-resolvent estimate in the mission. The latter remains open through eligible primes. [R247 mission](../coordination/missions/round-247/finite-secant-root-reduction.md)

## The actual family and its two-state loss

Use eligible primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\frac12\log(4T+1)\), \(r_*=(4T+1)^{-1}\), and \(I=[t_*-1/16,t_*]\). All vector norms and inner products count coordinates. At each width \(v\in I\) put \(r_v=e^{-2v}\), \(\rho_v=1-r_v\), \(\alpha_v=1+r_v\), \(\kappa_v=1-r_v^2\), and \(\delta_v=\rho_v/\alpha_v\). Use the true stationary family with a positive floor fixed in width, \(\omega_0=1\) and \(\omega_i=\tau/n\) off the root. We allow \(0<\tau\le1\) for the comparison estimates and take \(\tau=T^{-2}\) for the mission. This is an auxiliary stationary floor. The original orbit uses floor \(1/T\).

Write \(j=n^{-1/2}\mathbf1\), \(H=I-jj^{\mathsf T}\). The actual Paley operator satisfies \(K=K^{\mathsf T}\), \(K^2=H\), and \(Kj=0\). Let \(w_v=\delta_v K u_v\) and \(u_v(i)=\sqrt{w_v(i)^2+4\omega_i}\). Put
\[
 A_\tau=1+(1-1/n)\tau,\qquad
 g_v=\langle j,u_v\rangle/2,\qquad
 q_v=\tfrac12\operatorname{sech}(v)Hu_v,\qquad k_v=\|q_v\|.
\]
Use the R246 normalized variables
\[
 \bar E_v=\frac{\|w_v\|^2}{A_\tau},\qquad
 \bar g_v=\frac{g_v}{\sqrt{A_\tau}},\qquad
 \bar k_v=\frac{k_v}{\sqrt{A_\tau}},\qquad
 \beta_v=\operatorname{atanh}\bar g_v,\qquad e_v=q_v/k_v.
\]
Then \(\bar g_v^2+\bar k_v^2=1\), \(\bar k_v^2=r_v\bar E_v/\rho_v^2\), and \(|\beta_v'|\le1\). The true unit direction of \(w_v\) is \(K e_v\), since \(w_v=2\sinh(v)Kq_v\). The row bound \(|K_{ij}|\le\sqrt p/n\) and \(Kw_v=\delta_v Hu_v\) at the root give \(\bar g_v\gtrsim1\), \(u_v(0)\asymp1\), and \(\bar E_v\gtrsim1\). Indeed \(\|w_v\|_1\le\|u_v\|_1=2g_v\sqrt n\), \(u_v(0)\ge2\), and \(g_v\le\sqrt{A_\tau}\). The normalized mass identity gives \(\bar E_v=O(r_*^{-1})\). Also \(\bar E_v=4\sinh^2(v)\operatorname{sech}^2\beta_v\), so all energies \(\bar E_v\) on \(I\) are comparable uniformly, and \(r_v\asymp r_*\). [R233 stationary speed and cross pairings](gpt-positive-floor-root-drift-233.md) · [R246 normalized scalar](gpt-balanced-scalar-residual-246.md#positive-floor-endpoints)

For an edge \(s<t\) of length \(h=t-s\) in \(I\), define
\[
 L_i=\frac{u_t(i)u_s(i)-w_t(i)w_s(i)-4\omega_i}{4},\qquad L=\sum_iL_i .
\]
Writing \(\xi_i(v)=\operatorname{arsinh}(w_v(i)/(2\sqrt{\omega_i}))\) gives \(L_i=\omega_i(\cosh(\xi_i(t)-\xi_i(s))-1)\ge0\). Since \(\|u_v\|^2-\|w_v\|^2=4A_\tau\) at each width,
\[
 8L=\|w_t-w_s\|^2-\|u_t-u_s\|^2.
\]
The symmetric cross pairing at equal floor gives \(g_tg_s+\cosh(h)\langle q_t,q_s\rangle=A_\tau+L\). Divide its centered part by \(A_\tau\bar k_t\bar k_s\), using \((1-\bar g_t\bar g_s)/(\bar k_t\bar k_s)=\cosh(\beta_t-\beta_s)\), to obtain
\[
 \cosh h-\cosh(\beta_t-\beta_s)
 =\frac{\cosh h}{2}\|e_t-e_s\|^2+\frac{L}{A_\tau\bar k_t\bar k_s}.       \tag{1}
\]
This formula includes the root in \(L\). [R233 exact equal-floor identities](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate)

## A positive norm for the scalar increment

Write \(B^\tau_v=(\alpha_v/\rho_v)\bar E_v/(1-r_v\bar E_v/(2\rho_v))\). The normalized R246 derivative formula is
\[
 (B^\tau_v)'=
 \frac{\alpha_v\bar E_v}
      {\rho_v(1-r_v\bar E_v/(2\rho_v))^2}
 \left[2\bar g_v(1-\beta_v')+(1-\bar g_v)^2+
                 (1-\delta_v)\bar k_v^2+\frac{4r_v^2}{\kappa_v}\right].
\]
All terms in brackets are nonnegative. The last three terms together are comparable to \(r_*^2(1+\bar E_t)^2\), since \(1-\bar g_v=\bar k_v^2/(1+\bar g_v)\) and \(r_v\asymp r_*\), \(\bar E_v\asymp\bar E_t\). The scalar denominator is uniformly bounded below by the normalized mass identity. Set \(P=h-(\beta_t-\beta_s)\in[0,2h]\) and \(b=r_*(1+\bar E_t)\). Integration gives, uniformly for \(0<h\le1/16\),
\[
 B_t^\tau-B_s^\tau\asymp \bar E_t(P+h b^2).                         \tag{2}
\]
[Derivative and normalized mass parameters](gpt-balanced-scalar-residual-246.md#positive-floor-endpoints)

The logarithmic radial ratio \(\ell=\log(\sqrt{\bar E_t}/\sqrt{\bar E_s})\) is the integral of \(\alpha_v/\rho_v-\bar g_v\beta_v'\). The integrand is the sum of \(\bar g_v(1-\beta_v')\) and \(\alpha_v/\rho_v-\bar g_v\asymp b\). It follows that \(\ell\asymp P+h b\) and \(0\le\ell\lesssim h\). The squared radial contribution \((\|w_t\|-\|w_s\|)^2=A_\tau\bar E_t(1-e^{-\ell})^2\) is consequently comparable to \(\bar E_t(P^2+h^2b^2)\). The centered isometry of \(K\) gives the exact decomposition
\[
 \|w_t-w_s\|^2=(\|w_t\|-\|w_s\|)^2
                   +\|w_t\|\|w_s\|\|e_t-e_s\|^2.
\]
By (1) and \(A_\tau\bar k_t\bar k_s\asymp r_*\bar E_t\), the angular part of this decomposition plus \(L/r_*\) is comparable to \(\bar E_t(\cosh h-\cosh(h-P))\). For \(0\le P\le2h\), the last difference is \(2\sinh(P/2)\sinh(h-P/2)\asymp P(2h-P)\), with absolute constants on the full edge-length range. Adding the \(P^2\) radial term gives \(hP\) up to absolute constants. In particular the comparison includes negative \(\beta_t-\beta_s\). [R246 signed orientation test](gpt-two-width-scalar-prime-bound-246.md#actual-crossed-factors-and-orientation)

Define the actual diagonal secant and its positive weight by
\[
 D=\operatorname{diag}\frac{w_t(i)+w_s(i)}{u_t(i)+u_s(i)},\qquad
 M=I-D^2,\qquad W=I+r_*^{-1}M.
\]
For a positive floor, every \(|D_{ii}|<1\). Also \(u_t-u_s=D(w_t-w_s)\) by the difference of squares, including sites with \(w_t=w_s\). With \(\Delta w=w_t-w_s\) and \(\|z\|_W^2=\langle z,Wz\rangle\), one has
\[
 \boxed{\quad
 \|\Delta w\|_W^2=\|\Delta w\|^2+8L/r_*
             \asymp h(B_t^\tau-B_s^\tau).
 \quad}                                                           \tag{3}
\]
The comparability constants are uniform even as the edge length decreases within \(I\).

## One common forcing and the weighted response bounds

Use \(R_v=(I-\delta_v K D)^{-1}\) for \(v=s,t\) on this edge. These exist by contraction, since \(\|KD\|\le1\). The actual row
\[
 F=u_s-Dw_s=u_t-Dw_t=\tfrac12 M(u_s+u_t)
\]
is common to both widths and nonnegative. A coordinate computation gives
\[
 (u_s(i)+u_t(i))^2-(w_s(i)+w_t(i))^2=16\omega_i+8L_i,\qquad
 \frac{F_i^2}{M_{ii}}=4\omega_i+2L_i.
\]
At the root \(F_0=(8+4L_0)/(u_s(0)+u_t(0))\asymp1\), since the denominator is bounded, \(L_0\ge0\), and \(F_0\le(u_s(0)+u_t(0))/2\). The true stationary equations give \(w_v=\delta_v R_v KF\). The resolvent identity for the same operator \(KD\) then proves
\[
 \Delta w=(\delta_t-\delta_s)R_tR_s K F.                            \tag{4}
\]
This identity uses the same genuine secant at both endpoints.

Here are two bounds with explicit constants. For every such width \(v\), \(\delta_v\ge1/2\) and \(1-\delta_v^2\ge r_*\) once \(T\ge2\). If \(z=R_v a\), then \(z-a=\delta_v KDz\). Squaring and using \(\|K\|\le1\) gives
\[
 \tfrac14 r_*\|z\|_W^2
 \le (1-\delta_v^2)\|z\|^2+\delta_v^2\|M^{1/2}z\|^2
 \le 2\langle z,a\rangle-\|a\|^2
 \le 2\|z\|_W\|a\|.
\]
Thus \(\|R_v\|_{2\to W}\le8/r_*\).

For \(y=R_v K M^{1/2} a\), the equation for \(y\) places it in the centered subspace. Write \(b=M^{1/2}a\), \(\lambda=\langle j,Dy\rangle\), and \(d=\|M^{1/2}y\|\). The identity \(Ky=\delta_v HDy+Hb\) gives
\[
 (1-\delta_v^2)\|y\|^2+\delta_v^2(d^2+|\lambda|^2)
 =2\delta_v\langle HDy,Hb\rangle+\|Hb\|^2 .
\]
Since \(D\) commutes with \(M^{1/2}\), the first inner product is at most \((d+|\lambda|)\|a\|\), by removing its constant part and applying Cauchy–Schwarz to the two terms. Also \(\|Hb\|\le\|a\|\). Young's inequality bounds the right side by \(\delta_v^2(d^2+|\lambda|^2)/2+5\|a\|^2\). The remaining left side bounds \(r_*\|y\|_W^2/8\). Hence
\[
 \|R_v K M^{1/2}\|_{2\to W}\le\sqrt{40}\,r_*^{-1/2}.                \tag{5}
\]

## Absorbing the genuine bulk forcing

Let \(F_{\rm bulk}=F-F_0e_0\). The coordinate identity gives \(\|M^{-1/2}F_{\rm bulk}\|^2=4(1-1/n)\tau+2\sum_{i\ne0}L_i\le4\tau+2L\). On \(I\) the derivative \(\delta'_v=1-\delta_v^2\) lies between \(r_*\) and \(4e^{1/8}r_*\). Applying the two response bounds consecutively to (4) yields
\[
 \|(\delta_t-\delta_s)R_tR_s K F_{\rm bulk}\|_W
 \le C_0 h\sqrt{(4\tau+2L)/r_*}
 \le 2C_0 h\sqrt{\tau/r_*}+\tfrac12 C_0 h\,\|\Delta w\|_W ,
 \qquad C_0=32e^{1/8}\sqrt{40}<256 .                                \tag{6}
\]
The last inequality uses the exact norm identity in (3). For the numerical inequality on \(C_0\) it suffices to use \(e^{1/8}\le8/7\) and \(\sqrt{40}<7\).

Partition \(I\) into \(m\) equal edges with \(m\ge16\), for example \(m=16\) and \(h=1/256\). Keep \(m\) fixed through the primes. Then \(C_0h/2<1/2\). Put \(Z_{s,t}=\|R_tR_s K e_0\|_W\) using the weight of that edge. By the two triangle inequalities applied to (4) and (6),
\[
 \|\Delta w\|_W^2\lesssim h^2 r_*^2 Z_{s,t}^2+h^2\tau/r_*,
 \qquad
 h^2 r_*^2 Z_{s,t}^2\lesssim \|\Delta w\|_W^2+h^2\tau/r_* ,
\]
using \(F_0\asymp1\) and \(\delta_t-\delta_s\asymp h r_*\). By (3), summing after division by \(h\) gives
\[
 \boxed{
 \begin{aligned}
 [B^\tau]_I&\lesssim h r_*^2\sum_{\text{edges }s,t} Z_{s,t}^2+\tau/r_*,\\
 h r_*^2\sum_{\text{edges }s,t} Z_{s,t}^2&\lesssim [B^\tau]_I+\tau/r_* .
 \end{aligned}}                                                   \tag{7}
\]
The error term still uses the true secant. The part of the bulk forcing produced by crossed loss has been absorbed on each edge.

For \(\tau=T^{-2}\), one has \(\tau/r_*=O(T^{-1})=o(T^{-1/2})\). At every such fixed partition, therefore, \([B^\tau]_I=o(T^{-1/2})\) holds if and only if \(\sum_{\rm edges} Z_{s,t}^2=o(T^{3/2})\). The same equivalence holds at \(\tau=o(T^{-3/2})\). The equivalence is with the actual normalized soft scalar.

By R246, the scalar increment satisfies \([B^\tau]_I\gtrsim T^{-2}\bar E_{t_*}^3\), and thus the rooted estimate would give \(\bar E_{t_*}=o(\sqrt T)\). The same-width comparison in R233 then gives \(\|w(t_*,0)\|^2\lesssim A_\tau\bar E_{t_*}+\tau T=o(\sqrt T)\). R227 and R220 D2 imply the original first credited squared tail \(o(n^{7/6})\) for every fixed threshold at \(a=\lfloor\sqrt T\rfloor\), \(b=4T\) and orbit floor \(1/T\). The actual rooted estimate through eligible primes remains open. This argument makes no numerical claim and leaves the ordered nonzero-frequency Jacobi pairing pending. [R246 soft scalar implication](gpt-balanced-scalar-residual-246.md#positive-floor-endpoints) · [R233 same-width bound](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors) · [Transfer to the original tail](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

## A single-resolvent test for the endpoint energy

The same secant supplies a separate sufficient test. On any one edge of the above partition,
\[
 L\le(\cosh h-1)k_t k_s\le8 h^2 r_*\|w_s\|^2 .
\]
The first inequality is (1). For the second use \(\cosh h-1\le h^2\), \(k_t/k_s\le e^h\) from \(|\beta'_v|\le1\), and \(k_s^2=r_s\|w_s\|^2/\rho_s^2\), with \(e^h\le2\), \(r_s/r_*\le2\), and \(\rho_s\ge3/4\). Thus (5) gives
\[
 \|\delta_s R_s K F_{\rm bulk}\|
 \le 2\sqrt{40}\sqrt{\tau/r_*}+4\sqrt{40}\,h\,\|w_s\|.
\]
The last coefficient is less than \(1/2\) for \(h\le1/256\). The actual endpoint identity \(w_s=\delta_s F_0 R_s K e_0+\delta_s R_s K F_{\rm bulk}\) and \(\delta_s F_0\asymp1\) yield
\[
 \|w_s\|^2\lesssim \|R_s K e_0\|^2+\tau/r_*,
 \qquad
 \|R_s K e_0\|^2\lesssim \|w_s\|^2+\tau/r_* .                     \tag{8}
\]
Consequently, at any \(\tau=o(T^{-1/2})\), the actual counting-norm bound \(\|R_s K e_0\|^2=o(\sqrt T)\) on a single fixed edge is equivalent to the endpoint stationary energy estimate \(\|w(t_*,0)\|^2=o(\sqrt T)\). Here one uses width comparability and the R233 same-width comparison in both directions. This also suffices for the original first credited tail. The single-resolvent condition concerns the endpoint energy, while (7) concerns the scalar increment. Both use the secant from the true two endpoint states. The prime-uniform single-resolvent bound remains open. [R233 same-width comparison](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors)
