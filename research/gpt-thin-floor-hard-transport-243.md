# R243 uniform thin-floor transport of the actual observations

For every eligible prime the Paley root column has no zero entries. The resulting polynomial sublevel estimate bounds the widths at which any true zero-floor bulk coordinate is very small. At \(0<\tau\le \exp(-16n^2)\), the hard and soft rooted observations and the weighted constant fit are exponentially close in width-integrated absolute difference. The same comparison holds for an explicit soft expression that agrees at zero floor with the full R236 paired residual integrand. The uniform critical-scale upper bound on that integral remains open. [R243 mission](../coordination/missions/round-243/thin-floor-hard-transport.md)

## Actual stationary family and observations

Take eligible primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\log(4T+1)/2\), and \(I_1=[t_*-1/8,t_*]\). Write \(r=e^{-2t}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), and \(\delta=\rho/\alpha=\tanh t\). Throughout \(I_1\), \(r\asymp T^{-1}\), \(\rho,\alpha,\kappa\asymp1\), and \(\delta\ge1/2\). Use counting norms, \(j=\mathbf 1/\sqrt n\), \(K^2=I-jj^{\mathsf T}\), \(K=K^{\mathsf T}\), and \(P_s=(I-jj^{\mathsf T}+sK)/2\).

For \(\sigma=0\) or \(\sigma=\tau\), use the actual stationary row \(w^\sigma=\delta Ku^\sigma\), with \(u_i^\sigma=((w_i^\sigma)^2+4\omega_i^\sigma)^{1/2}\), \(\omega_0^\sigma=1\), and \(\omega_i^\sigma=\sigma/n\) off root. This is the unique contraction fixed point at each finite width. The floor is held fixed in \(t\). Set \(E^\sigma=\|w^\sigma\|^2\), \(g^\sigma=\langle j,u^\sigma\rangle/2\), \(A_s^\sigma=(u^\sigma+sw^\sigma)/2\), \(a_s^\sigma=A_{-s}^\sigma(0)\), and \(b_s^\sigma=(a_s^\sigma)^2\). The mass identity and the root estimate give, for \(0\le\sigma\le1/4\),
\[
 (g^\sigma)^2=1+(1-1/n)\sigma-\frac{rE^\sigma}{\rho^2},
 \qquad
 \|u^\sigma\|+\|w^\sigma\|\lesssim r^{-1/2},\qquad a_s^\sigma\asymp1.
 \tag{1}
\]
Indeed \(g^\sigma\) is bounded by the mass identity, and \(|w^\sigma(0)|\le \delta(\sqrt p/n)\|u^\sigma\|_1=O(1)\). The two root factors are reciprocal. Subtracting the contraction equations at the same width and applying the reverse triangle inequality for Euclidean norms in each activation gives
\[
 \|w^\tau-w^0\|^2\le\delta^2\|u^\tau-u^0\|^2,\qquad
 \|u^\tau-u^0\|^2\le \|w^\tau-w^0\|^2+4(1-1/n)\tau .
\]
In particular
\[
 L:=\|u^\tau-u^0\|+\|w^\tau-w^0\|\lesssim r^{-1/2}\sqrt\tau .       \tag{2}
\]
All constants below are independent of \(p,t,\tau\) within the stated ranges. [Actual floor family](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors) · [Soft normalization](gpt-soft-damping-all-amplitudes-242.md#stationary-equation-and-floor-scales)

On the bulk let \(C_s^0\) be the diagonal indicator of sign \(-s\) of \(w^0\), with a single compatible zero assignment for both signs and an even assignment when working in the even subspace. At positive floor set \(C_s^\tau=\operatorname{diag}(A_{-s}^\tau/u^\tau)\) on the bulk. Both operators are zero at the root. On \(V_s=\operatorname{ran}P_s\) define the quantities below for each floor, suppressing the floor superscript.
\[
 \begin{gathered}
 q_s=P_s e_0,\qquad N_s=r^2I_{V_s}+\kappa P_s C_sP_s,\qquad f_s=N_s^{-1}q_s,\\
 \mathcal Z_s=\langle q_s,f_s\rangle/4,\qquad
 \mathcal D_s=r^2\|f_s\|^2/4,\qquad v_s=\kappa N_s^{-1}P_s C_s j,\\
 R_s=\kappa\langle v_s-j,C_s(v_s-j)\rangle,\quad
 m_s=r^2\|v_s\|^2+R_s,\quad
 \lambda_s=\frac{\rho^2g^2}{4\kappa^2r^2a_s^2},\quad J_s=\lambda_sR_s .
 \end{gathered}                                                     \tag{3}
\]
Here \(m_s\) is the minimum of the associated ridge quadratic over \(V_s\), attained at \(v_s\). The cost \(J_s\) is the R242 weighted observation cost. [Hard observation and fit](gpt-moving-mask-damping-budget-235.md#an-exact-combination-across-the-moving-masks) · [Soft observation and fit](gpt-soft-damping-all-amplitudes-242.md#exact-fit-and-the-opposite-sector-energy)

## Root-column nonvanishing

Let \(Q=\mathbb F_p^{\times 2}\), and index the column by \(\psi\in\widehat Q\). The Paley convention gives
\[
 nK_{\psi,0}=\sum_{a\in Q}\psi(a)\chi(1-a),
\]
where \(\chi\) is the quadratic character of \(\mathbb F_p\), with nontrivial characters extended by zero at \(0\). For the trivial character of \(Q\), insert \((1+\chi(a))/2\) over \(a\ne0\). The first sum over \(\mathbb F_p^\times\) is \(-1\), and the second is \(J(\chi,\chi)=-\chi(-1)=-1\). The latter follows by substituting \(a/(1-a)\) for \(a\ne1\) and summing \(\chi\) over all values except \(-1\). The entry \(nK_{\psi,0}\) is therefore \(-1\) at the trivial index.

At a nontrivial \(\psi\), write \(\varphi,\varphi\chi\) for the two lifts to \(\mathbb F_p^\times\). Neither lift is trivial. The entry is the average of \(J(\varphi,\chi)\) and \(J(\varphi\chi,\chi)\). The Gauss ratios
\[
 J(\varphi,\chi)=\frac{G(\varphi)G(\chi)}{G(\varphi\chi)},\qquad
 J(\varphi\chi,\chi)=\frac{G(\varphi\chi)G(\chi)}{G(\varphi)}
\]
follow by expanding the Gauss products and grouping by the nonzero sum of the two arguments. Since each nontrivial Gauss sum has modulus \(\sqrt p\) and \(G(\chi)^2=\chi(-1)p=p\), the two Jacobi sums have modulus \(\sqrt p\) and product \(p\). They are therefore conjugates. If their average vanished, \(J(\varphi,\chi)^2=-p\). But \(J(\varphi,\chi)\in\mathbb Q(\zeta_{p-1})\), and \(p\) is unramified there. Indeed the reduction of the cyclotomic polynomial \(\Phi_{p-1}\) divides the square-free reduction of \(X^{p-1}-1\), so its discriminant, and consequently the field discriminant, is prime to \(p\). At a prime above \(p\), the normalized integral valuation of \(-p\) is \(1\), whereas the valuation of a square is even. This excludes vanishing.

Finally, \(nK_{\psi,0}\in\mathbb Z[\zeta_n]\), since \(\psi\) takes \(n\)-th root values, and all its conjugates in \(\mathbb Q(\zeta_n)\) have modulus at most \(n\). If \(d=[\mathbb Q(\zeta_n):\mathbb Q]\le n\), its nonzero integer norm shows
\[
 |K_{\psi,0}|\ge n^{-d}\ge n^{-n}.                                   \tag{4}
\]
In particular (4) includes all bulk indices at every eligible prime. [Paley column convention](gpt-masked-two-step-224.md#normalization-and-character-moments)

## A width sublevel bound for the true hard row

For any compatible hard sign pattern use \(D=\operatorname{diag}(0,d_1,\ldots,d_{n-1})\), \(d_i\in\{-1,1\}\) on the bulk. Then \(u^0=Dw^0+u^0(0)e_0\), and the stationary equation gives
\[
 w^0=\delta u^0(0)(I-\delta KD)^{-1}K e_0,\qquad
 P_i^D(\delta)=\big[\operatorname{adj}(I-\delta KD)K e_0\big]_i .
 \tag{5}
\]
The inverse exists since \(\|KD\|\le1\) and \(0<\delta<1\). The real polynomial \(P_i^D\) has degree at most \(n-1\) and constant term \(K_{i0}\). The absolute determinant in (5) is at most \(2^n\) by the singular-value bound \(1+\delta\). Also \(\delta u^0(0)\ge1\) on \(I_1\). Thus at any width there with \(|w_i^0|\le a\), the actual branch obeys \(|P_i^D(\delta)|\le 2^n a\). In particular every fixed-prime bulk zero lies over a root of some nonzero polynomial from a finite collection.

For clarity, if \(P\) has degree \(k\le n-1\), \(|P(0)|\ge n^{-n}\), and \(\eta n^n<1\), the set \(\{x\in[0,1]:|P(x)|\le\eta\}\) has length at most \(4n(\eta n^n)^{1/n}\). For \(k=0\) it is empty. Otherwise, if its length is \(\mu>0\), choose \(k+1\) of its points separated by at least \(\mu/(2(k+1))\). Greedily deleting intervals of that radius about each selected point leaves positive measure until all \(k+1\) points have been chosen. Interpolation at \(0\) gives
\[
 n^{-n}\le(k+1)\eta\left(\frac{2(k+1)}{\mu}\right)^k .
\]
Now use \((k+1)^{1/k}\le2\) and \((\eta n^n)^{1/k}\le(\eta n^n)^{1/n}\).

Take
\[
 a=\exp(-4n^2),\qquad B=\{t\in I_1:\min_{i\ne0}|w_i^0(t)|\le a\}.
\]
With \(\eta=2^n a\), each branch and bulk index has sublevel length in \(\delta\) at most \(8n^2 e^{-4n}\). There are at most \(2^{n-1}\) masks and \(n-1\) bulk indices. Finally \(dt/d\delta=(1-\delta^2)^{-1}\lesssim T\) on \(I_1\). It follows that
\[
 |B|\lesssim n^3 T \exp(-(4-\log 2)n)\lesssim e^{-3n}.                \tag{6}
\]
Every branch used in (5) is the actual branch at the width in question. The union bound only enlarges its set of small-coordinate widths.

## Transfer of the rooted and constant observations

Fix \(0<\tau\le a^4=\exp(-16n^2)\). For all sufficiently large eligible primes, (2) gives \(L\le a/2\) uniformly, so on \(I_1\setminus B\) every bulk sign agrees at the two floors and \(|w_i^\tau|\ge a/2\). The exact soft weight \((1-s w_i^\tau/u_i^\tau)/2\) differs from the hard indicator there by \(O(\tau/(n a^2))\), from \(1-|w_i^\tau|/((w_i^\tau)^2+4\tau/n)^{1/2}\). Put \(\varepsilon=\tau/(n a^2)\). Then on \(I_1\setminus B\),
\[
 \|C_s^\tau-C_s^0\|\lesssim\varepsilon,\qquad
 \|(N_s^\tau)^{-1}-(N_s^0)^{-1}\|\lesssim r^{-4}\varepsilon .
 \tag{7}
\]
The second bound follows by the resolvent identity since \(N_s^\sigma\ge r^2 I_{V_s}\). The resulting differences in \(\mathcal Z_s\) and \(\mathcal D_s\) are both \(O(r^{-4}\varepsilon)\), using \(r^2\|f_s^\tau-f_s^0\|(\|f_s^\tau\|+\|f_s^0\|)=O(r^{-4}\varepsilon)\) for the latter. At either floor \(m_s\le1\) by the zero trial, so \(R_s\le1\), \(\|v_s\|\le r^{-1}\), and \(m_s/r^2\le r^{-2}\).

Evaluating each quadratic at the other minimizer bounds \(|m_s^\tau-m_s^0|\lesssim r^{-2}\varepsilon\). The normal equations give
\[
 N_s^\tau(v_s^\tau-v_s^0)=\kappa P_s(C_s^\tau-C_s^0)(j-v_s^0),
\]
so \(\|v_s^\tau-v_s^0\|\lesssim r^{-3}\varepsilon\). Substituting in the quadratic observation part gives \(|R_s^\tau-R_s^0|\lesssim r^{-4}\varepsilon\), because the two vectors \(v_s^\sigma-j\) have norm \(O(r^{-1})\). The root factors and \(g^\sigma\) vary by at most \(O(L)\), so \(|\lambda_s^\tau-\lambda_s^0|\lesssim r^{-2}L\). Consequently the pointwise difference of each of
\[
 \mathcal Z_s,\quad \mathcal D_s,\quad b_s\mathcal D_s,\quad
 m_s,\quad r^{-2}m_s,\quad R_s,\quad \lambda_s m_s,\quad J_s,\quad
 \lambda_s r^2\|v_s\|^2
 \tag{8}
\]
between the two floors is \(O(r^{-6}(\varepsilon+L))\) on \(I_1\setminus B\). On \(B\) each quantity separately is \(O(r^{-2})\), by (1), (3), \(N_s\ge r^2I\), and \(0\le R_s\le m_s\le1\).

The bound \(r^{-6}(\varepsilon+L)\lesssim T^{13/2}\exp(-8n^2)\) follows from \(\tau\le a^4\). Combining this with (6) proves for each quantity \(F_s\) in (8) that
\[
 \int_{I_1}|F_s^\tau-F_s^0|\,dt\lesssim e^{-2n}.                      \tag{9}
\]
The estimate is uniform on the whole floor schedule and also bounds the difference of the integrals over every subinterval of \(I_1\). For each fixed eligible prime, the measures in (9) also converge in \(L^1(I_1)\) as \(\tau\downarrow0\) by the finite bulk zero set from (5), pointwise comparison outside that finite set, and the separate uniform bounds for small \(\tau\). Thus the zero convention does not affect any of the hard integrals.

## Transport of the R236 paired integrand

Use \(I=[t_*-1/16,t_*]\) for the R236 residual. In the R236 notation, the exact hard ridge identity is \(m_s/r^2=\alpha(x_s/\rho)/(1-rx_s/\rho)\) with its scalar paired energy \(x_s\). Define an expression at either floor using the actual ridge minimum, the stationary energy, and the ordinary root logarithm.
\[
 \begin{gathered}
 S_s^\sigma=\frac{\rho^2m_s^\sigma}{\kappa r^2},\qquad
 S_{\rm bal}^\sigma=\frac{E^\sigma}{1-rE^\sigma/(2\rho)},\qquad
 y^\sigma=1-(g^\sigma)^2,\qquad \xi^\sigma=\log A_+^\sigma(0),\\
 \mathcal C_{\rm pr}^\sigma
 =\frac{(g^\sigma)^2(\xi^\sigma)'}{8}(S_+^\sigma-S_-^\sigma)
   -\frac{(S_+^\sigma+S_-^\sigma-S_{\rm bal}^\sigma)(y^\sigma)'}{16},
 \qquad
 H^\sigma=\sum_s b_s^\sigma\mathcal D_s^\sigma+\mathcal C_{\rm pr}^\sigma .
 \end{gathered}                                                     \tag{10}
\]
Here primes denote width derivatives. At zero floor \(S_s^0=x_s/(1-rx_s/\rho)\), whose signed difference is the exact R236 \(\Delta_x/(u_+u_-)\). Thus \(H^0=\mathcal D^b+\mathcal C\) and \(\int_I H^0\,dt=\mathfrak M_I\) by R236. At positive floor (10) only uses actual soft ridge and stationary quantities. The mass identity (1) gives \(1-rE^\sigma/(2\rho)\ge 1-\rho(1+\sigma)/2\ge3/8\) for both floors. [Hard paired correction and residual](gpt-paired-ridge-signed-term-236.md#integrated-boundary-and-ridge-comparison)

To compare the derivatives, put \(L_\sigma=\operatorname{diag}(w_i^\sigma/u_i^\sigma)\) on every site at positive floor. At zero floor take the same ratio at the root and use the hard signs on the bulk off the finite bulk zero set. In the latter case each nonzero bulk sign is locally fixed, and the implicit function theorem applies to the branch. At both floors where needed,
\[
 (I-\delta K L_\sigma)(w^\sigma)'=\delta' K u^\sigma,\qquad
 (u^\sigma)'=L_\sigma(w^\sigma)' .
 \tag{11}
\]
Indeed \(\|L_\sigma\|\le1\), \(\delta'=1-\delta^2\), and \(\|(I-\delta K L_\sigma)^{-1}\|\le(1-\delta)^{-1}\). It follows that \(\|(w^\sigma)'\|+\|(u^\sigma)'\|\lesssim r^{-1/2}\) everywhere at positive floor and almost everywhere at zero. On \(I_1\setminus B\) the derivative diagonal differs by \(O(\varepsilon+L)\) in operator norm, using the same ratio estimate as in (7) off root and the Lipschitz root ratio \(x/\sqrt{x^2+4}\). Subtracting (11) at the two floors and multiplying by \((I-\delta K L_\tau)^{-1}\) gives
\[
 \|(w^\tau)'-(w^0)'\|+\|(u^\tau)'-(u^0)'\|
     \lesssim r^{-3/2}(\varepsilon+L) .
 \tag{12}
\]
Equations (1), (2), and (12) yield the same upper bound on the differences of \((y^\sigma)'\) and \((\xi^\sigma)'\) on \(I_1\setminus B\). Here \((g^\sigma)'=\langle j,(u^\sigma)'\rangle/2\) and \((\xi^\sigma)'=(w^\sigma(0))'/u^\sigma(0)\). Both derivatives separately are \(O(r^{-1/2})\) at all relevant widths.

Since \(|E^\tau-E^0|\lesssim r^{-1/2}L\) and the balanced denominator is bounded below, \(|S_{\rm bal}^\tau-S_{\rm bal}^0|\lesssim r^{-1/2}L\). Also \(|S_s^\tau-S_s^0|\lesssim r^{-4}\varepsilon\) by the ridge difference. The separate bounds \(S_s^\sigma=O(r^{-2})\) and \(S_{\rm bal}^\sigma=O(r^{-1})\) now give \(|H^\tau-H^0|\lesssim r^{-6}(\varepsilon+L)\) on the good widths and \(|H^\sigma|\lesssim r^{-5/2}\) on the bad widths almost everywhere. Both estimates use the genuine derivatives, with arbitrary assigned values at the finitely many excluded hard widths. Hence
\[
 \int_I|H^\tau-H^0|\,dt\lesssim e^{-2n},\qquad
 \mathfrak M_I=\int_I H^\tau\,dt+O(e^{-2n}) .
 \tag{13}
\]
The first comparison also holds on \(I_1\) for the formulas (10). The identification with the R236 residual in (13) uses its stated interval \(I\).

In particular the estimate \(\int_I H^\tau\,dt=o(T^{-1/2})\) on any positive floor schedule bounded by \(\exp(-16n^2)\) is equivalent to the R236 hard residual estimate at that scale, and would imply the first credited tail by R236. The analytic proof applies over the full stationary energy range \(E=O(T)\). Polynomial-floor transfer, the critical-scale bound for the soft integral, and the other soft damping, fit, and drift estimates in R242 remain open. A native positive-floor differential or coercive identity for (10) would require a separate argument. The first credited tail for the R220 orbit remains the prerequisite for the ordered nonzero-frequency Jacobi pairing.
