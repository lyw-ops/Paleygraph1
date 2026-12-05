# A spatial quantile test for the accumulated shallow mean

Use the genuine cold orbit \(x_s\), the original cross-floor chord \(L_s=(I+KD_s)/2\), and the centered early probe \(u_s=P_{s,a}u_a\). As before \(a=a_0\), \(m=b-q\), \(N=T^{1/4}\), \(G=\log(2+T)\), \(E_s=\|x_s\|^2\), and \(\mu_s=j_*^*\phi^0(x_s)/2\). Use actual cold continuation for the lagged data past \(b\) if necessary. The price and terminal probes still use only the original horizon. All estimates concern the genuine qualifying class, with the prime limit taken before the outer \(M\)-limit. This draft awaits independent review. [Physical mean–energy representation](round-296-full-marked-mean-energy-boundary.md)

## A time smoothing with controlled variation

Define
\[
 B_T=\frac1a\sum_{j=1}^{a}\sum_{s=a}^{m-1}|\mu_{s+j}-\mu_s|^2 .
\]
Choose \(h\in[\lceil a/2\rceil,a]\) for which the inner sum is at most \(2B_T\). Let
\[
 \eta_s=\left(1-\frac{E_{s+h}-E_s}{2h}\right)^{1/2},
 \qquad a\le s<m .
\]
The energy identity shows \(\eta_s^2=h^{-1}\sum_{j=0}^{h-1}(\mu_{s+j}^2+\|\delta_{s+j}\|^2/2)\). Thus it is a function of two physical energy readings and is at least the uniform positive mean lower bound. The argument for that lower bound also holds to \(b+a\), since \(b+a=O(T)\). If \(\lambda_s\) is the root mean square of the \(\mu_{s+j}\) on this window, the reverse triangle inequality in \(\mathbb R^h\) gives \(\sum_s|\lambda_s-\mu_s|^2\le 2B_T\). As in the block calculation, Jensen's inequality and \(\sum_{s=a}^{m+h-1}\|\delta_s\|^4=O(G)\) give \(\sum_s|\eta_s-\lambda_s|^2=O(G)\). The shifted windows have multiplicity at most \(h\) in this last estimate.

At consecutive clocks the change of \(\eta_s^2\) is
\[
 \eta_{s+1}^2-\eta_s^2
 =\frac{\mu_{s+h}^2-\mu_s^2}{h}
  +\frac{\|\delta_{s+h}\|^2-\|\delta_s\|^2}{2h}.
\]
Use the lower bound on \(\eta_s\), Cauchy–Schwarz with the chosen mean lag, and the global bounds \(\sum_{s\le m+h}\mu_s^2=O(T)\), \(\sum_{s\le m+h}\|\delta_s\|^2=O(\sqrt T)\). Since \(h\asymp\sqrt T\), this gives the two estimates
\[
 \sum_{s=a}^{m-1}|\eta_s-\mu_s|^2=O(B_T+G),\qquad
 \sum_{s=a}^{m-2}|\eta_{s+1}-\eta_s|=O(1+\sqrt{B_T}).                 \tag{1}
\]
The endpoint values \(\eta_a,\eta_{m-1}\) are \(O(1)\), by their energy formula and \(\|x_a\|+\|x_{m-1}\|=O(N)\). The second of these uses the original terminal energy and late speed. By the same-floor lag loss, \(B_T\le a A_T/2\) for the earlier average early-lag displacement \(A_T=a^{-2}\sum_{j\le a}\|x_{a+j}-x_a\|^2\). Thus \(B_T=o(N^2)\) holds on the branch \(A_T\to0\) and can also be tested independently of the full velocity criterion. [Earlier velocity estimate](round-296-full-marked-early-lag-velocity-test.md)

## The centered part of the accumulated defect is small

Put \(r_s=(D_s-K)u_s\) and \(m_s=j_*^*D_su_s\). The exact homogeneous update and \(K^2=I-j_*j_*^*\) give
\[
 r_s=j_*m_s+2K(u_{s+1}-u_s).
\]
Writing \(M_\eta=\sum_{s=a}^{m-1}\eta_s m_s\) and summing by parts gives
\[
 \sum_s\eta_s r_s-j_*M_\eta
 =2K\left(\eta_{m-1}u_m-\eta_a u_a
             -\sum_{s=a+1}^{m-1}(\eta_s-\eta_{s-1})u_s\right).
\]
Its counting norm is \(O_M(1+\sqrt{B_T})\) by (1). Also \(M_\eta=\sum_s\mu_s m_s+O_M(\sqrt{B_T+G})\) by the homogeneous loss of the original probe. Both bounds use signed quantities.

At each \(s\) retain the bulk outside the original receiver \(S\) with \(|x_b(i)|<G/T\) and \(|x_s(i)|<G\eta_s/T\). Call this set \(P_s\). Define the actual accumulated signed field in spatially normalized units by
\[
 R(i)=\sqrt n\sum_{s=a}^{m-1}\eta_s\mathbf1_{P_s}(i)r_s(i).
\]
The cut costs \(O_M(N/\sqrt G)\) in the spatial **mean absolute error**, which is stronger than a signed bound on the spatial average. Indeed
\[
 \frac1{\sqrt n}\left\|\sum_s\eta_s\mathbf1_{P_s^c}r_s\right\|_1
 \le \left(\frac2n\sum_s\eta_s^2|P_s^c|\right)^{1/2}
      \left(\sum_{s,\tau}\|\sqrt{I-\tau D_s}\,u_s^\tau\|^2\right)^{1/2}.
\]
Here \(r_s=-\sum_{\tau=\pm1}\tau(I-\tau D_s)u_s^\tau\), and the two weights at each site sum to two. As in the earlier shallow cut, the instantaneous cap omits at most \(2T\sqrt n\,\mu_s/(G\eta_s)\), and the terminal cap omits \(O(T^{5/2}/G^2)\). The original receiver and the mark omit \(O_\eta(T^{3/2})\) sites. The squared energy formula and time multiplicity bound \(\sum_s\eta_s^2=O(T)\), hence \(\sum_s\eta_s\mu_s=O(T)\). Cauchy–Schwarz in the normalized spatial norm for the uncut centered part now gives
\[
 \boxed{\quad
 \frac1n\sum_i\left|R(i)-\sum_{s=a}^{m-1}\mu_s m_s\right|
  \ll_M 1+\sqrt{B_T+G}+N/\sqrt G .
 \quad}                                                             \tag{2}
\]
The cut uses the original sector defect and leaves all original receiver charges in the terminal comparison.

## A positive-density site test keeps the terminal and velocity signs

Write \(\mathcal T=\langle F_m,w+u_m\rangle-L_m\) for the original price-adjusted terminal comparison and \(V_{\rm vel}=\sum_s\langle\delta_s,u_{s+1}-u_s\rangle\) for the original signed velocity. By (2) and the inherited full comparison,
\[
 \frac1n\sum_i
 \left|\mathcal T+V_{\rm vel}+R(i)-D_{\rm full}\right|
 \ll_M 1+\sqrt{B_T+G}+N/\sqrt G .                                     \tag{3}
\]
If \(B_T=o(N^2)\), every fixed interior spatial quantile of the local score \(\mathcal T+V_{\rm vel}+R(i)\) differs from \(D_{\rm full}\) by \(o_M(N)\). Indeed, any subset of at least \(\gamma n\) sites on which the local score is at most \(d\) gives \([D_{\rm full}-d]_+\) at most \(1/\gamma\) times the left side of (3). The reverse inequality follows from any such subset on which the local score is at least \(d\). On the branch \(A_T\to0\), the proved kinetic estimate also pays \(V_{\rm vel}\), so the required upper sign can be checked with \(\mathcal T+R(i)\) on any fixed positive-density subset. Conversely, a positive decision-size excess then forces the local score to be positive at the same scale on all but \(o(n)\) rows.

The spatial quantile criterion preserves the original combined sign and all price terms. The lag-smallness premise and a uniform upper bound on a suitable quantile still require proof.

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=181\) full marked fixture and \(h=2\). It checks the rolling energy and variation identities, the coordinatewise centered telescope, the omitted spatial error, and the quantile inequality with the original terminal comparison. The measured \(B_T\) is about \(0.0249050\), and the total variation of the energy weights is about \(0.180437\). The original centered mean is about \(0.0286230\), with spatial mean absolute deviation about \(0.221139\) for the retained field. The local median score is about \(-0.259079\), compared with \(-0.258994\) for the exact terminal, velocity and mean sum. The comparison is on the finite trace, including its actual omissions. The \(o(N)\) quantile claim uses the asymptotic premise in (3). [Replay script](round-296-full-marked-shallow-mean-quantile-check.py)
