# R246 balanced scalar increment for the hard paired residual

The true R236 integrand is comparable almost everywhere to the nonnegative derivative of a scalar function of the true energy and width. Its integral is therefore comparable to a difference of two scalar endpoint values. The normalized scalar also gives a sufficient first-tail test on the actual positive-floor stationary family. The prime-uniform upper bound for the scalar increment remains open. [R246 mission](../coordination/missions/round-246/balanced-scalar-residual.md)

## Hard quantities and exact derivative

Use eligible primes \(p\equiv1\bmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\frac12\log(4T+1)\), \(I=[t_*-1/16,t_*]\), \(r=e^{-2t}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), \(\delta=\rho/\alpha\). A prime denotes differentiation in width. Work first with the actual zero-floor stationary state \(w(t,0)\), and use counting energy \(E=\|w(t,0)\|^2\), true sector energies \(E_s=\|P_sw(t,0)\|^2\), and \(\Delta_E=E_+-E_-\). Let \(g\) be the normalized mean of the stationary activation as in R232, so that \(y=1-g^2=rE/\rho^2\) and \(\beta=\operatorname{atanh}g\). The standard Paley entry bound and the marked activation lower bound give \(g\gtrsim1\), \(E\gtrsim1\), \(rE=O(1)\), and in fact \(y\le0.501\) for sufficiently large eligible primes on \(I\). The corresponding root weights \(b_s\) are bounded above and below. [R232 width speed](gpt-moving-width-mass-growth-232.md#local-derivative-on-the-actual-moving-family) · [R235 bounds](gpt-moving-mask-damping-budget-235.md#quantitative-control-and-the-remaining-scale) · [R236 Paley range](gpt-paired-ridge-signed-term-236.md#absorption-at-the-actual-paley-parameters)

Use the true hard complementary bulk masks \(C_s\) and R235 minima and minimizers \(m_s,v_s\). The R234 fit scalars, denoted \(x_s\) in R236, will be written \(\chi_s\). They are nonnegative, \(\chi_++\chi_-=E\). Set
\[
 c=\frac r\rho,\qquad d=\chi_+-\chi_-,\qquad
 u_s=1-c\chi_s,\qquad u_{\mathrm{bal}}=1-cE/2,\qquad
 S_s=\frac{\chi_s}{u_s},\qquad S=S_++S_-,\qquad
 S_{\mathrm{bal}}=\frac E{u_{\mathrm{bal}}}.
\]
All three denominators are bounded below uniformly. Keep the R236 notation \(\mathcal D^b\) for the weighted root damping, \(\mathcal Q\) for the weighted ridge cost, and \(\mathcal U=g^2S/(4\kappa)\). Let \(H^0=\mathcal D^b+\mathcal C\) be the exact R236 paired integrand, whose integral over \(I\) is \(\mathfrak M_I\). Define
\[
 B(t)=\frac{\alpha}{\rho}S_{\mathrm{bal}}
     =\frac{\alpha}{\rho}\frac{E(t)}{1-rE(t)/(2\rho)},\qquad
 R=S-S_{\mathrm{bal}} .
\]
This is the endpoint statistic in the mission. The finite sign partition in R235 justifies all computations below on open hard sign intervals. Its cardinality can depend on the prime. The scalar \(B\) is absolutely continuous on \(I\) by its formula in terms of \(E\) and \(t\). [R234 fit](gpt-adaptive-paired-damping-234.md#stationary-quantities-and-uniform-sector-comparison) · [R235 sign partition](gpt-moving-mask-damping-budget-235.md#exact-derivative-and-interval-identity) · [R236 residual](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison)

On any such interval put \(M_s=m_s/r^2\). The hard fit identity gives \(M_s=(\alpha/\rho)S_s\). The fixed-mask envelope identity of R235 gives
\[
 \begin{split}
 M_s'&=\frac4\kappa(M_s-\|v_s\|^2),\qquad
 M_s-\|v_s\|^2=\frac{\kappa}{r^2}\|C_s(v_s-j)\|^2\ge0,\\
 \mathcal Q&=\frac{\rho^2g^2}{16\kappa}\sum_s M_s',
 \qquad
 \mathcal Q+r\mathcal U=\frac{g^2}{16}S'.
 \end{split}                                                     \tag{1}
\]
In the last step \((\alpha/\rho)'=-4r/\rho^2\). The scalar inverse formula \(\chi_s=\rho M_s/(\alpha+rM_s)\) is increasing in \(M_s\) at fixed \(r\) and nonincreasing in \(r\) at fixed \(M_s\ge0\). In fact its derivatives in \(M_s,r\) are \(\rho\alpha/(\alpha+rM_s)^2\) and \(-M_s(2+M_s)/(\alpha+rM_s)^2\). Since \(r'=-2r\), \(\chi_s'\ge0\) on the branch. Hence \(E'\ge0\) and \(|d'|\le E'\) there.

With \(A=1+E/\rho\), the R236 weighted identity after balanced subtraction is \(16H^0=2A'+S_{\mathrm{bal}}y'-16(\mathcal Q+r\mathcal U)\). Insert (1), using \(y'=-(g^2)'\) and \(2A-g^2 S_{\mathrm{bal}}=2+B\). This proves
\[
 \boxed{\qquad 16H^0=B'-g^2 R' \qquad} .                         \tag{2}
\]
Here \(R'\) is the ordinary derivative on each open sign interval. No continuity of \(R\) at switches is used, and (2) is integrated as an almost-everywhere formula with this derivative.

Direct differentiation, including \(c'=-2r/\rho^2\), gives
\[
 B'=\frac{\alpha}{\rho u_{\mathrm{bal}}^2}
              \left(E'-\frac r\kappa E(E+4)\right).              \tag{3}
\]
For example \(S_{\mathrm{bal}}'=u_{\mathrm{bal}}^{-2}(E'+c'E^2/2)\), and the coefficient of \(E^2\) after differentiating \(\alpha/\rho\) simplifies to \(r/\kappa\). By R232 and \(E=4\sinh^2(t)y\), \(E'=2E(\alpha/\rho-g\beta')\). The bracket in (3) is exactly
\[
 E\left[2g(1-\beta')+(1-g)^2+(1-\delta)y+\frac{4r^2}{\kappa}\right].
                                                                    \tag{4}
\]
Indeed \(rE/\kappa=\delta y\), \(2(1-g)-y=(1-g)^2\), and \(2\alpha/\rho-4r/\kappa=2+4r^2/\kappa\). Since \(|\beta'|\le1\), (4) is nonnegative. The inequality \(1-g=y/(1+g)\ge y/2\) gives \(B'\gtrsim r^2E^3\). Also the R232 speed identity implies
\[
 2(1-\beta')\ge 1-\beta'^2\ge y(\Delta_E/E)^2 .
\]
Here the signed fraction is \(\langle e,Ke\rangle=\Delta_E/E\), with \(e\) the normalized centered direction of R232. Since \(g\gtrsim1\), this gives \(B'\gtrsim r\Delta_E^2\). Finally (3) and \(E'=2E(\alpha/\rho-g\beta')=O(E)\) give \(B'\lesssim E\).

## Pointwise comparison across the full energy range

The exact R236 difference of the ridge fractions is
\[
 R=\frac{cd^2}{2u_{\mathrm{bal}}u_+u_-}.
\]
View it as a function of \(c,E,d\) with \(\chi_\pm=(E\pm d)/2\). At fixed \(E,d\), the three denominator factors are nonincreasing in \(c\) and bounded below, so \(0\le\partial_c R\lesssim d^2\), using \(cE=O(1)\). Differentiation in \(E,d\) at fixed \(c\) gives \(|\partial_E R|\lesssim c^2d^2\) and \(|\partial_d R|\lesssim c|d|\). The second bound follows from \(u_+u_-=u_{\mathrm{bal}}^2-c^2d^2/4\); its \(d\)-derivative contributes at most \(O(c^3|d|^3)\). Combining \(c'\le0\), \(|d'|\le E'\), and \(c\asymp r\) yields
\[
 R'\le C r|d|E',\qquad
 -R'\le C r d^2+C r|d|E' .                                       \tag{5}
\]
Thus (2) gives, for a uniform \(C\),
\[
 B'-C r|d|E'\ \le\ 16H^0\
 \le\ B'+C r d^2+C r|d|E'.                                     \tag{6}
\]

Place \(X=r d^2\) in the bounds below. The hard fit comparison \(|d-\Delta_E|\le16\sqrt{E\mathcal D^b}\), the R236 absorption, and (4) imply
\[
 X\lesssim H^0,\qquad X\lesssim B'+(rE)H^0 .                    \tag{7}
\]
From (3), \(E'\lesssim B'+rE(E+4)\). Since \(|d|\le E\) and \(E\gtrsim1\), the error \(C r|d|E'\) in (6) is at most \(C_1(rE)B'+C_2 r^2E^2|d|\). By Young's inequality, for any fixed \(\varepsilon>0\),
\[
 C_2r^2E^2|d|\le \varepsilon r^2 E^3+C_\varepsilon r^2 E d^2 .
\]
Choose \(\varepsilon\) small using \(B'\gtrsim r^2 E^3\), then an absolute \(a_0>0\) small enough that \(C_1 rE\le1/4\) if \(rE\le a_0\). The error is at most \(B'/2+C_\varepsilon(rE)X\) on that range. The lower inequality in (6) and the first bound in (7) prove \(B'\lesssim H^0\). The upper inequality in (6) gives \(H^0\lesssim B'+X\), which by the second bound in (7) implies \(H^0\lesssim B'\) after decreasing \(a_0\) to absorb the coefficient of \((rE)H^0\).

For \(rE\ge a_0\), the cubic bounds \(H^0\gtrsim r^2E^3\) and \(B'\gtrsim r^2E^3\) give \(H^0,B'\gtrsim a_0^2 E\). The pointwise bound for \(H^0\) follows as in R236. If \(|\Delta_E|\ge E/2\) use its imbalance part and \(rE=O(1)\). Otherwise the smaller physical sector energy is \(\gtrsim E\); since \(E\ge a_0/r\) grows through the primes, the R234 cubic damping comparison applies. For the upper bound, \(\mathcal D^b=O(E)\) by R235 and \(|\mathcal C|\lesssim rE^2=O(E)\) by the R236 signed formula and \(|y'|\lesssim y\). Together with \(B'\lesssim E\) this proves the comparison on the remaining range. [R234 cubic damping](gpt-adaptive-paired-damping-234.md#adaptive-width-comparison-and-the-original-width-refinement) · [R236 coercivity and cubic consequence](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison)

Consequently \(c_0 B'\le H^0\le C_0 B'\) holds for absolute \(c_0,C_0>0\) almost everywhere on \(I\) for all sufficiently large eligible primes. Absolute continuity of \(B\) gives
\[
 \boxed{\qquad
        c_0[B]_I\le\mathfrak M_I\le C_0[B]_I,\qquad
        [B]_I=B(t_*)-B(t_*-1/16)\ge0 .
        \qquad}                                                   \tag{8}
\]
In particular the two upper tests at scale \(o(T^{-1/2})\) are equivalent. This applies to the actual masks without requiring a prime-uniform count of sign changes. Also \(E(t)\asymp E(t_*)\) on \(I\), as \(0\le E'\lesssim E\), and \(r\asymp T^{-1}\). Thus (4) gives \([B]_I\gtrsim T^{-2}E(t_*)^3\), so \([B]_I=o(T^{-1/2})\) would imply \(E(t_*)=o(\sqrt T)\) and the original first credited tail by R227 and R220 D2. This last implication does not require the signed absorption once the scalar estimate is known. [R227 to the original tail](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R220 D2](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate)

## Positive-floor endpoints

For the actual stationary row \(w(t,\tau)\) with fixed positive bulk floor \(\tau/n\) and unchanged marked floor \(1\), use \(\gamma=1-1/n\), \(A_\tau=1+\gamma\tau\), and normalize
\[
 \bar E_\tau=A_\tau^{-1}\|w(t,\tau)\|^2,\quad
 \bar g_\tau=A_\tau^{-1/2}g_\tau,\quad
 \bar k_\tau=A_\tau^{-1/2}k_\tau,\quad
 B_\tau(t)=\frac{\alpha}{\rho}
                \frac{\bar E_\tau(t)}{1-r\bar E_\tau(t)/(2\rho)} .
\]
Here \(g_\tau,k_\tau\) are the R233 coordinates \(x_\tau=g_\tau j+q_\tau\), \(\|q_\tau\|=k_\tau\). The R233 mass and speed equations give \(\bar g_\tau^2+\bar k_\tau^2=1\), \(\bar k_\tau^2=r\bar E_\tau/\rho^2\), and \(\|\partial_t(x_\tau/\sqrt{A_\tau})\|^2\le\bar k_\tau^2\). For \(0<\tau\le1\) and \(t\in I\) at sufficiently large \(p\), \(k_\tau>0\): otherwise \(w(t,\tau)=0\), which would force \(K(2\sqrt{\omega})=0\) with the nonconstant floor vector \(\omega\). Thus \(\beta_\tau=\operatorname{atanh}\bar g_\tau\) is defined. Decomposing the squared speed into the derivative of \((\bar g_\tau,\bar k_\tau)\) and the rotation of \(q_\tau/k_\tau\) yields \(|\beta_\tau'|\le1\). Equations (3) and (4) therefore hold for \(B_\tau,\bar E_\tau,\bar g_\tau,\beta_\tau\), with \(y\) replaced by \(\bar k_\tau^2\). In particular \(B_\tau'\gtrsim r^2\bar E_\tau^3\), and \(0\le\bar E_\tau'\lesssim\bar E_\tau\) from the corresponding energy derivative. This argument uses no hard-mask comparison. [R233 canonical family](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors) · [R233 positive-floor speed](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate)

For each \(t\in I\), R233 gives \(\|q_\tau-q_0\|\le\sqrt{\gamma\tau}\) and \(E=\rho^2 k_0^2/r\). The norm difference multiplied by \(k_\tau+k_0\), followed by normalization by \(A_\tau\), gives
\[
 |\bar E_\tau-E|
       \lesssim \sqrt{\tau E/r}+\tau/r .
\]
The additional normalization loss \(O(\tau E)\) is absorbed by \(\tau/r\) using \(rE=O(1)\). On both endpoint energies the denominator \(1-r\bar E_\tau/(2\rho)\) or \(1-rE/(2\rho)\) is at least \(1/2\), by the normalized mass equations. The derivative of \(B\) in its energy argument is uniformly bounded along the intervening segment. In particular, with \(E_*=E(t_*)\),
\[
 \bigl|[B_\tau]_I-[B]_I\bigr|
        \lesssim \sqrt{\tau T E_*}+\tau T .                       \tag{9}
\]
For the full \(E_*=O(T)\) range this is \(o(T^{-1/2})\) if \(\tau=o(T^{-3})\), for example \(\tau=T^{-4}\). On \(E_*=O(\sqrt T)\) it is \(o(T^{-1/2})\) if \(\tau=o(T^{-5/2})\). These are endpoint comparisons with the hard statistic.

A direct soft sufficient test holds at wider floors. The positive-floor cubic lower bound and width comparability give \([B_\tau]_I\gtrsim T^{-2}\bar E_\tau(t_*)^3\). Thus \([B_\tau]_I=o(T^{-1/2})\) implies \(\bar E_\tau(t_*)=o(\sqrt T)\). The same-width R233 norm estimate gives \(E(t_*)\lesssim A_\tau\bar E_\tau(t_*)+\tau T\). Therefore the soft scalar upper test implies the original first tail on any schedule \(\tau=o(T^{-1/2})\), including \(\tau=1/T\) for this auxiliary stationary comparison. The original orbit retains its prescribed floor \(1/T\), and its window \(a=\lfloor\sqrt T\rfloor\), \(b=4T\) and fixed threshold are unchanged.

The prime-uniform upper bound for either scalar increment is unproved here. At wider floors the direct sufficient test does not give a comparison of the soft proxy to the hard integrand. The argument uses no finite numerical evidence. Ordered nonzero-frequency Jacobi pairing remains outside the first-tail task.
