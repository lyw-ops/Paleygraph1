# R255 · Blockwise credit absorption on the actual warm adjoint

Investigator report for `cand:delayed-window-negative-tail`. The R254 coordinator hash, the frozen R255 calculation and the nine listed research-source hashes agree with the assignment. The checked export matches its saved mission byte for byte.

## Receiver and time interval

Use counting norms on the character group of the nonzero squares of a prime field of order \(p\equiv1\pmod4\). Put \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(I=[a+1,b-1]\cap\mathbb Z\). In particular \(|I|=d-1\). Both trajectories start from zero. Write \(K=\mathcal U^*c\mathcal U\), \(c(x)=\chi_p(1-x)\) on the squares, \(P=I_n-\mathbf1\mathbf1^*/n=K^2\), and \(k=Ke_0\). The mark has weight one. The bulk has warm weight \(w=1/(nT)\) and cold weight zero. Each forward row is \(z'=(z+K\phi)/2\), \(\phi=\sqrt{z^2+4w_i}\) coordinatewise. A superscript zero denotes the cold orbit. All activations \(A_{\sigma,t}=(\phi_t+\sigma z_t)/2\) below are warm and unscaled.

For every fixed \(\eta>0\) take the actual bulk hinge
\[
 g_i=(-z_b^0(i)-|z_a^0(i)|-\textstyle\sum_I A_{+,t}(i)-\eta d/\sqrt n)_+,\qquad g_0=0.
\]
Write \(H=\|g\|,\ v=g/H\) or zero when \(H=0\), \(S=\mathrm{supp}\,v,\ F_o=S^c\setminus\{0\}\). The R220 §E same-threshold endpoint comparison gives the scaled undivided squared hinge \(nH^2\) and the target \(H=o(T^{1/4})\). The divided spectrum error in counting norm is \(O(n^{1/6}\log(2+T))=o(n^{1/4})\), the original spectral mark is eventually harmless and \(d^2\sqrt n\sim16n^{7/6}\). These facts preserve the equivalence to the original squared tail \(o(\sqrt n)\).

## Backward observation and marked rows

Write \(m_t=z_t/\phi_t,\ \epsilon_t=2\sqrt{w_i}/\phi_t\), and \(M_t=\operatorname{diag}m_t\). Propagate \(u_b=Pv\), \(h=Ku_{t+1}\), \(u_t=(u_{t+1}+PM_th)/2\), \(\Delta u=u_{t+1}-u_t\). Put \(r_t=\langle k,u_t\rangle\), \(s_t=u_t(0)\), \(\mu_t=n^{-1}\sum_i(M_th)_i\), and \(q_{\sigma,t}=A_{-\sigma,t}(0)\). The midpoint identity and \(m^2+\epsilon^2=1\) give
\[
 \|u_{t+1}\|^2-\|u_t\|^2=\|\Delta u\|^2+\tfrac12\|\epsilon_t h\|^2+n\mu_t^2/2 .
\]
It telescopes to at most one. Since \(Kh=u_{t+1}\), the two marked scalar rows are \(2r_t=r_{t+1}+\langle k,M_th\rangle\) and \(2s_t=s_{t+1}+m_t(0)r_{t+1}-\mu_t\). Expanding \(2A_\sigma/\phi=1+\sigma m\) and using the marked product \(A_+(0)A_-(0)=1\) gives, for either sign,
\[
 \epsilon_t(0)r_{t+1}=2\sigma q_{\sigma,t}\langle k,(A_{\sigma,t}/\phi_t)h\rangle
       +2q_{\sigma,t}\Delta(r-\sigma s)+\sigma q_{\sigma,t}\mu_t.       \tag{1}
\]
The full unspent signed comparison begins with
\[
 B=\langle z_a^0,u_{a+1}\rangle+\langle |z_a^0|,v\rangle,\quad
 C_v=\sum_{t\in I}\langle A_{+,t},v\rangle,\quad D=\eta d\|v\|_1/\sqrt n.
\]
The affine forward source is \(K(\sqrt w\,\epsilon_t)\). Its bulk sum against the adjoint costs at most \(\sqrt{2b/T}\). Nonexpansiveness bounds a step by \(\sqrt{\sum w_i}\), and the two-floor midpoint estimate gives \(\|z_t-z_t^0\|^2\le2t/T\). Telescoping through \(I\) thus gives \(H=-B-D-C_v-\sum_I\epsilon_t(0)r_{t+1}+O(1)\). This uses the signed start even on primes where its sign is unknown. Cold energy gives \(\|z_b^0\|^2\le2b\), hence \(|S|\le2bn/(\eta d)^2\) and the total nonnegative debit \(\langle|z_a^0|,v\rangle+C_v+D\le\sqrt{2b}\) by the exact hinge identity.

### Choosing boundaries before choosing signs

Set \(G=\log(2+T)\). The R254 forward estimates for each of the two mark factors are
\[
 \max q_{\sigma,t}\ll G,\quad \sum_{t<b}q_{\sigma,t}^2\ll b,\quad
 \sum_{t=1}^{b-1}|q_{\sigma,t}-q_{\sigma,t-1}|^2/\epsilon_{t-1}(0)^2\ll G^4 .
\]
For the last inequality, midpoint comparison of successive forward trajectories bounds the sum of the marked lag deficits \((\Delta z(0))^2-(\Delta\phi(0))^2\) by \(2\|z_1\|^2\). The secant formula for \(\sqrt{x^2+4}\) bounds each deficit below by \(16(\Delta z(0))^2/(\phi_t(0)+\phi_{t-1}(0))^2\). Use \(\phi_t(0)\ll G\), \(1/\epsilon_{t-1}(0)\ll G\) and the Lipschitz bound on \(A_\sigma\). The pointwise marked bound uses the prime column estimate \(\|k\|_\infty\le\sqrt p/n\), the geometric marked forward row and R254's logarithmic bound on \(\|\phi_t\|_1/(2\sqrt n)\). Jensen in the same geometric row and the prefix mean-square energy bound give the time-square estimate.

The observation loss controls \(\sum_t\epsilon_{t-1}(0)^2r_t^2\le2\). The marked backward row expresses \(s_t=m_{t-1}(0)r_t-\mu_{t-1}+2\Delta s_{t-1}\), so the corresponding weighted sum of \(s_t^2\) is bounded as well. For \(a+2\le t\le b-1\) put \(e_t=\epsilon_{t-1}(0)^2(r_t^2+s_t^2)\). Of the \(L\) residue classes, a minimizer has total \(e_t\ll1/L\). Cut before its times, leaving both end pieces when nonempty. For \(1\le L\le|I|\) there are \(O(T/L)\) cuts. Empty observation sets cause no difficulty.

Let signs \(\sigma_J\) and extra multipliers \(\lambda_J\in[-1,1]\) be constant on blocks, both freely chosen after the partition. Abel summation on the whole interval for \(r,s\) uses coefficients \(2\lambda_J q_{\sigma,t}\) and \(-2\lambda_J\sigma_J q_{\sigma,t}\). Away from cuts the sum of squared differences divided by \(\epsilon_{t-1}(0)^2\) is \(O(G^4)\) by adding the two lag estimates. At cuts the quotient of the absolute difference by \(\epsilon_{t-1}(0)\) is \(O(G^2)\) pointwise. Cauchy–Schwarz gives \(O(G^2)\) off cuts and \(O(G^2\sqrt{T/L}\sqrt{1/L})\) at cuts. The outer endpoints cost \(O(G)\). Summing the mean costs \(O(b/\sqrt n)\); on the mark the signed summand itself is \(\sigma k_0\epsilon_t(0)r_{t+1}\), costing \(O(|k_0|\sqrt b)\). Both are bounded. In particular the **sum of absolute block errors** between each chosen full bulk marked representation and the common root-source blocks is
\[
 E_L=O\big(G^2(1+\sqrt T/L)\big).                                  \tag{2}
\]
Choose the extra multiplier to be the error sign of each block. The same Abel calculation also applies to \(\sum\lambda_J q_{\sigma,t}\Delta r_t\) alone. With \(L=\lceil T^{1/3}\rceil\), (2) is subcritical. No block choice changes either trajectory.

## Charging the inside and measuring the loss of the cutoff

Set \(D_I=\eta |I|\|v\|_1/\sqrt n\). For \(i\in S\) and a nonempty block define
\[
 b_{Ji}=\tfrac12 v_i(\textstyle\sum_{t\in J} A_{+,t}(i)+\eta |J|/\sqrt n),\quad
 \ell_{Ji}=\sum_{t\in J}(\epsilon_t(i)h(i))^2,\qquad
 Q_{\sigma Ji}=\frac{k_i^2}{w_i}\sum_{t\in J}q_{\sigma,t}^2 A_{\sigma,t}(i)^2.
\]
Thus \(b_{Ji}>0\). No ratio is formed off \(S\). Define \(Z_{\sigma Ji}=2\sigma k_i\sum_{t\in J} q_{\sigma,t}(A_{\sigma,t}(i)/\phi_t(i))h(i)\) everywhere. Factoring out \(\epsilon_t(i)h(i)\) leaves \(\sigma k_i q_{\sigma,t}A_{\sigma,t}(i)/\sqrt{w_i}\). Hence \(|Z|\le\sqrt{Q\ell}\). Completing the square gives \(b_{Ji}+Z\ge-R_{\sigma Ji}\ell_{Ji}\) with \(R=Q/(4b_{Ji})\), since \(b-\sqrt{Q\ell}+Q\ell/(4b)\ge0\). Use \(M=T^{1/5}\). Denote the covered coordinates \(R\le M\) by \(N_{\sigma J}\) and the remaining inside by \(A_{\sigma J}^{\rm hi}=S\setminus N_{\sigma J}\). For every choice of signs the common budget satisfies \(\sum_{J,i}\ell_{Ji}\le2\). In particular even the tighter covered debit \(\sum_{J,i\in N}R\ell\) costs at most \(2M\).

The retained quantity in the mission is
\[
 F_{\sigma J}=\sum_{F_o} Z_{\sigma Ji}
             +\sum_{A^{\rm hi}_{\sigma J}}(Z_{\sigma Ji}+b_{Ji}).
\]
Write \(W=B+D-D_I/2+C_v/2\). Indeed \(\sum_{Ji}b_{Ji}=(D_I+C_v)/2\); the one missing time contributes \(D-D_I=\eta\|v\|_1/\sqrt n\), and the endpoint \(b\) receives no extra positive activation. Dropping only the covered charge and summand gives
\[
 H\le -W-\sum_J\max_\sigma F_{\sigma J}+O(E_L+M+1).               \tag{3}
\]
In big-O expressions \(E_L\) denotes the positive error scale from (2). The signed inequality \(W+\sum_J\max F_{\sigma J}\ge-o(T^{1/4})\) suffices.

There is an explicit converse **with an additional charge condition**. Put
\[
 U_{\sigma J}=\sum_{i\in N_{\sigma J}}b_{Ji},\qquad
 U_* = \sum_J\min_\sigma U_{\sigma J}.
\]
For any schedule \(s\) write \(U_s=\sum_J U_{s(J),J}\), \(F_s=\sum_J F_{s(J),J}\). On the covered coordinates Cauchy–Schwarz *a second time* gives
\[
 \left|\sum_{J,i\in N_{s(J),J}} Z_{s(J),Ji}\right|
 \le 2\sum_{J,i\in N}\sqrt{M b_{Ji}\ell_{Ji}}\le 2\sqrt{2M U_s}.
\]
Before deletion (1)–(2) represent the same full bulk source for every schedule. Consequently
\[
 -W-F_s= H+U_s+O(E_L+1)+e_s,\qquad |e_s|\le2\sqrt{2M U_s}.       \tag{4}
\]
This quantifies why a favorable exterior does not price the combined expression. For any collection of allowed schedules, let \(U_0\) be its minimum discarded charge. The minimum of the left side of (4) lies at
\[
 H+U_0+O\!\left(E_L+1+\sqrt{M U_0}+M\right).                    \tag{5}
\]
For the upper bound evaluate at a charge minimizer. For the lower bound write \(U_s=U_0+x\) and use \(\sqrt{U_s}\le\sqrt{U_0}+\sqrt x\) and \(x-2\sqrt{2Mx}\ge-2M\). The same result holds for the envelope subtracting \(R\ell\) on the covered sites, by the common \(2M\) bound. With the stated \(L,M\), \(H,U_0\ge0\) and Young's inequality in (5), the lower-bound test for that envelope holds **if and only if**
\[
                     H=o(T^{1/4})\quad\text{and}\quad U_0=o(T^{1/4}).   \tag{6}
\]
This is a threshold-by-threshold assertion. The exact fully charged signed criterion only requires the first term. For adaptive signs \(U_0=U_*\). For the best constant sign \(U_0=\min_\sigma\sum_J U_{\sigma J}\), and for a prescribed sign it is its own sum. The excess of the constant-sign minimum over the adaptive minimum equals
\[
 \tfrac12\big(\sum_J |U_{+J}-U_{-J}|-|\sum_J(U_{+J}-U_{-J})|\big).   \tag{7}
\]
The full representations agree to subcritical error even after switching. At the decision scale (6)–(7) specify exactly when switching changes the *sufficient test*. The forward low-charge comparison alone can measure this difference once the actual hinge and partition are fixed. If a single sign also means doing the cutoff just once on \(I\), use \(R_{\sigma,I,i}=\sum_J b_{Ji}R_{\sigma Ji}/\sum_J b_{Ji}\). Formula (6) then uses the charge below this *averaged* ratio. Regrouping times before thresholding can reclassify a coordinate; equality to either charge on the short-block partition would need its own estimate.

## Sector replacement and a prime estimate on the charged retained terms

Let \(P_\sigma=(P+\sigma K)/2\), \(V_{\sigma J}=\sum_{t\in J}q_{\sigma,t}u_{t+1}\). Direct substitution of the backward row gives the vector identity
\[
 \sigma(A_{\sigma,t}/\phi_t)h=P_\sigma u_{t+1}-\Delta u+\mu_t\mathbf1/2 .
\]
Write \(k_F=1_F k\). The exterior replacement is \(\sum_{F_o} Z=2\langle k_{F_o},P_\sigma V_{\sigma J}\rangle+e_{\sigma J}\). For arbitrary selected signs \(\sum_J|e_{\sigma J}|\ll_\eta E_L+1\). In detail, on \(k\) the mean vanishes and the increment is \(\sum q\Delta r\), bounded in blockwise absolute sum by (2). Subtract \(k_S\) and \(k_0 e_0\). For **any** block-dependent subset \(A\subseteq S\), \(\|k_A\|\ll_\eta T^{-1/2}\) by the support and column bounds. The summed absolute increment cost is at most \(2\sup_A\|k_A\|(\sum q^2)^{1/2}(\sum\|\Delta u\|^2)^{1/2}\ll_\eta1\); here mixed \(q^2\) are bounded by the sum for both signs. With \(|\mu_t|\le n^{-1/2}\), the mean costs \(O_\eta(b|S|/n)=O_\eta(1)\). The singleton mark obeys the same bounds using \(|k_0|\ll n^{-1/2}\). This controls the summed absolute errors with signs and masks chosen from the actual data.

For the exterior alone, in physical square positions the resulting signed expression is
\[
 \frac{2}{\sqrt n}\Re\sum_{x:\,c(x)=\sigma}
 [\sigma-k_0-\sqrt n\,\overline{\mathcal U(k_S)(x)}]\,
 (\mathcal U V_{\sigma J})(x).                                      \tag{8}
\]
Here \(\mathcal U k=c/\sqrt n\), \(\mathcal U e_0=1/\sqrt n\). The correction and all high-ratio terms are essential. The same subset estimate permits projecting the *high inside signed term* at total absolute cost \(O_\eta(1)\). Algebraically this adds \(+\sqrt n\,\overline{\mathcal U(k_{A^{\rm hi}})(x)}\) inside the bracket in (8). The threshold and occupation for those sites remain in the retained amount.

One can remove an additive Fourier contribution from the **joint charged expression** on primes. Here is a version allowing mode selection by the actual charge correlation on *each* time block. Put \(E=F_o\cup A^{\rm hi}_{\sigma J}\) and, on square positions, set
\[
 f_{\sigma J}=\tfrac{2}{\sqrt n}\Re\,\mathcal U(1_E P_\sigma V_{\sigma J}).
\]
Extend it by zero to \(\mathbb F_p\). The sector and the receiver mask are in this order. The signed projected bulk pairing in (8) with its high inside added equals \(\sum_{\mathbb F_p} c f_{\sigma J}\), extending \(c=\chi_p(1-x)\) to the field. For any schedule, \(\sum_J\|f_{\sigma J}\|_2\ll T/\sqrt n\) by projection, unitarity and the two time-square bounds. This form includes the \(k_S\) subtraction through \(1_E=1-1_{\{0\}}-1_S+1_{A^{\rm hi}}\).

To incorporate the actual charge, set \(m_i^J=(1+1_{A^{\rm hi}}(i))v_i/2\). On the squares form the nonnegative density
\[
 P_J^{\rm ch}(x)=\sum_{t\in J}|\mathcal U\sqrt{m^J A_{+,t}}(x)|^2+
            |\mathcal U\sqrt{m^J\eta |J|/\sqrt n}(x)|^2 ,
\]
also extended by zero. The square roots are coordinatewise. Parseval gives its mass \(\sum_{i\in S} b_{Ji}+\sum_{i\in A^{\rm hi}}b_{Ji}\). This includes the reserved halves and exactly the high-ratio part of the other halves. The sum of these masses is at most \(C_v+D_I\le\sqrt{2b}\) for *every* schedule. The start and the last threshold unit stay outside. For \(g_J=f_{\sigma J}+cP_J^{\rm ch}\), the contribution for this schedule to the signed lower bound, including all residual charges, is
\[
 W+F_s=B+(D-D_I)+\sum_J\left[P_J^{\rm ch}(1)+\langle c,g_J\rangle\right]+O_\eta(E_L+1).  \tag{9}
\]
In particular the charge at the zero of \(c\) is retained.

Use the unitary additive Fourier transform on \(\mathbb F_p\). Its coefficient \(\widehat c(0)=0\) and \(|\widehat c(j)|=1\) at every \(j\ne0\). Indeed the complete shifted correlation is \(p-1\) at zero and \(-1\) otherwise by the ratio substitution for the quadratic character. Taking its additive transform gives the squared unnormalized Fourier magnitudes \(0,p\). For any \(N\) selected modes *per block* (possibly different for each sign, charge and time block), the total absolute deleted pairing is at most
\[
 \begin{split}
 \sum_J\sum_{j\ \rm selected}|\widehat c(j)\,\widehat g_J(j)|
 &\le \sqrt N\sum_J\|f_{\sigma J}\|_2+
       \frac{N}{\sqrt p}\sum_J\|P_J^{\rm ch}\|_1\\
 &\ll \sqrt N\,T/\sqrt n+N\sqrt{T/p}.                         \tag{10}
 \end{split}
\]
The second term uses the actual total occupation and threshold on this hinge, regardless of correlation with the symbol. For \(N=\lfloor T^{5/4}/\log(2+T)\rfloor\) this is \(O(T^{1/8}/\sqrt{\log(2+T)}+T^{1/4}/\log(2+T))\). One may take the largest products of the **combined** charged array, pairing conjugate modes if a real remainder is desired. There is no multiplier equal to the number of time blocks. Equations (8)–(10) remove a subcritical contribution from the actual signed comparison. They do not control the sign of the remaining modes. In particular the required prime lower bound is still on \(B+(D-D_I)\) plus the sum of the identity charges and the signed *remaining* pairs \(\Re(\overline{\widehat c(j)}\widehat g_J(j))\), optimized over block signs. Independent sign or phase choices for these pairs would change the question.

A stronger *signed* deletion chooses a translate using the joint test's actual charge. Take any additive-frequency pattern \(\Lambda_J\) of size \(N\) for this block and sign. For a shift \(h\) let \(c_h\) be the inverse transform of \(1_{h+\Lambda_J}\widehat c\). The prime Gauss formula is \(\widehat c(j)=\alpha\chi_p(j)e_p(-j)\), \(|\alpha|=1\), where \(e_p(y)=\exp(2\pi i y/p)\). It follows by scaling the variable of the complete character transform and translating its argument. Expanding the square and using the same complete correlation for the *frequency* shifts gives the pointwise identity
\[
 \frac1p\sum_h |c_h(x)|^2=\frac Np-\frac1{p^2}
       \left|\sum_{j\in\Lambda_J}e_p(j(x-1))\right|^2\le N/p.
\]
Choose the shift minimizing \(\sum_x P_J^{\rm ch}(x)|c_h(x)|^2\). It is legitimate to use different shifts for each actual sector and charge mask. On each block the charge pairing lost with these modes costs at most \(\sqrt{N/p}\sum_xP_J^{\rm ch}(x)\), by weighted Cauchy–Schwarz. The actual projected row costs at most \(\sqrt N\|f_{\sigma J}\|_2\). Consequently, for \(N=\lfloor\sqrt p/\log(2+p)\rfloor\) (or zero if empty), the sum of the **absolute blockwise signed deletions** is
\[
 O\big(\sqrt N\,T/\sqrt n+\sqrt{N/p}\sqrt T\big)
       =O(T^{1/4}/\sqrt{\log(2+p)}).
\]
This prices a longer translated frequency pattern through its measured overlap with the high-ratio and unspent charge. The choice loses freedom to specify its translate. Cancellation within its frequency sum is allowed, and the physical identity charge is still in (9). This and (10) are alternative deletions; either leaves the complementary signed pairs in (9). Neither requires a distributional assumption on the adjoint.

## What the adaptive test does in the coherent Walsh control

In this paragraph alone take the R218 five-cell reflection, \(n=2m^2\), \(m=2^k\to\infty\), with both original floors, window and backward products for that operator. Fix \(0<\eta<\gamma=\sqrt2-1\). R254 gives, eventually, \(S=A_0\setminus\{0\}\), \(v_i=(m-1)^{-1/2}\) there, \(k_i=-(1-m/n)/m\), \(q_{\pm,t}=1+o(1)\), \(z_t(i)\le-ct/m\) on \(I\), and \(A_{+,t}(i)\le1/\sqrt{nT}\). Thus uniformly over all nonempty blocks and all these coordinates,
\[
 b_{Ji}\asymp_\eta |J|m^{-3/2},\quad
 Q_{+Ji}\ll |J|/m^2,\qquad Q_{-Ji}\gg |J|T a^2/m^2 .
\]
For the last inequality use \(A_-\ge-z_t(i)\), \(w=1/(2m^2T)\) and \(t>a\). Hence \(R_+\ll_\eta m^{-1/2}<M\) and \(R_-\gg_\eta T a^2/\sqrt m>M\) eventually, since \(T\asymp m^{2/3}\). Every plus site is covered; every minus site is retained. The best constant sign and the adaptive rule both have \(U_0=0\); the prescribed plus rule discards \((C_v+D_I)/2\).

For minus, (4) has zero covered error. For any schedule, \(U_s-2\sqrt{2M U_s}\ge-2M\), so the adaptive optimum differs from fixed minus by at most \(O(E_L+M+1)\). The R254 genuine receiver has \(H=(\gamma-\eta+o(1))d/\sqrt{2m}\), \(D=(\eta+o(1))d/\sqrt{2m}\), \(C_v=o(T^{1/4})\), \(B=O(1)\). Consequently the *signed* \((W+\sum_J\max F_{\sigma J})/T^{1/4}\) tends to \(-4\,2^{-1/4}(\gamma-\eta)\), also for the tighter variant. The plus-only signed bound has the further negative loss \(D_I/2+o(T^{1/4})\) in unnormalized units by (4). Thus the obstruction persists even for the optimized **joint** exterior, actual retained high inside, remaining charge and signed prefix. It excludes an operator-uniform proof based on the reflection, column, lag and dissipation bounds shared by this control. The operator has a planted negative axis and lacks the prime affine Legendre symbol used in (8)–(10). Its limiting deficit gives no prime counterexample.

## Finite evidence and replay

The checker starts the actual two prime trajectories from zero, computes the hinge and then fixes the residue by backward observations. Ties use the smallest offset. It checks both scalar identities, loss, the exact finite hinge telescope including its endpoint and bulk corrections, the two physical sectors including the mask correction, and the coordinate bound. It tests alternating, retained-maximizing, tight-maximizing and least-discarded-charge schedules. The optional additive replay verifies Parseval with the block's actual charge density, the largest-product bound, and a charge-weighted translate of an interval satisfying the mean-square threshold. The computations below use double precision.

At \(\eta=.005\) the following amounts are divided by \(T^{1/4}\). Columns \(F^{\rm tight}_\pm\) sum the retained expression **minus** \(R\ell\) on covered sites at a fixed sign, before adding \(W\). The column \(W+\max F\) includes the signed prefix and reserved charges, and uses the ordinary blockwise maximum in (3). Its finite difference from \(-H\) includes the displayed analytical error terms.

| Prime | \(H\) | \(F^{\rm tight}_+\) | \(F^{\rm tight}_-\) | \(W+\max F\) | \(U_*\) | Blocks choosing tight minus / total |
|---:|---:|---:|---:|---:|---:|---:|
| 53 | .4867402 | −.7377806 | −.2248446 | .2263671 | 0 | 5/5 |
| 373 | .1769097 | −.3040854 | −.1876868 | .1730709 | 0 | 9/11 |
| 997 | .2344845 | −.3930432 | −.2517251 | .0782126 | 0 | 15/15 |
| 9413 | .0788243 | −.2248974 | −.1637961 | .0972661 | .0013016 | 21/21 |
| 65537 | .0352246 | −.1321536 | −.0978156 | .0464356 | .0001709 | 31/31 |
| 100049 | .0259719 | −.1070272 | −.0774014 | .0459772 | .0001173 | 36/36 |

The numerical sign label in the frozen calculation is reversed under its displayed definitions. Its tight maxima of approximately \(-.2517\) and \(-.0978\) reproduce, with \(q_-=A_+(0)\) multiplying the **negative** signed \(A_-/\phi\) row. All five nonzero examples listed in that calculation select minus on every block. At the additional prime 373 both signs occur, and the ordinary adaptive maximum exceeds the best fixed-sign total by \(.0024075 T^{1/4}\) there. The tighter maximum is \(-.1853403 T^{1/4}\). The observation was found by testing small primes and is individually replayable. None of these finite switches establishes a difference in asymptotic scope. The zero receivers at \(p=5,\eta=.005\) and \(p=9413,65537,\eta=.1\) exercise the empty-support case.

Run from the repository root. The first pair of commands checks the assignment bytes and compares its saved export. The next commands replay the finite diagnostics. The last one replays the inherited five-cell inputs used in the Walsh argument, including full-matrix checks at \(m=4,8\).

~~~sh
python3 -B scripts/round_review.py check --current
python3 -B scripts/round_review.py mission --call blockwise-credit-absorption | cmp - coordination/missions/round-255/blockwise-credit-absorption.md
shasum -a 256 coordination/drafts/round-255-blockwise-credit-absorption.md coordination/round-254.json
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
.venv/bin/python -B research/paley-255-blockwise-credit-absorption-check.py --primes 5 53 373 997 9413 --fourier
.venv/bin/python -B research/paley-255-blockwise-credit-absorption-check.py --primes 65537 100049
.venv/bin/python -B research/paley-255-blockwise-credit-absorption-check.py --primes 9413 65537 --eta .1
.venv/bin/python -B research/paley-254-positive-floor-adjoint-credit-check.py --primes 9413 65537 --walsh 4 8 64 1024 16384 262144 --eta .1
~~~

R255 checker SHA-256 is `2433b4c14e9c9cf92e6a7dd2ebe738682ebe08a8d8617f128c9be1f96af08e34`. Source scope follows [R220 §E](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate), the [R218 prime transform](gpt-delayed-window-tail-prime-input-218.md), [R253 genuine debit](gpt-credited-terminal-adjoint-253.md), [R254 warm rows](gpt-positive-floor-adjoint-credit-254.md), the [R254 audit](gpt-independent-audit-254.md) and the [five-cell definition](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md).

## Verdict

The coordinate payment, observation-selected boundaries and summed absolute sector errors hold with the stated floors, time indices and every fixed threshold. The adaptive retained lower bound is equivalent to D2 **plus** a subcritical minimum discarded charge \(U_*\). Equation (7) measures the extra cost of a constant sign on the same blocks. Prime arithmetic removes the selected contributions in (10) or its charge-weighted translated variant; a lower bound for the remaining signed pairs with the actual prefix and charges is open. The optimized joint bound fails at critical scale in the coherent Walsh orbit. Its prime asymptotic and the original prime hinge remain unresolved. Keep the R250 actual two-sided stationary window and its R252 equivalent fixed-bias test as sufficient backups. The ordinary Lovász theta limit remains open. This is a sole-investigator assessment.
