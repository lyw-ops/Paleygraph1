# R254 · The exterior of the positive-floor adjoint

Investigator report for `cand:delayed-window-negative-tail`. The checked R253 export agrees byte for byte with the saved mission. Its nine source hashes, the parent coordinator hash and the supplied pre-dispatch calculation hash match. The latter is an input to this derivation.

## Counting units and the exact debits

Let \(p=2n+1\equiv1\pmod4\) be prime, \(T=\lceil n^{1/3}\rceil\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(d=b-a\), \(I=\{a+1,\ldots,b-1\}\). All vector norms and pairings are counting norms. On the character group of the nonzero squares use the unitary inverse Mellin transform `U` and the multiplier \(c(x)=\chi_p(1-x)\). Then \(K=U^*cU\) is real symmetric, \(K^2=P=I_{n}-J\), where \(J\) takes the constant mean. Write \(k=Ke_0\). Its entries have modulus at most \(\sqrt p/n\) by the two character lifts in R218. The mark is the trivial frequency. At floor \(\rho\in\{0,1/T\}\), \(w_0=1, w_{i\ne0}=\rho/n\). Start at zero and iterate \(z'=(z+K\phi)/2, \phi=\sqrt{z^2+4w}\). Use a superscript 0 for the cold orbit, and omit the superscript for the warm orbit. In this report \(A_\pm=(\phi\pm z)/2\) are **unscaled**.

For each fixed \(\eta>0\), let \(H\) be the counting norm of the bulk positive part of
\[
 -z_b^0-|z_a^0|-\sum_{t\in I} A_{+,t}-\eta d/\sqrt n .
\]
Use this actual hinge divided by \(H\) for \(v\), putting \(v_0=0\), and \(v=0\) when \(H=0\). Set \(S=\operatorname{supp}v\). On \(S\) the cold terminal value is strictly negative. In \(y=\sqrt n z\) units the undivided squared D2 hinge is exactly \(nH^2\); the R253 norm of the divided hinge is \(\sqrt n H/d\). Therefore D2 asks for \(H=o(T^{1/4})\). At the same fixed threshold R220 §E and the R253 audit compare the original bulk spectrum \(E-U_{\rm occ}\) with \((x-C)/d\) at counting-norm cost \(O(n^{1/6}\log(2+T))=o(n^{1/4})\); the original mark is eventually harmless. Here \(x=(-y_b^0)_+\), \(C=|y_a^0|+\sqrt n\sum_{t\in I}A_{+,t}\). The original occupation averages times \(a<t\le b\); combining its last term with the endpoint leaves exactly \(I\). The original spectrum \(E-U_{\rm occ}\) must have squared tail \(o(\sqrt n)\).

Writing \(W=\sum w,\ g_t=\sum_i\phi_t(i)/(2\sqrt n)\), the parallelogram identity gives \(\|z_{t+1}\|^2-\|z_t\|^2=2W-2g_t^2-\|z_{t+1}-z_t\|^2\). Cold energy implies \(|S|\le2bn/(\eta d)^2\). Both trajectories are centered. Their squared distance is at most \(2t(1-1/n)/T\), by applying the reverse triangle inequality to the scalar norms of \((z,2\sqrt w)\) at the two floors and iterating the midpoint bound. Equal-floor steps are nonexpansive, giving increments at most \(\|z_1\|\le\sqrt W\).

For completeness the original warm scaled numerator is
\[
 d(E-U_{\rm occ})=
 \tfrac12\{K(y_b-y_a)+\psi_b-\psi_a\}
 -\sqrt n\sum_{a<t\le b} A_{+,t},\qquad \psi_t=\sqrt n\,\phi_t .
\]
Substitute \(Ky_t=P\psi_t+R_t,\ R_t=-2K(y_{t+1}-y_t)\). The result is \(\sqrt n A_{-,b}-\psi_a-\sqrt n\sum_{t\in I}A_{+,t}-(g_b-g_a)\mathbf1+(R_b-R_a)/2\). After division by \(d\), the last two counting norms together are \(O(\sqrt n\log(2+T)/d)\) using the mean bound proved below and nonexpansiveness. On the bulk the warm endpoint activations differ from the warm negative part and absolute value by at most \(\sqrt{1/T}\) and \(2\sqrt{1/T}\) per coordinate in scaled units. The cross-floor bound handles both endpoint substitutions at cost \(O(\sqrt n/d)\) in divided counting norm. The primal projected marked row is eventually positive by the R218 nonnegative complementary test and the marked product, so its negative tail drops out. Since \(d^2\sqrt n\sim16 n^{7/6}\), these errors and the Lipschitz hinge give the same-threshold equivalence above. [R220 §E](gpt-isolated-audit-220.md#e-what-remains-of-the-first-estimate) · [R253 audit of endpoints and mark](gpt-independent-audit-253.md#original-window-and-the-actual-d2-receiver)

## Warm adjoint and marked summation

Put \(m_t=z_t/\phi_t,\ M_t=\mathrm{diag}(m_t),\ \epsilon_t=2\sqrt w/\phi_t,\ \alpha_t=A_{+,t}/\phi_t,\ \beta_t=A_{-,t}/\phi_t\). Define \(u_b=Pv\), \(h=Ku_{t+1}\), \(u_t=(u_{t+1}+PM_th)/2\), \(\Delta u=u_{t+1}-u_t\). Here and below \(h,\Delta u\) refer to time \(t\). All \(u_t\) are centered. The exact squared norm lost in this backward step is
\[
 \|u_{t+1}\|^2-\|u_t\|^2
 =\|\Delta u\|^2+\tfrac12\|\epsilon_t h\|^2+\tfrac12\|JM_th\|^2 .
\]
This uses \(\|h\|=\|u_{t+1}\|\) and \(1-m_t^2=\epsilon_t^2\). The total loss is at most one. In the centered forward row the linear part is \((I+KM_t)/2\) restricted to centered inputs. Its affine source is \(K(\sqrt w\,\epsilon_t)\), since \(\phi_t-M_tz_t=4w/\phi_t\). On any time subset the sum of the absolute bulk pairings is at most \((b/T)^{1/2}\sqrt2\), by the observation loss and \(\sum_{i\ne0}w_i\le1/T\).

Write \(r_t=\langle k,u_t\rangle,\ s_t=u_t(0),\ \mu_t=(M_th)_{\rm mean}\), and \(\Delta f=f_{t+1}-f_t\). Thus \(h(0)=r_{t+1}\) and \(\langle k,h\rangle=s_{t+1}\). The two scalar backward rows are \(2r_t=r_{t+1}+\langle k,M_th\rangle\) and \(2s_t=s_{t+1}+m_t(0)r_{t+1}-\mu_t\). For \(\theta_t=A_{-,t}(0)\) and \(\vartheta_t=A_{+,t}(0)\) one gets the two exact identities
\[
\begin{split}
 \epsilon_t(0)r_{t+1}
 &=\theta_t[2\langle k,\alpha_t h\rangle+2\Delta(r-s)+\mu_t],\\
 &=\vartheta_t[-2\langle k,\beta_t h\rangle+2\Delta(r+s)-\mu_t].
\end{split} \tag{1}
\]
Indeed the brackets reduce to \((1\pm m_t(0))r_{t+1}\), respectively. The marked product \(\theta_t\vartheta_t=1\) supplies both prefactors. The bulk product is \(1/(nT)\).

Here is a direct cost for (1). Comparing time-shifted warm rows by the midpoint identity gives
\[
 \sum_{s\ge0}(g_{s+j}-g_s)^2\le\|z_j\|^2/2\le Wj .
\]
The lost constant component is \(2(g_{s+j}-g_s)^2\). For \(j=1\) the same identity also loses half the sum of all coordinate squared input differences minus squared activation differences. Each is nonnegative. In particular \(\sum_{t=1}^b L_t\le2\|z_1\|^2\) for the marked difference \(L_t=(\Delta z_{t-1}(0))^2-(\Delta\phi_{t-1}(0))^2\). Adjacent length-\(j\) averages of \(g\) differ by at most \(\sqrt W\). Double a forward average starting at \(t\) until its length is at least \(t+1\); its final absolute value is \(O(1)\) by \(\sum_{s<N}g_s^2\le WN\). This bounds \(g_t=O(\log(2+T))\) through \(b\). The marked forward row is a geometric convolution of \((K\phi_s)(0)\), bounded by \(2\|k\|_\infty\sqrt n\,g_s\). Hence \(\phi_t(0),\theta_t,\vartheta_t=O(\log(2+T))\). We also use \(\sum_{t<b}(\theta_t^2+\vartheta_t^2)=O(b)\): the geometric weights have sum at most one, so Jensen and the same prefix energy bound control the squared root values in time.

For \(f(x)=\sqrt{x^2+4}\), the secant slope is \((x+y)/(f(x)+f(y))\), valid as a divided-difference formula also by continuity. Since \(f(x)f(y)-xy\ge4\), \(L_t\ge16(\Delta z_{t-1}(0))^2/(\phi_t(0)+\phi_{t-1}(0))^2\). Both root activations are 1-Lipschitz. For \(q=\theta,\vartheta\) this proves
\[
 \sum_{t=1}^{b-1}(q_t-q_{t-1})^2/\epsilon_{t-1}(0)^2
 \ll\log^4(2+T).
\]
The backward loss controls \(\sum_{t=1}^b\epsilon_{t-1}(0)^2r_t^2\le2\). The marked row gives \(s_t=m_{t-1}(0)r_t-\mu_{t-1}+2\Delta s_{t-1}\), with \(|\mu|\le n^{-1/2}\). Its weighted squared sum is \(O(1+b/n)\). On \([l,j]\), summation of \(q_t\Delta f_t\) produces \(q_j f_{j+1}-q_l f_l-\sum_{t=l+1}^{j}(q_t-q_{t-1})f_t\); the boundary values of \(r,s\) are bounded by one. Cauchy–Schwarz pays \(O(\log^2(2+T))\) including both boundaries. The mean sum costs \(O(b/\sqrt n)\) by the time-square bound for \(q\). Thus on any contiguous subinterval both signed occupation sums in (1) reproduce the same marked source to \(O(\log^2(2+T))\).

Telescoping from \(a+1\) retains the full prefix \(\langle z_{a+1},u_{a+1}\rangle\). Replacing its forward row by \(z_a^0\) costs \(O(1)\) by the step and cross-floor bounds. Replacing \(z_b\) by \(z_b^0\) in the terminal pairing costs \(O(1)\). Write
\[
 B=\langle z_a^0,u_{a+1}\rangle+\langle |z_a^0|,v\rangle,\quad
 D=\eta d\|v\|_1/\sqrt n,\quad C_v=\sum_{t\in I}\langle A_{+,t},v\rangle .
\]
For any frequency set \(F\) define
\[
 X_F=2\sum_{t\in I}\theta_t\langle 1_F k,\alpha_t h\rangle,\qquad
 Y_F=-2\sum_{t\in I}\vartheta_t\langle 1_F k,\beta_t h\rangle .
\]
In particular \(F_o=S^c\setminus\{0\}\). The hinge identity is
\[
 H=-B-D-C_v-X_S-X_{F_o}-X_{\{0\}}+O(\log^2(2+T)). \tag{2}
\]
The whole \(X\)-sum can be replaced by the whole \(Y\)-sum. The errors do not assign either sign to \(B\). At the mark the plus summand equals \(k_0\epsilon_t(0)r_{t+1}\), the minus summand its negative, giving cost \(O(|k_0|\sqrt b)\) for each.

On \(i\in S\) with \(A_{+,t}(i)\le\lambda/\sqrt{nT}\), the plus summand is exactly \((\epsilon_t(i)h_i)(\theta_t k_i A_{+,t}(i)/\sqrt{w_i})\). The first factor has spacetime squared sum at most two. The second has squared sum \(O(\lambda^2 |S|\, b/n)=O_\eta(\lambda^2)\) by the time-square estimate for \(\theta\). Thus even the **absolute** weak contribution is \(O_\eta(\lambda)\), sharpening the draft's logarithmic bound. At \(\lambda=T^{1/8}\) this is subcritical. The entire \(C_v\), including these sites and times, is still in (2). The opposite form permits the same calculation on weak \(A_-\) with \(\vartheta\); it has its own signed strong and exterior terms.

## What the true backward row contributes on the prime field

Put \(P_\pm=(P\pm K)/2\). Before summing in time one has the **vector** equations
\[
 \alpha_t h=P_+u_{t+1}-\Delta u+\tfrac12\mu_t\mathbf1,\qquad
 -\beta_t h=P_-u_{t+1}-\Delta u+\tfrac12\mu_t\mathbf1. \tag{3}
\]
Thus replacing a masked warm product by an arbitrary bounded Mellin test discards a spectral constraint. For \((q,\sigma)=(\theta,+),(\vartheta,-)\), put \(L_q=\sum_{t\in I}q_t u_{t+1}\). For \(F=S\) the error in replacing \(X_F\) by \(2\langle 1_Fk,P_+L_\theta\rangle\), or \(Y_F\) by \(2\langle 1_Fk,P_-L_\vartheta\rangle\), is \(O_\eta(1)\). In fact \(\|1_S k\|\ll_\eta T^{-1/2}\), and Cauchy–Schwarz bounds the difference contribution by \(2\|1_Sk\|(\sum q_t^2)^{1/2}(\sum\|\Delta u\|^2)^{1/2}=O_\eta(1)\). The mean contribution is \(O_\eta(b|S|/n)=O_\eta(1)\). These estimates also apply to the singleton mark. On the entire space the mean vanishes and the difference contribution is \(2\sum q_t\Delta r=O(\log^2(2+T))\) by marked Abel. Subtracting gives for the requested exterior
\[
 X_{F_o}=2\langle 1_{F_o}k,P_+L_\theta\rangle+O_\eta(\log^2(2+T)),
 \qquad
 Y_{F_o}=2\langle 1_{F_o}k,P_-L_\vartheta\rangle+O_\eta(\log^2(2+T)). \tag{4}
\]
These are tests of the **signed time sums**. The identity does not estimate the sum of their individual negative parts.

For example, writing \(\mathcal U\) for the transform denoted by \(U\) above, the first pairing on the right of (4), including its factor two, is exactly
\[
 \frac{2}{\sqrt n}\Re\sum_{\substack{x\in Q\\c(x)=1}}
 \left(1-k_0-\sqrt n\,\overline{\mathcal U(1_Sk)(x)}\right)
 (\mathcal U L_\theta)(x). \tag{5}
\]
Here \(\mathcal U k=c/\sqrt n\) and \(P_+\) selects the positive physical positions. The opposite formula has \(c(x)=-1\), \(-1-k_0\) in the constant term, and \(L_\vartheta\). In particular one cannot equate the two exterior field sums. Equations (1)–(4) give the quantitative cancellation rule
\[
 X_{F_o}-Y_{F_o}=Y_S-X_S+O_\eta(\log^2(2+T)). \tag{6}
\]
The correction from \(1_Sk\) in (5) has the same row and sign-sector projection as the inside. Dropping it by absolute values would only give \(O_\eta(\sqrt T)\) using \(\|L_q\|=O(T)\).

A separate prime arithmetic estimate removes some of the exterior even with the mask in its original place. Extend
\[
 f(x)=\frac{2}{\sqrt n}\Re\,\mathcal U\left(\sum_{t\in I}
           \theta_t\,1_{F_o}\alpha_t Ku_{t+1}\right)(x)
\]
by zero off \(Q\). Exactly \(X_{F_o}=\sum_{\mathbb F_p} c(x)f(x)\), now with \(c(x)=\chi_p(1-x)\) on the whole field. By the time-square estimate and contraction, \(\|f\|_2=O(T/\sqrt n)=O(T^{-1/2})\). The same construction works with \(-\vartheta_t\beta_t\) for \(Y_{F_o}\). On the R218 additive partition with \(N=\lfloor\sqrt p/\log(2+p)\rfloor\) balanced blocks (at least one), an offset with \(\|\operatorname{proj}_{\rm means}c\|\le\sqrt{N-1}\) exists by the complete translate correlation \(-1\). Its block-mean contribution is \(O(T^{1/4}/\sqrt{\log(2+p)})\). For any \(M\le p^{1/8-\delta}\) selected Haar details, fixed \(0<\delta<1/8\), the R218 prime Burgess bound gives total absolute contribution
\[
 O_\varepsilon\big((T/\sqrt n)\sqrt M\,p^{3/16+\varepsilon}\big)
 =O_\varepsilon(T^{1/4}p^{-\delta/2+\varepsilon}).
\]
One may choose the largest products after forming this actual masked, time-summed source. These are subcritical for \(\varepsilon<\delta/2\). This argument applies the R218 arithmetic estimate to a different source. It gives no sign for the sum of the remaining details. In (5) the unweighted part samples only the positive sector, where character sign counts alone give no cancellation of the row values. Neither observation controls the isolated negative part on primes. [R218 prime estimates](gpt-delayed-window-tail-prime-input-218.md#what-prime-arithmetic-removes-mathematical-proof)

## An exterior obstruction with a genuine forward and backward orbit in the Walsh control

The five-cell reflection from the R218 roadmap allows an asymptotic calculation of the **particular** exterior in (2), including its sign. In this subsection alone \(n=2m^2,\ m=2^k\to\infty\), with \(T,a,b,d,w\) as functions of \(n\) exactly as above. Fix \(0<\eta<\gamma=\sqrt2-1\). Put \(A=A_0\), the distinguished size-\(m\) axis, \(A'=A_1\), and \(E\) the union of the two sign cells off the axes. Write \(*\) for the common value on \(A\setminus\{0\}\). The result is
\[
 \begin{split}
 S&=A\setminus\{0\}\quad\hbox{eventually},\\
 X_S&=o(T^{1/4}),\qquad
 X_{F_o}=-(\gamma+o(1))\,d/\sqrt{2m},\\
 Y_S&=-(2+o(1))\,d/\sqrt m,\qquad
 Y_{F_o}=(2-\gamma/\sqrt2+o(1))\,d/\sqrt m .
 \end{split} \tag{7}
\]
In particular \((-X_{F_o})_+/T^{1/4}\to 4(\sqrt2-1)2^{-1/4}>0\). This controls a specific summand beyond the inherited lower bound on the full model tail. Both backward rows here are the same true warm backward orbit from the model's normalized D2 hinge. [Definition and full reflection](../coordination/roadmaps/delayed-window-signed-sector-obstruction.md#an-exact-coherent-reflection-obstruction-at-the-same-window)

**Forward calculation.** In the invariant five-cell space use the roadmap's orthonormal basis \(j,V,U_0,W_0,V_1\). The constant \(j\) is killed, \(K V=-V,\ K V_1=V_1,\ K U_0=W_0,\ K W_0=U_0\).
Here \(V=(1_A-(m/n)\mathbf1)/\sqrt{m(1-m/n)}\), \(U_0=(e_0-1_A/m)/\sqrt{1-1/m}\), \(W_0\) has opposite values \(\pm1/\sqrt{|E|}\) on the two equal exterior sign cells and zero elsewhere. \(V_1\) is proportional to \(1_{A'}-m1_{A^c}/(n-m)\).

Uniformly for \(0\le t\le b\) and either floor, energy gives \(\|z_t\|=O(\sqrt T)\). The common exterior offset in \(z_t\) is \(O(\sqrt{Tm}/n)=o(1/\sqrt n)\) by the exterior entries of \(V,V_1\). Evenness and the 1-Lipschitz property give \(|\langle W_0,\phi_t\rangle|=O(\sqrt{T/m})=o(1)\). The damped swap into \(U_0\) and \(V(0)=O(1/\sqrt m)\) then give \(z_t(0)=o(1)\), hence \(\phi_t(0)=2+o(1)\), \(\theta_t,\vartheta_t=1+o(1)\) on the warm row. On both nonroot axis cells energy gives \(\phi=o(1)\). Consequently \(\langle U_0,\phi_t\rangle=\sqrt{1-1/m}(\phi_t(0)-\phi_t(*))=2+o(1)\). Iteration of the other side of the swap yields \(\langle W_0,z_t\rangle=2(1-2^{-t})+o(1)\) uniformly, the accumulated error being a geometrically weighted average. The per-coordinate exterior heights are therefore \(\pm 2(1-2^{-t})/\sqrt n+o(1/\sqrt n)\). The bulk smoothing width is \(o(1/\sqrt n)\). The axes contribute \(o(1/\sqrt n)\) to the all-coordinate mean of \(\phi_t\), so
\[
 \overline\phi_t=(2(1-2^{-t})+o(1))/\sqrt n .
\]

The exact \(A\setminus\{0\}\) forward row is
\[
 2z_{t+1}(*)=z_t(*)-(1-1/m)\phi_t(*)-\phi_t(0)/m+
 \overline\phi_t+U_0(*)\langle W_0,\phi_t\rangle .
\]
Indeed \(-V(*)\langle V,\phi_t\rangle=-\mathrm{mean}_A\phi_t+\overline\phi_t\). The last term is \(o(1/m)\). Since \(2/m-2/\sqrt n=(2-\sqrt2)/m>0\), induction from zero gives \(z_t(*)\le0\). Now \(0\le z_t(*)+\phi_t(*)\le2/\sqrt{nT}\) at either floor. Subtracting \(2z_t(*)\) in the row gives
\[
 z_{t+1}(*)-z_t(*)=-\gamma/\sqrt n-2^{-t}/\sqrt n+o(1/m).
\]
In particular \(z_t(*)\le-c t/m\) for a fixed \(c>0\) and large \(m\), including the warm row. The terminal cold height at this cell is \(-(\gamma+o(1))d/\sqrt n\), its cold start has modulus \(O(a/m)\), and every warm \(A_{+,t}(*)\le1/\sqrt{nT}\).

On \(A'\) the exact value of \(K\phi\) is \(\phi-\overline\phi+2(m/n)(\mathrm{mean}_A\phi-\overline\phi)/(1-m/n)\). This follows by writing \(K=I-J-2VV^*-(U_0-W_0)(U_0-W_0)^*\) on the five cells. Since \(z+\phi\ge0\), its forward value is bounded below by \(-O(1/m)\). The off-axis cold values are already \(O(1/\sqrt n)\). All these magnitudes on the negative side are below the fixed terminal cutoff for large \(m\). This proves the support assertion and \(v=1_S/\sqrt{m-1}\). Thus
\[
 H=(\gamma-\eta+o(1))\,d/\sqrt{2m},\quad
 D=(\eta+o(1))\,d/\sqrt{2m},\quad C_v=o(T^{1/4}).
\]

The signed prefix can also be bounded here. For the cold forward map use the reference point \(2W_0\); its activation is exactly \(2e_0+2\,1_E/\sqrt{|E|}\). The normalized exterior constant is within \(O(m^{-1/2})\) of \(j\), and \(Ke_0=\sqrt{1-1/m}\,W_0-V(0)V\). The reference one-step residual thus has norm \(O(m^{-1/2})\). Nonexpansiveness from zero gives \(\|z_a^0\|\le4+O(a/\sqrt m)=O(1)\) and hence \(B=O(1)\). This argument prices the actual prefix in this model only. The receiver lies entirely in the weak plus set even at \(\lambda=1\), so its inside absolute cost is \(O_\eta(1)\). The entry bound used for the cutoff and marked Abel proof holds for the model with an absolute constant. Equation (2) now gives the stated plus exterior, without any approximation to its backward test.

**Opposite inside and exterior.** On \(I\), \(1+m_t(*)=O(1/(Tt^2))\), since \(z_t(*)\le-ct/m\) and \(w_*=1/(nT)\). On the two exterior sign cells the warm slopes tend uniformly to \(+1,-1\), respectively; at the root the slope is \(o(1)\). To see the effect on the actual adjoint, split the centered five-cell space into \(\mathrm{span}(V,V_1)\) and \(\mathrm{span}(U_0,W_0)\). Both are \(K\)-invariant. For the compression of \(M_t\) to the second plane the off-diagonal vanishes by disjoint support. The two diagonal entries are \(o(1)\) by the marked slope and the equal exterior sizes (the nonroot mass of \(U_0^2\) is \(1/m\)). Its backward diagonal block therefore has norm at most \(1/2+o(1)\). Each mixed entry of \(M_t\) between planes is \(O(m^{-1/2})\): \(U_0\) is concentrated at the mark, where \(V=O(m^{-1/2})\) and \(V_1=0\), while \(V,V_1\) each have exterior squared mass \(O(1/m)\). The bound also follows directly by summing the absolute products on the five cells. The terminal \(Pv\) differs from \(V\) by \(O(m^{-1/2})\). Backward iteration with this strict contraction and \(\|u_t\|\le1\) keeps the second-plane component \(O(m^{-1/2})\) on the entire charged interval.

On the first plane \(\langle V,M_tV_1\rangle=O(1/m)\): \(V_1=0\) on \(A\), and the sum of absolute products on \(A'\) and \(E\) is \(O(m/n)\). Also \(1+\langle V,M_tV\rangle=O(1/m+1/(Ta^2))=O(1/m)\) by the negative slope on \(S\) and the \(O(1/m)\) squared mass of \(V\) outside \(S\). Since \(KV=-V\), the \(V\)-diagonal of the backward row is \(1-O(1/m)\). Its change in the \(V\)-coefficient is \(O(1/m)\) per step, including the mixed terms just bounded. Thus \(\langle V,u_{t+1}\rangle=1+O(m^{-1/2}+b/m)=1+o(1)\) uniformly, and \(\langle v,h\rangle=-1+o(1)\). The actual marked column has \(k_i=-(1-m/n)/m\) on \(S\). Now \(\beta_t(*)=1-o(1)\) and \(\vartheta_t=1+o(1)\). Substitution gives \(Y_S=-(2+o(1))d/\sqrt m\). Equation (6) supplies the final line of (7). Thus choosing the more favorable-looking exterior from the opposite representation alone would discard a larger negative inside contribution.

This construction has the original weights, receiver, signed source rows and marked products for its own reflection. It gives no affine Legendre multiplier on a prime field. Conversely the reversed square-order example has a subfield with a single sign, but its pinned repair obstruction and the R253 finite unpinned rows give no asymptotic for this exterior on the square D2 witness. A bounded comparison adjoint from R253 also need not obey (3).

## Finite replay

The accompanying checker builds cold and warm states from zero. It uses the prime Legendre symbol directly, and uses the roadmap's orthonormal five-cell operator for the Walsh comparison, with a full-matrix check at \(m=4,8\). It checks the original shifted-window projection, marked forward lag budget, exact positive-floor backward loss, both scalar marked identities, both exterior sector replacements with their signed corrections, the weak Cauchy bound and the terminal affine source telescope. The prime character sum is recomputed in physical coordinates. All real-valued checks use double precision.

Quantities from \(H\) through \(Y_{F_o}\) below are divided by \(T^{1/4}\). The two exterior columns are from different signed representations of the same whole source.

| Field or model | \(\eta\) | \(T\) | Support size | \(H\) | \(B\) | \(D\) | \(C_v\) | \(X_S\) | \(X_{F_o}\) | \(Y_S\) | \(Y_{F_o}\) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Prime 53 | .005 | 3 | 4 | .486740 | .307338 | .013104 | .273452 | .066438 | −.721201 | −1.605567 | 1.238040 |
| Prime 997 | .005 | 8 | 40 | .234485 | .251587 | .020497 | .135522 | .010088 | −.391245 | −1.172420 | .843027 |
| Prime 9413 | .005 | 17 | 212 | .078824 | .210060 | .026037 | .075536 | .001392 | −.224836 | −.402631 | .189645 |
| Prime 65537 | .005 | 32 | 606 | .035225 | .111772 | .026384 | .038360 | .000203 | −.132127 | −.118490 | −.011420 |
| Walsh \(m=1024\) | .1 | 128 | 1023 | 1.018612 | .013799 | .328971 | .000432 | .000050 | −1.359344 | −9.062860 | 7.703909 |
| Walsh \(m=262144\) | .1 | 5161 | 262143 | 1.050955 | .000342 | .335219 | .0000004 | \(<10^{-7}\) in magnitude | −1.386451 | −9.448936 | 8.062487 |

The checker computes \(H\) directly. Reconstructing it from the displayed signed columns also requires the marked, bulk, endpoint and Abel corrections in the derivation of (2). The separate replay assertions check the finite identities with their corrections. The maximum absolute pointwise error in either marked source row was below \(2\cdot10^{-16}\) in the two replays below. At \(p=5,\eta=.005\), and at \(p=9413,65537,\eta=.1\), the computed witness was zero. Those cases test the zero convention. None of the finite rows bounds a cofinal prime sequence.

From the repository root the following commands completed with exit status zero. The checker writes only to standard output.

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-254-positive-floor-adjoint-credit-check.py
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 .venv/bin/python -B research/paley-254-positive-floor-adjoint-credit-check.py --primes 9413 65537 --walsh 4 8 64 1024 16384 262144 --eta .1
~~~

Checker SHA-256: 33e88fe7106d22bc356f17eb39426a55eabce4275600d160a43924fff25c3da9.

## Verdict

**The warm transfer and cutoff hold. The isolated exterior has a critical negative part in the genuine Walsh control. Its all-prime bound remains open.** In this control the plus exterior has the explicit limit in (7); switching signs introduces an even larger inside term. On the genuine primes (4)–(5) constrain the exterior to a particular time-weighted row on one physical Legendre sector, and the block-mean and selected-detail estimates remove subcritical pieces. The signed contribution of the surviving details has neither a proved subcritical lower bound nor a cofinal prime obstruction here. The exact remaining D2 obligation at each fixed \(\eta>0\) is
\[
 [-B-D-C_v-X_S-X_{F_o}]_+=o(T^{1/4}).
\]
The mark and the Abel error have already been paid. The weak part of \(X_S\) can also be removed with its error bound; all of \(C_v\) stays. No necessity of inside cancellation on the genuine primes follows from the model. Retain the R250 actual two-sided stationary window and its R252 fixed-bias equivalent as a sufficient backup. The prime tail and the ordinary theta target remain open. This is an investigator assessment.
