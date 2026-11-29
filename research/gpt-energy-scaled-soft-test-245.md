# R245 energy-scaled criterion for the genuine soft residual

The R244 absorption error from rescaling the soft sector fit is at most \(O(rE|\Sigma-E|+(\Sigma-E)_+^2/E)\) apart from harmonic errors. Thus on any eligible-prime subsequence at the critical endpoint scale or above, the relative mixed-root estimate in the mission and an independent upper bound for the genuine soft residual imply the original first credited tail. The two estimates remain open. [R245 mission](../coordination/missions/round-245/energy-scaled-soft-test.md)

## Widths and quantities

For \(p\equiv1\bmod4\), put \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(t_*=\frac12\log(4T+1)\), and \(I=[t_*-1/16,t_*]\). Use the counting norm, \(r=e^{-2t}\), \(r_*=e^{-2t_*}\), \(\rho=1-r\), \(\alpha=1+r\), \(\kappa=1-r^2\), and \(\delta=\rho/\alpha\). Fix an auxiliary stationary floor \(0<\tau\le T^{-8}\), constant in \(t\). The test below allows any fixed choice \(\tau=T^{-B}\) with \(B\ge8\). Take the genuine stationary family
\[
 w=\delta Ku,\qquad u_i^2=w_i^2+4\omega_i,\qquad
 \omega_0=1,\quad \omega_i=\tau/n\ (i\ne0).
\]
Write \(j=\mathbf1/\sqrt n\), \(g=\langle j,u\rangle/2\), \(A_s=(u+sw)/2\), \(a_s=A_{-s}(0)\), \(b_s=a_s^2\), \(E_s=\|P_sw\|^2\), \(E=E_++E_-=\|w\|^2\), and \(\Delta_E=E_+-E_-\). Here \(P_s=(I-jj^{\mathsf T}+sK)/2\). Also set \(\gamma=1-1/n\), \(k^2=rE/\rho^2=1+\gamma\tau-g^2\), \(y=1-g^2\), and \(\xi=\log A_+(0)\). The R242 and R244 bounds give \(g,a_s\asymp1\) and \(k^2\le0.501\) for all sufficiently large eligible primes. Throughout \(I\), \(r\asymp r_*\asymp T^{-1}\).

Use the actual soft masks \(C_s=\operatorname{diag}(A_{-s}/u)\) on the bulk and zero at the root, and \(N_s=r^2I+\kappa P_s C_s P_s\) on \(\operatorname{ran}P_s\). The root probe is \(f_s=N_s^{-1}P_s e_0\), with height \(\mathcal Z_s=\langle P_s e_0,f_s\rangle/4\) and damping \(\mathcal D_s=r^2\|f_s\|^2/4\). Let \(m_s\) be the R242 ridge minimum of \(r^2\|v\|^2+\kappa\|C_s^{1/2}(v-j)\|^2\) over \(\operatorname{ran}P_s\), and define
\[
 S_s=\frac{\rho^2 m_s}{\kappa r^2},\qquad
 \chi_s=\frac{S_s}{1+(r/\rho)S_s},\qquad
 \Sigma=\chi_++\chi_-,\quad D=\Sigma-E,\qquad
 \Theta=\langle C_+C_- f_+,f_-\rangle .
\]
Here \(D_+=\max(D,0)\) denotes the positive part of the scalar defect. Write \(D_b=\sum_s b_s\mathcal D_s\) for the weighted damping. The actual R243 proxy is
\[
 H^\tau=D_b+\frac{g^2\xi'}8(S_+-S_-)
       -\frac{y'}{16}(S_++S_--S_{\rm bal}),
 \qquad S_{\rm bal}=\frac{E}{1-rE/(2\rho)} .
\]
The R244 scalar pairing (3) gives
\[
 |D|\lesssim r^{-1}|\Theta|+\sqrt\tau\,r^{-5/2}+\tau r^{-3}.       \tag{1}
\]
All estimates below use these genuine quantities. [R242 state and fit](gpt-soft-damping-all-amplitudes-242.md) · [R244 scalar pairing](gpt-soft-ridge-coercivity-244.md)

## Energy-sensitive absorption

For \(E>0\), set \(\zeta_s=E\chi_s/\Sigma\) when \(\Sigma>0\), and \(\zeta_s=E/2\) when \(\Sigma=0\). Then \(\zeta_++\zeta_-=E\) and \(|\chi_s-\zeta_s|\le |D|\). The R244 denominator bound holds for both families \(1-r\chi_s/\rho\) and \(1-r\zeta_s/\rho\), so \(z\mapsto z/(1-rz/\rho)\) is uniformly Lipschitz on the intervening segments.

In \(H^\tau\) first replace \(\xi'\) by \(r\Delta_E/\rho^2\). The error is \(O(\sqrt\tau(1+E))\) by the R233 root identity, its bulk log bound \(O(\sqrt\tau\,k)\), and \(S_s=O(1+E)\). Now replace \(S_s\) by \(\zeta_s/(1-r\zeta_s/\rho)\), keeping \(S_{\rm bal}\) fixed. The changed signed coefficients are \(O(rE)\), since \(|y'|\le2gk^2\) from the R233 weighted speed as in R244. Thus for the resulting proxy \(\widetilde H\),
\[
 |H^\tau-\widetilde H|\lesssim rE|D|+\sqrt\tau(1+E).              \tag{2}
\]

For the fit bound write \(F(z)=(\delta g^2 z/(1-rz/\rho))^{1/2}\). R242 (2) and \(m_s\ge r^2\|v_s\|^2\) give
\[
 \sqrt{E_s}\le F(\chi_s)+2\rho\sqrt{b_s\mathcal D_s}
                                  +O(\sqrt\tau/r).
\]
When \(\chi_s\le\zeta_s\), monotonicity gives \(F(\chi_s)\le F(\zeta_s)\). In the other case \(\Sigma>E\) and
\[
 \sqrt{\chi_s}-\sqrt{\zeta_s}
   =\sqrt{\zeta_s}\frac{\Sigma-E}{\sqrt E(\sqrt\Sigma+\sqrt E)}
   \le \frac{D_+}{\sqrt E}.
\]
The factor \((1-rz/\rho)^{-1/2}\) has derivative \(O(r)\) on the same segment. Using \(rE=O(1)\) gives \(F(\chi_s)-F(\zeta_s)\lesssim D_+/\sqrt E\). Finally \(g^2\le 1-r\zeta_s/\rho+\gamma\tau\) and \(\delta\le1\) give \(F(\zeta_s)\le\sqrt{\zeta_s}+O(\tau\sqrt E)\). Adding the errors to the damping square root with the same fixed relative slack as R244 gives
\[
 \sqrt{E_s}\le\sqrt{\zeta_s}+2\rho\sqrt{\widetilde D_s},
 \qquad \widetilde D_s=1.01\,b_s\mathcal D_s
         +C\left(D_+^2/E+\tau/r^2+\tau^2E\right)                  \tag{3}
\]
for an absolute \(C\).

The signed part of \(\widetilde H\) is precisely the rescaled signed part from R244, using the same \(\zeta_s\), bounded denominators, and coefficient \(\nu=\rho y'/(4(1-rE/(2\rho)))\) with \(\nu/g^2<12/25\). Applying the strict ratio estimate there with (3) yields
\[
 \widetilde H\ge D_b+\frac{r\Delta_\zeta^2}{1000}
                    -\frac{19}{20}\sum_s\widetilde D_s.
\]
Here \(\Delta_\zeta=\zeta_+-\zeta_-\). The signed comparison uses (3) as its sole fit constraint. Since both sector decompositions sum to \(E\), applying (3) in the sector with \(E_s\ge\zeta_s\) gives
\[
 |\Delta_E-\Delta_\zeta|^2
 \le 64\rho^2 E\sum_s\widetilde D_s.
\]
Consequently replacing the reserved square by \(r\Delta_E^2/16000\) costs at most \((128/16000)rE\sum_s\widetilde D_s\). With \(rE\le0.501\), the available damping coefficient exceeds \(1/40\), since \(1-1.01(19/20+128\cdot0.501/16000)>1/40\). Combining with (2), and using \(\tau^2E\lesssim\tau/r^2\), gives
\[
 \boxed{\quad H^\tau\ge \frac{D_b}{40}+\frac{r\Delta_E^2}{16000}
  -C\left(rE|D|+\frac{D_+^2}{E}+\sqrt\tau(1+E)+\frac{\tau}{r^2}\right).\quad}       \tag{4}
\]
This holds uniformly wherever \(E>0\). The one-sided square comes from the fit alone. The signed part still incurs the absolute linear loss in (2). [R244 strict absorption](gpt-soft-ridge-coercivity-244.md#strict-absorption-with-the-defect-kept) · [R236 coefficient bound](gpt-paired-ridge-signed-term-236.md#absorption-at-the-actual-paley-parameters)

## Rooted height recovery on the actual family

Take a subsequence with \(E_*=E(t_*,\tau)\gtrsim\sqrt T\). By R233 the centered width row \(q\) has norm \(k\) and speed at most \(k\). Grönwall's inequality gives \(k(t)\asymp k(t_*)\) with absolute constants on \(I\). Thus \(E(t)\asymp E_*\) throughout \(I\). Fix a sufficiently small absolute \(c_0>0\). On widths with \(|D|\le c_0 E\),
\[
 D_b+r\Delta_E^2\gtrsim r^2 E^3.                                \tag{5}
\]
Indeed if \(|\Delta_E|\ge E/2\), the imbalance alone gives (5), since \(rE=O(1)\). Otherwise both \(E_s\ge E/4\). If \(D_b\) exceeds a sufficiently small fixed multiple of \(E\), damping alone gives (5). In the remaining case apply (3) with \(|D|\le c_0E\) and use \(\tau/r^2+\tau^2E=o(E)\) on this subsequence. Choosing first the damping threshold and then \(c_0\) sufficiently small makes \(2\rho\sqrt{\widetilde D_s}\le\sqrt E/4\). Therefore \(\zeta_s\ge E/16\) and \(\zeta_s\le15E/16\) for both signs.

Use the R242 boundary comparison (4) with \(\varepsilon=\sqrt\tau/r\). The exact equality \(4\kappa b_s\lambda_s m_s=g^2 S_s\) gives
\[
 4\kappa b_s\mathcal Z_s
 =E/\rho+1+2\gamma\tau-b_s-g^2S_s
       +O\bigl(\varepsilon\sqrt{1+E}+\varepsilon^2\bigr).
\]
The same Lipschitz bound as in (2) and \(g^2\le1-r\zeta_s/\rho+\gamma\tau\) give
\(g^2 S_s\le \zeta_s+C|D|+C\tau E\). Reducing \(c_0\) if needed, and using \(E\gtrsim\sqrt T\) and \(\tau\le T^{-8}\), the displayed boundary comparison gives \(\mathcal Z_s\gtrsim E\) for both genuine probes. The R242 paired damping estimate (7) then gives \(\max_s\mathcal D_s\gtrsim r^2 E^3\). This proves (5) with actual soft observations and requires no estimate for the soft fit observation cost. [R242 boundary and paired damping](gpt-soft-damping-all-amplitudes-242.md#paired-damping-and-a-width-averaged-sufficient-test) · [R233 width speed](gpt-positive-floor-root-drift-233.md#the-weighted-log-and-the-width-difference-estimate)

## Conditional first credited tail

For a chosen floor schedule \(0<\tau\le T^{-8}\), suppose that the following two estimates hold along every eligible-prime subsequence with \(E_*\gtrsim\sqrt T\):
\[
 \|\Theta\|_{L^2(I)}=o(r_*^2 E_*^2),
 \qquad \int_I H^\tau\,dt\le o(r_*^2 E_*^3).                     \tag{6}
\]
In the second condition, a prime-uniform upper bound \(\int_I H^\tau\,dt\le o(T^{-1/2})\) suffices. The first condition is `cand:stationary-mixed-root-relative-overlap`, and its scale is \(o(T^{-1})\) when \(E_*\asymp\sqrt T\). For the sufficiency argument the first condition can also be replaced by the pair \(\|\Theta\|_{L^1(I)}=o(r_*^2 E_*^2)\) and \(\|(\Theta)_+\|_{L^2(I)}=o(r_*^2 E_*^2)\). This follows from (4) and the positive coefficient of \(\Theta\) in R244 (3).

Indeed (1) and the floor bound show \(\|D\|_{L^2(I)}=o(r_* E_*^2)\) under the first condition in (6). The uniform harmonic error \(O(T^{-3/2})\) in (1) is negligible because \(r_*E_*^2\gtrsim1\). Also \(\|D\|_{L^2(I)}/E_*=o(1)\), since \(r_*E_*=O(1)\). Thus \(|D|\le c_0E\) on a subset whose measure tends to \(|I|\). Using \(E(t)\asymp E_*\), Cauchy–Schwarz, and (4), the linear and quadratic errors integrate to \(o(r_*^2E_*^3)\). The remaining harmonic terms in (4) are \(O(T^{-3})\) uniformly, which is \(o(r_*^2 E_*^3)\) since \(r_*^2 E_*^3\gtrsim T^{-1/2}\). By (5) the nonnegative damping and imbalance terms give an integrated lower bound \(\int_I H^\tau\,dt\gtrsim r_*^2 E_*^3\). This contradicts the second condition of (6). Under the alternative pair of overlap norms the same calculation uses \(\|D\|_{L^1}\), \(\|D_+\|_{L^2}\), and the \(L^1\) bound to estimate the exceptional set.

Therefore (6) implies \(E(t_*,\tau)=o(\sqrt T)\). At the same endpoint the R233 comparison gives \(\|w^\tau-w^0\|\lesssim\sqrt{\tau/r_*}\), hence \(E(t_*,0)=o(\sqrt T)\). R227 and the original R220 D2 then give, for every fixed \(\eta>0\), the actual credited unscaled squared tail \(o(n^{7/6})\) with \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), and original orbit floor \(1/T\).

This implication uses analytic inequalities. The genuine mixed-root estimate and the upper bound for the actual soft proxy remain separate open obligations. If the latter is sought through the polynomial-floor boundary-minus-cost formula alone, the R244 signed motion must also be controlled. No ordered nonzero-frequency Jacobi pairing has begun. [R233 same-width comparison](gpt-positive-floor-root-drift-233.md#cross-pairings-at-arbitrary-widths-and-floors) · [R227 first-tail transfer](gpt-damped-trial-audit-227.md#transfer-to-the-original-first-credited-tail) · [R244 native residual](gpt-native-soft-residual-244.md)
