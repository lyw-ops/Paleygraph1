# The mean readout as an energy boundary term and a shallow signed sum

Use the genuine cold and warm orbits, the original cross-floor chord \(L_s=(I+KD_s)/2\), and the centered early probe \(u_s=P_{s,a}u_a\). Set \(a=a_0\), \(m=b-q\), \(N=T^{1/4}\), \(G=\log(2+T)\). Let \(\delta_s=x_{s+1}-x_s\), \(E_s=\|x_s\|^2\), and \(\mu_s=j_*^*\phi^0(x_s)/2\). All time and price probes are the original ones. All prime limits concern the qualifying class at fixed sufficiently large \(M\) before the outer limit. This draft awaits independent review. [Original mean and terminal comparison](round-296-full-marked-velocity-mean-blocks.md)

## The genuine cold mean is uniformly bounded away from zero

Let \(r_s=(Kx_s)(0)\). The true iteration and \(K^2=I-j_*j_*^*\) give
\[
 r_{s+1}=\tfrac12 r_s+\tfrac12\phi^0(x_s)(0)-\mu_s/\sqrt n .
\]
Since \(\|x_s\|\le\sqrt{2s}\) and \(\phi^0(x_s)(0)\ge2\), one has \(\mu_s=O(\sqrt T)\) for \(s\le b\), and \(r_{s+1}\ge r_s/2+1-O(T^{-1})\). Starting at \(r_0=0\) gives \(r_s\ge1-O(T^{-1})\) for \(1\le s\le b\). The flat column bound \(\sqrt n\max_i|K_{0i}|\le L_K=O(1)\) and \(\|x_s\|_1\le2\sqrt n\,\mu_s\) give
\[
 \mu_s\ge \mu_*>0\qquad(1\le s\le b)                                  \tag{1}
\]
for an absolute constant \(\mu_*\) and all sufficiently large primes. No monotonicity of the energy or of the mean is used. [Kernel bound and audited mean loss](../../research/gpt-independent-audit-276.md)

## The sector loss pays spatial restrictions of the mean

Write \(u_s^\tau=Q_\tau^0 u_s\) for \(\tau=\pm1\), and \(m_s=j_*^*D_su_s\). Centering gives
\[
 m_s=\sum_{\tau=\pm1}\langle j_*,(D_s-\tau I)u_s^\tau\rangle,\qquad
 \sum_{s=a}^{m-1}\sum_\tau\|\sqrt{I-\tau D_s}\,u_s^\tau\|^2
 \le2\|u_a\|^2 .
\]
For the second estimate the summand over \(\tau\) is \(\|u_s\|^2-\langle u_s,KD_su_s\rangle\), by cancellation of the two cross terms. This equals \(\|u_s\|^2-\|u_{s+1}\|^2+\|u_{s+1}-u_s\|^2\), and the homogeneous loss pays the last term. With any time weights \(w_s\), spatially selected sites \(B_s\) contribute mean work at most
\[
 O_M\!\left(\left[n^{-1}\sum_s |w_s|^2|B_s|\right]^{1/2}\right).        \tag{2}
\]
This uses the sector form of the summand. The same Cauchy–Schwarz calculation at each time bounds the squared time norm of every such restricted mean coefficient by \(O_M(1)\).

## Replace the true mean by a function of block endpoint energies

For a contiguous time block \(I=[l_I,r_I)\) of length \(h_I\), write
\[
 \lambda_I=\left(h_I^{-1}\sum_{s\in I}\mu_s^2\right)^{1/2},\qquad
 \eta_I=\left(1-\frac{E_{r_I}-E_{l_I}}{2h_I}\right)^{1/2}.
\]
The exact cold energy identity gives
\[
 \eta_I^2-\lambda_I^2=\frac{1}{2h_I}\sum_{s\in I}\|\delta_s\|^2.
\]
Thus \(\eta_I\ge\lambda_I\ge\mu_*\). By (1), Cauchy–Schwarz and the audited physical speed,
\[
 \sum_I h_I(\eta_I-\lambda_I)^2
 \ll \sum_{s=a}^{m-1}\|\delta_s\|^4\ll G .                            \tag{3}
\]
This estimate removes the kinetic term inside the square root on any partition. Also
\(\sum_{s\in I}|\mu_s-\lambda_I|^2\le2\sum_{s\in I}|\mu_s-\overline\mu_I|^2\), since the ratio of the two expressions for positive variance is \(2\lambda_I/(\lambda_I+\overline\mu_I)\).

Use the original dyadic blocks for the mean whose total within-block variance is \(O(N^2/G^2)\). Replace \(\mu_s\) by \(\eta_{I(s)}\) against \(m_s\) at cost \(O_M(N/G+\sqrt G)\). Within each block \(I\) keep only bulk sites outside the original receiver \(S\) with both \(|x_b(i)|<G/T\) and \(|x_s(i)|<G\eta_I/T\). Let \(\widetilde m_s\) be the sector sum on those sites. The terminal energy bound gives \(O(T^{5/2}/G^2)\) sites above its cap. The instantaneous cap omits at most \(2T\sqrt n\,\mu_s/(G\eta_I)\) sites, by the true first norm. The original hinge has \(|S|\ll_\eta T^{3/2}\) since \(-x_b(i)\ge\theta\) there. The mark costs one row. The sums \(\sum_s\mu_s^2\) and \(\sum_I h_I\eta_I^2\) are at most \(b\), the latter by telescoping \(E_{r_I}-E_{l_I}\) and using \(E_a\le2a\). Applying (2) with weights \(w_s=\eta_{I(s)}\) and using \(\sum_s\eta_{I(s)}\mu_s\le b\) yields
\[
 \sum_I\eta_I\sum_{s\in I} m_s
    =\sum_I\eta_I\sum_{s\in I}\widetilde m_s+O_M(N/\sqrt G).          \tag{4}
\]
One may also impose the same depth cap on the vector average of \(x_s\) over \(I\), because its first norm is at most \(2\sqrt n\,\lambda_I\le2\sqrt n\,\eta_I\). Thus the original receiver is excluded from this sector mean readout while its full charge stays in the terminal comparison.

Combining the replacements gives
\[
 \sum_{s=a}^{m-1}\mu_s m_s
   =\sum_{s=a}^{m-1}\widetilde m_s
       -\sum_I(E_{r_I}-E_{l_I})c_I
       +O_M(1+N/\sqrt G),\qquad
 c_I=\frac{\overline{\widetilde m}_I}{2(1+\eta_I)} .                  \tag{5}
\]
Indeed \((\eta_I-1)\sum_{s\in I}\widetilde m_s=-(E_{r_I}-E_{l_I})c_I\) exactly. The signed covariance in (5) uses only endpoint energies and the shallow leak of the original propagated probe. The retained sites are also determined by the block endpoint energies and the physical trajectory.

## The final energy correction joins the original terminal price

Order the blocks as \(I_1,\ldots,I_k\), with their internal boundaries \(t_i=r_{I_i}=l_{I_{i+1}}\). Let \(V_{\rm vel}\) be the original signed velocity work and \(w,L_m\) the original price-adjusted terminal probe and shortage. Summation by parts in (5) gives the full comparison
\[
 \begin{aligned}
 D_{\rm full}={}&
 \langle F_m,w+u_m\rangle-L_m-E_m c_{I_k}
 +V_{\rm vel}+\sum_{s=a}^{m-1}\widetilde m_s\\
 &+E_a c_{I_1}+\sum_{i<k}E_{t_i}(c_{I_{i+1}}-c_{I_i})
 +O_M(1+N/\sqrt G).
 \end{aligned}                                                       \tag{6}
\]
The original gated warm debit, threshold and both signed price probes enter exactly as before. Formula (6) explicitly couples the final energy correction to the paid terminal mismatch.

If the earlier \(A_T=a^{-2}\sum_{j=1}^a\|x_{a+j}-x_a\|^2\) test is small, use a partition with every \(h_I\) between \(a/2\) and \(a\) for the full interval, rounding to integers with uniform constants. The lag loss gives a variance bound \(O(a A_T)\) on this partition. Indeed divide pairwise variance by the minimum block length, then sum over lags \(j<a\) and telescope each true lag on the interval starting at \(a\). The physical lag loss pays the squared mean gap by \(\|x_{a+j}-x_a\|^2/2\). With these blocks the costs of the velocity and mean approximations are \(O_M(N\sqrt{A_T})\). Since \(|c_{I_k}|=O_M(1/N)\), the true late lag estimate lets one replace the first three terms of (6) by
\[
 \langle x_b,w+u_m-c_{I_k}x_b\rangle-L_m
\]
at cost \(O_M(1+N/G)\). Here \(\|F_m-x_b\|=O(1+N/G)\) and \(|E_m-E_b|=O(N^2/G)\). A uniform upper bound on the signed shallow leak and its energy covariance with this terminal term remains open. [Earlier kinetic criterion](round-296-full-marked-early-lag-velocity-test.md) · [Original terminal comparator](../../research/gpt-independent-audit-294.md)

## Finite replay

The 1024-bit Arb replay uses the genuine \(p=181\) marked fixture. It checks the marked-column recurrence, the physical mean lower bound on the available window, the sector loss, the energy identity, the kinetic correction bound, and the exact signed boundary rearrangement. Illustrative widths two, three and five include fixed and shorter final blocks. The actual centered mean is about \(0.0286230\). At width two the retained constant readout is \(0.0277064\), and its signed energy correction is \(-0.00571214\). The correction attached to the terminal end in the summation by parts is \(+0.00398122\). These finite identities include the original terminal price. They do not establish the uniform signed estimate in (6). [Replay script](round-296-full-marked-mean-energy-boundary-check.py)
