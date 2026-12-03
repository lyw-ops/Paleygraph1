# A common low-occupation sender for both Paley lag windows

Use the genuine R294 decision family, the original cold and warm zero starts, the original receiver \(v=g/H\) with \(H\ge\varepsilon N\), both original lag windows and the complete price \(P_M^*\). Write \(N=T^{1/4}\), \(G=\log(2+T)\), \(a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(q=\lfloor a_0/G\rfloor\), and \(U=A_b-A_{a_0}\). The mask \(a=\mathbf1_E m_0\) is the original R283 multiplication operator, with \(0\le a_i\le1\) and \(W_i\le M^3|U_i|\) on \(E\). First take qualifying primes at fixed sufficiently large \(M\), then take \(M\to\infty\). This draft awaits independent review. [Original sender and receiver](../../research/gpt-independent-audit-283.md) · [Original signed comparison](../../research/gpt-independent-audit-294.md)

## A pointwise maximum over both physical windows

Set \(L=\lfloor T^{3/20}\rfloor\). For both orbits write \(x^0=x\), \(x^1=y\), and \(C^r_t=(\phi^r(x^r_t)+x^r_t)/2\) for the positive factors. On an off-mark sender site put
\[
 B_i=\max_{\substack{r=0,1;\ j=a_0,b\\ L+1\le k\le q}} C^r_{j-k}(i),
\]
and set \(B=0\) off \(E\setminus\{0\}\). Then
\[
 \boxed{\ \|B\|\ll_M T^{1/10}.\ }                                      \tag{1}
\]
In particular the time and floor attaining the maximum can vary independently at every spatial site.

To prove (1), the actual endpoint occupation sums give \(\sum_{t=j-a_0}^{j-1}[x^r_t(i)]_+\le W_i\) for \(j=a_0,b\) and \(r=0,1\). In fact \(W\) includes the entire sum of both positive factors on each of these two intervals. For \(t=j-k\) with \(L+1\le k\le q\), both length-\(L\) lists immediately to its left and right lie in the same occupation interval for large \(T\). From each list choose a time whose positive part is at most \(W_i/L\). Their signed values are then at most \(W_i/L\). Interpolate linearly between these values. As in the scalar first-difference argument, the interpolation error at \(t\) is at most \((2L)^{3/2}\) times the square root of the sum, between the selected ends, of the squared second differences at site \(i\). This follows by subtracting the mean first difference and bounding each deviation by the total variation of the first differences on the interval. The interpolated signed value is at most \(W_i/L\). Adding \(1/\sqrt{nT}\) bounds the warm factor \(C^1_t\) off the mark, since it exceeds \([y_t]_+\) by at most that amount. The cold bulk factor is exactly \([x_t]_+\).

Use the same curvature envelope for all \(t,j,r\), taking the square root of the sum of the two orbits' squared second differences over all times from \(a_0-q-L\) to \(b-2\). For each orbit its squared counting norm is at most \(\|x^r_{a_0-q-L+1}-x^r_{a_0-q-L}\|^2\) by the true lag-one midpoint telescope. The physical speed for either floor gives \(O(T^{-1/4})\), since \(q+L=o(a_0)\). For the warm orbit the same speed proof uses its same-floor contraction and growth bound \(\|y_h\|^2\le2(1+1/T)h\). Consequently the right side after restriction to \(E\) and taking counting norms is
\[
 O\big(M^3\|U\|/L+L^{3/2}T^{-1/8}+T^{-1/2}\big)=O_M(T^{1/10}).
\]
[Original occupation mask and lag shifts](../../research/gpt-signed-priced-donor-pairs-283.md) · [Physical speed](../../research/gpt-independent-audit-276.md)

With \(\gamma=T^{-3/40}\) let \(E_0=\{i\in E\setminus\{0\}: B_i\le\gamma|U_i|\}\) and set \(a_{\rm keep}=a\mathbf1_{E_0}\) as a multiplication operator. By (1), \(\|a(U-\mathbf1_{E_0}U)\|\ll_M T^{7/40}\). The marked row is outside \(E\) eventually. The two positive factors are both one at the common zero start at the mark, so \(W(0)\ge2\), while membership in \(E\) at the mark would require \(W(0)\le M^3|U(0)|\le M^4/(4\sqrt T)\). Each site of \(E_0\) has both endpoint positive factors at most \(\gamma|U_i|\) on both floors at every retained lag. In particular for **independent** data-dependent choices of \(k_a(i),k_b(i)\) and floors \(r_a(i),r_b(i)\), with \(L+1\le k_a(i),k_b(i)\le q\), the masked difference of the two physical states differs from the corresponding difference of their negative factors by a row bounded in absolute value by \(B_i\). The sign convention is \(x_{a_0-k_a}^{r_a}-x_{b-k_b}^{r_b}=A_{b-k_b}^{r_b}-A_{a_0-k_a}^{r_a}+C_{a_0-k_a}^{r_a}-C_{b-k_b}^{r_b}\). Both nonnegative \(C\) values are at most \(B_i\). This conclusion is valid on all off-mark \(E\). It concerns the replacement of the positive factors in the same choice of states.

The short end \(1\le k\le L\) contains fraction \(O(L/q)\) of the original early mean and is disjoint from the original late mean eventually. Each unweighted masked lag source has norm \(O(N)\), so removing this end and renormalizing the early mean costs \(O(N L/q)\) in counting norm. The comparison below continues to use the original means in all coefficient definitions.

Equation (1) also pays a time-dependent deletion in the unnormalized forcing. At each sender site one may remove up to \(\lfloor L/G\rfloor\) samples with \(k>L\), selected independently across sites and either sign of \(U\). For each deleted sample take the difference of any two positive factors appearing in the definition of \(B_i\), with a real coefficient of modulus at most one. The entire removed cumulative row is bounded coordinatewise by \(\lfloor L/G\rfloor B_i\). Its counting norm and the norm of its image under \(K a\) are \(O_M(N/G)\). This permits deletions within the original long lag windows in the cumulative forcing. [Previous cumulative bounds for positive \(U\) or shortened windows](round-284-lag-window-full-forcing.md)

## Transfer the full signed test to the original nonnegative receiver

Keep the original \(f=\mathbb E_{k\in B_f}a(x_{a_0-k}-x_{b-k})\), \(t=\nu Kf\), \(Z=-KaU\), Schur field \(z\), original charges \(\pi\) on \(S\), and \(s_i=g_i+\pi_i\). Set \(e_M=M^{-1}+1/\log(2+M)\). The R283 estimates give \(\|Kf+Z\|=o_M(N)\), since \(f=aU+o_M(N)\), and
\[
 \limsup_{p\ {\rm qualifying}} N^{-1}(\|z-Z\|+\|z-s\|_{v,1})\ll_\eta e_M,
 \qquad \|w\|_{v,1}=\sum_S v_i|w_i|.
\]
For \(i\in S\), \(0\le v_i-\nu_i z_i\le v_i\min(1,|z_i-s_i|/s_i)\), including the rows with \(z_i\le0\). Since \(s_i\ge Hv_i\), squaring and summing gives \(\|v-\nu z\|^2\le\|z-s\|_{v,1}/H\). Also \(\|t+\nu z\|\le(\|Kf+Z\|+\|Z-z\|)/H\). Hence
\[
 \limsup_{p\ {\rm qualifying}}\|t+v\|\ll_{\eta,\varepsilon}\sqrt{e_M}.      \tag{2}
\]
This argument takes counting norms on all receiver rows, including the rows excluded from the original selector.

There is a sharper error when the paired field comes from the same physical sender. Write \(d_i=v_i-\nu_i z_i\). The original clipping gives \(|d_i z_i|\le v_i|z_i-s_i|\) on each receiver row. For \(0<z_i<s_i\) this is multiplication of the bound for \(d_i\) by \(z_i\le s_i\). For \(z_i\le0\) use \(|z_i|\le|z_i-s_i|\), and for \(z_i\ge s_i\) use \(d_i=0\). Since \(0\le d_i\le v_i\), replacing \(z_i\) by \(Z_i\) costs \(\|Z-z\|_{v,1}\). Thus
\[
 \sum_{i\in S}|(t_i+v_i)Z_i|
 \le \frac{\|Z\|\|Kf+z\|}{H}+\|z-s\|_{v,1}+\|Z-z\|_{v,1}.              \tag{2a}
\]
The prime limsup of the right side divided by \(N\) is \(O_{\eta,\varepsilon}(e_M)\). Taking the original late source \(h=\mathbb E_{k\in B_h}a(x_{a_0-k}-x_{b-k})\), \(\|Kh+Z\|=o_M(N)\) by its own lag bound. In particular the actual two-window product has a rowwise comparison at the same sharper rate:
\[
 \limsup_{p\ {\rm qualifying}}N^{-1}\sum_{i\in S}
       \big|t_i(Kh)_i-v_i\pi_i-Hv_i^2\big|\ll_{\eta,\varepsilon} e_M .   \tag{2b}
\]
Indeed \(t_i(Kh)_i-v_i s_i=t_i((Kh)_i+Z_i)-(t_i+v_i)Z_i+v_i(Z_i-s_i)\). Equation (2b) holds before choosing any receiver subset, and uses both lag windows and the original full row price. A general projected complementary field still uses the estimate in (2) or retains its full Fourier-bank correction separately.

Put \(u=x_b-x_{a_0}\), \(Q=Q_-^0\), \(Q_c=Q-P_\Lambda\), and use the original residual bank probe \(g_-\) and spatial correction \(e_J[\tau]\). From the signed endpoint transfer the full tested scalar is
\[
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-P_M^*-\langle g_-,u\rangle
    -\langle t,K a Q_c u\rangle+O_M(1+N/\sqrt G).
\]
Use \(Q_c(u+U)=Q_c(C_b-C_{a_0})\) and \(Q C_j=-Q(x_{j+1}-x_j)\), so its norm is \(O(1)\). Also \((I-Q)U\) is the positive-sector velocity difference plus a constant component \((\mu_b-\mu_{a_0})\mathbf1/\sqrt n\). The mean is \(O(T^{1/16}+1)\) in counting norm by the original endpoint energy and speed bound. Thus the complement can be replaced by \(-\langle v,K(a_{\rm keep} U-aP_\Lambda U)\rangle\) with prime-limsup normalized error \(O_{\eta,\varepsilon}(\sqrt{e_M})\), using (2) against the entire transported state of norm \(O(N)\) and (1) for the removed physical sender. The two-sided result is
\[
\boxed{\displaystyle
 S_\sharp[\tau]+D_{\rm sep}=e_J[\tau]-P_M^*-\langle g_-,u\rangle
    -\langle v,K(a_{\rm keep} U-aP_\Lambda U)\rangle+\mathcal E,
 \qquad \limsup_{p\ {\rm qualifying}}\frac{|\mathcal E|}{N}\ll_{\eta,\varepsilon}\sqrt{e_M}.}        \tag{3}
\]
The term \(aP_\Lambda U\) uses the full original multiplication mask. The residual bank still uses the original receiver leg, spatial sites and cuts. The complete price includes the same clipped prefix, signed deep rectangle and all three warm gates. [Endpoint comparison with the full price](round-295-joint-cold-lag-sign-gram.md) · [Actual endpoint bounds](round-295-joint-cold-endpoint-spectral-cut.md)

## A rowwise condition on the arithmetic subfamily

Take the relative-density-one ambient prime set from the earlier divisor count, on which there is **no** divisor \(e\mid n\) in \((\sqrt T/(d(n)G^4),\sqrt T]\). On this subfamily the residual bank is empty and the full Fourier bank satisfies \(\operatorname{rank}P_\Lambda\le d(n)\sqrt T/(d(n)G^4)\). Every normalized Fourier column has absolute value \(1/\sqrt n\). The sender count \(|E|\ll_M T^{5/2}\) gives \(\|aP_\Lambda\|\le\sqrt{|E|\operatorname{rank}P_\Lambda/n}\ll_M G^{-2}\). Thus on these primes (3) has only \(\langle v,Y\rangle-P_M^*\) as its leading term, where \(Y=-K(a_{\rm keep}U)\). The rank conclusion uses the absence of the entire divisor interval.

By R283's weighted absolute row estimate and (1), \(\limsup_p\|Y-g-\pi\|_{v,1}/N\ll_\eta M^{-1}\). In particular for every adaptive subset \(S'\subseteq S\), the actual excess on that subset equals \(H\sum_{i\in S'}v_i^2\) with absolute error at most \(\|Y-g-\pi\|_{v,1}\). Equivalently, for any fixed \(0<\delta<1\) the bad rows \(Y_i<\pi_i+(1-\delta)g_i\) have squared receiver mass at most \(\|Y-g-\pi\|_{v,1}/(\delta H)\). A qualifying sequence on this arithmetic subfamily would therefore require the signed Paley image of the common sender to exceed the full row price by a fixed fraction of the hinge on almost all receiver squared mass in the iterated limit. A uniform exclusion of that rowwise excess would suffice there. The signed upper bound for (3), including the potentially nonempty bank on the remaining primes, is still open. [Divisor count and empty residual bank](round-295-residual-bank-empty-density-one.md) · [R283 weighted row estimate](../../research/gpt-independent-audit-283.md#direct-linear-comparison-and-the-rowwise-draft)

## Finite replay

The 1024-bit Arb replay reconstructs the original Schur field, selector, two receiver rows and complete price on the enlarged \(p=181\) fixture. With the original sender mask, the complementary excess is about \(-0.25668312\), and the nonnegative receiver form before the three signed restorations is about \(-0.18934581\). The restorations recover the complementary excess with equality residual enclosing zero below \(10^{-50}\) in absolute value. The finite \(\|t+v\|\) is about \(0.70731221\). The small error in (2) uses the outer \(M\)-limit. On the same two trajectories, illustrative longer endpoint lists and radius two give 364 certified interpolation bounds at the 26 active off-mark sender sites. The resulting common positive-factor envelope has norm about \(0.17660839\), and the replay checks the adaptive endpoint substitution there. [Replay script](round-295-sender-uniform-endpoint-occupation-check.py)
