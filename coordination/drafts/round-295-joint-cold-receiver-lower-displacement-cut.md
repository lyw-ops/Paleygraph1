# The common lag test can discard displacements below a fixed multiple of \(T^{-1}\)

Use the genuine R294 decision family, both cold and warm zero starts, original receiver \(v=g/H\) with \(H\ge\varepsilon N\), both original lag blocks and the complete price. Write \(N=T^{1/4}\), \(a=\lfloor\sqrt T\rfloor\), \(b=4T\), \(\ell=b-a\), \(G=\log(2+T)\), and \(q=\lfloor a/G\rfloor\). The auxiliary times below supply a reference state for an estimate on the original blocks. Take qualifying primes at fixed parameters before taking any outer limit. This draft awaits independent review. [Original signed comparison](../../research/gpt-independent-audit-294.md) · [Previous upper displacement cutoff](round-295-joint-cold-receiver-fourth-moment-depth-cut.md)

On the cold orbit write \(\delta_t=x_{t+1}-x_t\), \(u_s=x_{s+\ell}-x_s\), and \(\mu_t=\frac12\langle j_*,\phi^0(x_t)\rangle\) with \(j_*={\bf1}/\sqrt n\). The genuine negative Fourier projector is \(Q=Q_-^0\). As before, \(P_Z^-\) projects onto the negative Fourier vectors supported on the set \(Z\) of persistently nonpositive off-mark sites between \(a\) and \(b\). Set \(m_s=P_Z^-u_s\), \(z_s=(Q-P_Z^-)u_s\), and \(d_s(i)=(|u_s(i)|^2+|m_s(i)|^2)^{1/2}\).

## Find a nearby actual lag with bounded first norm

Use \(L=\lfloor c a\rfloor\) with \(0<c<1/8\) fixed and \(I_c=[a-L,a-1]\). The genuine late states occurring in \(I_c+\ell\) have \(\|x_t\|\ll N\) and \(\|\delta_t\|\ll N^{-1}\), by terminal energy and the true cold speed. The single-step mean identity gives \(\mu_t^2=1-\langle x_t,\delta_t\rangle-\|\delta_t\|^2\), hence \(\mu_t=O(1)\) on this late range. The constant here can be taken uniform in \(c\). [Terminal mean and speed](../../research/gpt-independent-audit-285.md)

The exact two-time midpoint loss retains the squared mean difference. Put \(\Delta\phi_s=\phi^0(x_{s+\ell})-\phi^0(x_s)\). Then
\[
 \|u_s\|^2-\|u_{s+1}\|^2
 =\|u_{s+1}-u_s\|^2+\tfrac12(\|u_s\|^2-\|K\Delta\phi_s\|^2)
 \ge 2(\mu_{s+\ell}-\mu_s)^2 .                                          \tag{1}
\]
Indeed \(\|K\Delta\phi_s\|^2=\|\Delta\phi_s\|^2-|\langle j_*,\Delta\phi_s\rangle|^2\) and the exact same-floor activation is 1-Lipschitz. The actual lag drift satisfies \(\|u_s-u_t\|\le 2\sqrt{2|s-t|}\), by nonexpansiveness and the cold growth bound from zero. Thus the sum of (1) over \(I_c\) is \(O(N\sqrt L)\). It follows that one true start \(t_0\in I_c\) has
\[
 |\mu_{t_0+\ell}-\mu_{t_0}|\ll c^{-1/4},\qquad
 \|u_{t_0}\|_1\le 2\sqrt n(\mu_{t_0+\ell}+\mu_{t_0})\ll\sqrt n\,c^{-1/4}.  \tag{2}
\]
The second step uses \(\phi^0(x)\ge |x|\) on the whole orbit, including the mark. This reference estimate uses only one true lag, for both original blocks simultaneously. [Two-time loss](../../research/gpt-independent-audit-285.md) · [Original lag drift and telescope](round-295-joint-cold-two-block-gram-overlap.md)

## Bound the projected lag where the observed displacement is small

Fix a small \(\alpha>0\), put \(h=\alpha/T\), and choose \(c=\alpha^{4/5}\). For sufficiently small \(\alpha\) and large qualifying primes, \(q\le L\). For any \(s\in[a-q,a]\), the mask \(D_s(h)=\mathbf1_{\{d_s\le h\}}\) satisfies
\[
 \|D_s(h)u_s\|
 \le \|\mathbf1_{\{|u_{t_0}|\le 2h\}}u_{t_0}\|+\|u_s-u_{t_0}\|
 \ll (h\sqrt n\,c^{-1/4})^{1/2}+N\sqrt c
 \ll N\alpha^{2/5}.                                                       \tag{3}
\]
For the first inequality, \(|u_s(i)|\le h\) on the mask. If \(|u_{t_0}(i)|>2h\), then \(|u_s(i)|\le |u_s(i)-u_{t_0}(i)|\). Else use the ordinary triangle inequality. The next bound is (2), using \(\sqrt n\asymp T N^2\). Constants in (3) are uniform in fixed sufficiently small \(\alpha\) as the prime tends to infinity.

Use the actual hard cold secant between \(s\) and \(s+\ell\), with masks \(R_s^+,R_s^-\) and \(\mathcal E_s=-\langle u_s,u_{s+1}-u_s\rangle\). The true mismatch bound is \(\|R_s^+Qu_s\|^2+\|R_s^-Q_+^0u_s\|^2\le2\mathcal E_s\). The decomposition \(Qu_s=R_s^-u_s+R_s^+Qu_s-R_s^-Q_+^0u_s\) has disjoint supports in its last two terms. Therefore
\[
 \|D_s(h)z_s\|\le \|D_s(h)u_s\|+\sqrt{2\mathcal E_s}+\|m_s\|.             \tag{4}
\]
Here \(\|m_s\|\le\|\delta_a\|+O(\sqrt q)\) by the previously paid exact zero modes at \(a\) and the same drift estimate. On each original aligned range \(I_f,I_h\), \(\mathbb E\mathcal E_s=O(\sqrt G)\), while at \(a\) it is \(O(T^{1/8})\). Hence
\[
 \max_{I\in\{I_f,I_h,\{a\}\}} \mathbb E_{s\in I}\|D_s(\alpha/T)z_s\|
 \ll N\alpha^{2/5}+N/\sqrt G+T^{1/16}+G^{1/4}.                            \tag{5}
\]
This pays a physical small-displacement mask against any uniformly bounded counting-norm test on these ranges. In particular the original endpoint term \(-\langle h_-,Qu_a\rangle\) may use only \(d_a>\alpha/T\) after paying the exact persistent zero modes. Its error is \(O_M(N\alpha^{2/5}+o(N))\). The bounded probe \(h_-\), the full price \(P_M^*\) and the spatial Gram \(e_J[\tau]\) enter the original comparison. Choose \(\alpha\) at each fixed \(M\) to make the normalized new error small. [Full-price endpoint form and original probe](round-295-joint-cold-lag-sign-gram.md)

## The receiver correlation now uses only an intermediate displacement range

Let \(\mathcal L_s v\) be the depth-dependent field from the previous fourth-moment cutoff, on its genuine row set \(F_s\). Its norm is uniformly \(O(1)\) for \(M\ge1\) by its pointwise estimate \(\|\mathcal L_s v-\mathbf1_{F_s}Kv\|\ll_\eta M^{-1/2}\). Taking \(\alpha=M^{-5/4}\) in (5) shows that on each original aligned block a qualifying family must satisfy
\[
 \frac1N\mathbb E_s
 \langle\mathbf1_{\{d_s>M^{-5/4}/T\}}\mathcal L_s v,z_s\rangle
 \ge \varepsilon/2-O_\eta(M^{-1/2})-o_{M,\varepsilon}(1).                 \tag{6}
\]
For a receiver band \(2^j\theta<r\le2^{j+1}\theta\), an edge in (6) now requires \(M^{-5/4}/T<d_s<h_j\). At each fixed \(M\), the common floor \(MT^{-5/4}\) is below the new lower cutoff for large primes. The fourth-moment upper cutoff therefore forces \(M\theta 2^{-2j}>M^{-5/4}/T\), hence \(r\le 2\theta(M^{9/4}\theta T)^{1/2}\ll_\eta M^{9/8}T^{-1/4}\). Thus (6) removes all larger depths from this signed receiver test. The intermediate signed work and the full-price first-gate estimate remain open. [Signed receiver test and upper cutoffs](round-295-joint-cold-receiver-fourth-moment-depth-cut.md)

## Finite replay

Use the genuine \(p=181\) cold pairs at starts \(0,1,2\) and lag \(18\). The inherited interval certificate gives \(P_Z^-=0\) on this fixture. The 1024-bit Arb replay checks the exact two-time loss and its constant-mode term, the telescope over starts \(0,1\), and the single-step mean identities. The selected reference starts at \(1\), with mean difference \(0.4480171717430\) and lag first norm \(10.86862676924\). For illustrative threshold \(0.12\), there are 31, 60 and 68 small rows at the three starts. The restricted negative lag norms are \(1.004147768124\), \(0.6833843496700\) and \(0.4490080974695\). Each satisfies the transfer and mismatch bounds. The equality residuals are enclosed below \(10^{-50}\) in absolute value. [Replay script](round-295-joint-cold-receiver-lower-displacement-cut-check.py)
