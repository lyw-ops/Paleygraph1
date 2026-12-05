# A chronological residual certificate for cumulative exterior occupation

Use the genuine zero-start cold and warm midpoint trajectories with unit mark and the original receiver \(S\). On the warm orbit let \(F_i\) be its actual floor, with \(F_0=1\) and \(F_i=1/(nT)\) elsewhere. Take \(I=[l,r)\) with true warm anchor \(y_l\), length \(h=r-l\). The first-gate application uses \(l=a_0+1,\ r=b\) and retains the original price, receiver and mark. This draft adds a relation across the actual clocks to the cumulative occupation comparison. It awaits independent review. [Previous endpoint-moment obstruction](round-296-priced-exterior-endpoint-moment-obstruction.md) · [Original price](../../research/gpt-independent-audit-295.md#return-to-r287-7)

## Eliminate the states from the positive activation recurrence

Use the genuine \(P=Q_+^0,\ Q=Q_-^0,\ J=J_0\), so \(P+Q+J=I\), \(K=P-Q\). The warm factors \(c_s=C_s^y\), \(a_s=A_s^y\) satisfy \(c_s-a_s=y_s\) and \(c_s(i)a_s(i)=F_i\). Their genuine midpoint step has
\[
 P y_{s+1}=P c_s,\qquad Q y_{s+1}=Q y_s-Q c_s .
\]
For a time array \(z\) on \(I\), define
\[
 (\mathcal Lz)_s=z_s-\mathbf1_{s>l}Pz_{s-1}+Q\sum_{l\le j<s}z_j,
 \qquad b_s=Qy_l+\mathbf1_{s=l}Py_l.
\]
The exact eliminated equation is \((\mathcal L c)_s-a_s=b_s\). Conversely, nonnegative factors with the given products that solve this equation reproduce the physical orbit from \(y_l\), by substituting the two sector recurrences. In particular the exterior field has more constraints than positivity, cumulative contact, and endpoint norms alone.

The symmetric part \(S_{\rm time}=(\mathcal L+\mathcal L^*)/2\) is positive definite. For an array \(e\) use the quadratic form
\[
\begin{aligned}
 \mathcal E(e)=\langle e,\mathcal L e\rangle
   ={}&\sum_s\|Je_s\|^2
       +\tfrac12\sum_s\|Qe_s\|^2+\tfrac12\Big\|Q\sum_s e_s\Big\|^2\\
     &+\tfrac12\Big(\|Pe_l\|^2+\|Pe_{r-1}\|^2+
                 \sum_{s=l}^{r-2}\|P(e_{s+1}-e_s)\|^2\Big).
\end{aligned}                                                           \tag{1}
\]
The \(Q\) terms come from summing the strictly triangular product, and the \(P\) terms from the ordinary adjacent difference with zero exterior values at the two ends of the time interval. This identity singles out the cumulative negative component with a fixed coefficient, even for a long time window.

## Compare with any nonnegative candidate pair

Let \(c_s^\star,a_s^\star\ge0\) be real arrays with products \(F^\star_{si}=c_s^\star(i)a_s^\star(i)\). They may have zeros and need not satisfy the true floor. Put \(e=c^\star-c\), \(\mathfrak r=\mathcal Lc^\star-a^\star-b\), and
\[
 \mathcal D_F=\sum_{s,i}(\sqrt{F^\star_{si}}-\sqrt{F_i})^2,\qquad
 \mathcal B_{\rm mix}
 =\sum_{s,i}\left(a_s^\star(i)c_s(i)+a_s(i)c_s^\star(i)
                            -2\sqrt{F^\star_{si}F_i}\right).
\]
The contact \(\mathcal B_{\rm mix}\) is nonnegative by AM–GM. Multiplying the eliminated comparison by \(e\) gives the exact identity
\[
 \boxed{\quad \mathcal E(e)+\mathcal B_{\rm mix}
                    =\langle e,\mathfrak r\rangle+\mathcal D_F .\quad}    \tag{2}
\]
Indeed the product expansion of \((c^\star-c)(a^\star-a)\) equals the two floor products minus the two cross products. On original receiver visits where \(c_s^\star(i)=0\), the contact is \(a_s^\star(i)c_s(i)\), which dominates \(a_s^\star(i)\) times the actual admitted positive warm debit. These known contacts can be deducted in (2) while keeping their original price in the full score.

Let \(U=\langle\mathfrak r,S_{\rm time}^{-1}\mathfrak r\rangle^{1/2}\), and let \(L_0\le\mathcal B_{\rm mix}\) be any certified lower charge. If \(L_0=0\), Cauchy–Schwarz in (2) gives
\[
 \sqrt{\mathcal E(e)}\le\frac{U+\sqrt{U^2+4\mathcal D_F}}2,\qquad
 \left|\left\langle w,\sum_s e_s\right\rangle\right|
       \le\frac{\|w\|}{\sqrt2}\big(U+\sqrt{U^2+4\mathcal D_F}\big)
       \quad(w\in\operatorname{ran}Q).                                 \tag{3}
\]
With a positive certified charge use \(\mathcal D_F-L_0\) in the quadratic inequality \(\mathcal E\le U\sqrt{\mathcal E}+\mathcal D_F-L_0\). Its upper root is real by feasibility.

No physical-space inverse is required to compute \(U\). The time blocks of \(S_{\rm time}^{-1}\) are the identity on the constant sector, \(2(I_h-\mathbf1_h\mathbf1_h^*/(h+1))\) on the negative sector, and \(2\min(i,j)(h+1-\max(i,j))/(h+1)\) on the positive sector, with \(i,j\) numbered from one. The last matrix is the inverse tridiagonal Dirichlet form. Equivalently let \(B_0=0\), \(B_t=\sum_{j=1}^t(P\mathfrak r)_j\) for \(1\le t\le h\), and \(\bar B=(h+1)^{-1}\sum_{t=0}^h B_t\). The positive contribution to \(U^2\) is \(2\sum_{t=0}^h\|B_t-\bar B\|^2\), by the first differences of the Dirichlet solution. This reads the chronological residual in a single forward sum. A constant-in-time negative residual \(g\) has squared inverse energy \(2h\|g\|^2/(h+1)\), and a positive residual at the first time only has the same factor.

For the actual cold pair as candidate, \(\mathfrak r_s=Q(x_l-y_l)+\mathbf1_{s=l}P(x_l-y_l)\). Thus \(U^2=2h\|x_l-y_l\|^2/(h+1)\) and \(\mathcal D_F=h(n-1)/(nT)\). Both are bounded on the original interval. This recovers the bounded warm-to-cold projected error and keeps the nonnegative contact lower charge in (2). More generally the floor mismatch only uses products of the paired candidate, including zero products on any specified sites.

Completing the square in (2) preserves the sign of the mean residual:
\[
 \Big\|e-\tfrac12S_{\rm time}^{-1}\mathfrak r\Big\|_{S_{\rm time}}^2
                \le U^2/4+\mathcal D_F-L_0 .
\]
The inverse acts by \(2/(h+1)\) on the constant-in-time negative probe \(w\), so
\[
 \left|\left\langle w,\sum_s e_s\right\rangle
             -\frac{1}{h+1}\sum_s\langle w,\mathfrak r_s\rangle\right|
 \le \sqrt{\frac{2h}{h+1}}\,\|w\|\sqrt{U^2/4+\mathcal D_F-L_0}.           \tag{3a}
\]
This gives a one-sided correction to a candidate's price-adjusted score by keeping the signed center of the interval and using any certified warm receiver contact in \(L_0\).

## Apply the residual to the original signed comparison

Take \(w=Q I_Sv\), where \(v=g/\|g\|\) is the original receiver probe and \(I_S\) extends it by zero. The preceding priced identity can be read as
\[
 H+\theta\|v\|_1+\langle v,H^y|_S\rangle
          =\left\langle w,H^y\right\rangle+O_\eta(1).
\]
This uses the two true endpoint phases on the original receiver. If a candidate agrees with the true receiver occupation, (3) therefore supplies a comparison to its own signed cumulative readout with the original mark and receiver charges retained. More generally keep the explicit actual receiver debit on the left. A near-feasible candidate with \(U=o(N)\), \(\mathcal D_F=o(N^2)\), and a paid signed readout would suffice. A low residual alone does not supply its sign.

Conversely an array with the correct floor and the correct receiver and mark occupation that changes the priced readout by \(d\) must satisfy
\[
 U\ge |d|/(\sqrt2\|w\|),\qquad
 \langle e,\mathfrak r\rangle\ge d^2/(2\|w\|^2)
 \quad (w\ne0).                                                        \tag{4}
\]
Thus the endpoint-moment perturbations can be tested against a definite chronological requirement even though the original cost and several endpoint values still agree. To apply this to a cumulative perturbation, multiply \(c_s(i)\) by the same positive site multiplier on all clocks and set \(a^\star_s(i)=F_i/c^\star_s(i)\). This defines a candidate on the true warm floor, and (2) detects its internal violations. The first gate still needs a sign estimate for the actual orbit or for an independently paid candidate with a subcritical residual. [Priced receiver and exact endpoint restoration](round-296-priced-receiver-positive-sector-extension.md#all-receiver-rows-give-one-priced-vector-before-testing-against-v)

## Finite replay

The 1024-bit Arb replay verifies the eliminated chronological equation on the genuine warm paths at \(p=389\) and \(2069\), then checks (1)–(3a) with the actual cold pair as candidate and the original gated receiver contact deducted in (3a). At \(p=2069\) the cold candidate changes the signed readout by about \(0.099286\), and its inverse residual norm is about \(0.168228\), given entirely by the physical anchor difference.

On the same \(p=2069\) trace, the synthetic candidate preserves the original exterior mass, low endpoint moments, negative-sector mark readout, global endpoint norm bound and reciprocal allowance from the preceding relaxation. It changes the price-adjusted readout by about \(-0.229632\), which gives a negative relaxed score. Once realized as a sitewise multiplier at the actual clocks with the true warm floor, its chronological inverse residual norm is about \(2.77905\) and the residual work is about \(0.187549\). The latter equals the sum of its quadratic trajectory error and mixed contact within the interval enclosures. This verifies a violation of the exact chronology by the particular extrapolated array, with no assertion about a growing-prime limit. [Replay script](round-296-chronological-occupation-residual-check.py)
