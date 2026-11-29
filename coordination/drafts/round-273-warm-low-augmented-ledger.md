# The constant term in the lowest augmented band

Post-dispatch calculation pending independent review. Use the actual cold and warm zero starts \(x,z\), original charged window \(I=\{l,\ldots,b-1\}\), \(l=a+1\), and original hinge \(v\) with \(v(0)=0\). The centered plus projection is \(Q_c=(P+K)/2\). Write \(u_-=(f_b-x_b)/2\) with \(f_k=\phi^0(x_k)\), \(u_+=(f_b+x_b)/2\), \(f^w_k=\phi^w(z_k)\), and \(\mu_k^w=j^*f_k^w/2\), \(\mu_a=j^*f_a/2\). All norms use counting coordinates. Set \(\widetilde N=N\cup\{0\}\), \(\widetilde P=P_{\widetilde N}\), and \(\widetilde C_c=\widetilde P Q_c\widetilde P\) on this domain.

Define the actual debit on this domain by
\[
 b_{\rm aug}=\widetilde P\left(\theta\mathbf1+\sum_{k\in I}c_k+|x_a|\right)+u_+(0)e_0 ,
 \qquad D_{\rm aug}=u_--b_{\rm aug}.
\]
The added marked scalar evaluates to zero on the original \(v\). It ensures \(D_{\rm aug}=\widetilde P(-x_b-|x_a|-\sum_Ic_k-\theta\mathbf1)\) also at the mark. Thus \(H=\langle D_{\rm aug},v\rangle\).

## The complete debit in the low band

Set \(\sigma_a=|x_a(0)|-f_a(0)\), so \(-2\le\sigma_a\le0\), and put
\[
 U_*=\sum_{k\in I} f_k^w+2f_a,\qquad
 M_*=\theta\sqrt n+\sum_{k\in I}\mu_k^w+2\mu_a,\qquad
 d_*=(z_b-x_b)-(z_l-x_l)+\delta_a-\sigma_a e_0 .
\]
There is the following exact identity on the augmented domain.
\[
               D_{\rm aug}=\widetilde P(-Q_c U_*-M_*j+d_*).       \tag{1}
\]
Indeed the actual midpoint gives \(c_k=Q_cf_k^w-(z_{k+1}-z_k)+\mu_k^w j\). Its sum includes the complete \(z_b-z_l\). The cold prefix gives
\[
 x_l+|x_a|=2Q_cf_a-\delta_a+2\mu_a j+\sigma_a e_0 ,
\]
using \(x_l=x_a+\delta_a\). Substituting both identities proves (1), with the displayed signs.

The difference of the two orbits has norm at most \(\sqrt8\) up to \(b=4T\). To see this, the squared activation difference off the mark is at most \((z_k(i)-x_k(i))^2+4/(nT)\), and at the mark the activation is 1-Lipschitz. Convexity of the squared norm in the midpoint and \(\|K\|\le1\) give a squared injection at most \(2/T\) per step from the common zero start. Hence \(\|d_*\|=O(1)\). Also \(\|U_*\|\ll T^{3/2}\) by the inherited energy bound for the two zero starts, or by \(\|z_{k+1}\|^2\le\|z_k\|^2+2\sum_i w_i\) on the warm orbit. The midpoint energy sum gives \(\sum_I(\mu_k^w)^2=O(T)\), so \(\eta d\le M_*\ll_\eta T\).

For \(v_l=\mathbf1_{[0,\varepsilon]}(\widetilde C_c)v\) with \(\varepsilon=T^{-5/2}G^{-2}\), \(\|Q_cv_l\|\le\sqrt\varepsilon\|v_l\|\). It follows from (1) that
\[
      \langle D_{\rm aug},v_l\rangle
           =-M_*\langle j,v_l\rangle+O(T^{1/4}/G+1).       \tag{2}
\]
In the exact kernel the activation term vanishes. The single surviving signed scalar uses the actual projection of \(j\), with the coefficient from the original mean and threshold charges. In particular \([-\langle j,v_l\rangle]_+=o(T^{-3/4})\) would suffice to pay this whole very-low band's positive contribution. On the orthogonal complement of the projection of \(j\) in this band, the complete signed score already has subcritical absolute size.

## Combining with the terminal upper cut

On \(\widetilde N\), \(Q_cu_-=Q_c\delta_b\). Consequently
\[
 \|\mathbf1_{[G^2/T,1]}(\widetilde C_c)u_-\|
       \le (G^2/T)^{-1/2}\|\delta_b\|=O(T^{1/4}/G).
\]
Put \(v_m=\mathbf1_{(\varepsilon,G^2/T)}(\widetilde C_c)v\) and \(v_h=\mathbf1_{[G^2/T,1]}(\widetilde C_c)v\). The full physical score is therefore
\[
 H=\langle u_-,v_m\rangle-\langle b_{\rm aug},v_m+v_h\rangle
        -M_*\langle j,v_l\rangle+O(T^{1/4}/G+1).           \tag{3}
\]
The very-low occupation, threshold and prefix have been accounted for in (2). The debit tested on \(v_m+v_h\) uses this signed projected receiver and has no automatic sign. This is a bound on portions of the whole score, not separate deletions of the Schur, annular or original activity terms. The physical identities use no visit or centered constant mass premise. Through the original R272 whole-score equivalence, (3) gives another joint test on the assigned subclass; the remaining signed upper bound is open.

## Paying the lowest band with a rank-one constant term

One can pay all of the lowest band's *signed* score by using the operator
\[
 C_{\gamma}=\widetilde P(Q_c+\gamma jj^*)\widetilde P,\qquad \gamma=T^{-1}.
\]
This is a positive contraction on \(\widetilde N\). It is used only in the physical-score comparison. On its spectral band \(v_l^\gamma=\mathbf1_{[0,\varepsilon]}(C_\gamma)v\), the two exact bounds are
\[
 \|Q_cv_l^\gamma\|^2+\gamma|\langle j,v_l^\gamma\rangle|^2
       \le\varepsilon\|v_l^\gamma\|^2 .
\]
Substitution in (1) gives \(\langle D_{\rm aug},v_l^\gamma\rangle=O(T^{1/4}/G+1)\), because \(T\sqrt{\varepsilon/\gamma}=T^{1/4}/G\). The high state cut is still valid with the same \(\lambda_H=G^2/T\). At the true endpoint,
\[
 \langle u_-,C_\gamma u_-\rangle
      =\|Q_c\delta_b\|^2+\gamma\mu_b^2=O(T^{-1/2}),
 \qquad \mu_b=j^* f_b/2=O(1)
\]
on the critical class. Here \(j^*u_-=\mu_b\) by centering, and the last bound on \(\mu_b\) follows from the actual terminal energy identity and late speed. Define \(v_m^\gamma,v_h^\gamma\) at the same intermediate and high bands as in (3). The resulting single signed spectral test is
\[
 H=\langle u_-,v_m^\gamma\rangle
       -\langle b_{\rm aug},v_m^\gamma+v_h^\gamma\rangle
       +O(T^{1/4}/G+1).                                 \tag{4}
\]
The remaining debit still uses its actual signed receiver. This identity gives no sign for the high debit pairing by itself.

The [augmented pencil transfer](round-273-augmented-negative-receiver.md) also holds with \(C_\gamma\) for \(r\ge1/T\). Its witness \(z\) has \(\|z\|\ll\|P_rw\|\), and the additional form \(\gamma|\langle j,z\rangle|^2\ll r\|P_rw\|^2\) has the same bound as its original \(Q_c\) form. Thus a decision-scale failure still forces \(C_\gamma\) receiver mass at a fixed multiple of \(1/T\). This necessary concentration includes frequencies below \(\varepsilon\). Equation (4) pays their joint signed score, and does not exclude receiver norm there.

In-memory interval checks reused the [R271 genuine orbit](../../research/paley-271-schur-terminal-activation-check.py) at \(p=53,181\) with \(\eta=119/1000\) and \(p=97,389\) with \(\eta=1/200\). They checked (1) and the decomposition (4), with its two error bounds, at each input. For the latter test the isolated lowest-band scores were enclosed near \(-0.00082997,0,0.14190270,0.03132343\), respectively, with absolute enclosure below \(2.3\cdot10^{-123}\) at \(181\). The \(389\) cut used 4096-bit balls and the [R272 preconditioned sign iteration](../../research/paley-272-signed-annulus-defect-pairing-check.py). These scores directly concern the exact finite inputs. The asymptotic prices come from the analytic norm estimates.
