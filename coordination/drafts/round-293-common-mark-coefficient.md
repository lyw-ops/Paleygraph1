# Both signed works with the same actual mark coefficient

Use the genuine R292 decision class and its original retained state tests, physical chord, single receiver price, and pooled mark comparator. Limits take qualifying primes at fixed sufficiently large \(M\) first. This calculation moves the bank projection in time and awaits independent review. [R292 audit](../../research/gpt-independent-audit-292.md) · [Single marked trace](round-293-one-mark-trace.md)

## A moving exceptional direction

Write \(j=\mathbf1/\sqrt n\), \(p_0=e_0-j/\sqrt n\), and \(q_0=Ke_0\), so \(Kq_0=p_0\). Let \(d_s=D_s(0,0)\) be the marked entry of the genuine cold–warm chord and let
\[
 \chi_s=x_s(0),\quad u_s=(Kx_s)(0),\quad
 \phi_s=\sqrt{\chi_s^2+4},\quad
 \alpha_s=(\phi_s-d_s\chi_s)/2,\quad
 \zeta_s=q_0-d_s p_0.                                                \tag{1}
\]
Here \(\alpha_s\) is exactly the original mark intercept divided by two. Since \(\|p_0\|^2=\|q_0\|^2=1-1/n\) and \(\langle p_0,q_0\rangle=K_{00}=O(n^{-1/2})\), the norms of \(\zeta_s\) are bounded above and below for all sufficiently large primes. Let \(Q_s\) project orthogonally onto \(\zeta_s\) and \(P_s=I-Q_s\). At a terminal time without an outgoing step one may still define \(d_s\) from the two actual states there.

The exact-order tests \(b_j\) have variation \(\sum_j\|b_j\|=O_M(1)\) and common Fourier support of rank at most \(k\sqrt T\). Both \(q_0\) and \(p_0\) have coefficient modulus at most \(1/\sqrt n\) in counting-orthonormal Fourier space. Thus replacing every test by \(P_jb_j\) changes its aggregate physical window by at most \(O_M(\sqrt k\,T^{-3/4})\), using \(\sup_{j\le b}\|x_j\|\le\sqrt{2b}\). Define the bank adjoint by
\[
 \lambda_b=P_b b_b,\qquad \lambda_s=P_s b_s+P_s L_s^*\lambda_{s+1},\qquad
 h_s=Q_s L_s^*\lambda_{s+1},\qquad
 r_s=\langle\zeta_s,h_s\rangle/\|\zeta_s\|^2.                        \tag{2}
\]
In this formula \(h_s\) retains \(Q_s\lambda_{s+1}/2\), since the adjacent projections need not agree. More explicitly,
\[
 2r_s=\frac{(d_{s+1}-d_s)\langle p_0,\lambda_{s+1}\rangle
                 +\langle\zeta_s,D_sK\lambda_{s+1}\rangle}{\|\zeta_s\|^2}. \tag{3}
\]
The first term is exactly the change of projection at that time, using \(\lambda_{s+1}\perp\zeta_{s+1}\).

For any single terminal test, the loss of norm along the homogeneous backward recursion is at least
\[
 \tfrac12\|\sqrt{1-D_s^2}\,K\lambda_{s+1}\|^2+\|h_s\|^2
\]
at step \(s\), by the midpoint identity and orthogonal decomposition with \(P_s\). Telescope and superpose all injected tests in the counting space-time norm. The two sums of squares are \(O_M(1)\), uniformly for these changing projections. In particular \(\sum_s r_s^2=O_M(1)\). The same estimates pay the actual off-mark affine work at \(O_M(1)\) by the R289 ratio. [Exact chord and bulk ratio](../../research/gpt-signed-receiver-defect-289.md)

## Common coefficient and the sign of the budget

For the projected state tests, the exact telescoping of the genuine cold recurrence from zero gives bulk work, the direct work \(\sum_s\alpha_s\langle q_0,\lambda_{s+1}\rangle\), and the transfer \(\sum_s\langle x_s,h_s\rangle\). Because the true state is centered, (1) gives the pointwise identity
\[
 \langle x_s,\zeta_s\rangle=u_s-d_s\chi_s=2\alpha_s+(u_s-\phi_s).
\]
The last term has time norm \(O(T^{1/8})\) from the true scalar recurrence and the same-orbit secant bound. Pair it with \(r_s\) and restore the projected tests. The resulting signed bank representation is
\[
 B_{\mathcal H}=\sum_{s<b}\alpha_s\big(2r_s+\langle q_0,\lambda_{s+1}\rangle\big)
                   +O_M(1+T^{1/8}).                                 \tag{4}
\]
The coefficient is now the original positive mark intercept, with no inverse factor introduced for the bank.

Let \(\mu_s^{\rm cmp}\) be the original full comparator adjoint and \(L\) the original shortage. Its signed work is \(D_{\rm sep}=\sum_{s<m}\alpha_s\langle q_0,\mu_{s+1}^{\rm cmp}\rangle-L\). Thus the unchanged joint score equals
\[
 e_J[\tau]-L+\sum_{s<b}\alpha_s
 \big(2r_s+\langle q_0,\lambda_{s+1}\rangle
               +\mathbf1_{s<m}\langle q_0,\mu_{s+1}^{\rm cmp}\rangle\big)
 +O_M(1+N_T/G+T^{1/8}).                                              \tag{5}
\]
One may instead use the common-time ledger, gathering the bank tests at \(m\) and pulling the original late mark tests back to \(m\). Then (5) uses only \(s<m\) and the exact shortage \(L_m\). The signs of all tests, original budgets and true coupled trajectories are retained. [Common time m](round-293-common-time-window-and-comparator.md)

The square sum of the signed works displayed in (5) is \(O_M(1)\): \(\alpha_s\) is bounded, \(r_s\) has the stated square sum, and for either mark readout use \(\alpha_s^2/(1-d_s^2)=O(1)\) from the exact R289 scalar formula. Consequently the absolute work on any selected \(o(\sqrt T)\) times is subscale. It remains to bound the signed sum over the genuine qualifying family against the single shortage, including any cancellation between (3), the direct readouts and the pooled comparator.
