# Decision-size energy in the original sender's middle depth band

Use the genuine qualifying family, the original \(a=a_0\), \(b=4T\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(U=A_b-A_a\), and \(H=\|g\|\ge\varepsilon N\). Keep the original receiver, the R280 time set and sender band, and the corrected R295 mask \(a_{\rm keep}\). Constants can depend on the fixed endpoint energy constants and on \(\varepsilon\). This draft transfers a depth-spread condition from the cold terminal activation to the actual endpoint difference and to the original masked sender at sufficiently small fixed \(\eta\). It awaits independent review. [Terminal depth spread](round-296-terminal-depth-phase-exclusion.md#a-necessary-spread-of-the-true-terminal-negative-depths) · [Original R280 band](../../research/gpt-independent-audit-280.md#band-cut-adjoint-and-the-true-time-rejection) · [Original R295 sender deletion](../../research/gpt-independent-audit-295.md#optional-draft-3--common-sender-orientation-and-squared-receiver-mass)

## Pay the small depths of the actual endpoint difference

For any diagonal \(m\) with \(|m_i|\le1\), the joint physical lag reference with integer \(1\le L\le a/8\) gives a real \(U_L=A_{s_L+b-a}-A_{s_L}\), \(s_L\in[a-L,a)\), with
\[
 \|m(U-U_L)\|\ll\sqrt L,\qquad
 \|mU_L\|_1\ll\sqrt n\,N^{1/2}L^{-1/4}.
\]
Here the light bound is taken on the **original** \(mU\). The reference selects one jointly shifted pair with controlled means, using the same-floor lag loss. No price or mask is formed on the shifted pair. [Joint physical lag construction](round-296-price-weighted-receiver-first-norm.md#replace-the-two-state-samples-with-one-jointly-selected-physical-lag)

The scalar map \(u\mapsto\min(|u|,\tau)\) is 1-Lipschitz. Thus
\[
\begin{aligned}
 \|\min(|mU|,\tau)\|
 &\le \|m(U-U_L)\|+\sqrt{\tau\|mU_L\|_1}\\
 &\ll \sqrt L+\sqrt{\tau\sqrt n}\,N^{1/4}L^{-1/8}.
\end{aligned}
\]
For \(\tau=\kappa/T\) with sufficiently small fixed \(\kappa>0\), take \(L\asymp \kappa^{4/5}N^2\) within the allowed range. This proves the uniform bound
\[
              \|\min(|mU|,\kappa/T)\|\ll \kappa^{2/5}N .                 \tag{1}
\]
In particular the actual coordinates of \(mU\) of magnitude below \(\kappa/T\) have this norm bound. The shifted reference is used under the Lipschitz estimate, so no identification of the reference's small coordinates with the original ones is needed.

## An energy band for the unmasked endpoint difference

On the original receiver \(U_i=A_b(i)-A_a(i)\ge g_i+\theta+\Omega_i\). Hence \(\|U\|\ge H\), and zero-start growth and the terminal energy give \(\|U\|\ll N\). The cold positive phase has \(\|P U\|=\|P(\delta_b-\delta_a)\|\ll N^{-1/2}\), where \(P=Q_+^0\). Also \(|U(0)|\ll N^{1/4}\) by the actual early and late marked bounds. [Endpoint phase and inherited bounds](../../research/gpt-independent-audit-280.md#schur-energy-normalization-and-support)

For a fixed \(\Lambda\) define the bulk band
\[
 \mathcal D=\{i\ne0:\ \kappa/T\le|U_i|\le\Lambda/\sqrt T\}.
\]
The number of bulk sites above \(\Lambda/\sqrt T\) is \(O(\sqrt n/\Lambda^2)\). Choose \(\Lambda\) large depending only on the fixed energy bounds and the Paley flatness constant so that the compression of \(P=(I+K-J)/2\) to this high set is at least \(I/4\). Write \(U_h,U_m,U_\ell\) for the restrictions to the bulk high, middle and light sets. Then
\[
 \tfrac12\|U_h\|\le\|P U\|+|U(0)|+\|U_m\|+\|U_\ell\| .
\]
Since \(\|U\|\ge\varepsilon N\), (1) with \(\kappa\) sufficiently small gives \(\|U_m\|\ge c_\varepsilon N\) for large primes. In particular a decision-size squared norm and \(\gg_\varepsilon \sqrt n\) sites are in the band for the true unshifted \(U\). This assertion is about the difference, so negative depths already present at the prefix do not by themselves certify it.

The same argument applies to any \(V=mU\) with \(\|V\|\ge dN\): if \(\|P V\|\le dN/8\), it gives decision-size band energy for \(V\), with \(\kappa\) chosen for \(d\). In particular a mask losing this band at fixed positive norm must create a positive-sector defect. Indeed \([K,m]U=(I+K)(mU)-m(I+K)U\), and both \(\|J(mU)\|\) and \(\|(I+K)U\|\) are \(O(N^{1/4})\) by the early mean and endpoint phase. Thus this alternative is equivalently an order-\(N\) commutator on the true input.

## Transfer the band through the original mask at small fixed \(\eta\)

Let \(q_0=M^{-3}/T\), \(q_1=M/(4\sqrt T)\), and \(E=\mathcal P\cap\{q_0<s'\le q_1\}\), with \(s'=r=-x_b|_S\) on \(S\) and \(|U|\) elsewhere. Take \(M\) sufficiently large at fixed \(\eta\). The actual R280 low set has \(\limsup_p\|U_L\|/N\ll_\eta M^{-1}\). The high R280 set can meet \(\mathcal D\) only on \(S\) with \(r>q_1\). Its contribution in the band is \(O(\Lambda N/M)\), because there are \(O(\sqrt n/M^2)\) such sites and \(|U|\le\Lambda/\sqrt T\). Consequently \(U|_{\mathcal D\cap E}\) retains the decision-size norm as \(M\) grows.

Use the unchanged prefix clip \(B_{\rm clip}\), the actual split \(A_b=u_0+u_1+u_2\), \(t_0=(TG^2)^{-1}\), \(t_1=\max(t_0,2L_K\|A_b\|^2/(\eta(b-a)))\), and \(F=u_1-A_a+B_{\rm clip}=\gamma(u_1-A_a)\). The cutoff \(m_0=\gamma\mathbf1_{\{|F|>q_0\}}\) is the original one.

On \(\mathcal D\cap\{u_2>0\}\), the squared norm of \(U\) is at most
\[
 \frac{\Lambda^2}{T}\frac{\|A_b\|^2}{t_1^2}
       \ll_\varepsilon \Lambda^2\eta^2 N^2 ,
\]
using \(\|A_b\|\ge H\) and \(L_K\) bounded below by the column norm of \(K\). On \(\mathcal D\cap\{u_2=0\}\), one has \(u_1-A_a=U-u_0\) and \(B_{\rm clip}\le|U|+u_0\le\Lambda/\sqrt T+t_0\). With \(\|B_{\rm clip}\|_1\le \eta(b-a)/(4L_K)\), its squared norm on these rows is \(O(\Lambda\eta N^2)\). Also \(\|u_0\|\ll N/G\).

On the rows passing \(|F|>q_0\), \(|U-m_0U|\le B_{\rm clip}+u_0\). On the other rows of the same band with \(u_2=0\), use \(|U|\le B_{\rm clip}+u_0+q_0\), where \(q_0\le(M^{-3}/\kappa)|U|\) on \(\mathcal D\). Combining the disjoint estimates and the R295 keep deletion \(\|(m_0\mathbf1_E-a_{\rm keep})U\|\ll_M T^{7/40}=o(N)\) gives
\[
 \limsup_{p\ {\rm qual}}\frac{\|(\psi-U)|_{\mathcal D}\|}{N}
 \ll_\varepsilon \sqrt{\Lambda\eta}+\Lambda\eta+
                          \frac{1}{\kappa M^3}
                +O_\eta((1+\Lambda)/M),\qquad \psi=a_{\rm keep}U .        \tag{2}
\]
The constants used for the first two terms, and the aperture \(\kappa,\Lambda\), can be chosen before \(\eta\) and \(M\). No price clip is recalculated. Choose \(\eta>0\) sufficiently small depending on \(\varepsilon\) and the fixed energy constants, then \(M\) sufficiently large, retaining the original prime-first order. Removing \(\{u_2>0\}\) from \(\mathcal D\) costs \(O_\varepsilon(\Lambda\eta N)\) in the true \(U\) norm, by the same estimate used in (2). Equations (1)–(2) therefore give
\[
 \sum_{\substack{i\ne0,\ A_b(i)\le t_1\\ \kappa'/T\le|\psi_i|\le\Lambda/\sqrt T}}
                      |\psi_i|^2\gg_\varepsilon N^2                    \tag{3}
\]
for a sufficiently small fixed \(\kappa'>0\), by applying (1) to the actual mask once more. There are \(\gg_\varepsilon\sqrt n\) original masked senders in this band before any use of the signed deep rectangle. The signed price and every original correction remain in the first gate. The band norm supplies no pointwise signed receiver deficit or sign bound for the residual bank.

## Finite replay

The 1024-bit Arb replay checks the original signed endpoint phase, clipping under a true jointly shifted lag, the high-set compression, and the rowwise mask-loss majorant. It uses the \(p=389\) and \(p=2069\) genuine fixtures, \(M=4\), one illustrated prefix shift, and the two illustrative endpoint lags to exercise the keep rule at these sizes. The upper band edge is placed at the finite flatness cutoff.

| Prime | Original band rows | Original band norm | Kept band norm | Norm of transfer loss | Certified loss bound |
| --- | ---: | ---: | ---: | ---: | ---: |
| 389 | 104 | 0.708272 | 0.684097 | 0.174786 | 0.256147 |
| 2069 | 494 | 0.706067 | 0.690645 | 0.132723 | 0.208418 |

The finite replay exercises the retention and loss decomposition. The growing-prime lower bound uses the analytic aperture, mask budgets and prime-first limit in (1)–(3). [Replay script](round-296-original-masked-sender-middle-band-check.py)
