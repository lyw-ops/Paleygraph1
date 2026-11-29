# Signed price of negative-frequency compensation

Post-dispatch calculation for **cand:delayed-window-negative-tail**, pending independent review. Keep the genuine critical decision family, actual cold \(O_h\), compensated columns \(J'\), frozen \(D_f=aK(\nu Kf)\), \(w'=R_{J'}D_f\), and entire \(P_M^*\) of [R285](../../research/gpt-signed-cold-bulk-occupation-285.md). Use the real retained height \(F_i\), crossing set \(\mathcal Y\), and paid \(E_{\rm few}\) of [R286 (17)](../../research/gpt-signed-persistent-positive-visits-286.md). The qualifying-prime limsup at a sufficiently large fixed \(M\) precedes the \(M\)-limit. This extends the [pending sparse negative-frequency calculation](round-286-sparse-negative-frequency-compression.md) by recording a signed price on a larger frequency set.

## The signed price

Write \(d=Q_-O_h\), \(N_T=T^{1/4}\), \(U=A_b-A_{a_0}\). The actual endpoint and total-force compensation estimates give
\[
 \|R_{J'}d-U\|\ll_{\eta,\varepsilon} N_T/\sqrt G .                   \tag{1}
\]
Indeed, R284 (8) and the terminal speed give \(\|d-U\|\ll N_T/G+1+T^{1/16}\), and R285 (2), (5) give \(\|\Pi_{J'}d\|\ll T^{5/28}+N_T/\sqrt G\).

Let \(\Lambda\) be any possibly adaptive, conjugation-invariant subset of the negative frequencies with \(|\Lambda|\le m_*=o(\sqrt n)\). Let \(\mathcal F_\Lambda\) be the inclusion of their orthonormal counting-norm characters, \(P_\Lambda=\mathcal F_\Lambda\mathcal F_\Lambda^*\), and \(B_\Lambda=\mathcal F_\Lambda^*R_{J'}\mathcal F_\Lambda\). The spatial compression gives
\[
 B_\Lambda=I_\Lambda- (I_{J'}^*\mathcal F_\Lambda)^*
                   G_{J'}^{-1}I_{J'}^*\mathcal F_\Lambda,\qquad
 \|I_\Lambda-B_\Lambda\|\ll |\Lambda|/\sqrt n .
\]
This uses \(\|G_{J'}^{-1}\|\le4\) and the squared Frobenius norm \(|J'||\Lambda|/n\). Thus \(B_\Lambda^{-1}=I_\Lambda+O(|\Lambda|/\sqrt n)\). Define the real compensated adjoint
\[
 w_\Lambda=w'-e,\qquad
 e=R_{J'}\mathcal F_\Lambda B_\Lambda^{-1}\mathcal F_\Lambda^*w'.
\]
It remains in the negative sector, is zero on \(J'\), and is orthogonal to \(\Lambda\). The exact scalar lost and its first-order expression are
\[
 \begin{split}
 \langle e,O_h\rangle
 &=\langle\mathcal F_\Lambda^*w',
            B_\Lambda^{-1}\mathcal F_\Lambda^*R_{J'}d\rangle\\
 &=\operatorname{Re}\langle P_\Lambda w',P_\Lambda U\rangle
        +O_{\eta,\varepsilon}(N_T/\sqrt G+N_T|\Lambda|/\sqrt n).
 \end{split}                                                       \tag{2}
\]
The scalar is real, including when complex characters represent it. In the first equality the factor on the right is the *whole* projected occupation. In the second, use (1), \(\|w'\|=O(1)\) and \(\|d\|=O(N_T)\). This allows a signed deletion even when it would cost decision size in absolute value.

In the iterated limit the leading expression in (2) can also be evaluated with \(-aKv\) in place of \(w'\). For the spatial compensation part, \(\|P_\Lambda Q_- I_{J'}\|\le\sqrt{|J'||\Lambda|/n}\) and its coefficient vector is \(O(1)\) by the compression inverse. For the replacement \(D_f\mapsto-aKv\), use the actual estimate \(\|\nu Kf+v\|\) from R284 following (9). The two additional errors are bounded by \(O(N_T\sqrt{|\Lambda|/\sqrt n})\) and \(O_{\eta,\varepsilon}((\sqrt{e_M}+e_M)N_T)\), respectively, where \(e_M\) is the original R283 error. Thus the signed term amounts to a test between the original receiver and the negative-mode portion of the real endpoint difference.

## A stable relative time gate for the modified adjoint

Off \(J'\), each row of \(R_{J'}\mathcal F_\Lambda\) has norm \(O_{\eta,\varepsilon}(\sqrt{|\Lambda|/n})\). Its direct Fourier row has exactly that bound. The correction through \(G_{J'}^{-1}\) costs \(O(\sqrt{|J'|/n})\cdot4\sqrt{|J'||\Lambda|/n}\) by flatness. On \(J'\) the row vanishes. Hence \(\|e\|_\infty\le C_{\eta,\varepsilon}\sqrt{m_*/n}\) for sufficiently large primes, even for the enlarged cardinality allowance. In particular the original \(O_{\eta,\varepsilon}(G/\sqrt T)\) cap persists. Choose a common floor \(\lambda=C_{\eta,\varepsilon}\sqrt{m_*/n}\), so the same height row can be used before selecting any \(\Lambda\) of size at most \(m_*\).

Let \(\tau_p=G/\sqrt T\) and define \(F^\lambda\) by the original spatial mask and cold visits, replacing the R285 time threshold at site \(i\) by
\[
 \theta\min\{1,\max(|w'_i|,\lambda)/\tau_p\}.
 \tag{3}
\]
On sites with \(|w'_i|\ge\lambda\) this is exactly the original threshold. It fills additional time atoms only on the remaining sites, so \(F^\lambda\ge F\). The original discarded gross bound shows \(\sum_i|w_i'|(F_i^\lambda-F_i)=O_{\eta,\varepsilon}(N_T/G)\). By the layer-cake formula this also pays the change on any fixed measurable subset of the original level axis, including \(\mathcal Y\), when using the **original** \(w'\).

For the new adjoint \(|(w_\Lambda)_i|\le 2\max(|w_i'|,\lambda)\). On a time atom discarded by (3) one therefore has \(|(w_\Lambda)_i|\le C_{\eta,\varepsilon}\tau_p L_t(i)/\theta\), using its persistent sup cap on the saturated sites. The sum of discarded absolute weights is \(O_{\eta,\varepsilon}(N_T/G)\) by R285 (7). The two adjoints both vanish on \(J'\) and actual cold visits vanish on \(S\). Equations (1)–(3), the original relative gate compensation and the paid \(E_{\rm few}\) give the following full comparison:
\[
 U_{\mathcal Y}-V_{\mathcal Y}-P_M^*
   =\langle w_\Lambda,F^\lambda\rangle-P_M^*
      +\operatorname{Re}\langle P_\Lambda w',P_\Lambda U\rangle
      +O_{\eta,\varepsilon}(N_T/\sqrt G+N_T|\Lambda|/\sqrt n).
 \tag{4}
\]
A nonpositive signed spectral term up to \(o(N_T)\) makes the changed score a sufficient upper test. For \(|\Lambda|=o(\sqrt T)\) the earlier two-sided price follows even from the uniform adjoint Fourier bound. Equation (4) retains the full signed contribution when the larger allowance does not have that absolute price.

## Approximate periodicity on selected levels of the auxiliary height

Let \(d_1\mid n\) be a spatial period with \(d_1=o(\sqrt n)\), let \(\mathcal A\) average the translates by multiples of \(d_1\), and take \(\Lambda\) to contain the negative modes divisible by \(n/d_1\). For any measurable set of levels \(\mathcal L\), write \(h_\mathcal L(x)=|\mathcal L\cap[0,x)|\). Since \(w_\Lambda\) is negative-sector and orthogonal to the deleted periodic negative modes, \(\langle w_\Lambda,\mathcal A h_\mathcal L(F^\lambda)\rangle=0\). Thus those levels cost at most \(O(\|(I-\mathcal A)h_\mathcal L(F^\lambda)\|)\) in the shifted signed score. This covers an exactly common short period and also any approximately periodic accumulated level row with that norm \(o(N_T)\). The pointwise \(1\)-Lipschitz property of \(h_\mathcal L\) gives
\[
 \|(I-\mathcal A)h_\mathcal L(F^\lambda)\|^2
 \le\|(I-\mathcal A)F^\lambda\|^2 ,
\]
by expressing both squared distances as half the average of squared differences over the subgroup. This observation applies simultaneously to all measurable level subsets. In using it through (4), the signed spectral term is counted once and the full \(P_M^*\) remains. There is no assertion that the actual high-component levels satisfy approximate periodicity or that their signed spectral price is nonpositive.

## Finite checks

An in-memory 1024-bit replay used the actual R285 tapered occupation and the basic compensated adjoint on five archived allocations at \(p=53,97,181\). It tested all conjugate single-pair negative-mode cuts and an illustrative joint cut of up to three pairs on each allocation. It compared the exact Gram price with the real endpoint sum and its finite error bound, checked the eliminated modes and columns, and verified the enlarged relative gate budget for both adjoints. The 63 finite spectral prices include 34 positive, 16 negative and 13 zero values. These checks concern the algebra and gate accounting. The cardinality and normalized limits above follow from the analytic bounds.
