# The signed change of the two cold endpoint factors

Post-dispatch calculation pending independent review. Use the exact R275 hypotheses, warm selection, counting units and original receiver \(v\). Put \(A_t=(\phi^0(x_t)-x_t)/2\), use \(Q_c=(P+K)/2\), and write
\[
 U=A_b-A_a,\qquad U_\pm=(\pm U)_+,\qquad C=\min(A_b,A_a).
\]
Here \(U\) is formed from the full actual endpoint factors before any height cut. In particular \(U_-=0\) on \(S_v=\operatorname{supp}v\), since \(A_b=-x_b>|x_a|\ge A_a\) on the off-mark hinge. The estimates below use the whole signed score and its transfer through \(H\).

## A joint cap which preserves the actual gain and loss supports

Write \(L_K=\sqrt n\|Ke_0\|_\infty\) and \(\theta=\eta d/\sqrt n\). Choose \(h_\star\asymp_\eta T^{-1/2}\) so that
\[
 L_K\sum_j(|U(j)|-h_\star)_+\le\eta d/2 .
\]
Such a choice is available since \(\|U\|^2=O(\sqrt T)\) and \((y-h)_+\le y^2/(4h)\). For example take the larger of \(T^{-1/2}\) and \(L_K\|U\|^2/(2\eta d)\). With \(W_\pm=\min(U_\pm,h_\star)\) and \(B_\pm=U_\pm-W_\pm\), define
\[
 W=W_+-W_-,\qquad
 \Theta_\star=\theta\mathbf1+K(B_+-B_-).
\]
The flat entry bound gives \(\Theta_\star\ge\theta/2\) pointwise. Both peeled fields are present with their exact signs, and the threshold pays their joint signed correction once.

The physical hinge gives \(H=\langle U,v\rangle-\langle(x_a)_++\theta\mathbf1+\Omega,v\rangle\). Off the root this is exact, and \(v(0)=0\). By the cold midpoint, \((I+K)U=2Q_c(\delta_b-\delta_a)+(\mu_b-\mu_a)j\). The first empty visit at \(a+1\) pays \((x_a)_+\) on the original receiver by \(\|\delta_a\|\le1\). The midpoint terms cost \(O(1)\), since \(\mu_a=O(T^{1/4})\), \(\mu_b=O(1)\), and \(\langle j,v\rangle=O_\eta(T^{-3/4})\). With the original R274 time-selected \(V\), the result is
\[
 H=-\langle KW,v\rangle-\langle\Theta_\star,v\rangle-V+
 O_\eta(1+T^{1/4}/G).                                               \tag{1}
\]
This gives an alternative accounting at the decision scale to R275 (4). In particular both \(W_-\) and \(B_-\) remain disjoint from the original receiver. A terminal donor removed before matching the prefix can create an apparent loss on the receiver in the R275 accounting, with its compensation in the corresponding effective threshold.

## Receiver blocks formed from net terminal depth

On \(S_v\) put \(e_i=-x_b(i)-|x_a(i)|>\theta\), and let \(v_R=v\mathbf1_{\{R\le e_i<2R\}}\) for \(R=2^k\theta\), \(k\ge0\). The warm selection continues to use the actual terminal depth \(-x_b\) and the original site-times. The new blocks use only the tested scalar weight \(e\), which satisfies \(\langle e,v\rangle=H+\theta\|v\|_1+\langle\Omega,v\rangle\ll T^{1/4}\).

Use \(h_R=\max\{h_0,M^2T^{-3/2}/R^2\}\) and \(W_R=W\mathbf1_{\{h_0<|W|\le h_R\}}\). The [R275 low-change bound](../../research/gpt-signed-middle-height-pairing-275.md#small-changes-at-the-prefix) applies because \(\min(|W|,h_0)\le\min(A_b,h_0)+\min(A_a,h_0)\). The [fourth-moment price](../../research/gpt-signed-middle-height-pairing-275.md#the-prime-estimate-on-the-remaining-interactions) also applies with these disjoint \(v_R\). In its \(\ell^1\) term use \(\sum_R R\|v_R\|_1\le\langle e,v\rangle\); the geometric \(\ell^2\) part and the common-floor combination of block signs are unchanged. Thus with \(M\ge1\) fixed and \(h_0=1/(M^3T)\),
\[
 H=-\sum_R\langle KW_R,v_R\rangle-\langle\Theta_\star,v\rangle-V+
 O_\eta\big(1+T^{1/4}/G+T^{1/4}/M+M^{3/2}T^{1/8}\big).             \tag{2}
\]
Take primes before \(M\to\infty\). Every retained negative donor is off the whole original receiver. Also, any block with \(h_R<\min(R,h_\star)\) has every retained donor off that block: a site in the block has \(U_+\ge e_i\ge R\), hence \(W_+\ge\min(R,h_\star)\). For fixed \(M\) and large \(T\), the displayed strict cutoff holds for \(R>C_{\eta,M}T^{-1/2}\) with a sufficiently large constant. This provides an exact separation of the tested sites and their donors in deeper blocks. It gives no sign for the remaining cross-block kernel.

## The common-profile condition for the full loss field

For the full loss field, combine the \(\langle K W_-,v\rangle\) term with the \(+\langle K B_-,v\rangle\) supplied by \(\Theta_\star\) in (1). Because \(U_-v=0\) entrywise and \(Q_c U_-=Q_c(\delta_a-C)\), their sum is
\[
 \langle K U_-,v\rangle
   =-2\langle Q_c C,Q_c v\rangle+O_\eta(1).
\]
Here the constant mode costs \(O_\eta(T^{-1/2})\) using \(\|U_-\|_1\le\mu_a\sqrt n\). This adapts the [common endpoint component of the earlier warm-orbit comparison](../roadmaps/delayed-window-endpoint-change.md#growth-decline-and-their-common-endpoint-part) to the present cold hinge and the peeled threshold. Consequently
\[
 H=-\langle K W_+,v\rangle-\langle\theta\mathbf1+KB_+,v\rangle-V
   -2\langle Q_c C,Q_c v\rangle+O_\eta(1+T^{1/4}/G).                 \tag{3}
\]
The full loss can supply positive decision-scale forcing only through an adverse common-profile pairing. For example when \(L_K\|U_+\|_1\le\eta d+o(T)\), flatness pays the entire raw gain field against the original threshold up to \(o(T^{1/4})\). In this branch a failure \(H\ge cT^{1/4}\) forces \(-2\langle Q_c C,Q_cv\rangle\ge H+V-o(T^{1/4})\), in particular \(\|Q_c C\|\gg_c T^{1/4}\) and \(\|Q_c v\|\gg_c1\). This branch condition is auxiliary. Equations (1)–(3) retain every original charge across the respective transfers and leave the unrestricted two-sign upper bound open.

## Replacing the retained donor by the actual cold displacement

Let \(C_t^+=(\phi^0(x_t)+x_t)/2\), so \(x_t=C_t^+-A_t\). The orthogonal sector identities \(Q_c A_t=Q_c\delta_t\), \(Q_-C_t^+=-Q_-\delta_t\) and \(j^*A_t=j^*C_t^+=\mu_t\) give
\[
 0\le\langle A_b,C_a^+\rangle+\langle A_a,C_b^+\rangle
       \ll T^{1/4}.
\]
Indeed both factor norms are \(O(T^{1/4})\), \(\|\delta_a\|\le1\), \(\|\delta_b\|\ll T^{-1/4}\), and the mean product is \(\mu_a\mu_b=O(T^{1/4})\). This estimate concerns the two actual cold endpoints.

At an unmarked gain site \(U>0\), \(C_b^+=0\) and \(x_a-x_b=U+C_a^+\). At an unmarked loss site \(U<0\), \(C_a^+=0\) and \(x_a-x_b=U-C_b^+\). Set \(\varepsilon=T^{-1/12}\). On either sign remove a site when its opposite endpoint positive height is larger than \(\varepsilon |U|\). Over all these sites the squared norm of \(W\) is at most
\[
 \varepsilon^{-1}\big(\langle A_b,C_a^+\rangle+\langle A_a,C_b^+\rangle\big)
       =O(T^{1/3}).
\]
The mark can be removed from \(W\) at norm cost \(h_\star\), with its original peeled field still inside \(\Theta_\star\). On the retained sites use the actual displacement \(\widehat W=\operatorname{clip}_{[-h_\star,h_\star]}(x_a-x_b)\). It has the same sign and differs in magnitude from \(W\) by at most \(\varepsilon|W|\). Extend \(\widehat W\) by zero to the removed sites and to sites with \(U=0\). The whole replacement therefore costs \(O(T^{1/6})\) in norm and in the signed spatial comparison (1).

The same \(O_M(T^{1/6})\) price holds in (2) with the depth cuts kept at the original \(|W|\). For an error row \(f\), use the decomposition into \(f\mathbf1_{|W|>h_0}\) and the subtracted large tails \(f\mathbf1_{|W|>h_R}\). The common part costs at most \(\|f\|\) after choosing the signs of the disjoint receiver blocks. On removed sites \(|f|=|W|\), so the tail has \(4/3\) norm at most \(h_R^{-1/2}\|f\|^{3/2}\). On the remaining sites \(|f|\le\varepsilon|W|\), giving the tail bound \(\varepsilon h_R^{-1/2}\|W\|^{3/2}\). Apply the same R275 geometric summation. With \(h_0=M^{-3}/T\) the second-norm parts are \(O(M^{3/2}T^{1/24})\); the first-norm parts and the common pairing are \(O_M(T^{1/6})\).

In particular \(\widehat W\) in the retained signed score is a single diagonal weighting of the true sum \(-\sum_{t=a}^{b-1}\delta_t\), with the same weights at every time. For each receiver block this weighting includes its original cut based on \(W\). The argument pays the discrepancy from switches at the two endpoints. A signed estimate on the remaining time sum with the actual charges is open.

## Finite spot checks

An in-memory outward-rounded replay of the archived [R271 exact-input orbits](../../research/paley-271-schur-terminal-activation-check.py) used \((p,\eta)=(53,119/1000),(97,1/200),(181,119/1000)\). The signed cap used physical heights from the orthonormal even basis and a certified upper bound on \(L_K\) in the half-threshold budget. It clipped respectively \(1,1,5\) even representatives. The checks enclosed the two exact signed reconstructions with full warm occupation, the pointwise threshold half, and the support disjointness of both loss pieces. The full raw loss pairing had midpoints \(0.213006904,0.155888224,0.121424513\). Finite block cutoffs chosen below both the block start and the cap tested the off-block condition, with \(7,7,18\) retained even representatives, respectively. These computations concern the exact finite orbits and exercise the clipping and block geometry.

On the same inputs the displacement identity and the excluded squared-norm bound were checked at the finite relative tolerance \(1/10\), excluding \(2,4,5\) non-marked representatives. The norm of the displacement replacement error had midpoints \(0.296370863,0.166552248,0.311735039\). The asymptotic \(O(T^{1/6})\) uses \(\varepsilon=T^{-1/12}\) in the analytic argument.
