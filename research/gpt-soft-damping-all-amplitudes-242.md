# R242 soft damping across the stationary energy range

The actual factor ratios preserve the two-sign rooted damping inequality and give a soft form of the R235 root and constant identity. The opposite sector is measured by the rooted height together with the observation part of the constant fit, up to a damping error and an explicit harmonic error. This yields a sufficient first-tail test on the genuine positive-floor family, including the lower-only case. The test requires a bound on that observation cost. [R242 mission](../coordination/missions/round-242/soft-damping-all-amplitudes.md)

## Stationary equation and floor scales

Use eligible primes \(p\equiv1\pmod4\), \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(t\in[t_*-1/8,t_*]\) with \(t_*=(\log(4T+1))/2\). Put \(r=e^{-2t}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), \(h=2r\), and \(\delta=\rho/\alpha\). At each width take the actual positive-floor stationary row \(w=\delta Ku\), \(u_i=(w_i^2+4\omega_i)^{1/2}\), with \(\omega_0=1\) and \(\omega_i=\tau/n\) on the bulk. The prime-dependent floor is fixed in width and satisfies \(0<\tau=o(T^{-1/2})\). Use counting norms, \(j=\mathbf1/\sqrt n\), \(K^2=I-jj^{\mathsf T}\), \(P_s=(I-jj^{\mathsf T}+sK)/2\), \(g=\langle j,u\rangle/2\), \(A_s=(u+sw)/2\), and \(x_s=P_sA_s\). Let \(E_s=\|P_sw\|^2=\rho^2\|x_s\|^2\), \(E=E_++E_-\), and \(\gamma=1-1/n\). In particular,

\[
 A_s=g j+x_s+r x_{-s},\qquad A_+A_-=\omega,\qquad
 g^2=1+\gamma\tau-rE/\rho^2.
\]

These identities follow from the eigenvalue equations and \(\langle A_+,A_-\rangle=1+\gamma\tau\). They give \(g=O(1)\) and \(E=O(T)\). For either root factor \(a_s=A_{-s}(0)\), the Paley entry bound gives \(w_0=O(1)\) from \(\|u\|_1=2g\sqrt n\), so \(a_s\asymp1\). Also \(g\gtrsim1\) since \(\delta(2-2g/\sqrt n)\le (Kw)_0\le C\|w\|_1/\sqrt n\le2Cg\). All constants are uniform. [R233 stationary family](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors) · [R236 Paley entry bound](gpt-paired-ridge-signed-term-236.md#absorption-at-the-actual-paley-parameters)

On the bulk define \(C_s=\operatorname{diag}(A_{-s}/u)\) and \(\ell_i=\tau/(nu_i)\). Put both quantities equal to zero at the root. Thus \(C_++C_-=I-e_0e_0^{\mathsf T}\), \(C_sA_s=\ell\), and \(C_sA_{-s}=A_{-s,\mathrm{bulk}}-\ell\). On \(V_s=\operatorname{ran}P_s\) set

\[
 q_s=P_s e_0,\qquad N_s=r^2I_{V_s}+\kappa P_s C_sP_s,\qquad
 f_s=N_s^{-1}q_s,\qquad z_s=(1+r)N_s^{-1}P_s\ell.
\]

Applying \(C_s\) to \(rA_{-s}-A_s=-\rho g j-\kappa x_s\) and using \(P_sA_{-s}=r x_s\) gives

\[
 N_s x_s=r a_s q_s-\rho g P_s C_sj+(1+r)P_s\ell .                       \tag{1}
\]

The inverse square root of \(C_s\) is taken on the bulk, with zero root output. The exact weighted estimate is

\[
 \|C_s^{-1/2}\ell\|^2=(\tau/n)\sum_{i\ne0}A_s(i)/u_i\le\gamma\tau.
\]

Since \(\kappa P_s C_sP_s\le N_s\) and \(N_s\ge r^2I\), this gives \(\|N_s^{-1/2}P_s\ell\|\le \sqrt{\gamma\tau/\kappa}\) and \(\|N_s^{-1}P_s\ell\|\le r^{-1}\sqrt{\gamma\tau/\kappa}\). Write \(\mathcal Z_s=\langle q_s,f_s\rangle/4\) and \(\mathcal D_s=r^2\|f_s\|^2/4\), the R234 normalization with \(M_s=4N_s\). The root forcing in the inverse-square-root norm is \(2r a_s\sqrt{\mathcal Z_s}\). For \(\mathcal Z_s\asymp\sqrt T\) the harmonic forcing is smaller in that norm when \(\tau=o(T^{-3/2})\). The counting estimate for \(z_s\) gives \(o(T^{-1/4})\) when \(\tau=o(T^{-5/2})\). These are sufficient scales from the respective bounds.

## Exact fit and the opposite-sector energy

Define \(v_s=\kappa N_s^{-1}P_s C_s j\) and the ridge minimum and weighted observation cost

\[
 m_s=r^2\|v_s\|^2+\kappa\|C_s^{1/2}(v_s-j)\|^2,
 \qquad \lambda_s=\frac{\rho^2g^2}{4\kappa^2r^2a_s^2},\qquad
 J_s=\lambda_s\kappa\|C_s^{1/2}(v_s-j)\|^2.
\]

The definition of \(v_s\) is the normal equation for minimizing the first displayed quadratic over \(V_s\). The counting part of the fit is exact by (1):

\[
 x_s=r a_s f_s-(\rho g/\kappa)v_s+z_s,
 \qquad 4a_s^2\lambda_s r^2\|v_s\|^2=\|x_s-r a_s f_s-z_s\|^2.           \tag{2}
\]

For a second exact identity put \(B=C_s^{1/2}|_{V_s}\), \(d=C_s^{1/2}u\), \(c=C_s^{1/2}j\), \(b=(1+r)C_s^{-1/2}\ell\), and \(N'=r^2I+\kappa BB^*\) on the bulk space. The true factor equations give

\[
 r x_s-B^*d=a_s q_s,\qquad \kappa Bx_s+r d=-\rho g c+b.
\]

The block matrix with rows \((rI,-\sqrt\kappa B^*)\) and \((\sqrt\kappa B,rI)\), acting on \((x_s,d/\sqrt\kappa)\), has block diagonal row Gram \(\operatorname{diag}(N_s,N')\). Both diagonal blocks are positive definite. Left normalizing the row blocks therefore gives an orthogonal matrix. Taking squared norms and using \(m_s=\kappa r^2\langle c,N'^{-1}c\rangle\) gives

\[
 \begin{split}
 \frac{E/\rho+1+2\gamma\tau-a_s^2}{\kappa}
 &=\|x_s\|^2+\|d\|^2/\kappa\\
 &=4a_s^2\mathcal Z_s+\kappa^{-1}\|N'^{-1/2}(-\rho g c+b)\|^2.          \tag{3}
 \end{split}
\]

For the first equality, \(\|d\|^2=\langle A_{-s},u\rangle-a_su_0\), with \(\langle A_{-s},u\rangle=2g^2+(1+r)(r\|x_s\|^2+\|x_{-s}\|^2)\) and \(a_su_0=1+a_s^2\). The stated formula for \(m_s\) follows by expanding its minimum and using \(I-\kappa BN_s^{-1}B^*=r^2N'^{-1}\).

Let \(\varepsilon=\sqrt\tau/r\). In the last term of (3) the pure constant square is \(4a_s^2\lambda_s m_s\) and \(\|N'^{-1/2}b\|\lesssim\varepsilon\). Consequently

\[
 \begin{split}
 \mathcal Z_s+\lambda_s m_s&\lesssim 1+E+\varepsilon^2,\\
 \left|4a_s^2(\mathcal Z_s+\lambda_s m_s)-
     \frac{E/\rho+1+2\gamma\tau-a_s^2}{\kappa}\right|
     &\lesssim\varepsilon\sqrt{1+E}+\varepsilon^2 .                     \tag{4}
 \end{split}
\]

The first bound uses the triangle inequality in the same block representation, and the second expands the square and uses the first. A signed version, recovered by pairing (1) with \(f_s\) and \(v_s\), is

\[
 \mathcal Z_s+\lambda_s m_s=
 \frac{1+E/\rho-a_s^2-\rho\gamma\tau/r}{4\kappa a_s^2}
 +\frac{(1+r)\rho g}{4\kappa r^2a_s^2}\langle j-v_s,\ell\rangle
 -\frac{z_s(0)}{4ra_s}.                                                  \tag{5}
\]

Indeed, writing \(t_s=P_sC_sj\), the equation for \(r C_s A_{-s}-C_s A_s\) paired with \(j\) gives \(\kappa\langle t_s,x_s\rangle=-\rho g\langle j,C_sj\rangle-r(g-a_sj_0)+(1+r)\langle j,\ell\rangle\). Substituting (2) into that equation gives \(r a_s\langle t_s,f_s\rangle=-\rho g m_s/\kappa^2-r(g-a_sj_0)/\kappa+(1+r)\langle j-v_s,\ell\rangle/\kappa\). Now use the root of (2) together with \(\kappa x_s(0)=a_s^{-1}-r a_s-\rho g j_0\) and the mass identity. At zero floor (5) has the same right side as R235. [R235 root and constant fit](gpt-moving-mask-damping-budget-235.md#an-exact-combination-across-the-moving-masks)

Subtract the counting component in (2) from (4). Since \(\|r a_s f_s+z_s\|\lesssim\sqrt{\mathcal D_s}+\varepsilon\) and \(E/(\rho\kappa)-E_s/\rho^2=E_{-s}/\rho^2+O(1)\) when \(E=O(T)\), this gives the full-range comparison

\[
 \boxed{\quad
 \left|4a_s^2(\mathcal Z_s+J_s)-E_{-s}/\rho^2\right|
 \lesssim 1+\sqrt{E\mathcal D_s}+\mathcal D_s
              +\varepsilon\sqrt{1+E}+\varepsilon^2 .\quad}                \tag{6}
\]

Thus on a critical balanced branch with \(\mathcal D_s=o(E)\) and \(\tau=o(T^{-3/2})\), a small \(\mathcal Z_s\) leaves \(J_s\) of order \(E_{-s}\). The precise residual in (6) identifies the extra information needed to infer a height lower bound from small damping. There is also a direct height-and-fit criterion. Summing (6), using \(\mathcal D_s\le\mathcal Z_s\) and absorbing the square-root errors by Young's inequality gives

\[
 E\lesssim1+\max_s(\mathcal Z_s+J_s)+\varepsilon^2.
\]

The converse upper bound for \(\max_s(\mathcal Z_s+J_s)\) follows from (4). With \(\tau=o(T^{-3/2})\), the two positive height-and-fit costs are \(o(\sqrt T)\) exactly when the soft stationary energy is \(o(\sqrt T)\). Neither comparison uses a top-energy hypothesis.

## Paired damping and a width-averaged sufficient test

Put \(R_s=f_s/4\). The exact identities \(R_s(0)=\mathcal Z_s\), \(h^2\|R_s\|^2=\mathcal D_s\), and \(4\kappa\|C_s^{1/2}R_s\|^2=\mathcal Z_s-\mathcal D_s\) follow from the rooted equation. Split \(\langle R_+,R_-\rangle=0\) into the root and the two bulk pairings with weights \(C_+,C_-\). In a pairing with weight \(C_s\), bound \(\|C_s^{1/2}R_{-s}\|\) by \(\|R_{-s}\|\). Thus with \(d_s=\mathcal D_s/\mathcal Z_s\) for positive heights,

\[
 2h\sqrt{\kappa\mathcal Z_+\mathcal Z_-}
 \le \sqrt{(1-d_+)d_-}+\sqrt{(1-d_-)d_+} .
\]

Writing \(Z_{\min}=\min_s\mathcal Z_s\), one has \(\max_s d_s\ge\kappa h^2\mathcal Z_+\mathcal Z_-\). Together with \(\mathcal D_s\ge h^2\mathcal Z_s^2\), from \(\langle q_s,R_s\rangle=\mathcal Z_s\) and \(\|q_s\|\le1\), it yields

\[
 \max_s\mathcal D_s\ge\kappa h^2\mathcal Z_+\mathcal Z_- Z_{\min},\qquad
 \mathcal D_+\mathcal D_-\ge\kappa h^4\mathcal Z_+^2\mathcal Z_-^2 Z_{\min}.   \tag{7}
\]

These also hold with a zero height. This is the same paired geometry as R234 and uses the actual simultaneous soft weights. [R234 original-width inequality](gpt-adaptive-paired-damping-234.md#adaptive-width-comparison-and-the-original-width-refinement)

For a sufficient test, choose \(\tau=o(T^{-3/2})\), let \(I=[t_*-1/16,t_*]\), and use either R233 positive-floor drift \(L_\tau=\Delta_{1/8}\xi_0(t_*,\tau)\) or \(\Delta_{1/8}\Psi_\tau(t_*)\). The following three estimates through the target primes would imply the first credited tail:

\[
 \int_I\max_s\mathcal D_s\,dt=o(T^{-1/2}),\qquad
 \int_I\max_s J_s\,dt=o(\sqrt T),\qquad |L_\tau|=o(T^{-1/2}).           \tag{8}
\]

To see this, suppose the zero-floor endpoint energy \(E_{0,*}\gtrsim\sqrt T\) on a subsequence. If its relative imbalance is at least \(3/4\) in magnitude, the R232 root-drift lower bound and R233 transfer give \(|L_\tau|\gtrsim E_{0,*}/T\), contrary to (8). Otherwise the zero-floor sector direction is balanced throughout \(I\) by R232 and R235, with each sector energy \(\gtrsim E_{0,*}\) and total energy \(\asymp E_{0,*}\) there. The R233 same-width state estimate gives \(|\sqrt{E_{s,\tau}}-\sqrt{E_{s,0}}|\lesssim\sqrt{\tau/r}\) for each sector, since \(w=(\rho/\sqrt r)K(\operatorname{sech}(t)Hu/2)\). So the positive-floor sector energies have the same bounds on \(I\). The second estimate in (8) implies that \(\max_s J_s\le c E_{0,*}\) on a subset of \(I\) whose measure tends to \(|I|\), for every fixed \(c>0\). At each such width, either \(\max_s\mathcal D_s\ge c E_{0,*}\), or (6), with \(c\) sufficiently small and \(\varepsilon=o(T^{1/4})\), gives both heights \(\gtrsim E_{0,*}\). In the latter case (7) gives \(\max_s\mathcal D_s\gtrsim E_{0,*}^3/T^2\). The former case gives the same lower bound because \(E_{0,*}=O(T)\). Integrating contradicts the first estimate in (8). This proves the conditional implication \(E_{0,*}=o(\sqrt T)\), which transfers to the first credited tail through R227 and R220 D2. [R232 direction and drift](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width) · [R233 transfer](gpt-positive-floor-root-drift-233.md#absolute-and-relative-transport-near-the-prescribed-width) · [R235 balance](gpt-moving-mask-damping-budget-235.md#width-averaged-first-tail-test) · [R227 tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail)

## Smooth weight motion

At positive floor the stationary family and both weights are smooth. In the individual R235 differentiated identity the extra term from holding the weights fixed becomes

\[
 \frac{\kappa^2}{16}\big[\langle f_s,C_s' f_s\rangle
                    -4\lambda_s\langle v_s-j,C_s'(v_s-j)\rangle\big]
\]

on the right of the formula for \(\mathcal D_s\), with \(F_s=\mathcal Z_s+\lambda_s m_s\) using the exact soft value (5). This follows by differentiating the inverse for \(\mathcal Z_s\) and differentiating the ridge minimum at its minimizer. There is a cancellation on the actual factors. On every bulk coordinate,

\[
 C_{+,ii}'=-C_{-,ii}'=-2\omega_i w_i'/u_i^3,\qquad
 \sum_s C_{s,ii}'(x_s(i)+\rho g j_i/\kappa)^2
       =-(2\omega_i/\kappa)(\log u_i)' .
\]

Indeed \(x_s+\rho g j/\kappa=(A_s-r A_{-s})/\kappa\), and the difference of the two numerator squares is \(\kappa u_iw_i\). The bulk sum of \(\omega_i| (\log u_i)'|\) is at most \(\sqrt{\gamma\tau}\,k\), using \((\log u_i)'=(w_i/u_i)\xi_i'\) and the R233 weighted speed identity. For the actual motion term, let \(X_s=r a_s f_s\), \(Y_s=(\rho g/\kappa)(v_s-j)\). The two marked motion terms sum to \(\kappa^2/(16r^2)\sum_s\langle C_s',X_s^2-Y_s^2\rangle\), reading the last pairing coordinatewise. In (2), \(X_s-Y_s=x_s+\rho g j/\kappa-z_s\). Expanding the difference of squares as \(2X_s(X_s-Y_s)-(X_s-Y_s)^2\) gives the actual factor cancellation above and further products with \(X_s,z_s\). The unweighted smallness bounds for these vectors do not estimate their pairings with \(C_s'\) at the needed scale. [R233 width speed](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate) · [R235 differentiated identity](gpt-moving-mask-damping-budget-235.md#exact-derivative-and-interval-identity)

The prime-uniform estimates in (8) remain open. The smooth motion identity leaves a quantitative comparison with the hard R236 boundary and ridge residual open. No numerical evidence is used. The first credited tail, ordered nonzero-frequency Jacobi pairing, and the ordinary theta limit remain open.
