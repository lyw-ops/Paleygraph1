# R236 high-amplitude trim for the smoothed signed drift

The R226 fourth-moment comparison removes the very largest activations from the genuine smoothed drift. The resulting arithmetic question is a Jacobi quadratic in the actual positive activation restricted to a middle amplitude band, with the original logarithmic-width weight retained. The complete scalar moment comparisons of the untrimmed activation do not by themselves control that band. An explicit moment-data example meets their precision, the scalar stationary budget, and the exact second-moment correction while carrying a signed energy of critical order. [R236 mission](../coordination/missions/round-236/smoothed-high-sign-drift.md)

## Exact signed drift and the low cutoff

Let \(p\equiv1\pmod4\) be prime, \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), and \(t_*=(\log(4T+1))/2\). On \(I=[t_*-1/8,t_*]\) use the genuine positive-floor stationary pair \(w=\delta Ku\), \(u=\Phi_\tau(w)\), where \(\delta=\tanh t\), \(\omega_0=1\), \(\omega_i=\tau/n\) in the bulk, and \(u_i=(w_i^2+4\omega_i)^{1/2}\). Fix \(0<\tau\le1\) at both endpoints. Use counting norms, set \(E(t)=\|w\|^2\), \(g=\langle j,u\rangle/2\), and write \(\Gamma(t)=\operatorname{sech}^2(t)/4\). The exact R233 derivative is

\[
\Psi_\tau'(t)=\Gamma(t)\langle u,Ku\rangle
              =\frac{\Gamma(t)}{\delta}\langle u,w\rangle .       \tag{1}
\]

Here \(\Gamma(t)\asymp T^{-1}\) uniformly on \(I\). The scalar energy identity gives \(g^2+\Gamma(t)E/\delta^2=1+(1-1/n)\tau\), hence \(g\lesssim1\) and \(E=O(T)\). The Paley entry bound and \(Kw=\delta Hu\) give \(\delta(u_0-2g/\sqrt n)\le 2g\sqrt{p/n}\), using \(\|w\|_1\le\|u\|_1=2g\sqrt n\). Since \(u_0\ge2\), this gives \(g\gtrsim1\) for sufficiently large primes. The same entry bound gives \(|w_0|+u_0=O(1)\). In particular, the bulk difference between the signed square and the signed product in (1) has counting absolute sum bounded by \(2\sqrt{\tau/n}\|w\|_1=O(\sqrt\tau)\), and the root product is \(O(1)\). At a low cutoff \(|w_i|\le L/\sqrt n\), the counting signed square is bounded in absolute value by \(2gL\). [R233 derivative and floor transport](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate)

## A prime-specific upper trim

Set \(\beta_j=u_j/\|u\|_1\), \(\phi_i(j)=nK_{ij}/\sqrt p\), and \(A=2\delta g\sqrt{p/n}\). Then \(w_i=A\sum_j\beta_j\phi_i(j)\) exactly, \(A\asymp1\), and

\[
n\sum_j\beta_j^2=\frac{\|u\|^2}{4g^2}\lesssim 1+E .
\]

For any real coefficients \(f_i\), the R226 fourth-moment comparison on the actual columns gives

\[
\mathbb E_j\left(\sum_i f_i\phi_i(j)\right)^4
\le \frac34\|f\|_2^4+\frac{C}{\sqrt p}\|f\|_1^4 .              \tag{2}
\]

The independent cosine fourth moment is at most \(3\|f\|_2^4/4\), and each ordered tuple has an absolute \(O(p^{-1/2})\) error, including repeated centers. Summing errors gives the second term. The bound is uniform in the signs and values of the weights and in sets chosen from the actual state. [R226 moment comparison](gpt-actual-opposite-leakage-226.md#a-weighted-corner-estimate-for-the-actual-columns)

For \(U=\{i\ne0:|w_i|\ge\eta\}\), let \(E_U=\sum_U w_i^2\), choose \(f=w\mathbf1_U\), and write \(F_j=\sum_i f_i\phi_i(j)\). The weighted mean is \(\sum_j\beta_jF_j=E_U/A\). Jensen for the positive probability \(\beta\), followed by Cauchy–Schwarz against counting measure, gives

\[
(E_U/A)^4\le\left(\sum_j\beta_j F_j^2\right)^2
       \le \left(n\sum_j\beta_j^2\right)\mathbb E_j F_j^4 .
\]

Since \(\|f\|_1\le E_U/\eta\), (2) yields

\[
E_U^4\lesssim(1+E)\left(E_U^2+\frac{E_U^4}{\sqrt p\,\eta^4}\right).
\]

Consequently there is an absolute \(C_0\) such that for \(C_1\ge C_0\),

\[
\boxed{\quad \eta=C_1\left(\frac{1+E}{\sqrt p}\right)^{1/4}
\quad\Longrightarrow\quad E_U\lesssim\sqrt{1+E} .\quad}       \tag{3}
\]

This is an unsigned energy estimate at the upper end of the actual amplitudes. It uses a single weighted probe, with no dyadic loss. In the regime \(E=O(\sqrt T)\) one can also use \(\eta=C_1'p^{-1/12}\) with \(C_1'\) large enough relative to the energy constant. The removed energy then is \(O(T^{1/4})\). The amplitude needed at the low end in the same regime can be a constant times \(\sqrt T/\sqrt n\asymp p^{-1/3}\), much smaller than the upper cutoff in (3).

The upper trim also controls the pointwise cost of deleting its input. Since \(\eta\gg\sqrt{\tau/n}\) through the target primes, \(u_i\le2|w_i|\) on \(U\) for large enough \(p\). By (3) and the entry bound,

\[
\|\delta K(u\mathbf1_U)\|_\infty
\lesssim\frac{\sqrt{1+E}}{\eta\sqrt n}
\lesssim\frac{1}{C_1}\frac{E}{\sqrt n}
\qquad(E\gtrsim\sqrt T).                                      \tag{4}
\]

The last constant can depend on the lower critical energy constant. Its counting norm is \(O((1+E)^{1/4})\) by \(K^2=H\). Deleting the root input costs another \(O(n^{-1/2})\) pointwise and \(O(1)\) in counting norm.

## The remaining middle-band Jacobi quadratic

For \(\epsilon>0\), retain the actual bulk band

\[
M_\epsilon(t)=\{i\ne0:\epsilon E(t)/\sqrt n<|w_i|<\eta(t)\},
\qquad z=u\mathbf1_{M_\epsilon(t)},\qquad d=u-z .
\]

For each fixed \(\epsilon\) the thresholds are ordered at all sufficiently large primes, since \(E=O(T)\). The exact symmetry and stationarity give

\[
\langle u,Ku\rangle-\langle z,Kz\rangle
=2\delta^{-1}\sum_{i\notin M_\epsilon(t)}u_iw_i-\langle d,Kd\rangle . \tag{5}
\]

The low bulk values contribute \(O(\epsilon E)\) to the signed product by the mass bound. Their \(u\)-energy is \(O(\epsilon E+\tau)\), since \(u_i^2=w_i^2+4\tau/n\). The upper end contributes \(O(\sqrt{1+E})\) to both quantities by (3), and the root costs \(O(1)\). With \(\|K\|\le1\), (5) implies the uniform bound

\[
\big|\langle u,Ku\rangle-\langle z,Kz\rangle\big|
\lesssim \epsilon E+\sqrt{1+E}+1 .                             \tag{6}
\]

Thus the same actual cut can be made on both sides of the quadratic, with linear \(\epsilon\) error. The remaining expression retains the nonnegative true weights and their genuine selection rule:

\[
\langle z,Kz\rangle=\frac{\sqrt p}{n}
        \sum_{i,j\in M_\epsilon(t)}u_i u_j\phi_i(j).           \tag{7}
\]

For example, the entry bound proves \(\langle z,Kz\rangle=o(E)\) uniformly in any regime in which \(\|z\|_1=o(n^{1/4}\sqrt E)\). At critical energy the mass threshold in this sufficient estimate is of order \(n^{1/3}\). The unconditional mass bound \(\|z\|_1\lesssim\sqrt n\) does not reach it.

For the width test let \(E_*=\|w_{t_*,0}\|^2\) and suppose \(E_*\gtrsim\sqrt T\), with \(\tau=o(T^{-1/2})\). The R232 zero-floor width comparison and the R233 floor comparison give \(E(t)\asymp E_*\) uniformly on \(I\). Indeed \(k_0(t)\asymp k_0(t_*)\asymp\sqrt{E_*/T}\), the floor perturbation in \(k\) is \(O(\sqrt\tau)=o(\sqrt{E_*/T})\), and \(E(t)=4\sinh^2(t)k_\tau(t)^2\). Integrating (1) and (6) shows

\[
\frac{T}{E_*}\left|\Delta_{1/8}\Psi_\tau(t_*)-
 \int_I\Gamma(t)\langle z(t),Kz(t)\rangle\,dt\right|
\lesssim \epsilon+E_*^{-1/2}.                                 \tag{8}
\]

This keeps the width coefficient inside the signed integral. At \(E_*\asymp\sqrt T\), the remaining arithmetic target is a little-oh bound on that integral at scale \(T^{-1/2}\), with \(\epsilon\downarrow0\) after the prime limit. On a critical-or-larger subsequence it is enough for the drift part to show that \(T/E_*\) times this integral tends to zero in the same order. In fact, with the averaged damping hypothesis of R235, a failing subsequence has the root-drift lower bound \(\gtrsim E_*/T\) from the R235 split. R233 carries this lower bound to the smoothed observable with relative error \(o(1)\). The bound on (7) in the general genuine middle band is unproved. [R232 width comparison](gpt-moving-width-mass-growth-232.md#root-drift-detects-a-persistent-sector-imbalance-at-the-prescribed-width) · [R235 averaged test](gpt-moving-mask-damping-budget-235.md#width-averaged-first-tail-test)

## Limitation of the complete scalar moments

For the genuine row, put \(Y_i=w_i/A\) and \(\widetilde Y=\sum_j\beta_j\cos\Theta_j\) with independent uniform angles. Summing the R226 monomial comparison against the positive weights gives

\[
\left|\mathbb E_iY_i^d-\mathbb E\widetilde Y^d\right|
\lesssim d/\sqrt p                                             \tag{9}
\]

in its stated degree range. At degree two there is a stronger exact identity from \(K^2=H\):

\[
\mathbb E_iY_i^2=\frac np\left(\sum_j\beta_j^2-\frac1n\right).   \tag{10}
\]

Here the comparison (9) has been contracted to scalar moments of the activation. Even imposing (10), the scalar data are insufficient for a critical signed-energy estimate. To see this, fix a width in \(I\) and \(0<\tau=o(T^{-1/2})\). Take an even integer \(m\asymp n/\sqrt T\) and put \(2m\) entries at \(+a\), \(m\) entries at \(-2a\), and the other entries, including the root, at zero. Both level sets can be chosen as unions of inversion pairs in the character group. Call this test row \(w^{\mathrm{test}}\), set \(u^{\mathrm{test}}=\Phi_\tau(w^{\mathrm{test}})\), and let \(g(a)=\langle j,u^{\mathrm{test}}\rangle/2\). Choose \(a\) by the exact scalar balance

\[
g(a)^2+\frac{\Gamma(t)}{\delta^2}\,6ma^2=1+(1-1/n)\tau .       \tag{11}
\]

The left side is strictly increasing for \(a>0\) and starts below the right side. At \(a_*=\sqrt n/(2m)\), it exceeds the right side for large primes since \(g(a_*)\ge1+1/\sqrt n\) and \(\Gamma(t)6ma_*^2/\delta^2\asymp T^{-1/2}\gg\tau\). At the solution \(a\le a_*\), \(g(a)=2ma/\sqrt n+O(n^{-1/2}+\sqrt\tau)\) and (11) implies \(a/a_*\to1\). The row is centered and has \(E^{\mathrm{test}}=6ma^2\asymp\sqrt T\). Both nonzero levels lie in the corresponding middle band for any fixed \(0<\epsilon<1/4\) and large \(p\), since \(a\sqrt n/E^{\mathrm{test}}\to1/3\). Its signed energy is \(-2ma^2=-E^{\mathrm{test}}/3\).

For this example use \(A^{\mathrm{test}}=2\delta g(a)\sqrt{p/n}\), the normalized activation \(Y^{\mathrm{test}}=w^{\mathrm{test}}/A^{\mathrm{test}}\), and the genuine positive weights of its own activation \(\beta^{\mathrm{test}}=u^{\mathrm{test}}/\|u^{\mathrm{test}}\|_1\) in the independent comparison. Equation (11) implies \(\|Hu^{\mathrm{test}}\|^2=E^{\mathrm{test}}/\delta^2\), so (10) holds exactly and the first moment vanishes. The normalized amplitude is \(O(p^{-1/3})\) and its second moment is \(O(\sqrt T/n)\). Its moments of degree \(d\ge3\) in absolute value are bounded by this second moment times \(O(p^{-1/3})\). On the independent side \(|\widetilde Y|\le1\), and its second moment is \(\|\beta^{\mathrm{test}}\|^2/2=O(\sqrt T/n)\), so all higher moments are also bounded by \(O(\sqrt T/n)\). These errors are \(o(p^{-1/2})\), uniformly in \(d\ge3\). At degree two (10) differs from the independent variance by \(O(p^{-1})\). Thus every comparison (9) is consistent with this scalar example. The test row supplies no solution of the actual Jacobi fixed-point equation and gives no counterexample through eligible primes. It shows precisely why contracting the column estimates to (9) and (10) loses necessary sign information.

There is also a coefficient limitation for using (9) by direct termwise error summation. At the two positive magnitudes \(b=a/A^{\mathrm{test}}\asymp p^{-1/3}\) and \(2b\), an odd polynomial \(P(y)=\sum_d c_d y^d\) approximating \(y|y|\) to at most \(b^2/4\) at both points has \(|P(2b)-2P(b)|\ge 5b^2/4\). Its linear term cancels in that difference. The remaining terms have absolute sum at most \(10b^3\sum_{d\ge3}|c_d|\) for \(2b\le1\). Therefore \(\sum_{d\ge3}d|c_d|\gtrsim p^{1/3}\). To conclude by the triangle-inequality error guarantee from (9), the target normalized accuracy \(o(\sqrt T/n)=o(p^{-5/6})\) would instead require \(\sum_{d\ge3}d|c_d|=o(p^{-1/3})\), after using exact centering on the linear term. This comparison concerns the error guarantee of the method. It places no lower bound on the actual arithmetic error of a joint estimate retaining the coefficients and the real band selection.

The new upper trim uses the uncontracted column information through a probe selected by the genuine activation. The middle-band weighted quadratic, the averaged damping bound of R235, and the first credited tail remain open. Ordered nonzero-frequency Jacobi pairing is outside this test. No numerical evidence is used.
