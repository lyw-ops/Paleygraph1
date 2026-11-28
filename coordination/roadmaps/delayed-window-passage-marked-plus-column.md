# An explicit marked correction for the current negative probe

The current negative probe admits a one-row form with a fixed explicit correction. The correction removes the mark exactly and preserves the negative-sector pairing up to a subcritical bulk-mean error. The deduction awaits independent review.

Use the actual eligible times and zero-floor \(U_t\) of the [current negative probe](delayed-window-passage-current-negative-probe.md#robust-choices-of-the-two-times). In particular \(W_tU_t=0\), \(\|W_t\|=O(R)\), and \(\|W_t\|_1=O(\sqrt n)\), for \(R=T^{1/4}\). Its penalized normalized localized ratio at an eligible \(t\) is \(\gg\delta\), where \(\delta=\kappa/\sqrt T\).

Let \(e_0\) be the unit marked row. With \(P_+=(I-J+K)/2\), set
\[
d_0=(P_+e_0)(0)=\tfrac12(1-1/n+K_{00}),\qquad
c=P_+e_0/d_0 .
\]
Flatness of \(K\) gives \(d_0=1/2+O(n^{-1/2})\). Thus \(c(0)=1\), \(Kc=c\), \(Jc=0\), and for \(i\ne0\),
\[
c_i=\frac{K_{i0}-1/n}{1-1/n+K_{00}} .
\]
Define
\[
m_t=\frac{\sum_i U_t(i)}{(n-1)U_t(0)},\qquad
S_t=U_t/U_t(0)-c-m_t\mathbf1_{i\ne0}.
\]
The marked and mean coordinates of \(S_t\) are zero. Since \(P_-c=0\) and \(P_-\mathbf1_{i\ne0}=-P_-e_0\),
\[
\langle W_t,P_-S_t\rangle
=\frac{\langle W_t,P_-U_t\rangle}{U_t(0)}
 +m_t\langle W_t,P_-e_0\rangle.
\]
The last term is \(O(\log^2(2+T)/\sqrt n)=o(\delta)\) uniformly. Here \(m_t=O(\log^2(2+T)/\sqrt n)\) by the instantaneous mass and marked bounds, and \(\langle W_t,P_-e_0\rangle=O(1)\) by flatness and \(W_t(0)=0\).

On a fixed complementary reflection cut, the signed comparison of \(S_t\) differs from \(\langle W_t,P_-S_t\rangle\) by \(O(\log^2(2+T)/T)=o(\delta)\). To obtain one cut for all candidate times, apply the [quadratic coloring estimate](delayed-window-passage-fixed-exterior-split.md#complementary-cuts-and-their-error) to the polynomial family of pairs \((W_t,S_t)\), with \(\|S_t\|=O(R\log(2+T))\). The nearby-negative deletion acts only on the transported genuine \(U_t/U_t(0)\) and costs at most \(B_W D_t^*/U_t(0)\), which was already budgeted in selecting the time. Thus the sign-specific, pruned exterior comparison on \(S_t\) is \(\gg\delta\) for the eligible times.

The local debit in this version is the explicit quantity
\[
-\tfrac12\langle W_t,c+m_t\mathbf1_{i\ne0}\rangle .
\]
The only orbit row in the transported source is \(U_t\); the correcting column and bulk mean have the stated closed formulas. A prime-uniform \(o(\delta)\) upper bound for this corrected one-row comparison would exclude the high-credit branch.
