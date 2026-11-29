# R234 paired damping at the stationary masks

The two original-width rooted inverse vectors satisfy a joint inequality that controls the smaller true Fourier-sector energy. With \(B=min_{s\in\{+,-\}}\|P_sw\|^2\), \(D_{\max}=\max_s\mathcal D_s\), and \(D_{\rm prod}=\mathcal D_+\mathcal D_-\), it yields

\[
B\lesssim 1+D_{\max}+\min\left\{
    (h^{-2}D_{\max})^{1/3},
    (h^{-4}D_{\rm prod})^{1/5}
\right\}.                                                     \tag{1}
\]

In particular, \(\mathcal D_+,\mathcal D_-=o(T^{-1/2})\) suffice to exclude balanced energy on every critical-or-larger subsequence. A quantitative cap transfers the remaining root-drift test to either positive-floor statistic of R233 without assuming a separate \(O(\sqrt T)\) energy cap. The damping and signed drift bounds are still open through the target primes. [R234 mission](../coordination/missions/round-234/adaptive-paired-damping.md)

## Stationary quantities and uniform sector comparison

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(b=4T\), and \(j=\mathbf1/\sqrt n\). The Paley operator satisfies \(K=K^{\mathsf T}\), \(K^2=H=I-jj^{\mathsf T}\), and \(P_s=(H+sK)/2\). Use the actual zero-floor stationary row \(w=(\rho/\alpha)Ku\), \(u=\Phi(w)\), with
\[
\rho=\frac{b}{b+1},\qquad \alpha=2-\rho,\qquad h=\alpha-\rho=\frac2{b+1},
\qquad \kappa=\alpha\rho,\qquad \delta=\frac h2 .
\]
Here \(\Phi(w)_i=|w_i|\) off root and \(\Phi(w)_0=(w_0^2+4)^{1/2}\). The actual fixed-point multiplier is \(\rho/\alpha=\tanh(t_*)\) with \(t_*=\frac12\log(b+1)\). Write \(g=\langle j,u\rangle/2\), \(E=\|w\|^2\), \(E_s=\|P_sw\|^2\), and \(A_s=(u+s w)/2\). The exact mass identity is \(g^2=1-hE/(2\rho^2)\). Thus \(0<g\le1\) and \(E=O(T)\). The Paley entry bound and \(\sum_i u_i=2g\sqrt n\) give \(w_0=O(1)\). With \(a_{0,s}=A_{-s}(0)\) and \(c_s=2\rho a_{0,s}\), the identity \((u_0+w_0)(u_0-w_0)=4\) gives \(c_s\asymp1\) in both signs. All norms are counting norms and all implicit constants are uniform. [Stationary setup](../coordination/roadmaps/delayed-window-stationary-root.md#selecting-the-sign-diagonal)

Assign each bulk zero to one sign and use that same bulk assignment for both probes. When working in the even subspace, make the assignment constant on inversion orbits. Let \(Q_s\) project onto the root and bulk sign \(s\), and set \(C_s=I-Q_s\). The coordinate projections \(C_+\) and \(C_-\) partition the bulk. Also \(C_s A_s=0\) for every such assignment. With \(V_s=\operatorname{ran}P_s\), set
\[
q_s=P_s e_0,\qquad \mathcal A_s=P_s C_sP_s\big|_{V_s},\qquad
M_s=h^2I_{V_s}+4\kappa\mathcal A_s .
\]
The rooted height and damping norm are \(\mathcal Z_s=\langle q_s,M_s^{-1}q_s\rangle\) and \(\mathcal D_s=h^2\|M_s^{-1}q_s\|^2\).

Write \(x_s=\rho((h g_s)^{-1}-1)\) for the scalar term of the paired root calculation, where \(g_s=(1+2hJ_s)/(2\alpha)\) and \(J_s=\langle j,L_s^{-2}j\rangle\) is its constant response. The two nonnegative terms satisfy \(x_++x_-=E\). The paired identities give
\[
U_s=\frac{E+x_s x_{-s}}{c_s^2[1+x_s-hx_s^2/(2\rho^2)]},
\qquad U_s-\tfrac14\le \kappa\mathcal Z_s\le U_s .                \tag{2}
\]
The denominator inside square brackets is \(\|u_s\|^2>0\) in the paired calculation. It is at most \(1+x_s\). Since \(E+x_s x_{-s}=(1+x_s)x_{-s}+x_s\), this gives the uniform lower bound
\[
 \kappa\mathcal Z_s\ge x_{-s}/c_s^2-\tfrac14 .                     \tag{3}
\]
At \(E=0\) the relevant inequalities are unchanged with \(x_s=0\). [Paired root and positive compression identities](../coordination/roadmaps/delayed-window-paired-root-observation.md)

For the other direction put \(N_s=M_s/4\), \(t_s=P_s C_s j\), and \(v_s^{\rm const}=-\rho gN_s^{-1}t_s\). The exact stationary fit identity is
\[
\|P_s A_s-v_s^{\rm const}\|=2a_{0,s}\sqrt{\mathcal D_s} .          \tag{4}
\]
The rank-one comparison used to control this fit works through the full \(E=O(T)\) range. Indeed, take \(j_I=Q_s j\) and \(J_0=\langle j_I,(4I_{Q_s}-4\kappa Q_sP_sQ_s)^{-1}j_I\rangle\). The rank-one relation is \(1-4\kappa J_0=(4J_s)^{-1}\). The identity for the inverse of \(I_{Q_s}-\kappa Q_sP_sQ_s\) gives \(4J_0=\|Q_s j\|^2+\kappa\langle t_s,N_s^{-1}t_s\rangle\), using \(P_s j=0\). Hence
\[
 (4J_s)^{-1}=\delta^2+\min_{v\in V_s}
       \big[\delta^2\|v\|^2+\kappa\|C_s(v-j)\|^2\big] .          \tag{5}
\]
The minimizer is \(\kappa N_s^{-1}t_s=-(\kappa/(\rho g))v_s^{\rm const}\). For \(\theta_s=x_s/\rho\), one has \(h^2J_s=(1-h\theta_s/2)/(1+\theta_s)\), so
\[
 (h^2J_s)^{-1}-1=\frac{\alpha\theta_s}{1-h\theta_s/2},
 \qquad
 1-h\theta_s/2\ge 1-\rho(1-g^2)\ge g^2 .
\]
Rescaling the minimizer of (5) bounds \(\|v_s^{\rm const}\|^2\) by \((\rho g/\kappa)^2[(h^2J_s)^{-1}-1]\). The \(g^2\) cancels the denominator bound, giving \(\|v_s^{\rm const}\|^2\le x_s/\kappa\). Since \(P_s A_s=(s/\rho)P_sw\), (4) gives
\[
 \sqrt{E_s}\le \sqrt{(\rho/\alpha)x_s}+c_s\sqrt{\mathcal D_s}.     \tag{6}
\]
In particular, when \(B\) is larger than a sufficiently large absolute multiple of \(1+D_{\max}\), (3) and (6) imply \(\min_s\mathcal Z_s\gtrsim B\) and \(\max_s\mathcal Z_s\gtrsim 1+E\). For the latter, use \(\max_s x_s\ge E/2\) and \(E\ge2B\). [Constant fit identity](../coordination/roadmaps/delayed-window-root-band.md#the-exact-input-in-each-observation-band)

## Adaptive-width comparison and the original-width refinement

For \(r\ge h^2\), at the same stationary mask in each sign, write \(v_s(r)=r(rI+4\kappa\mathcal A_s)^{-1}q_s\) and \(m_s(r)=v_s(r)(0)\). The inverse equation gives
\[
 r\|v_s(r)\|^2+4\kappa\|C_s v_s(r)\|^2=r\,m_s(r).
\]
Orthogonality of \(V_+\) and \(V_-\), with the root separated from the two bulk parts, implies \(m_+(r)m_-(r)\le r/\kappa\). The root product is the negative of the sum of the two bulk pairings. Each pairing is bounded in absolute value by \(\sqrt{r/(4\kappa)}\sqrt{m_+(r)m_-(r)}\) using the displayed norm identity. This proves the product bound even when one response is zero. [Two-width inequality](../coordination/roadmaps/delayed-window-intermediate-root.md#a-two-width-inequality) · [Orthogonality of the two observations](../coordination/roadmaps/delayed-window-intermediate-root.md#a-two-sign-obstruction-to-a-balanced-failure)

The proposed adaptive-width proof applies on the branch \(B\gg1+D_{\max}\). Put \(Z_{\min}=\min_s\mathcal Z_s\) and take \(r=1/Z_{\min}\). This is admissible since \(\mathcal Z_s\le h^{-2}\|q_s\|^2\le h^{-2}\). The archived two-width estimate gives
\[
 \mathcal Z_s\le m_s(r)/r+h^{-1}\sqrt{m_s(r)\mathcal D_s},
 \qquad \mathcal D_s\ge h^2\mathcal Z_s^2 .                       \tag{7}
\]
For the first inequality, split the integrand \((h^2+4\kappa\lambda)^{-1}\) of the rooted spectral measure using the factors \(r/(r+4\kappa\lambda)\) and \(4\kappa\lambda/(r+4\kappa\lambda)\). The first part is bounded by Cauchy–Schwarz, using \([r/(r+4\kappa\lambda)]^2\le r/(r+4\kappa\lambda)\). The second part is at most \(m_s(r)/r\). The second inequality in (7) follows by Cauchy–Schwarz with \(\|q_s\|\le1\). At least one term in the upper bound for \(\mathcal Z_s\) is at least \(\mathcal Z_s/2\). The first branch gives \(m_s(r)\ge r\mathcal Z_s/2\ge1/2\), and the second gives \(m_s(r)\ge h^2\mathcal Z_s^2/(4\mathcal D_s)\). By the second inequality in (7), both branches imply the latter bound. Multiplication and \(m_+m_-\le r/\kappa\) yield
\[
 \mathcal D_+\mathcal D_-\ge
 \frac{\kappa h^4}{16}\mathcal Z_+^2\mathcal Z_-^2 Z_{\min} .     \tag{8}
\]
Together with (3) and (6), this proves the candidate fifth-power bound.

Using both exact observation norms at \(r=h^2\) sharpens the estimate and gives a maximum-only bound. Put \(R_s=M_s^{-1}q_s\) at that width, so \(R_s(0)=\mathcal Z_s\), and
\[
 h^2\|R_s\|^2=\mathcal D_s,\qquad
 4\kappa\|C_sR_s\|^2=\mathcal Z_s-\mathcal D_s .                   \tag{9}
\]
Write \(d_s=\mathcal D_s/\mathcal Z_s\in[0,1]\) when both heights are positive. The off-root decomposition of \(\langle R_+,R_-\rangle=0\), followed by Cauchy–Schwarz on the two parts and (9), gives
\[
 \begin{aligned}
 \mathcal Z_+\mathcal Z_-
  &\le \|C_+R_+\|\|R_-\|+\|C_-R_-\|\|R_+\|,\\
 2h\sqrt{\kappa\mathcal Z_+\mathcal Z_-}
  &\le \sqrt{(1-d_+)d_-}+\sqrt{(1-d_-)d_+} .
 \end{aligned}                                                  \tag{10}
\]
In particular \(\max_s d_s\ge\kappa h^2\mathcal Z_+\mathcal Z_-\). Combining with the individual lower bounds in (7) yields
\[
 \begin{aligned}
 D_{\max}&\ge\kappa h^2\mathcal Z_+\mathcal Z_- Z_{\min},\\
 D_{\rm prod}&\ge\kappa h^4\mathcal Z_+^2\mathcal Z_-^2 Z_{\min} .
 \end{aligned}                                                  \tag{11}
\]
On the large-\(B\) branch these give \(D_{\max}\gtrsim h^2(1+E)B^2\) and \(D_{\rm prod}\gtrsim h^4(1+E)^2B^3\). Using \(E\ge2B\) yields both estimates in (1), and the complementary branch is covered by \(1+D_{\max}\). The dependence on the larger rooted response in (11) can be retained when the total energy is supercritical. The direct proof uses only the two original-width inverses, with exactly the same mask choices as in (8).

## Quantitative drift cap and sufficient prime tests

The two physical sign energies agree with the respective Fourier-sector energies up to an absolute error. In fact let \(F_s=\sum_{i\ne0:s w_i>0}w_i^2\). From \(Kw=(\rho/\alpha)Hu\),
\[
 2E_s-E=s\langle w,K w\rangle
  = (\rho/\alpha)(2F_s-E+w_0^2+s w_0u_0) .
\]
Consequently \(F_s=E_s+O(1)\) since \(E=O(T)\), \(w_0=O(1)\), and \(1-\rho/\alpha=O(T^{-1})\).

Let \(k_*=k_{t_*,0}\) be the scaled zero-floor energy norm of R232. Its exact relation to this stationary energy is \(k_*^2=(b+1)E/b^2\asymp E/T\). For the fixed difference \(\ell=1/8\), write \(L_0=\Delta_\ell\xi_0(t_*,0)\). If \(E>4B\), the relative Fourier imbalance has absolute value \(1-2B/E>1/2\). The R232 drift persistence bound then gives \(|L_0|\gtrsim k_*^2\). In the remaining case \(E\le4B\). Thus both cases give \(E\lesssim B+T|L_0|\). [R232 root-drift inequality](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width)

For a positive floor with bulk value \(\tau/n\), let \(L_\tau\) denote either \(\Delta_{1/8}\xi_0(t_*,\tau)\) or \(\Delta_{1/8}\Psi_\tau(t_*)\) in the notation of R233. Both use the actual family across widths with \(\tau\) held fixed. Its transfer gives \(|L_0-L_\tau|\lesssim\sqrt\tau\,k_*+\tau\). Applying Young's inequality with a sufficiently small coefficient on \(E\) to \(T\sqrt\tau\,k_*\lesssim\sqrt{T\tau E}\) yields the unconditional quantitative cap
\[
 E\lesssim B+T|L_\tau|+T\tau .                                   \tag{12}
\]
The stationary masks used to prove (1) are held fixed. The two endpoints in \(L_\tau\) are the actual fixed points at their own widths. [R233 positive-floor transfer](gpt-positive-floor-root-drift-233.md#absolute-and-relative-transport-near-the-prescribed-width)

Either of the following prime-uniform damping tests implies \(B=o(\sqrt T)\) by (1), since \(h\asymp T^{-1}\).

- \(D_{\max}=o(T^{-1/2})\).
- \(D_{\max}=o(\sqrt T)\) and \(D_{\rm prod}=o(T^{-3/2})\).

In the first test the counting residuals in (4) need only be \(o(T^{-1/4})\) in both signs. In the second the maximum residual must be \(o(T^{1/4})\) and the product of the two residuals must be \(o(T^{-3/4})\). The product of the two residuals equals \(4\sqrt{D_{\rm prod}}\) exactly, since \(a_{0,+}a_{0,-}=1\).

With either damping test and \(\tau=o(T^{-1/2})\), a prime-uniform \(L_\tau=o(T^{-1/2})\) implies \(E=o(\sqrt T)\) by (12). There is also a fixed-multiple version \(\tau=\epsilon/\sqrt T\). In that case the ordered limit \(\lim_{\epsilon\downarrow0}\limsup_{p\to\infty}\sqrt T\,|L_{\epsilon/\sqrt T}|=0\) suffices with the same damping test, as follows by dividing (12) by \(\sqrt T\) and sending \(\epsilon\) to zero. These implications need no separate \(E=O(\sqrt T)\) hypothesis. Since \(E=\|w\|^2=(\rho/\alpha)^2\|Hu\|^2\), R227 and R220 D2 transfer \(E=o(\sqrt T)\) to the first credited tail at the original orbit floor. [R227 first-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R220 audit](gpt-isolated-audit-220.md)

The new inequalities are deterministic and use the true stationary masks. They weaken the needed stationary damping hypotheses, while leaving their prime-uniform verification and the signed drift estimate open. This analysis uses no finite numerical evidence. The first credited tail and the ordinary theta limit remain open, with ordered nonzero-frequency Jacobi pairing outside this round.
