# An early-lag test for eliminating the full velocity work

Use the original decision class, with \(a=a_0=\lfloor\sqrt T\rfloor\), \(b=4T\), \(m=b-q\), \(N=T^{1/4}\), and the genuine cold orbit \(x_s\) of the unit-mark Paley midpoint. Put \(\delta_s=x_{s+1}-x_s\). Keep the original centered early probe \(u_s\), cross-floor chord, signed mean readout and terminal price comparison. This draft gives a sufficient test on the true short cold trajectory and a sharp obstruction to using only the terminal energy and abstract midpoint loss. It awaits independent review. [Full marked price comparison](round-296-full-marked-velocity-mean-blocks.md) · [Independently reviewed cold speed](../../research/gpt-independent-audit-276.md)

## A mean squared displacement over early lags suffices

Define the genuine early statistic
\[
 A_T=\frac{1}{a^2}\sum_{j=1}^{a}\|x_{a+j}-x_a\|^2 .
\]
The observed times lie in \([a,2a]\). For every fixed \(j\ge1\), applying firm nonexpansivity to \(x_s,x_{s+j}\) gives
\[
 \|x_{s+j}-x_s\|^2-\|x_{s+1+j}-x_{s+1}\|^2
 \ge\|\delta_{s+j}-\delta_s\|^2+2|\mu_{s+j}-\mu_s|^2 .              \tag{1}
\]
For the bound on the physical velocities below it suffices to use the first term on the right. Same-floor contraction also gives \(\|x_{s+j}-x_s\|\le\|x_{a+j}-x_a\|\) whenever \(s\ge a\). Both facts apply to the true orbit through \(m+a\), using its ordinary steps past \(b\) where necessary. The full marked response and its actual late price still stop at their original clocks.

For \(h\ge1\), set \(v_s^{(h)}=(x_{s+h}-x_s)/h\). Jensen's inequality and (1) give
\[
\begin{aligned}
 \sum_{s=a}^{m-1}\|\delta_s-v_s^{(h)}\|^2
 &\le h^{-1}\sum_{j=1}^{h-1}\|x_{a+j}-x_a\|^2,\\
 \sum_{s=a}^{m-1}\|v_s^{(h)}\|^2
 &\le (m-a)h^{-2}\|x_{a+h}-x_a\|^2.
\end{aligned}                                                        \tag{2}
\]
Choose \(h\in[\lceil a/2\rceil,a]\) that minimizes the squared displacement in that band. Its displacement squared is at most \(2a A_T\). With \(m-a=O(a^2)\), (2) yields the unconditional estimate
\[
 \boxed{\quad \sum_{s=a}^{m-1}\|\delta_s\|^2\ll a A_T.\quad}          \tag{3}
\]
The corresponding warm squared sum is \(O(aA_T+1)\) by the audited total squared cold–warm velocity gap. Against the early probe's homogeneous squared loss, the signed work on **any** chosen site-times is \(O_M(N\sqrt{A_T})\) for cold velocity. Therefore if \(A_T\to0\) along a qualifying class at fixed \(M\), the full first-gate statistic on that class has the reduction
\[
 D_{\rm full}=\langle F_m,w+u_m\rangle-L_m
              +\sum_{s=a}^{m-1}\mu_s j_*^*D_su_s+o_M(N).            \tag{4}
\]
The same full price and mean occur in (4). Their joint upper bound stays open. More generally (3) bounds the normalized cost by a numerical constant times \(\|u_a\|\sqrt{A_T}\). Thus \(\limsup_M\limsup_{p\,\mathrm{qual}}\|u_a\|\sqrt{A_T}=0\) suffices for the deletion in the iterated limit. At fixed \(M\), a signed velocity contribution of magnitude bounded below by a fixed fraction of \(N\) forces \(A_T\) bounded below along that sequence. [Cold–warm lag discrepancy](round-296-full-marked-common-sign-velocity.md)

For example, the reviewed R220 cone-pair bound gives a separate sufficient condition for this **velocity** test. If a genuine normalized opposite cone pair \(u',v'\) has \(\|u'-v'\|^2=o(a)\) and root product \(\pi=u'(0)v'(0)=1-o(1)\), the cold energy through \(2a\) is at most \(4(\|u'-v'\|^2+4a(1-\sqrt\pi))=o(a)\). Then \(A_T\to0\). The relative product gap here only needs to vanish, because the comparison is made at time \(2a\). R220's route that bounds the entire cold energy at time \(b\) uses a stronger rate for the product gap. The required cone pair has yet to be established here. [R220 distance bound](../../research/gpt-isolated-audit-220.md#b-proof-report)

## Terminal critical energy and abstract lag losses permit a positive velocity term

Consider the real Euclidean plane written as complex numbers. For integers \(a\to\infty\), put \(T=a^2\), \(b=4T\), \(m=b-\lfloor a/\log(2+T)\rfloor\), \(\vartheta=2\pi/a\), \(r=\cos\vartheta\), \(\lambda=r e^{i\vartheta}\), and \(z_*=c\sqrt a\) with \(c=1/4\). Define the zero-start affine midpoint
\[
 x_{s+1}=\lambda x_s+(1-\lambda)z_* ,\qquad x_s=z_*(1-\lambda^s).
\]
Its linear part \(Lz=\lambda z\) is the average of the identity and the isometry \(z\mapsto e^{2i\vartheta}z\). Consequently the lag contraction holds with exact squared velocity-difference loss. It also has \(L=(I+KD)/2\) with the real orthogonal reflections \(Kz=\overline z\), \(Dz=e^{-2i\vartheta}\overline z\). The form \(KL\) is symmetric. For all \(s\), the zero-start energy satisfies \(\|x_s\|^2\le c^2 a\min(4,4\pi^2s^2/a^2)\le 2s\). The terminal energy is asymptotic to \(c^2(1-e^{-8\pi^2})^2\sqrt T\). The displacement at the single early lag \(a\) has \(\|x_{2a}-x_a\|^2=O(a^{-1})\), while \(A_T\to2c^2\).

Choose the unit probe \(u_a=-i\delta_a/\|\delta_a\|\) and evolve it under the same \(L\). Its squared increment budget is \(1-r^{2(m-a)}\). The actual signed work is
\[
 \sum_{s=a}^{m-1}\langle\delta_s,u_{s+1}-u_s\rangle
 =c\sqrt a\,r^{a+1}\big(1-r^{2(m-a)}\big)
 \sim c(1-e^{-16\pi^2})N>0 .                                         \tag{5}
\]
This follows from writing \(\delta_s=\lambda^{s-a}\delta_a\) and summing the geometric series, using \(\operatorname{Im}\lambda=r\sin\vartheta\) and \(1-r^2=\sin^2\vartheta\). The example is an affine reflection model. The physical nonlinear activation, receiver, test orientation and mark are additional structure of the genuine Paley proof. Equation (5) rules out dropping the velocity solely from abstract lag dissipation, homogeneous probe loss, one small early lag and critical terminal energy. The averaged early test (3) distinguishes this model from a trajectory to which (4) applies.

## Finite replay

On the genuine \(p=181\) full marked fixture, the 1024-bit Arb replay checks 32 cold lag inequalities, both estimates in (2) for all available \(h\le a\), and the Cauchy–Schwarz bound on the original centered velocity work. It gives \(A_T\approx0.0843034\), squared velocity sum \(0.295606\), and signed velocity work \(+0.00308917\). Three affine model sizes check the geometric-series formula directly. At \(a=256\), the signed work divided by \(N\) is about \(0.231376\), with \(A_T\approx0.103193\). On the genuine \(p=1{,}032{,}193\) cold orbit using the existing verified kernel construction in binary64, \(a=9\) and the early statistic is about \(0.0238205\). This last run reads only the first \(2a\) steps and makes no full-gate calculation. Neither prime sample establishes vanishing of the early statistic on a cofinal qualifying class. [Replay script](round-296-full-marked-early-lag-velocity-test-check.py)
