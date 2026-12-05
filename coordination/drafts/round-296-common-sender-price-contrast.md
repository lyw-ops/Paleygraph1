# The common sender in the translated row price

Use the original R283 and R296 physical data on the genuine qualifying prime class, with \(\psi=a_{\rm keep}U\), \(U=A_b-A_{a_0}\), \(Y=-K\psi\), \(N=T^{1/4}\), \(G=\log(2+T)\), and \(S=\operatorname{supp}g\) off the mark. Keep the original row prices \(\pi_i\), timed warm debit \(\beta_i\), threshold \(\theta\), all cuts and the signed rectangle. The prime limsup is at every sufficiently large fixed \(M\). This draft gives a comparison for the translated price test and awaits independent review. [Original charges](../../research/gpt-independent-audit-283.md) · [Physical sender and deep row split](../../research/gpt-physical-sender-squared-receiver-mass-296.md)

## One signed sender carries the extra price on every row

In the original notation put
\[
 P_0=m_0u_2\mathbf1_{\mathcal P^c\cap\{W>G^3|F|\}},
 \qquad C_{\pi}=B-(1-m_0)u_2-P_0 .
\]
Set \(R_i^\pi=\pi_i-\theta-\beta_i\) and write the original deep row coefficient as
\[
 A_i=m_0-\Gamma_{R_i}-\mathbf1_{r_i\le M\theta}m_0\mathbf1_X .
\]
The common sender \(P_0\) lies in the portion where both \(\Gamma_{R_i}\) and the rectangle vanish, for **every** \(i\in S\). Define \(d_i=[K(A_i u_2-P_0)]_i\). The original price gives the exact identity
\[
 R_i^\pi=-(KC_\pi)_i+d_i \quad(i\in S).                                  \tag{1}
\]
The prefix and the deep terms have opposite signs in \(C_\pi\). Also \(\|KC_\pi\|_\infty\le3\theta/4\). Indeed \(B\) has the original \(\theta/4\) entrywise budget, and the nonnegative deep coefficient \((1-m_0)+m_0\mathbf1_{\operatorname{supp}P_0}\) is bounded by one and has budget \(\theta/2\).

For all sufficiently large primes at fixed \(M\), one has
\[
 |d_i|\ll_\eta r_i/M\quad(i\in S).                                        \tag{2}
\]
For \(r_i>M\theta\), the remaining deep multiplier lies in \([0,1]\), so \(|d_i|\le\theta/2<r_i/(2M)\). For \(r_i\le M\theta\), the donors with \(W\le G^3|F|\) have coefficient \(m_0\mathbf1_{|F|>h_{R_i}}\). Kernel flatness and \(\sum_{|F|>h}u_2\le\|u_2\|_2\|F\|_2/h\) give \(O_\eta(r_i^2/(M^2\theta))\). The time-rejected donors outside \(\mathcal P\) have been assigned exactly to \(P_0\) in (1). On the time-rejected donors inside \(\mathcal P\), those with \(m_0\le 1/G\) cost at most \(\theta/(2G)\), and those with \(u_2>Mt_1\) cost at most \(\theta/(2M)\). Every other nonzero contributor satisfies the original \(X\) tests for large \(p\) at fixed \(M\). In fact \(A_{a_0}<M^3|U|/G^2\) follows from \(\gamma>1/G\) and the two occupation inequalities. With \(M^3/G^2<1\), \(U=u_2-A_{a_0}\) is positive and \(A_{a_0}<M^3u_2/G^2\). The original rectangle cancels this coefficient on \(r_i\le M\theta\). This proves (2), uniformly over the original depth blocks.

In particular, \(\|\mathbf1_S d\|_2\ll_\eta N/M\). On \(S_1=\{i\in S:r_i\le t_1\}\) the stronger pointwise statement is \(\|d\|_{\infty,S_1}\ll_\eta\theta/M\), since \(t_1\ll_\eta\theta\) by the terminal upper energy bound. Here \(B=0\) because \(u_1=A_b=r\) and \(u_1-A_{a_0}=U>0\), and \(u_2=0\). Thus \(C_\pi\) vanishes on \(S_1\). Define \(Q_+^0=(I-J+K)/2\), where \(J\) is the constant projection. For any \(d_{\rm sh}\) and any pair \(i,j=i+d_{\rm sh}\) in \(S_1\),
\[
 R_i^\pi-R_j^\pi
  =-2\big((Q_+^0C_\pi)_i-(Q_+^0C_\pi)_j\big)+d_i-d_j.                    \tag{3}
\]
Indeed \(K=2Q_+^0-I+J\), the two physical entries of \(C_\pi\) vanish, and the constant cancels. On the directed overlap of any subset of \(S_1\) with its shift, the counting norm of the last term is \(O_\eta(N/M)\). Applying an absolute-value threshold and a cap keeps this bound on the norm of the clipped amplitudes, by the 1-Lipschitz property. Finite shifts may be chosen from the same trajectory after observing the prices.

## The source left after subtracting the common correction

Write \(\mathcal C\) for the original high set, \(L=(E\cup\mathcal C)^c\), \(h=m_0\mathbf1_{\mathcal C}U\), and \(F_{\rm lo}=F\mathbf1_{|F|\le q_0}\). The auxiliary sender \(\widetilde\psi=\psi-C_\pi+h\) admits the exact identity
\[
 \widetilde\psi=U+P_0-(1-m_0)u_0-F_{\rm lo}
                  -m_0\mathbf1_LU-(a-a_{\rm keep})U .                   \tag{4}
\]
This follows by substituting \(m_0U=U+B-(1-m_0)(u_0+u_2)-F_{\rm lo}\) and splitting \(E^c=L\sqcup\mathcal C\). In particular no projection has been moved through a mask.

On \(\operatorname{supp}P_0\), \(m_0u_2\le |F|+|U|\) and the sites belong to \(L\). The accepted time rejection and low-set bounds therefore give a normalized prime limsup \(O_\eta(M^{-1})\) for \(\|P_0\|_2\). The other four corrections on the right of (4) use the original shallow, clipped-prefix, low-set and endpoint-occupation bounds, with the same normalized rate. The exact midpoint identity controls \(Q_+^0U=Q_+^0(x_{b+1}-x_b-x_{a_0+1}+x_{a_0})\) with subscale counting norm. Consequently
\[
 \limsup_{p\ {\rm qual}}N^{-1}\big(\|\widetilde\psi-U\|_2+
                                   \|Q_+^0\widetilde\psi\|_2\big)
 \ll_\eta M^{-1}.                                                       \tag{5}
\]
Uniformly on \(S\), \(|Kh|\ll_\eta\theta/M\) by the high-set first-norm bound and kernel flatness. For sufficiently large fixed \(M\), \(q_1\ge t_1\), so \(h=0\) on \(S_1\). On the fully retained rows in \(S_1\), \(\widetilde\psi=\psi=U\) and
\[
  g_i+\pi_i+(KC_\pi)_i-\widetilde\psi_i
  =d_i-(\Omega_i-\beta_i)-[x_{a_0}(i)]_+ .
\]
The latter two terms have combined counting norm \(O_\eta(1+N/G)\) on \(S\) by the timed occupation estimate and the first cold step. Hence the translated contrast of this adjusted target is \(O_\eta(N/M)+O_\eta(1+N/G)\) on those pairs, in prime limsup.

The same rate holds locally for the original source after subtracting \(C_\pi\), even without restoring \(h\). Indeed \(2Q_+^0 h=h-Jh+Kh\), and on pairs in \(S_1\) the translated \(h-Jh\) is zero. Write \(I_{\rm sh}=\{i:i,i+d_{\rm sh}\in S_1\}\). For every symmetric positive-frequency set \(\mathcal F\) with \(|\mathcal F|\le T^{3/2}/G^2\), (5) implies
\[
 \limsup_{p\ {\rm qual}} N^{-1}\!
 \sup_{d_{\rm sh},\,\mathcal F}
 \big\|\mathbf1_{I_{\rm sh}}(I-T_{d_{\rm sh}})
                  (Q_+^0-P_{\mathcal F})(\psi-C_\pi)\big\|_2
 \ll_\eta M^{-1}.                                                       \tag{6}
\]
The packet deletion costs \(O_\eta(\theta/G)\) per entry by flat Fourier columns and \(\|\psi-C_\pi\|_2\ll N\), hence \(O_\eta(N/G)\) on \(I_{\rm sh}\). This also bounds the change in (3) when using \(Q_+^0-P_{\mathcal F}\) on \(C_\pi\). Thus any extra-price contrast of order \(N\) on the middle pairs uses the same positive-sector field of \(C_\pi\) that enters the original sender. The contrast remaining after subtracting this common field is subscale in the iterated limit. The signed joint first gate still carries the original full warm debit and the residual bank against its own pooled credit. [Timed occupation](../../research/gpt-independent-audit-277.md) · [Low-set estimate](../../research/gpt-independent-audit-280.md) · [Endpoint occupation and bank](../../research/gpt-independent-audit-295.md)

## Finite replay

The genuine \(p=389\) control uses a nonzero clipped prefix, an empty deep donor set and the same illustrative lag width two as the earlier contrast fixture. At \(M=4\), sixteen receivers are fully retained middle rows. At 1024-bit Arb precision the independently projected prefix accounts for the full extra-price difference on all 240 directed distinct pairs. The four pairs at shift \(54\) have unadjusted squared contrast about \(1.9234453\cdot10^{-5}\). Its disappearance after subtraction follows from (3), with \(d_i=0\) on this fixture. The coordinate checks of (4) and the pair equalities enclose zero within \(10^{-50}\). The original R296 model replay supplies a separate exact check of the deep coefficient and the three donor branches on rational inputs. [Arb replay](round-296-common-sender-price-contrast-check.py) · [Deep donor model](../../research/paley-296-physical-sender-squared-receiver-mass-check.py)
