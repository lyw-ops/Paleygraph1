# R244 native residual for the smooth stationary family

The actual positive-floor R243 proxy has a native boundary-minus-cost identity. The harmonic boundary error is negligible at the critical scale on \(\tau=o(T^{-4})\). On the R243 superthin schedule, the signed motion has an exponentially small primitive, so the single boundary-minus-cost comparison is equivalent to the hard R236 comparison. The critical-scale upper bound on that boundary-minus-cost comparison remains open. [R244 mission](../coordination/missions/round-244/native-soft-residual.md)

## Exact pair identity

Use \(n=(p-1)/2\) for eligible primes \(p\equiv1\bmod4\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\log(4T+1)/2\), \(I=[t_*-1/16,t_*]\), and the counting norm. Fix the positive stationary floor \(\tau=o(T^{-1/2})\) in width. Put \(r=e^{-2t}\), \(\rho=1-r\), \(\kappa=1-r^2\), \(\delta=\rho/(1+r)\), and take the genuine solution \(w=\delta Ku\) with \(u_i^2=w_i^2+4\omega_i\), \(\omega_0=1\), and \(\omega_i=\tau/n\) on the bulk. Use \(g=\langle j,u\rangle/2\), \(j=\mathbf{1}/\sqrt n\), \(E=\|w\|^2\), \(\gamma=1-1/n\), and \(A_s=(u+s w)/2\), with \(s\in\{+1,-1\}\). Let \(\xi=\log A_+(0)\), \(a_s=A_{-s}(0)=e^{-s\xi}\), and \(b_s=a_s^2\). These quantities are smooth on \(I\), with \(g,a_s\asymp1\) and \(E=O(T)\). The original R220 orbit retains its different prescribed floor \(1/T\). [R233 smooth stationary family](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate) · [R242 definitions and estimates](gpt-soft-damping-all-amplitudes-242.md#stationary-equation-and-floor-scales)

Take the actual R242 weights \(C_s=\operatorname{diag}(A_{-s}/u)\) off the root, zero at the root, and the normal operators \(N_s=r^2 I+\kappa P_s C_s P_s\) on \(\operatorname{ran}P_s\). Use \(f_s=N_s^{-1}P_s e_0\), root height \(\mathcal Z_s=\langle P_s e_0,f_s\rangle/4\), damping \(\mathcal D_s=r^2\|f_s\|^2/4\), and the same fit minimizer \(v_s=\kappa N_s^{-1}P_s C_s j\). Write
\[
 m_s=r^2\|v_s\|^2+\kappa\|C_s^{1/2}(v_s-j)\|^2,\qquad
 \lambda_s=\frac{\rho^2 g^2}{4\kappa^2r^2 b_s},\qquad
 J_s=\lambda_s\kappa\|C_s^{1/2}(v_s-j)\|^2 .
\]
Define \(F_s=\mathcal Z_s+\lambda_s m_s\), \(A=1+E/\rho\), and the signed boundary defect
\[
 e_s=\frac{\kappa F_s}{4}-\frac{A-b_s}{16b_s},\qquad
 \mathcal E=\sum_s b_s e_s,\qquad
 \mathcal W=2\xi'\sum_s s b_s e_s .
\]
Primes denote differentiation in width on the actual fixed-floor family. The individual identity at positive floor is
\[
 \begin{split}
 \mathcal D_s={}&\left(\frac{\kappa F_s}{4}\right)'
       -J_s-\lambda_s m_s\left[r+\frac{\kappa}{2}
                         \left(\frac{g'}g-\frac{a_s'}{a_s}\right)\right]
       +M_s,\\
 M_s={}&\frac{\kappa^2}{16}
 \left[\langle f_s,C_s'f_s\rangle
       -4\lambda_s\langle v_s-j,C_s'(v_s-j)\rangle\right] .
 \end{split}                                                        \tag{1}
\]
Indeed the inverse derivative for \(\mathcal Z_s\) gives \(\mathcal D_s=(\kappa\mathcal Z_s/4)'+(\kappa^2/16)\langle f_s,C_s'f_s\rangle\). The derivative of \(m_s\) at its minimizing vector is
\[
 m_s'=\frac{4r^2}{\kappa}(m_s-\|v_s\|^2)
              +\kappa\langle v_s-j,C_s'(v_s-j)\rangle .
\]
Combining terms uses \(r^2\lambda_s\|v_s\|^2=\lambda_s m_s-J_s\) and \(2r^2-1+\kappa \lambda_s'/(4\lambda_s)=r+\frac{\kappa}{2}(g'/g-a_s'/a_s)\). This gives (1) with the sign of the weight motion as displayed. [R235 fixed-mask derivative](gpt-moving-mask-damping-budget-235.md#exact-derivative-and-interval-identity) · [R242 smooth motion](gpt-soft-damping-all-amplitudes-242.md#smooth-weight-motion)

The marked weights \(b_s\) must stay outside the individual model derivative. In fact
\[
 \sum_s b_s\left(\frac{A-b_s}{16b_s}\right)'=\frac{A'}8,\qquad
 \sum_s b_s e_s'=\mathcal E'+\mathcal W ,
\]
where \(b_s'=-2s\xi' b_s\). Put \(S_s=\rho^2m_s/(\kappa r^2)\), \(S=S_++S_-\), \(y=1-g^2\), and \(S_{\rm bal}=E/(1-rE/(2\rho))\). Then
\[
 \mathcal Q=\sum_s b_s J_s,\qquad
 \mathcal U=\sum_s b_s\lambda_s m_s=\frac{g^2 S}{4\kappa},\qquad
 M^b=\sum_s b_s M_s .
\]
The sum of the logarithmic pieces of (1) after pairing is \(g^2\xi'(S_+-S_-)/8-Sy'/16\). This follows from \(a_s'/a_s=-s\xi'\), \(y'=-2gg'\), and \(b_s\lambda_s m_s=g^2 S_s/(4\kappa)\). It gives the exact R243 proxy on the left of the identity
\[
 \begin{split}
 H^\tau&=\sum_s b_s\mathcal D_s
       +\frac{g^2\xi'}8(S_+-S_-)-\frac{(S-S_{\rm bal})y'}{16},\\
 H^\tau+\mathcal Q+r\mathcal U
       &=\frac{A'}8+\frac{S_{\rm bal}}{16}y'
                  +\mathcal E'+\mathcal W+M^b .
 \end{split}                                                        \tag{2}
\]

The correct argument for the balanced primitive is \(\widetilde y=1+\gamma\tau-g^2=rE/\rho^2\), with \(\widetilde y'=y'\). Set
\[
 \mathcal P(t,z)=\frac{\rho^2}{16r}\int_0^z\frac{q}{1-\rho q/2}\,dq,
 \qquad
 \mathcal V=\frac{A}{8}+\mathcal P(t,\widetilde y)
       =\frac18-\frac{1}{4r}\log(1-\rho\widetilde y/2).
\]
The mass identity bounds \(0\le\widetilde y\le1+\gamma\tau\), giving a uniformly positive denominator on this domain for large primes. One has \(\partial_z\mathcal P(t,\widetilde y)=S_{\rm bal}/16\). Therefore for every \(J=[l,h]\subseteq I\), using \([F]_J=F(h)-F(l)\),
\[
 \boxed{\quad
 \int_J H^\tau\,dt=
   [\mathcal V+\mathcal E]_J
    -\int_J \bigl(\mathcal Q+r\mathcal U+\partial_t\mathcal P(t,\widetilde y)\bigr)\,dt
    +\int_J (M^b+\mathcal W)\,dt .\quad}                              \tag{3}
\]
The derivative \(\partial_t\mathcal P\) holds its second argument fixed. The three subtracted costs are nonnegative: \(\mathcal Q,\mathcal U\ge0\) by the fit minimum, while \(\rho^2/r\) and \((1-\rho q/2)^{-1}\) are nondecreasing in width on the allowed \(q\ge0\) range. At zero floor the corresponding formula has \(\mathcal E,\mathcal W,M^b\) absent and holds on every subinterval by the absolutely continuous hard identity. [Hard primitive and absorption](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison) · [Genuine soft proxy](gpt-thin-floor-hard-transport-243.md#transport-of-the-r236-paired-integrand)

## Harmonic defect and primitive of the signed motion

Write \(\epsilon=\sqrt{\tau}/r\) and \(k=\sqrt{\widetilde y}\). The square expansion in R242 (4) gives
\[
 \max_s |b_s e_s|\lesssim \tau+\epsilon\sqrt{1+E}+\epsilon^2 .
\]
Its \(2\gamma\tau\) mass shift is included here. The actual weighted speed identity in R233 gives \(|\xi'|\le k=O(1)\), since the marked site's weight is one. Consequently, with \(E_I=\sup_I E\), one has uniformly in \(J\subseteq I\)
\[
 |[\mathcal E]_J|+\int_J|\mathcal W|\,dt
 \ \lesssim\ \tau+\sqrt{\tau}\,T\sqrt{1+E_I}+\tau T^2.                 \tag{4}
\]
In particular (4) is \(o(T^{-1/2})\) on every \(\tau=o(T^{-4})\) schedule even at \(E_I=O(T)\), and on \(\tau=o(T^{-7/2})\) when \(E_I=O(\sqrt T)\). This controls the harmonic contributions in (3) on polynomial schedules. [R242 square expansion](gpt-soft-damping-all-amplitudes-242.md#exact-fit-and-the-opposite-sector-energy) · [R233 weighted speed](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate)

To assess \(M^b\), take \(0<\tau\le\exp(-16n^2)\). The same-width floor comparison gives \(\|w^\tau-w^0\|\lesssim\sqrt{\tau/r}\), whence \(|E^\tau-E^0|\lesssim\sqrt{\tau}/r\), \(|\widetilde y^\tau-y^0|\lesssim\sqrt{\tau}\) and \(\max_s|b_s^\tau-b_s^0|\lesssim\sqrt{\tau/r}\). The logarithmic expression for \(\mathcal V\) and the integral expression for \(\partial_t\mathcal P\) give
\[
 \begin{split}
  |\mathcal V^\tau-\mathcal V^0| &\lesssim \sqrt{\tau}/r,\\
  |\partial_t\mathcal P(t,\widetilde y^\tau)
            -\partial_t\mathcal P(t,y^0)|&\lesssim \sqrt{\tau}/r .
 \end{split}                                                         \tag{5}
\]
For the second bound, differentiating at fixed second argument gives \(\partial_z\partial_t\mathcal P=O(r^{-1})\) on \(0\le z\le1+\gamma\tau\) because the denominators are bounded below, \(\rho'=2r\), and \(r'=-2r\). By R243 (9), the differences of \(J_s,\lambda_s m_s\) have \(L^1(I)\) norm \(O(e^{-2n})\). Multiplication by \(b_s^\sigma\) and \(r\) preserves this error, since the marked weights are uniformly bounded and differ by \(O(\sqrt{\tau/r})\), while the unweighted quantities are separately \(O(r^{-2})\). It follows that \(\mathcal Q^\tau+r\mathcal U^\tau\) differs from its hard counterpart by \(O(e^{-2n})\) in \(L^1(I)\). The same norm bound for \(H^\tau-H^0\) is R243 (13). [R233 fixed-width floor comparison](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors) · [R243 integral comparisons](gpt-thin-floor-hard-transport-243.md#transport-of-the-r236-paired-integrand)

Subtracting the hard version of (3) from the smooth one and using (4) and (5) proves
\[
 \boxed{\qquad
 \sup_{J=[l,h]\subseteq I}\left|\int_J M^b(t)\,dt\right|
       \lesssim e^{-2n}
       \qquad(0<\tau\le e^{-16n^2}).\qquad}                             \tag{6}
\]
In particular any real bounded-variation weight \(\phi\) has signed pairing \(\bigl|\int_I \phi M^b\,dt\bigr|\lesssim e^{-2n}(\|\phi\|_\infty+\operatorname{TV}_I\phi)\), by integration by parts with the primitive based at the left endpoint. Equation (6) controls the signed primitive and does not bound \(\int_I |M^b|\) or the individual sector motions. Its proof uses superthin integral transport. The estimate in (4) by itself gives no bound for the signed motion at a polynomial floor.

## Remaining arithmetic comparison

Let
\[
 \mathfrak M^{\rm bd}_I(\tau)
     =[\mathcal V]_I-\int_I
             \bigl(\mathcal Q+r\mathcal U+\partial_t\mathcal P(t,\widetilde y)\bigr)\,dt .
\]
For every choice of \(0<\tau(p)\le e^{-16n^2}\), (3), (4), (6), and R243 give
\(\mathfrak M^{\rm bd}_I(\tau)=\mathfrak M_I+O(e^{-2n})\), where \(\mathfrak M_I\) is the hard R236 residual. Thus a prime-uniform upper bound \(\mathfrak M^{\rm bd}_I(\tau)\le o(T^{-1/2})\) would give the first credited tail by R236, R227 and R220 D2. At polynomial floors the motion contribution in (3) still requires a separate estimate if one wants to use the boundary-minus-cost expression alone. No energetic-top premise or numerical evidence was used. The arithmetic comparison, original first credited tail, ordered nonzero-frequency Jacobi pairing, and ordinary theta asymptotic remain open. [R236 criterion](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison) · [R227 first-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)
