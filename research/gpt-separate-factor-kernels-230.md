# R230 separate probability kernels for the canonical factors

A root-feasible trial from separate probability averages can have centered energy \(o(E)\) only if the kernels suppress opposite weighted Paley sectors and use shifts with almost no excess crossed overlap. The same conditions force a bulk negative part of squared norm \((1+o(1))\alpha^2 E\) in the projected factors. Its leading profile is explicit. In an active sector the root and energy tests also require a diverging number of near-root marks. These conclusions do not use an arithmetic estimate on the Paley signs.

## Setup and exact projection

Use the [R230 assignment](../coordination/missions/round-230/separate-factor-kernels.md) and the [R229 canonical normalization](gpt-canonical-factor-autocorrelation-229.md). Along eligible primes \(p\equiv1\pmod4\), let \(n=(p-1)/2\), \(T=\lceil n^{1/3}\rceil\), \(\delta=4T/(4T+2)\), \(\alpha=(1-\delta^2)/4\), \(j=\mathbf1/\sqrt n\), \(J=jj^{\mathsf T}\), and \(H=I-J\). The row group \(G=\widehat Q\) has root \(0\) and \(\tau_s f(i)=f(i-s)\). Convolution and norms use counting measure. The real self-adjoint Paley operator \(K\) commutes with translations and obeys \(K^2=H\) and \(Kj=0\).

Abbreviate the genuine canonical quantities by \(u=u_*\), \(w=\delta Ku\), \(h=Hu\), \(E=\|h\|^2\), \(g=g_*\), \(X=(u+w)/2\), and \(Y=(u-w)/2\). Then \(X,Y\) are nonnegative even factors of mass \(g\) in the \(j\)-normalization, \(XY=e_0\), \(g^2=1-\alpha E\), and \(\|w\|^2=\delta^2 E\). The entry bound \(\max_{ij}|K_{ij}|\le\sqrt p/n\) and \(\|u\|_1=2g\sqrt n\) give \(\|w\|_\infty=O(1)\). Off root \(u=|w|\), while \(u(0)=\sqrt{w(0)^2+4}\), so \(\|u\|_\infty=O(1)\) and \(X(0),Y(0)\asymp1\). Assume \(E\to\infty\) and \(E=o(T)\). Thus \(\alpha=o(\alpha E)\), \(\alpha E=o(1)\), and \(g\to1\). This includes the critical scale \(E\asymp\sqrt T\).

For arbitrary probability rows \(\pi_+,\pi_-\), put
\[
A=\pi_+*X,\qquad B=\pi_-*Y,\qquad v=A+B,\qquad X'=(I+\delta K)v/2,\qquad Y'=(I-\delta K)v/2 .
\]
Both projected factors have mass \(g\). Commuting the convolutions with \(K\) gives
\[
 C:=X'-A=\frac{(I+\delta K)B-(I-\delta K)A}{2}
      =(\pi_- -\pi_+)*(\alpha H+J/4)u
      =\alpha(\pi_- -\pi_+)*u,\qquad Y'-B=-C.                       \tag{1}
\]
The constant term cancels because the two kernel masses agree. Positivity of the probabilities gives \(\|C\|_\infty=O(\alpha)\). Reality of the rows suffices for the deductions. If evenness of the trial is required, reflection followed by averaging preserves both projected root entries, preserves bulk positivity when present, and cannot increase the centered norm.

## Root budget and sector separation

Use the unitary transform on \(G\). Write \(D_\sigma\) for the nontrivial frequencies with Paley eigenvalue \(\sigma\in\{+1,-1\}\), \(W(a)=|\widehat h(a)|^2\), and \(E_\sigma=\sum_{D_\sigma}W\). Let \(\chi_s(a)\) be the translation multiplier of \(\tau_s\), so \(m_\pi(a)=\sum_s\pi(s)\chi_s(a)\) and \(|m_\pi|\le1\). Write \(m_\pm=m_{\pi_\pm}\), and set
\[
L_\sigma(\pi)=\sum_{D_\sigma}W(a)(1-\Re m_\pi(a)),\qquad L(\pi)=L_+(\pi)+L_-(\pi).
\]
The R229 overlap is
\[
 R(s)=\langle Y,\tau_sX\rangle=1-\alpha\big(E-\langle h,\tau_s h\rangle\big).
\]
Write \(q_X(s)=X(s)/X(0)\) and \(q_Y(s)=Y(s)/Y(0)\). By evenness and \(X(0)Y(0)=1\), each ratio lies in \([0,R(s)]\subseteq[0,1]\). For either factor \(F\), write \(M_F(s)=R(s)-q_F(s)\). This subtracts the contributing mark at the root of the unshifted factor, so the remainder can include the other translated mark as well as the overlap away from both marks. For \(F=X\) use kernel \(\pi_+\), and for \(F=Y\) use \(\pi_-\). For these two choices respectively define
\[
\begin{aligned}
 t_X&=1-\mathbb E_{\pi_+}q_X=\alpha L(\pi_+)+\mathbb E_{\pi_+}M_X,\\
 t_Y&=1-\mathbb E_{\pi_-}q_Y=\alpha L(\pi_-)+\mathbb E_{\pi_-}M_Y .
\end{aligned}                                                       \tag{2}
\]
The equalities use \(\langle h,\tau_s h\rangle=\sum_{a\ne1}W(a)\Re\chi_s(a)\).

Suppose \(X'(0),Y'(0)\ge0\) and \(X'(0)Y'(0)\ge g^2\), as needed to normalize by \(g\) alone. By (1), the root product is \((1-t_X)(1-t_Y)+O(\alpha)\). Since \(0\le t_X,t_Y\le1\), the root test and arithmetic–geometric mean yield
\[
t_X+t_Y\le 2\bigl(1-\sqrt{1-\alpha E-O(\alpha)}\bigr)
         \le \alpha E+O\bigl(\alpha+(\alpha E)^2\bigr).
\]
All four sector losses and both overlap remainders are nonnegative. In particular
\[
L(\pi_+)+L(\pi_-)\le E+O(1+\alpha E^2)=(1+o(1))E.                  \tag{3}
\]

Assume further \(\|Hv\|^2=o(E)\). Write \(c=(1+\delta)/2\) and \(d=(1-\delta)/2\), with \(c\to1\), \(d=O(\alpha)\). On \(D_\sigma\), the multiplier of \(h\) in \(Hv\) is \(c m_\sigma+d m_{-\sigma}\). The triangle inequality and \(\sum W=E\) give
\[
 \sum_{\sigma}\sum_{D_\sigma}W|m_\sigma|^2=o(E),\qquad
 L_\sigma(\pi_\sigma)=E_\sigma+o(E).
\]
The second estimate uses Cauchy–Schwarz on \(\sum_{D_\sigma} W\Re m_\sigma\). Combine with (2)–(3) to obtain
\[
\begin{aligned}
 L_-(\pi_+)+L_+(\pi_-)&=o(E),\\
 \sum_{\sigma}\sum_{D_\sigma}W|1-m_{-\sigma}|^2&=o(E),\\
 \mathbb E_{\pi_+}M_X+\mathbb E_{\pi_-}M_Y&=o(\alpha E),\\
 t_X=\alpha E_++o(\alpha E),\qquad &t_Y=\alpha E_-+o(\alpha E).
\end{aligned}                                                       \tag{4}
\]
The second line follows from \(|1-m|^2\le2(1-\Re m)\). The corresponding mean squared phase displacement under the kernel equals \(2L_\sigma(\pi_{-\sigma})\), so preservation occurs for typical shifts in the averaged weighted sense, as well as for their averaged multiplier. These estimates require no projected bulk positivity. They measure both sectors on the scale \(E\). They imply relative separation on a subsequence with \(E_\sigma\gtrsim E\) in the sector being tested.

In physical space the two overlap remainders in (4) equal
\[
 \mathbb E_{\pi_+}M_X=\sum_{i\ne0}A_iY_i,\qquad
 \mathbb E_{\pi_-}M_Y=\sum_{i\ne0}B_iX_i.                           \tag{5}
\]
The second identity uses \(R(-s)=R(s)\). The root estimate also becomes sharp. By (1) and (4),
\[
 X'(0)Y'(0)=(1-t_X)(1-t_Y)+O(\alpha)=g^2+o(\alpha E),
 \qquad \rho:=\sqrt{X'(0)Y'(0)}=g+o(\alpha E).                       \tag{6}
\]

## The bulk defect and its repair cost

Equation (4) gives \(\|\pi_+*h-P_-h\|=o(\sqrt E)\) and \(\|\pi_-*h-P_+h\|=o(\sqrt E)\), where \(P_\sigma=(H+\sigma K)/2\). In (1) this identifies the signed correction:
\[
 \|C-(\alpha/\delta)w\|=o(\alpha\sqrt E).                             \tag{7}
\]
Let \(X_b=\mathbf1_{G\setminus\{0\}}X\), \(Y_b=\mathbf1_{G\setminus\{0\}}Y\), \(N_X=(X')_-\), and \(N_Y=(Y')_-\), with \(x_-=\max(-x,0)\). Root feasibility gives \(N_X(0)=N_Y(0)=0\). Replace \(C\) in the bulk by \((\alpha/\delta)w\). At a bulk site with \(X_i>0\), one has \(w_i=X_i\) and \(Y_i=0\). The replacement then gives negative parts \(0\) and \(((\alpha/\delta)X_i-B_i)_+\). The squared error in the second against \((\alpha/\delta)X_i\) is
\[
 \min\{(\alpha/\delta)X_i,B_i\}^2\le (\alpha/\delta)X_iB_i.
\]
At a bulk site with \(Y_i>0\), the analogous error in the first negative part is bounded by \((\alpha/\delta)Y_iA_i\). At all other bulk sites the ideal negative parts vanish. By (5) and (4) the sum of the ideal squared errors is \(o(\alpha^2E)\). The map taking negative parts is 1-Lipschitz, so (7) proves
\[
 \|N_X-(\alpha/\delta)Y_b\|^2+\|N_Y-(\alpha/\delta)X_b\|^2
        =o(\alpha^2E).                                               \tag{8}
\]
The complementary bulk factors have \(\|X_b\|^2+\|Y_b\|^2=\delta^2E-|w(0)|^2\). Therefore
\[
 \|N_X\|^2+\|N_Y\|^2=(1+o(1))\alpha^2E,qquad
 \langle N_X,Y_b\rangle+\langle N_Y,X_b\rangle=(1+o(1))\alpha E.     \tag{9}
\]
This excludes bulk positivity for the root-feasible separate-kernel trial, including after scaling by \(1/g\). The general [R227 mass-one comparison](gpt-damped-trial-audit-227.md#positive-activation-trial-and-mass-one-dual) already excludes any feasible mass-one trial with norm \(o(\sqrt E)\): such a trial must have norm at least \(\sqrt E/(1+g)\). Equations (8)–(9) locate the defect, including its sign at the two canonical bulk supports.

For the R227 bulk-violation criterion, take \(m\ge0\) majorizing \(N_X,N_Y\) in the bulk, \(\mu=\langle j,m\rangle\), and normalize \(v,m\) by \(g+\mu\). The root deficit of this normalized trial is \(d_0=(1-\rho/(g+\mu))_+\). If \(d_0=o(\alpha E)\), then (6) forces \(\mu=o(\alpha E)\). Bulk disjointness and (9) give
\[
 \langle h,Hm\rangle=\langle u,m\rangle-2g\mu
 \ge\langle N_X,Y_b\rangle+\langle N_Y,X_b\rangle-2g\mu
 \ge (1-o(1))\alpha E.
\]
Pairing \(H(v+m/(2\alpha))\) with \(h\) and using \(\langle h,Hv\rangle=o(E)\) yields
\[
 \frac{\|H(v+m/(2\alpha))\|}{g+\mu}\ge(1/2-o(1))\sqrt E .
\]
Thus this separate-kernel family also fails the simultaneous smallness test for the R227 priced bulk repair. This is a statement about the R227 penalty and normalization.

## Restrictions on the root-feasible spectral test

Suppose \(E_\sigma\gtrsim E\) along a subsequence. For \(\sigma=+1\) take \(F=X\), \(A_\sigma=A\), and \(q_F=q_X\); for \(\sigma=-1\) take \(F=Y\), \(A_\sigma=B\), and \(q_F=q_Y\). Since \(0\le A_\sigma\le v\), one has \(\|A_\sigma\|^2\le4g^2+\|Hv\|^2=o(E)\). Nonnegative translates of \(F\) have nonnegative inner products, so the diagonal terms give
\[
 \|A_\sigma\|^2=\|\pi_\sigma*F\|^2
 \ge \|\pi_\sigma\|_2^2\|F\|^2\ge c^2 E_\sigma\|\pi_\sigma\|_2^2 .
\]
Here \(c=(1+\delta)/2\) is the Fourier coefficient of \(F\) on \(D_\sigma\) relative to \(h\). It follows that \(\|\pi_\sigma\|_2=o(1)\). For each fixed \(C_0>1\), Markov's inequality and (4) give
\[
 \pi_\sigma\{s:q_F(s)\ge1-C_0\alpha E_\sigma\}\ge1-1/C_0-o(1).
\]
Cauchy–Schwarz forces the cardinality of this set to diverge, and removing \(s=0\) leaves the same conclusion. In particular a factor with an active sector and a uniformly bounded number of such nonroot marks rules out the root-feasible small-energy premise. The other sector may have vanishing energy share. At least one sector is active after passing to a subsequence.

A further test uses frequency multiplication in \(Q=\widehat G\). Suppose both energy shares are bounded below, and let \(\nu_\sigma(a)=\mathbf1_{D_\sigma}W(a)/E_\sigma\). For a kernel with preserved sign \(\sigma\), set \(m=m_{-\sigma}\) and
\[
 \epsilon=\int(1-\Re m)\,d\nu_\sigma,\qquad
 \zeta=\int |m|^2\,d\nu_{-\sigma}.
\]
These are \(o(1)\) by (4) and the suppression estimate. Let \(\lambda_k=\nu_\sigma^{*k}*\widetilde\nu_\sigma^{*k}\) be the law of the ratio of two independent \(k\)-fold products of \(\nu_\sigma\) samples, with \(\widetilde\nu_\sigma(a)=\nu_\sigma(a^{-1})\). If \(z_s=\int\chi_s(a)\,d\nu_\sigma(a)\), then
\[
 \int(1-\Re m)\,d\lambda_k
   =\mathbb E_{\pi_{-\sigma}}(1-|z_s|^{2k})
   \le 2k\,\mathbb E_{\pi_{-\sigma}}(1-\Re z_s)=2k\epsilon .
\]
This uses \(1-|z|^{2k}\le k(1-|z|^2)\le2k(1-\Re z)\) for \(|z|\le1\). At every frequency \(1-\Re m+|m|^2\ge3/4\) by completing the square. Hence the probability overlap satisfies
\[
 \sum_a\min\{\lambda_k(a),\nu_{-\sigma}(a)\}
 \le \tfrac43(2k\epsilon+\zeta).
\]
A fixed positive lower bound for this overlap on the actual canonical weights at some fixed \(k\) would rule out the root-feasible spectral separation, even before the projection defect. The upper bound also tends to zero at growing \(k\) with \(k\epsilon=o(1)\). When a sector has vanishing energy share, (4) alone does not give the two corresponding relative losses. No lower bound of the required kind on the actual prime weights is established here.

The new defect holds whenever this separate-kernel trial meets the stated root and energy hypotheses, including at \(E\asymp\sqrt T\). It gives no uniform bound on the actual \(E\). The sufficient criterion \(E=o(\sqrt T)\) for the first credited tail through R227 and R220 remains open. These are exact deductions from the frozen R229 identities. No numerical replay or ordered nonzero-frequency Jacobi pairing is used.
